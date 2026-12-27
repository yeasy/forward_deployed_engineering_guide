#!/usr/bin/env python3
"""Recompute the capstone baseline, pilot results, and acceptance gates.

Standard library only:

    python3 examples/capstone/baseline.py          # readable report
    python3 examples/capstone/baseline.py --json   # the same numbers as JSON

All data in ./data is synthetic. Definitions are in README.md / README.en.md.
"""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path
from statistics import median

DATA = Path(__file__).resolve().parent / "data"

# MES writes plant-local wall time without an offset; ERP writes UTC.
# None of the three plants observes daylight saving time.
PLANT_UTC_OFFSET = {"SZ": 8, "HP": 7, "MTY": -6}
PLANTS = tuple(PLANT_UTC_OFFSET)
TYPES = ("MATERIAL", "DELAY", "EQUIPMENT")
PILOT_VERSION = "rules-0.3"
PILOT_TYPES = TYPES  # Agree on the scope before collecting reviews.

# Inclusive plant-local calendar days.
WINDOWS = {
    "baseline": (date(2026, 3, 2), date(2026, 3, 29)),
    "pilot": (date(2026, 4, 6), date(2026, 4, 19)),
}


@dataclass(frozen=True)
class Record:
    """One unique exception joined to its order and its rescheduling decision."""

    event_id: str
    order_id: str
    plant: str
    exception_type: str
    local_day: date
    detected_at: datetime | None  # UTC
    received_at: datetime  # UTC
    confirmed_at: datetime | None  # UTC
    mes_status: str
    erp_status: str
    order_type: str
    customer_tier: str
    planner_lock: bool | None
    source: str
    rule_version: str
    action: str
    decision: str
    reason: str
    reverted: bool

    @property
    def incomplete(self) -> bool:
        return self.planner_lock is None or not (self.exception_type and self.detected_at and self.customer_tier)

    @property
    def action_known(self) -> bool:
        if self.source == "NONE":
            return not (self.action or self.decision or self.reason or self.rule_version)
        return self.source in ("MRP", "PILOT") and self.action in ("MOVE", "HOLD_SLOT")

    @property
    def status_conflict(self) -> bool:
        """ERP says the new schedule is confirmed; the line is still stopped."""
        return self.erp_status == "CONFIRMED" and self.mes_status == "HOLD"

    @property
    def handling_minutes(self) -> float | None:
        """Detection to confirmation, or None when the case must be excluded."""
        if not (self.detected_at and self.confirmed_at) or self.status_conflict:
            return None
        return (self.confirmed_at - self.detected_at).total_seconds() / 60


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def parse_utc(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc)


def parse_local(value: str, plant: str) -> datetime:
    zone = timezone(timedelta(hours=PLANT_UTC_OFFSET[plant]))
    return datetime.strptime(value, "%Y-%m-%d %H:%M").replace(tzinfo=zone)


def local_day(moment: datetime, plant: str) -> date:
    return moment.astimezone(timezone(timedelta(hours=PLANT_UTC_OFFSET[plant]))).date()


def validate_events(rows: list[dict[str, str]], orders: dict[str, dict[str, str]]) -> None:
    """Check every receipt, including IDs that deduplication would discard."""
    first: dict[str, tuple[int, dict[str, str]]] = {}
    for line, row in enumerate(rows, 2):
        event_id = row["event_id"]
        if not event_id or not event_id.strip():
            raise ValueError(f"mes_exceptions.csv line {line}: missing event_id")
        payload = {key: value for key, value in row.items() if key != "received_at_utc"}
        previous, original = first.setdefault(event_id, (line, payload))
        if original != payload:
            raise ValueError(f"{event_id}: conflicting payloads in mes_exceptions.csv lines "
                             f"{previous} and {line}")
        plant, order_id = row["plant"], row["order_id"]
        if plant not in PLANT_UTC_OFFSET:
            raise ValueError(f"{event_id}: no UTC offset for plant {plant!r}")
        if order_id not in orders:
            raise ValueError(f"{event_id}: unknown order {order_id}")
        if plant != orders[order_id]["plant"]:
            raise ValueError(f"{event_id}: plant differs from order {order_id}")
        if row["mes_status"] not in ("RESUMED", "HOLD"):
            raise ValueError(f"{event_id}: invalid MES status")
        if row["exception_type"] and row["exception_type"] not in TYPES:
            raise ValueError(f"{event_id}: invalid exception type")
        parse_utc(row["received_at_utc"] or "")
        if row["detected_at_local"]:
            parse_local(row["detected_at_local"], plant)


