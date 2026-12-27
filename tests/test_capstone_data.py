"""The capstone script must catch the planted data problems, and the book must quote its output."""

from __future__ import annotations

import contextlib
import csv
import io
import importlib.util
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "capstone"


def load_module():
    spec = importlib.util.spec_from_file_location("capstone_baseline", EXAMPLE / "baseline.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


baseline = load_module()

PAGES = {
    "zh": (ROOT / "appendix/capstone_answer.md", ROOT / "01_role/1.2_field.md"),
    "en": (ROOT / "en/appendix/capstone_answer.md", ROOT / "en/01_role/1.2_field.md"),
}


def event(event_id, received, *, order="SO-1", kind="MATERIAL", detected="2026-03-03 09:00"):
    return {
        "event_id": event_id,
        "order_id": order,
        "exception_type": kind,
        "detected_at_local": detected,
        "received_at_utc": received,
    }


def table_rows(text: str) -> list[list[str]]:
    return [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in text.splitlines()
        if line.startswith("|")
    ]


class DefinitionTests(unittest.TestCase):
    def test_resends_merge_whether_or_not_the_event_id_changes(self):
        unique, canonical = baseline.deduplicate(
            [
                event("EV-3", "2026-03-03T01:30Z"),
                event("EV-1", "2026-03-03T01:02Z"),
                event("EV-1", "2026-03-03T01:20Z"),
            ]
        )
        self.assertEqual([row["event_id"] for row in unique], ["EV-1"])
        self.assertEqual(canonical, {"EV-1": "EV-1", "EV-3": "EV-1"})

    def test_distinct_exceptions_on_one_order_stay_separate(self):
        unique, _ = baseline.deduplicate(
            [
                event("EV-1", "2026-03-03T01:02Z"),
                event("EV-2", "2026-03-03T01:03Z", kind="EQUIPMENT"),
                event("EV-3", "2026-03-04T01:03Z", detected="2026-03-04 09:00"),
            ]
        )
        self.assertEqual(len(unique), 3)

    def test_missing_detection_time_is_not_a_deduplication_key(self):
        unique, _ = baseline.deduplicate(
            [
                event("EV-1", "2026-03-03T01:02Z", detected=""),
                event("EV-2", "2026-03-05T01:02Z", detected=""),
            ]
        )
        self.assertEqual(len(unique), 2)

    def test_local_time_is_converted_with_the_plant_offset(self):
        for plant, expected in (("SZ", "01:00"), ("HP", "02:00"), ("MTY", "15:00")):
            local = baseline.parse_local("2026-03-03 09:00", plant)
            self.assertEqual(local.astimezone(baseline.timezone.utc).strftime("%H:%M"), expected)

    def test_conflicting_or_incomplete_cases_have_no_handling_time(self):
        _, _, records = baseline.load()
        conflicts = [r for r in records if r.status_conflict]
        undated = [r for r in records if r.detected_at is None]
        self.assertTrue(conflicts and undated)
        self.assertTrue(all(r.handling_minutes is None for r in conflicts + undated))
        self.assertTrue(
            all(r.handling_minutes > 0 for r in records if r.handling_minutes is not None)
        )


class BrokenExportTests(unittest.TestCase):
    def mutate(self, name, change):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            shutil.copytree(EXAMPLE / "data", data)
            rows = baseline.read(data / name)
            change(rows)
            with (data / name).open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, list(rows[0]), lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
            return baseline.load(data)

    def test_broken_references_stop_the_calculation(self):
        cases = {
            "unknown order": ("mes_exceptions.csv", lambda rows: rows[0].update(order_id="SO-X")),
            "no UTC offset": ("mes_exceptions.csv", lambda rows: rows[0].update(plant="XX")),
            "unknown event": ("erp_replans.csv", lambda rows: rows[0].update(event_id="EV-X")),
            "second decision": (
                "erp_replans.csv",
                lambda rows: rows[0].update(event_id=rows[1]["event_id"]),
            ),
            "no rescheduling record": ("erp_replans.csv", lambda rows: rows.pop(0)),
            "duplicate order": ("erp_orders.csv", lambda rows: rows.append(dict(rows[0]))),
            "plant differs": (
                "mes_exceptions.csv",
                lambda rows: rows[0].update(plant="HP" if rows[0]["plant"] != "HP" else "SZ"),
            ),
        }
        for message, (name, change) in cases.items():
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.mutate(name, change)


class GateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.data = Path(tmp.name) / "data"
        shutil.copytree(EXAMPLE / "data", self.data)

    def change(self, name, edit):
        path = self.data / name
        rows = baseline.read(path)
        fields = list(rows[0])
        edit(rows)
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fields)
            writer.writeheader()
            writer.writerows(rows)

    @staticmethod
    def gate(report, name):
        return next(row for row in report["gates"] if row["gate"] == name)

    def test_lock_evidence(self):
        orders = {"SO-0315", "SO-0349"}
        for lock in ("Y", "N", "", "?", "n"):
            with self.subTest(lock=lock):
                def edit(rows):
                    for row in rows:
                        if row["order_id"] in orders:
                            row["planner_lock"] = lock
                self.change("erp_orders.csv", edit)
                report = baseline.build_report(self.data)
                gate = self.gate(report, "G5")
                self.assertEqual(gate["passed"], lock == "N")
                if lock not in ("Y", "N"):
                    self.assertEqual(gate["status"], "INSUFFICIENT")
                    self.assertEqual(set(report["pilot"]["SZ"]["unknown_lock_orders"]), orders)
                    self.assertFalse(self.gate(report, "G6")["passed"])
                    self.assertIn("SO-0315", self.display(report))

    def test_action_evidence_for_locked_orders(self):
        for action, status in (("", "INSUFFICIENT"), ("?", "INSUFFICIENT"),
                               ("HOLD_SLOT", "PASS")):
            with self.subTest(action=action):
                def edit(rows):
                    for row in rows:
                        if row["event_id"] in ("EV-0067", "EV-0073"):
                            row["suggested_action"] = action
                self.change("erp_replans.csv", edit)
                report = baseline.build_report(self.data)
                self.assertEqual(self.gate(report, "G5")["status"], status)
                if status == "INSUFFICIENT":
                    self.assertEqual(report["pilot"]["SZ"]["unknown_action_orders"],
                                     ["SO-0315", "SO-0349"])
                    self.assertIn("SO-0315, SO-0349", self.display(report))

    def test_no_suggestion_is_distinct_from_a_missing_action(self):
        def edit(rows):
            for row in rows:
                if row["event_id"] in ("EV-0067", "EV-0073"):
                    row.update(suggestion_source="NONE", rule_version="", suggested_action="",
                               decision="", reason="")
        self.change("erp_replans.csv", edit)
        report = baseline.build_report(self.data)
        self.assertEqual(self.gate(report, "G5")["status"], "PASS")

    def test_known_locked_move_still_fails_with_another_action_missing(self):
        def edit(rows):
            next(r for r in rows if r["event_id"] == "EV-0067")["suggested_action"] = ""
        self.change("erp_replans.csv", edit)
        report = baseline.build_report(self.data)
        self.assertEqual(self.gate(report, "G5")["status"], "FAIL")
        self.assertEqual(len(report["pilot"]["SZ"]["unknown_action_orders"]), 1)

    def display(self, report):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            baseline.show(report)
        return output.getvalue()

    def test_validate_resends_before_deduplication(self):
        for update in (dict(order_id="ABSENT"), dict(plant="SZ"),
                       dict(exception_type="DELAY"), dict(mes_status="HOLD"),
                       dict(detected_at_local="2026-03-04 10:37")):
            with self.subTest(update=update):
                def edit(rows):
                    resend = dict(rows[0], received_at_utc="2026-03-04T03:48Z", **update)
                    rows[1:] = [r for r in rows[1:] if r["event_id"] != "EV-0001"]
                    rows.insert(1, resend)
                self.change("mes_exceptions.csv", edit)
                with self.assertRaisesRegex(ValueError, r"EV-0001.*2.*3"):
                    baseline.build_report(self.data)

    def test_missing_or_invalid_identifiers_and_receipt(self):
        for update in (dict(event_id=""), dict(received_at_utc="invalid"), dict(order_id="")):
            with self.subTest(update=update):
                def edit(rows):
                    rows[1:] = [r for r in rows[1:] if r["event_id"] not in ("", "EV-0001")]
                    rows.insert(1, dict(rows[0], **update))
                self.change("mes_exceptions.csv", edit)
                with self.assertRaises(ValueError):
                    baseline.build_report(self.data)

    def add_reviews(self, count, source="PILOT", version="rules-0.3", *, missing=0, reversed_=0, prefix=""):
        """Add Suzhou cases that differ only in the conditions under test."""
        orders, events, replans = [], [], []
        for n in range(count):
            key = f"{prefix}{source}-{version}-{n}"
            orders.append(dict(order_id=key, plant="SZ", order_type="STANDARD", planner_lock="N",
                               customer_tier="" if n < missing else "C",
                               released_at_utc="2026-04-06T00:00Z"))
            events.append(dict(event_id=key, order_id=key, plant="SZ", mes_status="RESUMED",
                               exception_type=baseline.TYPES[n % 3], detected_at_local="2026-04-07 09:00",
                               received_at_utc="2026-04-07T01:02Z"))
            replans.append(dict(replan_id=key, event_id=key, suggestion_source=source,
                                rule_version=version, suggested_action="MOVE", decision="ACCEPTED",
                                erp_status="CONFIRMED", confirmed_at_utc="2026-04-07T01:25Z",
                                reverted_24h="Y" if n < reversed_ else "N"))
        for name, extra in (("erp_orders.csv", orders), ("mes_exceptions.csv", events),
                            ("erp_replans.csv", replans)):
            self.change(name, lambda rows: rows.extend(extra))

    def test_pilot_evidence_is_version_and_source_specific(self):
        original = baseline.build_report(self.data)
        self.add_reviews(78, version="rules-0.2")
        self.add_reviews(2, version="")
        self.add_reviews(1, source="MRP")
        report = baseline.build_report(self.data)
        self.assertEqual(self.gate(report, "G7")["actual"], 22)
        self.assertFalse(self.gate(report, "G7")["passed"])
        self.assertEqual(report["pilot_sz_by_type"], original["pilot_sz_by_type"])
        self.assertEqual(report["pilot_sz_failures"], original["pilot_sz_failures"])
        for name in ("G1", "G2", "G3", "G4"):
            self.assertEqual(self.gate(report, name), self.gate(original, name))
        self.assertEqual(report["pilot_sz_scope"]["other_version"], 78)
        self.assertEqual(report["pilot_sz_scope"]["missing_version"], 2)
        self.assertEqual(report["pilot_sz_scope"]["other_source"], 1)
        self.add_reviews(78)
        self.assertTrue(self.gate(baseline.build_report(self.data), "G7")["passed"])

    def test_overruns_block_writeback_even_when_display_rounds_to_the_limit(self):
        def unlock(rows):
            for row in rows:
                if row["order_id"] in {"SO-0315", "SO-0349"}:
                    row["planner_lock"] = "N"
        self.change("erp_orders.csv", unlock)
        # Start with 22 cases, one incomplete and one reversed.
        self.add_reviews(97, missing=5)
        report = baseline.build_report(self.data)
        self.assertEqual(self.gate(report, "G6")["actual"], 5.0)
        self.assertEqual([g["gate"] for g in report["gates"] if not g["passed"]], ["G6"])
        self.add_reviews(101, reversed_=16, prefix="extra")
        report = baseline.build_report(self.data)
        self.assertEqual(self.gate(report, "G4")["actual"], 7.7)
        self.assertEqual([g["gate"] for g in report["gates"] if not g["passed"]], ["G4"])

    def test_percentages_use_counts_on_both_sides_of_the_cutoff(self):
        for gate, field, numerator, denominator, cases in (
            ("G2", "acceptance_pct", "accepted", "reviewed", [(4999, 10000), (1, 2), (5001, 10000)]),
            ("G3", "acceptance_pct", "accepted", "reviewed", [(3999, 10000), (2, 5), (4001, 10000)]),
            ("G4", "reverted_pct", "reverted", "confirmed", [(17, 220), (2, 26), (16, 220)]),
            ("G6", "incomplete_pct", "incomplete", "exceptions", [(6, 119), (6, 120), (6, 121)]),
        ):
            for (part, whole), expected in zip(cases, (False, True, True)):
                with self.subTest(gate=gate, part=part, whole=whole):
                    report = baseline.build_report(self.data)
                    summary = report["pilot"]["SZ"]
                    if gate == "G3":
                        summary = report["pilot_sz_by_type"]["EQUIPMENT"]
                    elif gate in ("G2", "G4"):
                        summary = report["pilot_sz_rules"]
                    summary.update({numerator: part, denominator: whole, field: baseline.ratio(part, whole)})
                    report["gates"] = baseline.gates(report)
                    self.assertEqual(self.gate(report, gate)["passed"], expected)

    def test_unobserved_type_and_missing_durations_do_not_abort_the_report(self):
        def edit(rows):
            for row in rows:
                if row["plant"] == "SZ" and row["exception_type"] == "EQUIPMENT":
                    row["exception_type"] = "DELAY"
        self.change("mes_exceptions.csv", edit)
        report = baseline.build_report(self.data)
        gate = self.gate(report, "G3")
        self.assertFalse(gate["passed"])
        self.assertIn("EQUIPMENT", gate["metric"])
        self.assertEqual(gate["status"], "INSUFFICIENT")
        self.assertIn("INSUFFICIENT", self.display(report))

        def clear(rows):
            for row in rows:
                row["confirmed_at_utc"] = ""
                row["erp_status"] = "OPEN"
                row["decision"] = ""
        self.change("erp_replans.csv", clear)
        report = baseline.build_report(self.data)
        self.assertEqual(len(report["gates"]), 7)
        for name in ("G1", "G2", "G3", "G4"):
            self.assertEqual(self.gate(report, name)["status"], "INSUFFICIENT")
            self.assertFalse(self.gate(report, name)["passed"])
        self.assertIn("INSUFFICIENT", self.display(report))


