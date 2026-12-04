"""The LaTeX supplement on open paradoxes: per-folder entries, generated files and numbers."""
import re
import subprocess

import pytest

from hrcm import supplement

DIR = supplement.ROOT / supplement.SUPPLEMENT
TEX = DIR / "supplement.tex"
CHAPTERS = sorted(DIR.glob("P*/chapter.tex"))


def fake_tree(root, entries=None, files=None):
    """A minimal paradoxes/ tree: entries maps id -> extra entry.toml text."""
    for pid, extra in (entries or {"P01": ""}).items():
        folder = root / "paradoxes" / pid
        folder.mkdir(parents=True)
        order = int(pid[1:])
        (folder / "entry.toml").write_text(
            f'id = "{pid}"\nname = "n"\nliterature = "open"\nproblem = "p"\nmodel = "m"\n'
            f'question = "q"\nverdict = "planned"\norder = {order}\nclaims = []\n{extra}', encoding="utf-8")
    for name, text in (files or {}).items():
        path = root / "paradoxes" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def test_the_catalogue_is_valid_and_every_tested_entry_names_its_question():
    entries = supplement.load()
    assert supplement.validate(entries) == []
    ids = [p["id"] for p in entries]
    assert sorted(ids) == [f"P{i:02d}" for i in range(1, 16)]
    assert ids[:5] == ["P01", "P02", "P03", "P04", "P14"]  # P14 is a tested entry, so it follows P04
    assert all(p["folder"] == p["id"] for p in entries)
    bad = [dict(entries[0], verdict="maybe"), dict(entries[1], question=""), dict(entries[2], folder="P99")]
    problems = supplement.validate(bad)
    assert any("unknown verdict" in p for p in problems) and any("names the question" in p for p in problems)
    assert any("does not match the id" in p for p in problems)


def test_latex_escaping_and_the_generated_catalogue():
    assert supplement.latex("a & b_c 50% $x$") == r"a \& b\_c 50\% \$x\$"
    entries = supplement.load()
    table = supplement.catalogue_tex(entries)
    first = supplement.load()[0]
    assert f"P01 & Tunnelling time & open & \\verdict{{{first['verdict']}}} \\\\" in table
    untested = supplement.untested_tex(entries)
    for p in supplement.load():
        has_chapter = (supplement.ROOT / "paradoxes" / p["id"] / "chapter.tex").exists()
        listed = f"\\item[{p['id']} " in untested
        assert listed == (p["verdict"] in ("out-of-reach", "solved") and not has_chapter), p["id"]
    assert r"\input{P01/chapter}" in supplement.chapters_tex(entries)


def test_the_id_prefix_spells_the_digits_as_letters():
    assert supplement.id_prefix("P01") == "PAB"
    assert supplement.id_prefix("P14") == "PBE"
    with pytest.raises(SystemExit):
        supplement.id_prefix("P1")


def test_numbers_come_from_one_csv_cell(tmp_path):
    fake_tree(tmp_path, files={
        "P01/results/r.csv": "case,value\na,0.123456\nb,2\n",
        "P01/numbers.toml": '[[number]]\nname = "numPABValueA"\ncsv = "results/r.csv"\n'
                            'where = { case = "a" }\ncolumn = "value"\nformat = ".3f"\n'})
    entries = supplement.load(tmp_path)
    tex = supplement.numbers_tex(entries, tmp_path)
    assert r"\newcommand{\numPABValueA}{0.123}" in tex
    assert r"\newcommand{\hrcmhasbib}{0}" in tex
    (tmp_path / "paradoxes/P01/numbers.toml").write_text(
        '[[number]]\nname = "numPABValueA"\ncsv = "results/r.csv"\n'
        'where = { case = "c" }\ncolumn = "value"\nformat = ".3f"\n', encoding="utf-8")
    with pytest.raises(SystemExit):
        supplement.numbers_tex(entries, tmp_path)


@pytest.mark.parametrize("name", ["numPzeroOneX", "numPBEx", "numValue", "numPABvalue", "PABValue"])
def test_a_macro_name_must_carry_the_letter_prefix_of_its_folder(tmp_path, name):
    fake_tree(tmp_path, files={
        "P01/results/r.csv": "case,value\na,1\n",
        "P01/numbers.toml": f'[[number]]\nname = "{name}"\ncsv = "results/r.csv"\n'
                            'where = { case = "a" }\ncolumn = "value"\nformat = ".1f"\n'})
    with pytest.raises(SystemExit):
        supplement.specs(supplement.load(tmp_path), tmp_path)