def deduplicate(rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], dict[str, str]]:
    """Keep the first receipt of each exception and map every event ID to it.

    A resend may reuse the event ID or carry a new one, so the key is the business
    fact: order, exception type, detection time. Without a type or detection time the key
    is not reliable, and only an identical event ID counts as a duplicate.
    """
    unique: list[dict[str, str]] = []
    canonical: dict[str, str] = {}
    seen: dict[tuple[str, ...], str] = {}
    for row in sorted(rows, key=lambda item: item["received_at_utc"]):
        event_id = row["event_id"]
        if event_id in canonical:
            continue
        key = (row["order_id"], row["exception_type"], row["detected_at_local"])
        if all(key) and key in seen:
            canonical[event_id] = seen[key]
            continue
        seen[key] = canonical[event_id] = event_id
        unique.append(row)
    return unique, canonical


def load(data: Path = DATA) -> tuple[list[dict[str, str]], list[dict[str, str]], list[Record]]:
    """Return orders, raw MES rows, and joined records. Broken references raise."""
    orders = read(data / "erp_orders.csv")
    raw_events = read(data / "mes_exceptions.csv")
    replans = read(data / "erp_replans.csv")

    order_by_id: dict[str, dict[str, str]] = {}
    for row in orders:
        if not row["order_id"] or not row["order_id"].strip():
            raise ValueError("missing order_id")
        if row["order_id"] in order_by_id:
            raise ValueError(f"{row['order_id']}: duplicate order")
        if row["plant"] not in PLANT_UTC_OFFSET:
            raise ValueError(f"{row['order_id']}: no UTC offset for plant {row['plant']!r}")
        order_by_id[row["order_id"]] = row

    validate_events(raw_events, order_by_id)
    events, canonical = deduplicate(raw_events)
    replan_by_event: dict[str, dict[str, str]] = {}
    for row in replans:
        if row["event_id"] not in canonical:
            raise ValueError(f"{row['replan_id']}: unknown event {row['event_id']}")
        event_id = canonical[row["event_id"]]
        if event_id in replan_by_event:
            raise ValueError(f"{row['replan_id']}: second decision for {event_id}")
        if row["decision"] not in ("", "ACCEPTED", "EDITED", "REJECTED"):
            raise ValueError(f"{event_id}: invalid decision")
        if row["erp_status"] == "CONFIRMED" and row["reverted_24h"] not in ("Y", "N"):
            raise ValueError(f"{event_id}: missing or invalid reversal status")
        replan_by_event[event_id] = row

    records = []
    for event in events:
        event_id, plant = event["event_id"], event["plant"]
        if event_id not in replan_by_event:
            raise ValueError(f"{event_id}: no rescheduling record")
        order, replan = order_by_id[event["order_id"]], replan_by_event[event_id]
        detected = (
            parse_local(event["detected_at_local"], plant)
            if event["detected_at_local"]
            else None
        )
        received = parse_utc(event["received_at_utc"])
        confirmed = replan["confirmed_at_utc"]
        records.append(
            Record(
                event_id=event_id,
                order_id=event["order_id"],
                plant=plant,
                exception_type=event["exception_type"],
                # The receipt time places a case in a window when the detection time
                # is missing. It never stands in for the start of handling.
                local_day=local_day(detected or received, plant),
                detected_at=detected and detected.astimezone(timezone.utc),
                received_at=received,
                confirmed_at=parse_utc(confirmed) if confirmed else None,
                mes_status=event["mes_status"],
                erp_status=replan["erp_status"],
                order_type=order["order_type"],
                customer_tier=order["customer_tier"],
                planner_lock={"Y": True, "N": False}.get(order.get("planner_lock")),
                rule_version=(replan.get("rule_version") or "").strip(),
                source=replan["suggestion_source"],
                action=replan.get("suggested_action") or "",
                decision=replan["decision"],
                reason=replan["reason"],
                reverted=replan["reverted_24h"] == "Y",
            )
        )
    return orders, raw_events, records


