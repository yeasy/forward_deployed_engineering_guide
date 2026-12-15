from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
EXPECTED = ("ci.yaml", "preview-pdf.yml", "auto-release.yml", "dependabot-automerge.yml")
PUBLICATION = ("ci.yaml", "preview-pdf.yml", "auto-release.yml")
FULL_SHA = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")
REPOSITORY = "owner/repo"
SHA = "a" * 40
STEPS = (
    "Synchronize mutable preview tag",
    "Create or update preview release",
    "Replace preview assets",
)


FAKE_GH = r'''#!/usr/bin/env python3
import json, os, sys
args = sys.argv[1:]
with open(os.environ["GH_LOG"], "a", encoding="utf-8") as stream:
    stream.write(json.dumps(args) + "\n")
scenario = os.environ["GH_SCENARIO"]
repo, sha = "owner/repo", "a" * 40
get_ref = ["api", "--include", "--method", "GET", f"repos/{repo}/git/ref/tags/preview-pdf"]
patch_ref = ["api", "--silent", "--method", "PATCH", f"repos/{repo}/git/refs/tags/preview-pdf", "--raw-field", f"sha={sha}", "--field", "force=true"]
post_ref = ["api", "--silent", "--method", "POST", f"repos/{repo}/git/refs", "--raw-field", "ref=refs/tags/preview-pdf", "--raw-field", f"sha={sha}"]
view = ["release", "view", "preview-pdf"]
edit = ["release", "edit", "preview-pdf", "--title", "Latest Preview Publications", "--notes-file", "dist/release-notes.md", "--prerelease"]
create = ["release", "create", "preview-pdf", "--title", "Latest Preview Publications", "--notes-file", "dist/release-notes.md", "--prerelease", "--latest=false", "--verify-tag"]
upload = ["release", "upload", "preview-pdf", "dist/forward_deployed_engineering_guide.pdf", "dist/forward_deployed_engineering_guide-en.pdf", "dist/forward_deployed_engineering_guide.html", "dist/SHA256SUMS", "--clobber"]
if os.environ.get("GH_REPO") != repo:
    raise SystemExit(2)
if args == get_ref:
    if scenario == "ref_404_exit2":
        print("HTTP/2.0 404 Not Found"); raise SystemExit(2)
    if scenario.startswith("ref_network"):
        print("network failure", file=sys.stderr); raise SystemExit(1)
    for code in ("401", "403", "404", "429", "503"):
        if scenario.startswith(f"ref_{code}"):
            print(f"HTTP/2.0 {code} Error"); print(code, file=sys.stderr); raise SystemExit(1)
    print("HTTP/2.0 200 OK"); raise SystemExit(0)
if args == view:
    if "release_missing_exit2" in scenario:
        print("release not found", file=sys.stderr); raise SystemExit(2)
    if "release_missing" in scenario:
        print("release not found", file=sys.stderr); raise SystemExit(1)
    if "release_network" in scenario:
        print("network failure", file=sys.stderr); raise SystemExit(1)
    for code in ("401", "403", "404", "429", "503"):
        if f"release_{code}" in scenario:
            print(code, file=sys.stderr); raise SystemExit(1)
    raise SystemExit(0)
if args in (patch_ref, post_ref, edit, create, upload):
    raise SystemExit(0)
print(f"unexpected argv: {args!r}", file=sys.stderr); raise SystemExit(2)
'''


def job_text(text: str, name: str) -> str:
    marker = f"  {name}:\n"
    start = text.index(marker) + len(marker)
    next_job = re.search(r"(?m)^  [A-Za-z0-9_-]+:\n", text[start:])
    end = start + next_job.start() if next_job else len(text)
    return text[start:end]


def step_names(text: str) -> list[str]:
    parts = text.split("\n  publish:\n", 1)
    if len(parts) != 2:
        return []
    publish = parts[1]
    return [
        match.group(1).strip()
        for match in re.finditer(r"(?m)^      - name:\s*(.+?)\s*$", publish)
        if match.group(1).strip() in STEPS
    ]


