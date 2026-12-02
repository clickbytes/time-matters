"""The LaTeX supplement on open paradoxes: catalogue, generated files and numbers."""
import re

import pytest

from hrcm import supplement

TEX = supplement.ROOT / "paper/supplement/paradoxes.tex"


def test_the_catalogue_is_valid_and_every_tested_entry_names_its_question():
    entries = supplement.load()
    assert supplement.validate(entries) == []
    assert [p["id"] for p in entries][:4] == ["P01", "P02", "P03", "P04"]
    bad = [dict(entries[0], verdict="maybe"), dict(entries[1], question="")]
    problems = supplement.validate(bad)
    assert any("unknown verdict" in p for p in problems) and any("names the question" in p for p in problems)


def test_latex_escaping_and_the_generated_catalogue():
    assert supplement.latex("a & b_c 50% $x$") == r"a \& b\_c 50\% \$x\$"
    table = supplement.catalogue_tex(supplement.load())
    assert r"P01 & Tunnelling time & open & \verdict{planned} \\" in table
    untested = supplement.untested_tex(supplement.load())
    assert "P05" in untested and "P01" not in untested


def test_numbers_come_from_one_csv_cell(tmp_path):
    (tmp_path / "r.csv").write_text("case,value\na,0.123456\nb,2\n", encoding="utf-8")
    tex = supplement.numbers_tex([("valueA", "r.csv", {"case": "a"}, "value", ".3f")], root=tmp_path)
    assert r"\newcommand{\valueA}{0.123}" in tex
    with pytest.raises(SystemExit):
        supplement.numbers_tex([("x", "r.csv", {"case": "c"}, "value", ".3f")], root=tmp_path)


def test_the_document_inputs_every_generated_file_and_defines_every_number():
    text = TEX.read_text(encoding="utf-8")
    inputs = set(re.findall(r"\\input\{(generated/[\w-]+\.tex)\}", text))
    generated = {str(p.relative_to("paper/supplement")).replace("\\", "/")
                 for p in supplement.generated() if p.suffix == ".tex"}
    assert inputs == generated
    defined = {spec[0] for spec in supplement.NUMBERS}
    used = set(re.findall(r"\\(num[A-Z]\w*)", text))
    assert used <= defined
    assert re.search(r"^\\newcommand\{\\hrcmversion\}\{\d+\.\d+\.\d+\}", text, flags=re.M)
    assert text.count("{") == text.count("}")