class PublishedNumberTests(unittest.TestCase):
    """Recompute each published table instead of pinning its text."""

    @classmethod
    def setUpClass(cls):
        cls.report = baseline.build_report()

    def share(self, language, group, part, whole, pct):
        text = f"{group[part]}/{group[whole]}"
        return text + (f"（{group[pct]}%）" if language == "zh" else f" ({group[pct]}%)")

    def test_baseline_table_matches_the_script(self):
        groups = [self.report["baseline"][name] for name in ("ALL", "SZ", "HP", "MTY")]
        for language, (answer, _) in PAGES.items():
            rows = [row[1:] for row in table_rows(answer.read_text(encoding="utf-8"))]
            expected = [[str(g[key]) for g in groups] for key in ("exceptions", "median_minutes", "timed")]
            expected += [
                [self.share(language, g, *keys) for g in groups]
                for keys in (
                    ("affected_orders", "orders", "affected_pct"),
                    ("accepted", "reviewed", "acceptance_pct"),
                    ("reverted", "confirmed", "reverted_pct"),
                    ("incomplete", "exceptions", "incomplete_pct"),
                )
            ]
            for cells in expected:
                with self.subTest(language=language, cells=cells):
                    self.assertIn(cells, rows)

    def test_type_table_matches_the_script(self):
        by_type, by_order = self.report["baseline_by_type"], self.report["baseline_by_order_type"]
        groups = [by_type[name] for name in ("MATERIAL", "DELAY", "EQUIPMENT")]
        groups += [by_order[name] for name in ("STANDARD", "RUSH")]
        for language, (answer, _) in PAGES.items():
            table = [row[1:] for row in table_rows(answer.read_text(encoding="utf-8"))]
            expected = [[str(g[key]) for g in groups] for key in ("exceptions", "median_minutes", "timed")]
            expected += [
                [self.share(language, g, *keys) for g in groups]
                for keys in (
                    ("accepted", "reviewed", "acceptance_pct"),
                    ("reverted", "confirmed", "reverted_pct"),
                    ("incomplete", "exceptions", "incomplete_pct"),
                )
            ]
            for cells in expected:
                with self.subTest(language=language, cells=cells):
                    self.assertIn(cells, table)

    def test_every_failed_suggestion_is_listed_under_its_reason(self):
        groups = {frozenset(ids) for ids in self.report["pilot_sz_failures"].values()}
        for answer, _ in PAGES.values():
            listed = {
                frozenset(re.findall(r"EV-\d+", row[1]))
                for row in table_rows(answer.read_text(encoding="utf-8"))
                if len(row) == 3 and "EV-" in row[1]
            }
            self.assertEqual(listed, groups)

    def test_undated_cases_all_arrived_after_confirmation(self):
        mistakes = self.report["common_mistakes"]
        self.assertEqual(
            mistakes["undated_cases"], mistakes["undated_cases_received_after_confirmation"]
        )

    def test_readme_explains_every_decision_and_reason(self):
        used = {
            row[field]
            for row in baseline.read(EXAMPLE / "data" / "erp_replans.csv")
            for field in ("decision", "reason", "suggested_action", "suggestion_source", "erp_status")
            if row[field]
        }
        for name in ("README.md", "README.en.md"):
            text = (EXAMPLE / name).read_text(encoding="utf-8")
            self.assertEqual({value for value in used if f"`{value}`" not in text}, set(), name)

    def test_gate_table_matches_the_script(self):
        for language, (answer, _) in PAGES.items():
            rows = {
                row[0][:2]: row
                for row in table_rows(answer.read_text(encoding="utf-8"))
                if row[0][:1] == "G" and row[0][1:2].isdigit()
            }
            self.assertEqual(sorted(rows), [gate["gate"] for gate in self.report["gates"]])
            for gate in self.report["gates"]:
                _, _, pilot, threshold, verdict = rows[gate["gate"]]
                with self.subTest(language=language, gate=gate["gate"]):
                    self.assertIn(str(gate["actual"]), pilot)
                    self.assertEqual("**" in verdict, not gate["passed"])
                    if gate["gate"] == "G1":
                        self.assertIn(gate["threshold"].split()[-1], threshold)

    def test_prose_figures_match_the_script(self):
        report = self.report
        before, after = report["baseline"], report["pilot"]
        mistakes = report["common_mistakes"]
        by_type, pilot_type = report["baseline_by_type"], report["pilot_sz_by_type"]
        answer_figures = [
            mistakes["rows_without_deduplication"],
            mistakes["count_deduplicated_by_order_only"],
            f"−{abs(mistakes['median_if_local_read_as_utc']):.0f}",
            mistakes["closed_according_to_erp"],
            mistakes["closed_according_to_mes"],
            *(group["exceptions"] for group in by_type.values()),
            *(f"{g['accepted']}/{g['reviewed']}" for g in pilot_type.values()),
            f"{after['SZ']['affected_pct']}%",
            *(window[plant]["median_minutes"] for window in (before, after) for plant in ("HP", "MTY")),
            f"{after['SZ']['reverted']}/{after['SZ']['confirmed']}",
        ]
        field_figures = [
            *(group["exceptions"] for group in by_type.values()),
            before["ALL"]["exceptions"],
            before["ALL"]["timed"],
            before["ALL"]["median_minutes"],
            before["ALL"]["accepted"],
            before["ALL"]["reviewed"],
            before["MTY"]["exceptions"],
            before["MTY"]["incomplete"],
            before["SZ"]["timed"],
            before["SZ"]["median_minutes"],
            after["SZ"]["timed"],
            after["SZ"]["median_minutes"],
            after["SZ"]["accepted"],
            after["SZ"]["reviewed"],
            after["SZ"]["locked_moves"],
        ]
        for language, (answer, field) in PAGES.items():
            for page, figures in ((answer, answer_figures), (field, field_figures)):
                text = page.read_text(encoding="utf-8")
                for figure in figures:
                    with self.subTest(language=language, page=page.name, figure=figure):
                        self.assertRegex(text, rf"(?<![\d.]){str(figure)}(?![\d.]*\d)")

    def test_published_row_counts_match_the_files(self):
        counts = [
            len(baseline.read(EXAMPLE / "data" / name))
            for name in ("erp_orders.csv", "mes_exceptions.csv", "erp_replans.csv")
        ]
        for prefix in ("", "en/"):
            text = (ROOT / prefix / "appendix/capstone.md").read_text(encoding="utf-8")
            for count in counts:
                self.assertRegex(text, rf"(?<!\d){count}(?!\d)")

    def test_locked_order_regressions_named_in_the_answer_exist(self):
        _, _, records = baseline.load()
        locked = {
            r.event_id
            for r in records
            if r.source == "PILOT" and r.planner_lock and r.action == "MOVE"
        }
        self.assertEqual(len(locked), self.report["pilot"]["SZ"]["locked_moves"])
        for answer, _ in PAGES.values():
            text = answer.read_text(encoding="utf-8")
            for event_id in locked:
                self.assertIn(event_id, text)


if __name__ == "__main__":
    unittest.main()
