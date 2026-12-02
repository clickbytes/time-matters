import runpy
import sys
import tomllib

import pytest

from hrcm import study_tools as study


def test_study_recipes_match_registry_files():
    claims = {c.id: c for c in study.load()}
    for key, recipe in tomllib.loads((study.ROOT / "tools/studies.toml").read_text(encoding="utf-8")).items():
        folder = (study.ROOT / claims[key].source).parent
        assert all((folder / f).is_file() for f in ["reproduce.py", "verify.py", "protocol.md", *recipe["tables"]])
        assert all((study.ROOT / f).is_file() for f in [recipe["module"], *recipe["tests"]])


def test_context_for_proof_and_next_experiment(monkeypatch, capsys):
    for key, expected in [("D3-010", "predicts 36"), ("D3-011", "proofs/D3-011.md")]:
        monkeypatch.setattr(sys, "argv", ["context", key])
        study.context()
        assert expected in capsys.readouterr().out


@pytest.mark.parametrize("changed", ["id,p\n1,0.51", "id,p\n", "id,p\n1,.5,extra", "name,p\n1,.5"])
def test_failed_replay_identifies_table(tmp_path, changed):
    saved = tmp_path / "saved.csv"
    replay = tmp_path / "actual.csv"
    saved.write_text("id,p\n1,0.5")
    replay.write_text(changed)
    with pytest.raises(ValueError, match="saved.csv"):
        study.compare_table(saved, replay)
    replay.write_text("id,p\n1,0.500000000001")
    assert study.compare_table(saved, replay) == 1


main_book = runpy.run_path(str(study.ROOT / "tools/tag_ci.py"))["main_book"]


def test_tag_waits_for_exact_main_and_book():
    sha = "abcd"
    base = dict(id=19, head_sha=sha, head_branch="main", event="push", status="completed", conclusion="success")
    other = dict(base, head_sha="different")
    runs = iter([[other], [dict(base, status="in_progress")], [base]])
    sleeps = []

    def request(endpoint):
        if "/artifacts?" in endpoint:
            assert "/19/" in endpoint
            return {"artifacts": [dict(id=11, name="hrcm-book", expired=False, size_in_bytes=512)]}
        assert "head_sha=abcd" in endpoint
        return {"workflow_runs": next(runs)}

    assert main_book("o/r", sha, request, sleeps.append) == (19, 11)
    assert sleeps == [15, 15]


@pytest.mark.parametrize("change,expired", [
    ({"head_sha": "other"}, False), ({"event": "pull_request"}, False),
    ({"head_branch": "dev"}, False), ({"conclusion": "failure"}, False),
    ({"status": "in_progress"}, False), ({}, True),
])
def test_tag_falls_back_without_eligible_artifact(change, expired):
    run = dict(id=1, head_sha="abc", head_branch="main", event="push", status="completed", conclusion="success")
    run.update(change)
    def request(endpoint):
        if "/artifacts?" in endpoint:
            return {"artifacts": [dict(id=2, name="hrcm-book", expired=expired, size_in_bytes=512)]}
        return {"workflow_runs": [run]}
    assert main_book("o/r", "abc", request, attempts=1) is None
