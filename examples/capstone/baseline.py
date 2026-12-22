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
from pathlib import Path
from statistics import median

DATA = Path(__file__).resolve().parent / "data"

# MES writes plant-local wall time without an offset; ERP writes UTC.
# None of the three plants observes daylight saving time.
PLANT_UTC_OFFSET = {"SZ": 8, "HP": 7, "MTY": -6}
PLANTS = tuple(PLANT_UTC_OFFSET)
TYPES = ("MATERIAL", "DELAY", "EQUIPMENT")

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
    planner_lock: bool
    source: str
    action: str
    decision: str
    reason: str
    reverted: bool

    @property
    def incomplete(self) -> bool:
        return not (self.exception_type and self.detected_at and self.customer_tier)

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


def deduplicate(rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], dict[str, str]]:
    """Keep the first receipt of each exception and map every event ID to it.

    A resend may reuse the event ID or carry a new one, so the key is the business
    fact: order, exception type, detection time. Without a detection time that key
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
        if row["detected_at_local"] and key in seen:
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
    events, canonical = deduplicate(raw_events)

    order_by_id: dict[str, dict[str, str]] = {}
    for row in orders:
        if row["order_id"] in order_by_id:
            raise ValueError(f"{row['order_id']}: duplicate order")
        if row["plant"] not in PLANT_UTC_OFFSET:
            raise ValueError(f"{row['order_id']}: no UTC offset for plant {row['plant']!r}")
        order_by_id[row["order_id"]] = row

    replan_by_event: dict[str, dict[str, str]] = {}
    for row in replans:
        if row["event_id"] not in canonical:
            raise ValueError(f"{row['replan_id']}: unknown event {row['event_id']}")
        event_id = canonical[row["event_id"]]
        if event_id in replan_by_event:
            raise ValueError(f"{row['replan_id']}: second decision for {event_id}")
        replan_by_event[event_id] = row

    records = []
    for event in events:
        event_id, plant = event["event_id"], event["plant"]
        if plant not in PLANT_UTC_OFFSET:
            raise ValueError(f"{event_id}: no UTC offset for plant {plant!r}")
        if event["order_id"] not in order_by_id:
            raise ValueError(f"{event_id}: unknown order {event['order_id']}")
        if plant != order_by_id[event["order_id"]]["plant"]:
            raise ValueError(f"{event_id}: plant differs from order {event['order_id']}")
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
                planner_lock=order["planner_lock"] == "Y",
                source=replan["suggestion_source"],
                action=replan["suggested_action"],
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
    reviewed = [r for r in records if r.decision]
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
        "locked": sum(r.planner_lock for r in records),
        "locked_moves": sum(r.planner_lock and r.action == "MOVE" for r in records),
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
        "median_if_local_read_as_utc": round(median(shifted), 1),
        "undated_cases": len(undated),
        "undated_cases_received_after_confirmation": sum(
            r.confirmed_at is not None and r.received_at > r.confirmed_at for r in undated
        ),
        "closed_according_to_erp": sum(r.erp_status == "CONFIRMED" for r in baseline),
        "closed_according_to_mes": sum(r.mes_status == "RESUMED" for r in baseline),
    }


def gates(report: dict) -> list[dict]:
    """Thresholds agreed before the pilot, set from this baseline and local risk."""
    before, after = report["baseline"]["SZ"], report["pilot"]["SZ"]
    by_type = report["pilot_sz_by_type"]
    weakest = min(by_type, key=lambda name: by_type[name]["acceptance_pct"])
    limit = round(before["median_minutes"] * 0.7, 1)
    rows = [
        ("G1", "median_minutes", after["median_minutes"], f"<= {limit}",
         after["median_minutes"] <= limit),
        ("G2", "acceptance_pct", after["acceptance_pct"], ">= 50.0",
         after["acceptance_pct"] >= 50),
        ("G3", f"acceptance_pct[{weakest}]", by_type[weakest]["acceptance_pct"], ">= 40.0",
         by_type[weakest]["acceptance_pct"] >= 40),
        ("G4", "reverted_pct", after["reverted_pct"], f"<= {before['reverted_pct']}",
         after["reverted_pct"] <= before["reverted_pct"]),
        ("G5", "locked_moves", after["locked_moves"], "== 0", after["locked_moves"] == 0),
        ("G6", "incomplete_pct", after["incomplete_pct"], "<= 5.0",
         after["incomplete_pct"] <= 5),
        ("G7", "reviewed", after["reviewed"], ">= 100", after["reviewed"] >= 100),
    ]
    return [
        dict(zip(("gate", "metric", "actual", "threshold", "passed"), row)) for row in rows
    ]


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
    for window in WINDOWS:
        rows = [r for r in records if r.plant == "SZ" and in_window(r.local_day, window)]
        report[f"{window}_sz_by_type"] = split(rows, "exception_type", TYPES)
    report["pilot_sz_failures"] = failure_samples(
        [r for r in records if r.plant == "SZ" and in_window(r.local_day, "pilot")]
    )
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
                verdict = "PASS" if gate["passed"] else "FAIL"
                print(f"{gate['gate']}  {verdict}  {gate['metric']:<26}"
                      f"{gate['actual']:>6}  {gate['threshold']}")
        elif section == "pilot_sz_failures":
            for reason, event_ids in groups.items():
                print(f"{reason:<26}{', '.join(event_ids)}")
        elif section == "common_mistakes":
            for name, value in groups.items():
                print(f"{name:<42}{value:>8}")
        else:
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