def test_references_are_joined_and_checked(tmp_path):
    fake_tree(tmp_path, {"P01": "", "P02": ""}, {
        "P01/references.bib": "@article{P01:a,\n  title={A}\n}\n",
        "P02/references.bib": "@book{P02:b,\n  title={B}\n}\n"})
    entries = supplement.load(tmp_path)
    bib = supplement.references_bib(entries, tmp_path)
    assert "P01:a" in bib and "P02:b" in bib
    assert r"\newcommand{\hrcmhasbib}{1}" in supplement.numbers_tex(entries, tmp_path)
    (tmp_path / "paradoxes/P02/references.bib").write_text("@book{P01:a,\n}\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        supplement.references_bib(entries, tmp_path)
    (tmp_path / "paradoxes/P02/references.bib").write_text("@book{other,\n}\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        supplement.references_bib(entries, tmp_path)


def test_the_bibliography_of_the_repository_is_consistent():
    assert isinstance(supplement.references_bib(supplement.load()), str)


@pytest.mark.parametrize("entry", supplement.load(), ids=lambda p: p["id"])
def test_every_folder_has_the_files_its_verdict_requires(entry):
    folder = DIR / entry["id"]
    assert (folder / "entry.toml").exists() and (folder / "__init__.py").exists()
    if entry["verdict"] in ("new", "known"):
        for name in ("protocol.md", "model.py", "run.py", "numbers.toml"):
            assert (folder / name).exists(), f"{entry['id']} lacks {name}"
        assert list(folder.glob("test_*.py")), f"{entry['id']} has no test"
        assert (folder / "results").is_dir(), f"{entry['id']} has no results/"


def uncommented(text):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in text.splitlines())


@pytest.mark.parametrize("path", CHAPTERS, ids=lambda p: p.parent.name)
def test_a_chapter_types_no_decimal_number(path):
    text = re.sub(r"\d+\.\d+\.\d+", "", uncommented(path.read_text(encoding="utf-8")))  # versions
    assert re.findall(r"(?<![\\\w])\d+\.\d+", text) == []


def defined_macros():
    return {s[0] for s in supplement.specs(supplement.load())}


@pytest.mark.parametrize("path", [TEX, *CHAPTERS], ids=lambda p: p.name if p == TEX else p.parent.name)
def test_every_number_macro_used_is_defined_and_braces_balance(path):
    text = uncommented(path.read_text(encoding="utf-8"))
    assert set(re.findall(r"\\(num[A-Z]\w*)", text)) <= defined_macros()
    assert text.count("{") - text.count(r"\{") == text.count("}") - text.count(r"\}")


def test_the_document_inputs_every_generated_file_it_needs():
    text = TEX.read_text(encoding="utf-8")
    inputs = set(re.findall(r"\\input\{(generated/[\w-]+\.tex)\}", text))
    generated = {p.relative_to(supplement.SUPPLEMENT).as_posix() for p in supplement.generated() if p.suffix == ".tex"}
    assert inputs == generated
    assert re.search(r"^\\newcommand\{\\hrcmversion\}\{\d+\.\d+\.\d+\}", text, flags=re.M)
    assert r"\bibliography{generated/references}" in text and r"\ifnum\hrcmhasbib=1" in text


def first_commit(path):
    out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ct", "--reverse", "--", path],
                         cwd=supplement.ROOT, capture_output=True, text=True, check=True).stdout.split()
    return int(out[0]) if out else None


@pytest.mark.parametrize("entry", supplement.load(), ids=lambda p: p["id"])
def test_the_protocol_is_committed_before_the_first_result(entry):
    folder = DIR / entry["id"]
    results = [p for p in (folder / "results").glob("*") if p.is_file()] if (folder / "results").is_dir() else []
    if not results:
        pytest.skip("no results yet")
    try:
        protocol = first_commit(str(folder / "protocol.md"))
        firsts = [first_commit(str(p)) for p in results]
    except (OSError, subprocess.CalledProcessError):
        pytest.skip("git is unavailable")
    committed = [t for t in firsts if t is not None]
    if protocol is None and not committed:
        pytest.skip("nothing committed yet")  # protocol and results still to be committed together
    assert protocol is not None, f"{entry['id']}: results committed without a protocol"
    if not committed:
        pytest.skip("results not committed yet")
    assert protocol <= min(committed)


def test_bibliography_text_is_made_safe_for_pdflatex():
    assert supplement.ascii_tex("Čapek — σ, Büttiker, ł") == \
        r"{\v{C}}apek --- {$\sigma$}, B{\"{u}}ttiker, {\l}"
    with pytest.raises(SystemExit):
        supplement.ascii_tex("☃")
    generated = supplement.generated()
    bib = next(text for path, text in generated.items() if path.name == "references.bib")
    assert all(ord(c) < 128 for c in bib)


def test_the_latex_sources_are_ascii():
    root = supplement.ROOT / "paradoxes"
    for path in [root / "supplement.tex", *root.glob("P*/chapter.tex")]:
        bad = sorted({c for c in path.read_text(encoding="utf-8") if ord(c) > 127 or (ord(c) < 32 and c != "\n")})
        assert not bad, f"{path.name}: write {bad} as LaTeX commands"


def test_titles_are_braced_once_so_the_style_keeps_capitals():
    assert supplement.protect_titles("title = {Hartman effect}, booktitle = {A}") == \
        "title = {{Hartman effect}}, booktitle = {A}"
    assert supplement.protect_titles("title={{Already}}") == "title={{Already}}"
    assert supplement.protect_titles("title = {{A} and {B}}") == "title = {{{A} and {B}}}"
