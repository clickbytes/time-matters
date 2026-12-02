"""The generated README status and the notes of a GitHub release."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


build = module("build.py", "build_script")
notes = module("tools/release_notes.py", "release_notes")

CHANGELOG = """# Changelog

## Unreleased

Work in progress on [a study](directions/x/README.md).

More.

## 1.2.3 — 2026-01-02

[A result](directions/y/README.md). It is
on two lines.

Second paragraph, see [the web](https://example.org) and [anchor](#top).

## 1.2.2 — 2026-01-01

Older.
"""


def test_changelog_sections_and_first_paragraph():
    sections = build.changelog_sections(CHANGELOG)
    assert [h for h, _ in sections] == ["Unreleased", "1.2.3 — 2026-01-02", "1.2.2 — 2026-01-01"]
    assert build.first_paragraph(sections[1][1]) == "[A result](directions/y/README.md). It is on two lines."


def test_status_block_names_the_latest_release_the_unreleased_work_and_the_counts():
    class Claim:
        def __init__(self, status):
            self.status = status
    block = build.status_block([Claim("open"), Claim("derived"), Claim("open")], CHANGELOG, True)
    assert block.startswith(build.STATUS_START) and block.endswith(build.STATUS_END)
    assert "**Latest release:** 1.2.3 of 2026-01-02 · [paper](paper/paper.md)" in block
    assert "releases/tag/hrcm-1.2.3" in block
    assert "**On main, not yet released:** Work in progress on [a study](directions/x/README.md)." in block
    assert "**Registry:** 3 claims · 1 derived · 2 open" in block
    quiet = build.status_block([], CHANGELOG.replace("Work in progress on [a study](directions/x/README.md).\n\nMore.",
                                                    "Nothing yet."), False)
    assert "not yet released" not in quiet and "[paper]" not in quiet


def test_readme_status_is_replaced_between_the_markers_only():
    readme = f"# T\n\nIntro.\n\n{build.STATUS_START}\nold\n{build.STATUS_END}\n\nRest.\n"
    new = build.readme_with_status(readme, f"{build.STATUS_START}\nnew\n{build.STATUS_END}")
    assert new == f"# T\n\nIntro.\n\n{build.STATUS_START}\nnew\n{build.STATUS_END}\n\nRest.\n"
    with pytest.raises(SystemExit):
        build.readme_with_status("# T\n", "x")


def test_release_notes_take_one_section_and_make_relative_links_absolute():
    text = notes.notes(CHANGELOG, "1.2.3")
    assert text.startswith("HRCM 1.2.3 of 2026-01-02.")
    assert f"[A result]({notes.REPOSITORY}/blob/hrcm-1.2.3/directions/y/README.md)" in text
    assert "[the web](https://example.org)" in text and "[anchor](#top)" in text
    assert "Older." not in text and "Work in progress" not in text
    with pytest.raises(SystemExit):
        notes.notes(CHANGELOG, "9.9.9")


def test_the_repository_readme_status_is_current():
    import subprocess
    import sys
    result = subprocess.run([sys.executable, str(ROOT / "build.py"), "--check"], cwd=ROOT,
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stderr + result.stdout
