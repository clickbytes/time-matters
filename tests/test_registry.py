"""The registry of claims is consistent and every verified claim points at a real test."""

from hrcm import registry


def test_registry_is_valid():
    claims = registry.load()
    assert claims
    assert registry.validate(claims) == []


def test_summary_counts_every_claim():
    claims = registry.load()
    last_row = registry.summary(claims).splitlines()[-1]
    assert last_row.endswith(f"| {len(claims)} |")


def test_validation_catches_a_missing_test(tmp_path):
    (tmp_path / "registry").mkdir()
    (tmp_path / "registry" / "d2.toml").write_text(
        """
[[claim]]
id = "D2-001"
title = "t"
statement = "s"
kind = "theorem"
status = "checked"
novelty = "new"
direction = "d2"
since = "0.8.1"
evidence = ["tests/test_missing.py::test_nothing"]
""",
        encoding="utf-8",
    )
    problems = registry.validate(registry.load(tmp_path), tmp_path)
    assert len(problems) == 1 and "test_missing.py" in problems[0]


DERIVED_CLAIM = """
[[claim]]
id = "D5-001"
title = "t"
statement = "s"
kind = "theorem"
status = "derived"
novelty = "new"
direction = "d5"
since = "0.8.2"
"""


def test_derived_needs_a_written_proof(tmp_path):
    (tmp_path / "registry").mkdir()
    (tmp_path / "registry" / "d5.toml").write_text(DERIVED_CLAIM, encoding="utf-8")
    problems = registry.validate(registry.load(tmp_path), tmp_path)
    assert len(problems) == 1 and "written proof" in problems[0]


def test_answered_question_must_name_its_answer(tmp_path):
    (tmp_path / "registry").mkdir()
    question = DERIVED_CLAIM.replace('kind = "theorem"', 'kind = "question"').replace(
        'status = "derived"', 'status = "answered"'
    )
    (tmp_path / "registry" / "d5.toml").write_text(question, encoding="utf-8")
    problems = registry.validate(registry.load(tmp_path), tmp_path)
    assert len(problems) == 1 and "answered" in problems[0]
    (tmp_path / "registry" / "d5.toml").write_text(question + 'note = "Answered by D5-007."\n', encoding="utf-8")
    assert registry.validate(registry.load(tmp_path), tmp_path) == []


def test_proof_must_name_an_existing_file(tmp_path):
    (tmp_path / "registry").mkdir()
    (tmp_path / "registry" / "d5.toml").write_text(
        DERIVED_CLAIM + 'proof = "proofs/D5-001.md#lemma"\n', encoding="utf-8"
    )
    problems = registry.validate(registry.load(tmp_path), tmp_path)
    assert len(problems) == 1 and "D5-001.md" in problems[0]
    (tmp_path / "proofs").mkdir()
    (tmp_path / "proofs" / "D5-001.md").write_text("# proof\n", encoding="utf-8")
    assert registry.validate(registry.load(tmp_path), tmp_path) == []


def test_validation_catches_wrong_prefix_and_unknown_reference(tmp_path):
    (tmp_path / "registry").mkdir()
    (tmp_path / "registry" / "d1.toml").write_text(
        """
[[claim]]
id = "D2-001"
title = "t"
statement = "s"
kind = "question"
status = "open"
novelty = "unknown"
direction = "d1"
since = "0.9"
assumes = ["ARC-999"]
""",
        encoding="utf-8",
    )
    problems = registry.validate(registry.load(tmp_path), tmp_path)
    assert any("must start with D1-" in p for p in problems)
    assert any("ARC-999" in p for p in problems)
