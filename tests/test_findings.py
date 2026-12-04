"""The findings the clickbytes index reads: every claim of the registry once, in the registry's own words."""

import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

from hrcm import registry

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("findings", ROOT / "tools" / "findings.py")
findings = importlib.util.module_from_spec(spec)
spec.loader.exec_module(findings)

KEYS = ["schema", "title", "repository", "version", "state", "released", "hypothesis", "counts",
        "claims", "overturned", "last_iteration", "open_questions"]
CLAIM_KEYS = ["id", "path", "title", "type", "status", "novelty", "statement_check", "introduced", "statement"]


def test_every_key_of_the_schema_is_there():
    data = findings.collect()
    assert data["schema"] == "clickbytes-findings/1"
    assert [k for k in KEYS if k not in data] == []
    assert data["hypothesis"] and data["version"]
    for c in data["claims"]:
        assert [k for k in CLAIM_KEYS if k not in c] == [], c["id"]


def test_every_claim_of_the_registry_is_reported_once_as_recorded():
    recorded = {c.id: c for c in registry.load()}
    reported = findings.collect()["claims"]
    assert sorted(c["id"] for c in reported) == sorted(recorded)
    for c in reported:
        r = recorded[c["id"]]
        assert (c["type"], c["status"], c["novelty"], c["introduced"]) == (r.kind, r.status, r.novelty, r.since)


def test_counts_and_overturned_agree_with_the_claims():
    data = findings.collect()
    assert sum(data["counts"]["claims"].values()) == len(data["claims"])
    assert sorted(data["overturned"]) == sorted(
        c["id"] for c in data["claims"] if c["status"] in ("refuted", "withdrawn"))


def test_every_claim_links_to_its_heading_on_the_generated_page():
    page = (ROOT / "claims" / "README.md").read_text(encoding="utf-8")
    anchors = {h.lower() for h in re.findall(r"^### (\S+)$", page, flags=re.M)}
    for c in findings.collect()["claims"]:
        path, _, anchor = c["path"].partition("#")
        assert path == "claims/README.md" and anchor in anchors, c["id"]


def test_the_command_prints_the_document_without_the_project_installed():
    # The index runs it on a bare clone with the system Python: no uv, no numpy.
    r = subprocess.run([sys.executable, "-S", str(ROOT / "tools" / "findings.py")], cwd=ROOT, capture_output=True)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")
    assert json.loads(r.stdout.decode("utf-8")) == json.loads(findings.render())
