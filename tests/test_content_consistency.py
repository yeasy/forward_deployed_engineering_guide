"""Figures, field names and tables that several chapters share must not drift apart."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = {"zh": ROOT, "en": ROOT / "en"}
CHAPTERS = "[01][0-9]_*/*.md"

FENCE = re.compile(r"^```(\w*)\n(.*?)^```$", re.M | re.S)

# Pages and products that were retired, moved, or replaced.
RETIRED = (
    "LLM Top 10 2025",
    "genai.owasp.org/llm-top-10/",
    "Humanloop",
    "guides/trace-grading",
    "guides/graders",
    "ai-challenges.nist.gov/aria",
    "mlflow.github.io/mlflow-website",
    "docs/registry/attributes/gen-ai.md",
    "kyverno.io/docs/policy-types/cluster-policy",
    "gemini-enterprise-agent-platform",
    "scale.com/careers",
    "openai.com/api/pricing",
    "出处证明",
    "边界上下文",
    "初级护理",
)


def read(edition: str, path: str) -> str:
    return (EDITIONS[edition] / path).read_text(encoding="utf-8")


def pages(edition: str) -> list[Path]:
    root = EDITIONS[edition]
    return sorted([*root.glob(CHAPTERS), *root.glob("appendix/*.md")])


def blocks(text: str, language: str) -> list[str]:
    return [body for name, body in FENCE.findall(text) if name == language]


def rows(text: str) -> list[list[str]]:
    return [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in text.splitlines()
        if line.startswith("|")
    ]


class EditionParityTests(unittest.TestCase):
    def test_both_editions_have_the_same_blocks_and_table_rows(self):
        for page in pages("zh"):
            path = page.relative_to(ROOT).as_posix()
            zh, en = read("zh", path), read("en", path)
            with self.subTest(path):
                self.assertEqual(
                    [name for name, _ in FENCE.findall(zh)],
                    [name for name, _ in FENCE.findall(en)],
                )
                self.assertEqual(
                    [len(row) for row in rows(FENCE.sub("", zh))],
                    [len(row) for row in rows(FENCE.sub("", en))],
                )

    def test_summary_titles_match_the_pages(self):
        for edition, root in EDITIONS.items():
            entries = re.findall(r"\[([^\]]+)\]\((\d\d_[^)#]+\.md)\)", read(edition, "SUMMARY.md"))
            self.assertGreater(len(entries), 90, edition)
            for title, path in entries:
                heading = re.search(r"^#+ (.+)$", (root / path).read_text(encoding="utf-8"), re.M).group(1)
                if path.endswith("summary.md"):
                    heading = re.sub(r"^\d+\.\d+ ", "", heading)
                heading = re.sub(r"^(第.+?章)：", r"\1 ", heading)
                heading = re.sub(r"^(Chapter \d+): ", r"\1 ", heading)
                with self.subTest(edition=edition, path=path):
                    self.assertEqual(title, heading)

    def test_references_agree_between_editions(self):
        links = {
            edition: [
                # The author's own books have a separate English address.
                re.sub(r"^(https://baohua\.ai/books/[^/]+/)en/$", r"\1", link)
                for link in re.findall(r"\]\((https?://\S+?)\)", read(edition, "appendix/references.md"))
            ]
            for edition in EDITIONS
        }
        self.assertGreater(len(links["zh"]), 100)
        self.assertEqual(links["zh"], links["en"])
        self.assertEqual(len(links["zh"]), len(set(links["zh"])))

    def test_json_examples_parse_and_match(self):
        for path in ("03_architecture/3.4_contract.md", "10_llmops/10.3_trace.md"):
            zh, en = (
                [json.loads(body) for body in blocks(read(edition, path), "json")]
                for edition in EDITIONS
            )
            self.assertTrue(zh, path)
            self.assertEqual([sorted(item) for item in zh], [sorted(item) for item in en], path)

    def test_claim_ledgers_agree_row_by_row(self):
        ids = {}
        for edition in EDITIONS:
            ledger = [row for row in rows(read(edition, "appendix/claim_ledger.md")) if row[0].startswith("FDE-")]
            ids[edition] = [
                (row[0], row[1], row[2], row[5], re.findall(r"\]\((\S+?)\)", row[4])) for row in ledger
            ]
            cited = {
                claim
                for page in EDITIONS[edition].glob("14_cases/*.md")
                for claim in re.findall(r"claim-id: (FDE-[\d.]+-\d{3})", page.read_text(encoding="utf-8"))
            }
            self.assertEqual(cited, {row[0] for row in ledger}, edition)
        self.assertEqual(ids["zh"], ids["en"])

    def test_retired_sources_and_terms_stay_out(self):
        for edition in EDITIONS:
            for page in pages(edition):
                text = page.read_text(encoding="utf-8")
                for item in RETIRED:
                    with self.subTest(page=page.relative_to(ROOT).as_posix(), item=item):
                        self.assertNotIn(item, text)


class SharedFigureTests(unittest.TestCase):
    def test_each_raci_row_has_one_accountable_role(self):
        for edition in EDITIONS:
            table = [
                row[1:]
                for row in rows(read(edition, "04_delivery/4.1_team.md"))
                if len(row) == 8 and set(row[1:]) <= set("RACI")
            ]
            self.assertEqual(len(table), 5, edition)
            for row in table:
                self.assertEqual(row.count("A"), 1, (edition, row))

    def test_each_environment_keeps_a_manifest_beside_its_kustomization(self):
        for edition in EDITIONS:
            text = read(edition, "06_pipeline/6.2_gitops.md")
            found = {
                name: set(re.findall(rf"^  (\w+)/payments-callback/{re.escape(name)}$", text, re.M))
                for name in ("kustomization.yaml", "release-manifest.yaml")
            }
            self.assertEqual(found["kustomization.yaml"], {"dev", "staging", "prod"}, edition)
            self.assertEqual(*found.values(), edition)

    def test_risk_weights_sum_to_one(self):
        for edition in EDITIONS:
            text = read(edition, "07_data/7.5_operational.md")
            formula = next(line for line in text.splitlines() if "customer_priority * " in line)
            weights = [float(value) for value in re.findall(r"\* (0\.\d+)", formula)]
            self.assertEqual(len(weights), 4)
            self.assertAlmostEqual(sum(weights), 1.0)

    def test_error_budget_figures_follow_from_the_window(self):
        hours = 30 * 24
        rates = [share * hours / window for share, window in ((0.02, 1), (0.05, 6), (0.10, 72))]
        for edition in EDITIONS:
            text = read(edition, "12_operations/12.2_slo.md")
            self.assertIn(f"{hours * 60 * 0.001:.1f}", text)
            for rate in rates:
                self.assertRegex(text, rf"burn rate (of )?{rate:g}(?!\d)", edition)

    def test_approval_incident_reads_the_same_everywhere(self):
        incident = "12_operations/12.3_incident.md"
        shared = {
            incident: ("10:18", "10:24", "10:28", "11:05", "model-a + approval-v17"),
            "appendix/templates.md": ("10:18", "10:24", "10:28", "11:05", "model-a + approval-v17"),
            "12_operations/12.4_runbook.md": ("ApprovalRecommendationQualityDrop", "model-a + approval-v17"),
        }
        for edition in EDITIONS:
            for path, facts in shared.items():
                for fact in facts:
                    self.assertIn(fact, read(edition, path), (edition, path))

    def test_freeze_uses_the_actual_budget_when_review_volume_varies(self):
        budget = 10000 * 0.05
        spent = 120 / budget
        rate = (120 / 2000) / 0.05
        for edition in EDITIONS:
            template = read(edition, "appendix/templates.md")
            self.assertNotIn("burn rate 2", template)
            text = read(edition, "12_operations/12.2_slo.md")
            self.assertIn(f"{spent:.0%}", text)
            self.assertRegex(text, rf"burn rate (of |为 )?{rate:g}(?!\d)")

    def test_quality_alert_thresholds_agree_with_the_incident(self):
        runbook, incident = "12_operations/12.4_runbook.md", "12_operations/12.3_incident.md"
        # The last row with the given label must state every fact.
        expected = {
            "zh": (
                (runbook, "触发条件", ("至少 50 条", "低于 92%", "2 倍")),
                (incident, "告警", ("至少 50 条", "低于 92%", "2 倍")),
                (runbook, "何时声明事件", ("100 条", "低于 92%", "SEV-2")),
                (incident, "SEV", ("超过 100 条", "低于 92%", "SEV-2")),
                (runbook, "验证方式", ("满 200 条", "不低于 94%", "30 分钟")),
                (incident, "恢复验证", ("超过 200 条", "高于 94%")),
                ("appendix/templates.md", "时间线", ("11:35",)),
                ("appendix/templates.md", "错误预算策略", ("30 天", "5%", "3 天", "20%")),
            ),
            "en": (
                (runbook, "Trigger conditions", ("at least 50", "below 92%", "twice")),
                (incident, "Alert", ("at least 50", "below 92%", "twice")),
                (runbook, "When to declare an incident", ("100 recommendations", "below 92%", "SEV-2")),
                (incident, "SEV", ("more than 100", "below 92%", "SEV-2")),
                (runbook, "Verification", ("at least 200", "at least 94%", "30 minutes")),
                (incident, "Recovery verification", ("more than 200", "above 94%")),
                ("appendix/templates.md", "Timeline", ("11:35",)),
                ("appendix/templates.md", "Error budget policy", ("30 days", "5%", "3 days", "20%")),
            ),
        }
        for edition, checks in expected.items():
            for path, label, facts in checks:
                found = [line for line in read(edition, path).splitlines() if line.startswith(f"| {label} |")]
                self.assertTrue(found, (edition, path, label))
                for fact in facts:
                    with self.subTest(edition=edition, path=path, label=label, fact=fact):
                        self.assertIn(fact, found[-1])

    def test_trace_example_has_the_fields_the_gates_read(self):
        for edition in EDITIONS:
            trace = json.loads(blocks(read(edition, "10_llmops/10.3_trace.md"), "json")[0])
            for field in ("human_takeover", "slo_id", "feature_flag", "business_process", "actual_response_model"):
                self.assertIn(field, trace)
            self.assertIn("time_to_first_token", trace["latency_ms"])
            for field in ("acl_filter_stage", "acl_policy_version", "deny_reason", "requested_scope"):
                self.assertIn(field, trace["retrieval"])
            self.assertIn("payload_hash", json.dumps(trace["tool_calls"]))


@unittest.skipUnless(shutil.which("opa"), "opa is not installed")
class GovernancePolicyTests(unittest.TestCase):
    """The policy in 13.5 must deny empty, mistyped, or expired input."""

    REQUESTS = {
        "create_resource": {
            "resource": {"owner": "team-a", "data_classification": "internal", "cost_center": "cc-1"},
        },
        "deploy_production": {
            "change": {"tests_passed": True, "sbom_signed": True, "rollback_plan": "revert"},
            "approval": {"change_id": "CHG-1"},
        },
        "request_data_access": {
            "request": {"purpose": "reconciliation", "expires_at": "2200-01-01T00:00:00Z"},
            "approval": {"data_owner": "owner-a"},
        },
        "ai_agent_write": {
            "agent": {"tool": "create_ticket", "risk_level": "low"},
            "audit": {"trace_id": "t-1"},
        },
    }
    BROKEN = (
        ("create_resource", "resource", "owner", " "),
        ("create_resource", "resource", "cost_center", None),
        ("create_resource", "resource", "data_classification", "restricted"),
        ("deploy_production", "change", "tests_passed", "false"),
        ("deploy_production", "change", "rollback_plan", ""),
        ("deploy_production", "approval", "change_id", ""),
        ("request_data_access", "request", "expires_at", "2020-01-01T00:00:00Z"),
        ("request_data_access", "approval", "data_owner", ""),
        ("ai_agent_write", "agent", "tool", "delete_customer"),
        ("ai_agent_write", "agent", "risk_level", "high"),
        ("ai_agent_write", "audit", "trace_id", ""),
    )

    def allowed(self, policy: Path, request: dict) -> bool:
        result = subprocess.run(
            ["opa", "eval", "--format=raw", "--stdin-input", "--data", str(policy),
             "data.platform.governance.allow"],
            input=json.dumps(request), capture_output=True, text=True, check=True, timeout=30,
        )
        return json.loads(result.stdout)

    def test_only_complete_requests_pass(self):
        for edition in EDITIONS:
            source = blocks(read(edition, "13_tooling/13.5_governance.md"), "rego")
            self.assertEqual(len(source), 1, edition)
            with tempfile.TemporaryDirectory() as tmp:
                policy = Path(tmp) / "policy.rego"
                policy.write_text(source[0], encoding="utf-8")
                for action, body in self.REQUESTS.items():
                    with self.subTest(edition=edition, action=action):
                        self.assertTrue(self.allowed(policy, {"action": action, **body}))
                for action, group, field, value in self.BROKEN:
                    request = json.loads(json.dumps({"action": action, **self.REQUESTS[action]}))
                    request[group][field] = value
                    with self.subTest(edition=edition, action=action, field=field):
                        self.assertFalse(self.allowed(policy, request))


if __name__ == "__main__":
    unittest.main()