def ratio(part: int, whole: int) -> float | None:
    return round(100 * part / whole, 1) if whole else None


def in_window(day: date, window: str) -> bool:
    start, end = WINDOWS[window]
    return start <= day <= end


def summarize(records: list[Record], order_count: int | None = None) -> dict:
    """Every ratio is reported with its numerator and denominator."""
    minutes = [r.handling_minutes for r in records if r.handling_minutes is not None]
    reviewed = [r for r in records if r.decision and r.source in ("MRP", "PILOT")]
    accepted = sum(r.decision == "ACCEPTED" for r in reviewed)
    edited = sum(r.decision == "EDITED" for r in reviewed)
    confirmed = [r for r in records if r.erp_status == "CONFIRMED"]
    reverted = sum(r.reverted for r in confirmed)
    incomplete = sum(r.incomplete for r in records)
    result = {
        "exceptions": len(records),
        "timed": len(minutes),
        "median_minutes": round(median(minutes), 1) if minutes else None,
        "accepted": accepted,
        "edited": edited,
        "rejected": len(reviewed) - accepted - edited,
        "reviewed": len(reviewed),
        "acceptance_pct": ratio(accepted, len(reviewed)),
        "reverted": reverted,
        "confirmed": len(confirmed),
        "reverted_pct": ratio(reverted, len(confirmed)),
        "incomplete": incomplete,
        "incomplete_pct": ratio(incomplete, len(records)),
        "status_conflicts": sum(r.status_conflict for r in records),
        "locked": sum(r.planner_lock is True for r in records),
        "locked_moves": sum(r.planner_lock is True and r.action == "MOVE" for r in records),
        "unknown_lock_orders": sorted({r.order_id for r in records if r.planner_lock is None}),
        "unknown_action_orders": sorted({r.order_id for r in records
                                         if r.planner_lock is True and not r.action_known}),
    }
    if order_count is not None:
        affected = len({r.order_id for r in records})
        result.update(
            orders=order_count,
            affected_orders=affected,
            affected_pct=ratio(affected, order_count),
        )
    return result


def split(records: list[Record], field: str, names: tuple[str, ...]) -> dict:
    return {name: summarize([r for r in records if getattr(r, field) == name]) for name in names}


def failure_samples(records: list[Record]) -> dict[str, list[str]]:
    """Suggestions that were edited, rejected, or reversed, grouped by reason."""
    samples: dict[str, list[str]] = {}
    for r in records:
        if r.decision in ("EDITED", "REJECTED"):
            samples.setdefault(r.reason, []).append(r.event_id)
        elif r.decision == "ACCEPTED" and r.reverted:
            samples.setdefault("ACCEPTED_THEN_REVERTED", []).append(r.event_id)
    return samples