def step_script(text: str, name: str) -> str:
    marker = f"      - name: {name}\n"
    start = text.index(marker) + len(marker)
    run = text.index("        run: |\n", start) + len("        run: |\n")
    end = text.find("\n      - name:", run)
    return textwrap.dedent(text[run : end if end >= 0 else len(text)])


class ReleaseWorkflowTests(unittest.TestCase):
    def text(self, name: str) -> str:
        return (WORKFLOWS / name).read_text(encoding="utf-8")

    def test_all_actions_are_full_sha_pinned_and_permissions_default_deny(self):
        failures = []
        for name in EXPECTED:
            text = self.text(name)
            self.assertIn("\npermissions: {}\n", text, name)
            lines = text.splitlines()
            for number, line in enumerate(lines, 1):
                match = re.search(r"\buses:\s*([^\s#]+)(?:\s+#\s*(\S+))?", line)
                if match:
                    action, version = match.groups()
                    shared_automerge = (
                        name == "dependabot-automerge.yml"
                        and action.startswith("yeasy/AgentGo/.github/actions/dependency-automerge@")
                    )
                    if not FULL_SHA.fullmatch(action) or (
                        not shared_automerge and not (version or "").startswith("v")
                    ):
                        failures.append(f"{name}:{number}:{line.strip()}")
                if "uses: actions/checkout@" in line:
                    self.assertIn("persist-credentials: false", "\n".join(lines[number - 1 : number + 8]))
        self.assertEqual(failures, [])

    def test_shared_dependency_merge_requires_successful_checks(self):
        text = self.text("dependabot-automerge.yml")
        self.assertRegex(
            text, r"yeasy/AgentGo/\.github/actions/dependency-automerge@[0-9a-f]{40}"
        )
        self.assertIn("required-checks: '[\"check-commit-identity\",\"build\"]'", text)
        self.assertIn("github.event.workflow_run.event == 'pull_request'", text)
        self.assertIn("github.event.workflow_run.conclusion == 'success'", text)
        self.assertIn("inputs.dry_run", text)
        self.assertIn("default: true", text)

    def test_printed_contents_keep_nested_sections(self):
        output = (ROOT / "book.yaml").read_text(encoding="utf-8").split("\noutput:\n", 1)[1]
        self.assertRegex(output, r"(?m)^  toc: true$")
        self.assertRegex(output, r"(?m)^  toc_max_depth: 0$")

    def test_publication_builds_are_read_only_complete_and_fail_closed(self):
        for name in PUBLICATION:
            text = self.text(name)
            build = job_text(text, "build")
            self.assertIn("permissions:\n      contents: read", build, name)
            install_channel = '"$MDPRESS_CHANNEL"' if name == "ci.yaml" else "locked"
            self.assertIn(f"bash tools/install-mdpress-ci.sh {install_channel}", build, name)
            self.assertIn("python3-pikepdf", text, name)
            self.assertRegex(
                text,
                r'--output ("?dist/\S+\.pdf"?)\s+/usr/bin/python3 tools/apply_cover\.py \1\s',
                f"{name}: apply the linked cover to the built PDF before verification",
            )
            for marker in (
                "python3 -m unittest discover",
                "PANDOC_SHA256",
                "sha256sum -c -",
                "npm ci --prefix tools/mermaid --ignore-scripts",
                "tools/render_mermaid.py",
                "--strict",
                "tools/build_html_reader.py",
                "tools/verify_artifacts.py",
                "SHA256SUMS",
                "if-no-files-found: error",
            ):
                self.assertIn(marker, text, f"{name}: {marker}")
            self.assertNotIn("continue-on-error: true", text)
        package = json.loads((ROOT / "tools/mermaid/package.json").read_text(encoding="utf-8"))
        lock = json.loads((ROOT / "tools/mermaid/package-lock.json").read_text(encoding="utf-8"))
        dependency = "@mermaid-js/mermaid-cli"
        pinned = package["dependencies"][dependency]
        self.assertIsNotNone(
            re.fullmatch(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", pinned),
            "mermaid-cli must be pinned to an exact version",
        )
        self.assertGreaterEqual(lock["lockfileVersion"], 3)
        self.assertEqual(
            lock["packages"][""]["dependencies"][dependency],
            pinned,
            "lockfile root dependency must match package.json",
        )
        self.assertEqual(
            lock["packages"][f"node_modules/{dependency}"]["version"],
            pinned,
            "resolved mermaid-cli version must match package.json",
        )

    def test_release_is_attested_and_write_permissions_are_isolated(self):
        auto = self.text("auto-release.yml")
        release = job_text(auto, "release")
        self.assertIn("contents: write", release)
        self.assertIn("id-token: write", release)
        self.assertIn("attestations: write", release)
        self.assertIn("actions/attest-build-provenance@", release)
        self.assertRegex(release, r"(?s)subject-path:.*?\.pdf.*?\.html.*?SHA256SUMS")
        self.assertRegex(release, r"(?s)files:.*?\.pdf.*?\.html.*?SHA256SUMS")
        self.assertIn("fail_on_unmatched_files: true", release)
        preview = self.text("preview-pdf.yml")
        self.assertIn("contents: write", job_text(preview, "publish"))
        self.assertNotIn("contents: write", job_text(preview, "build"))

    def run_preview(self, scenario: str, *, repo: str = REPOSITORY, sha: str = SHA):
        text = self.text("preview-pdf.yml")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            fake = root / "gh"
            fake.write_text(FAKE_GH, encoding="utf-8")
            fake.chmod(0o755)
            log = root / "log"
            env = os.environ.copy()
            env.update({"PATH": f"{root}{os.pathsep}{env['PATH']}", "GH_LOG": str(log), "GH_SCENARIO": scenario, "GH_REPO": repo, "GITHUB_SHA": sha, "GH_TOKEN": "test"})
            result = None
            for name in step_names(text):
                result = subprocess.run(["/bin/bash", "-c", step_script(text, name)], cwd=ROOT, env=env, text=True, capture_output=True, check=False)
                if result.returncode:
                    break
            if result is None:
                result = subprocess.CompletedProcess([], 127, "", "preview publish steps missing")
            commands = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
            return result, commands

    def test_preview_mutation_order_exact_argv_and_not_found_semantics(self):
        text = self.text("preview-pdf.yml")
        self.assertEqual(step_names(text), list(STEPS))
        success, commands = self.run_preview("ref_200_release_exists")
        self.assertEqual(success.returncode, 0, success.stderr)
        self.assertEqual([command[:3] for command in commands[:2]], [["api", "--include", "--method"], ["api", "--silent", "--method"]])
        self.assertEqual(commands[-1][-5:], ["dist/forward_deployed_engineering_guide.pdf", "dist/forward_deployed_engineering_guide-en.pdf", "dist/forward_deployed_engineering_guide.html", "dist/SHA256SUMS", "--clobber"])
        created, commands = self.run_preview("ref_404_release_missing")
        self.assertEqual(created.returncode, 0, created.stderr)
        self.assertIn(["release", "create", "preview-pdf", "--title", "Latest Preview Publications", "--notes-file", "dist/release-notes.md", "--prerelease", "--latest=false", "--verify-tag"], commands)

    def test_preview_fails_closed_for_ambiguous_rc_and_invalid_inputs(self):
        for scenario in ("ref_401", "ref_403", "ref_429", "ref_503", "ref_network", "ref_404_exit2"):
            result, commands = self.run_preview(scenario)
            self.assertNotEqual(result.returncode, 0, scenario)
            self.assertEqual(len(commands), 1, scenario)
        for scenario in ("ref_200_release_401", "ref_200_release_403", "ref_200_release_404", "ref_200_release_429", "ref_200_release_503", "ref_200_release_network", "ref_200_release_missing_exit2"):
            result, commands = self.run_preview(scenario)
            self.assertNotEqual(result.returncode, 0, scenario)
            self.assertEqual(commands[-1], ["release", "view", "preview-pdf"], scenario)
        for repo, sha in (("owner/repo/extra", SHA), (REPOSITORY, "a" * 39)):
            result, commands = self.run_preview("ref_200_release_exists", repo=repo, sha=sha)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(commands, [])


if __name__ == "__main__":
    unittest.main()