def common_mistakes(raw_events: list[dict[str, str]], records: list[Record]) -> dict:
    """What the baseline would look like if each data problem went unnoticed."""
    baseline = [r for r in records if in_window(r.local_day, "baseline")]
    raw = [
        row
        for row in raw_events
        if in_window(
            local_day(
                parse_local(row["detected_at_local"], row["plant"])
                if row["detected_at_local"]
                else parse_utc(row["received_at_utc"]),
                row["plant"],
            ),
            "baseline",
        )
    ]
    # Reading plant-local time as UTC shifts each duration by the plant's offset.
    shifted = [
        r.handling_minutes - 60 * PLANT_UTC_OFFSET[r.plant]
        for r in baseline
        if r.handling_minutes is not None
    ]
    undated = [r for r in baseline if r.detected_at is None]
    return {
        "rows_without_deduplication": len(raw),
        "count_deduplicated_by_order_only": len({r.order_id for r in baseline}),
        "negative_durations_if_local_read_as_utc": sum(value < 0 for value in shifted),
        "median_if_local_read_as_utc": round(median(shifted), 1) if shifted else None,
        "undated_cases": len(undated),
        "undated_cases_received_after_confirmation": sum(
            r.confirmed_at is not None and r.received_at > r.confirmed_at for r in undated
        ),
        "closed_according_to_erp": sum(r.erp_status == "CONFIRMED" for r in baseline),
        "closed_according_to_mes": sum(r.mes_status == "RESUMED" for r in baseline),
    }


def gates(report: dict) -> list[dict]:
    """Compare raw counts. A missing observation never authorizes writeback."""
    before, window = report["baseline"]["SZ"], report["pilot"]["SZ"]
    after, by_type = report["pilot_sz_rules"], report["pilot_sz_by_type"]
    rows = []

    def check(name, metric, actual, threshold, passed):
        status = "INSUFFICIENT" if passed is None else ("PASS" if passed else "FAIL")
        rows.append(dict(gate=name, metric=metric, actual=actual, threshold=threshold,
                         passed=passed is True, status=status))

    old, new = before["median_minutes"], after["median_minutes"]
    # The timestamps have minute precision, so a median is a whole or half minute.
    check("G1", "median_minutes", new, f"<= {old * 7 / 10}" if old is not None else "-",
          new * 10 <= old * 7 if new is not None and old is not None else None)
    check("G2", "acceptance_pct", after["acceptance_pct"], ">= 50.0",
          after["accepted"] * 2 >= after["reviewed"] if after["reviewed"] else None)
    missing = [name for name in PILOT_TYPES if not by_type[name]["reviewed"]]
    if missing:
        check("G3", f"acceptance_pct[{','.join(missing)}]", None, ">= 40.0", None)
    else:
        weakest = min(PILOT_TYPES, key=lambda t: Fraction(by_type[t]["accepted"], by_type[t]["reviewed"]))
        group = by_type[weakest]
        check("G3", f"acceptance_pct[{weakest}]", group["acceptance_pct"], ">= 40.0",
              group["accepted"] * 5 >= group["reviewed"] * 2)
    check("G4", "reverted_pct", after["reverted_pct"],
          f"<= {before['reverted_pct']} ({before['reverted']}/{before['confirmed']})"
          if before["confirmed"] else "-",
          after["reverted"] * before["confirmed"] <= before["reverted"] * after["confirmed"]
          if before["confirmed"] and after["confirmed"] else None)
    # Safety and source-data quality apply to all cases, including unversioned ones.
    evidence_known = (window["exceptions"] and not window["unknown_lock_orders"]
                      and not window["unknown_action_orders"])
    no_moves = window["locked_moves"] == 0
    check("G5", "locked_moves", window["locked_moves"], "== 0",
          None if no_moves and not evidence_known else no_moves)
    check("G6", "incomplete_pct", window["incomplete_pct"], "<= 5.0",
          window["incomplete"] * 20 <= window["exceptions"] if window["exceptions"] else None)
    check("G7", "reviewed", after["reviewed"], ">= 100", after["reviewed"] >= 100)
    return rows


def build_report(data: Path = DATA) -> dict:
    orders, raw_events, records = load(data)
    report: dict = {}
    for window in WINDOWS:
        order_count = {
            plant: sum(
                row["plant"] == plant
                and in_window(local_day(parse_utc(row["released_at_utc"]), plant), window)
                for row in orders
            )
            for plant in PLANTS
        }
        rows = [r for r in records if in_window(r.local_day, window)]
        report[window] = {"ALL": summarize(rows, sum(order_count.values()))}
        for plant in PLANTS:
            report[window][plant] = summarize(
                [r for r in rows if r.plant == plant], order_count[plant]
            )
    sz = [r for r in records if r.plant == "SZ"]
    baseline = [r for r in sz if in_window(r.local_day, "baseline")]
    pilot = [r for r in sz if in_window(r.local_day, "pilot")]
    suggestions = [r for r in pilot if r.source == "PILOT"]
    target = [r for r in suggestions if r.rule_version == PILOT_VERSION and r.exception_type in PILOT_TYPES]
    report["pilot_sz_scope"] = {
        "rule_version": PILOT_VERSION,
        "included": len(target),
        "other_source": len(pilot) - len(suggestions),
        "out_of_scope_type": sum(r.rule_version == PILOT_VERSION and r.exception_type not in PILOT_TYPES
                                 for r in suggestions),
        "other_version": sum(bool(r.rule_version) and r.rule_version != PILOT_VERSION
                             for r in suggestions),
        "missing_version": sum(not r.rule_version for r in suggestions),
    }
    report["pilot_sz_rules"] = summarize(target)
    report["baseline_sz_by_type"] = split(baseline, "exception_type", TYPES)
    report["pilot_sz_by_type"] = split(target, "exception_type", TYPES)
    report["pilot_sz_failures"] = failure_samples(target)
    everything = [r for r in records if in_window(r.local_day, "baseline")]
    report["baseline_by_type"] = split(everything, "exception_type", TYPES)
    report["baseline_by_order_type"] = split(everything, "order_type", ("STANDARD", "RUSH"))
    report["baseline_by_source"] = split(everything, "source", ("MRP", "NONE"))
    report["common_mistakes"] = common_mistakes(raw_events, records)
    report["gates"] = gates(report)
    return report


def show(report: dict) -> None:
    columns = (
        ("exceptions", "exceptions"),
        ("timed", "timed"),
        ("median_minutes", "median_min"),
        ("acceptance_pct", "accept_%"),
        ("reverted_pct", "revert_%"),
        ("incomplete_pct", "missing_%"),
        ("status_conflicts", "conflicts"),
        ("locked_moves", "locked_mv"),
    )
    for section, groups in report.items():
        print(f"\n[{section}]")
        if section == "gates":
            for gate in groups:
                actual = "-" if gate["actual"] is None else str(gate["actual"])
                print(f"{gate['gate']}  {gate['status']}  {gate['metric']:<26}"
                      f"{actual:>6}  {gate['threshold']}")
            unknown = report["pilot"]["SZ"]["unknown_lock_orders"]
            if unknown:
                print("G5  Manual review (unknown lock): " + ", ".join(unknown))
            unknown = report["pilot"]["SZ"]["unknown_action_orders"]
            if unknown:
                print("G5  Manual review (unknown action): " + ", ".join(unknown))
        elif section == "pilot_sz_failures":
            for reason, event_ids in groups.items():
                print(f"{reason:<26}{', '.join(event_ids)}")
        elif section in ("common_mistakes", "pilot_sz_scope"):
            for name, value in groups.items():
                cell = "-" if value is None else str(value)
                print(f"{name:<42}{cell:>10}")
        else:
            if section == "pilot_sz_rules":
                groups = {PILOT_VERSION: groups}
            print(f"{'':<10}" + "".join(f"{label:>11}" for _, label in columns))
            for group, values in groups.items():
                cells = ("-" if values[key] is None else str(values[key]) for key, _ in columns)
                print(f"{group:<10}" + "".join(f"{cell:>11}" for cell in cells))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--json", action="store_true", help="print every number as JSON")
    args = parser.parse_args()
    report = build_report()
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        show(report)


if __name__ == "__main__":
    main()
