"""Bump the hypothesis version wherever it is stated and close the changelog entry.

    uv run python tools/release.py 0.9.2

Edits pyproject.toml, src/hrcm/__init__.py, README.md, HYPOTHESIS.md,
CHANGELOG.md, the version line of paper/paper.md and the version macro of the
LaTeX supplement. The "Unreleased" section of the changelog becomes the section of
the new version. Committing, tagging and pushing stay manual (see WORKFLOW.md).
"""

import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def substitute(path, pattern, replacement):
    file = ROOT / path
    text = file.read_text(encoding="utf-8")
    new, count = re.subn(pattern, replacement, text, count=1, flags=re.M)
    if count != 1:
        sys.exit(f"{path}: nothing matches {pattern!r}")
    file.write_text(new, encoding="utf-8", newline="\n")


def close_changelog(version, today):
    file = ROOT / "CHANGELOG.md"
    head, marker, rest = file.read_text(encoding="utf-8").partition("## Unreleased\n")
    if not marker:
        sys.exit("CHANGELOG.md has no Unreleased section")
    body, separator, older = rest.partition("\n## ")
    if body.strip() in ("", "Nothing yet."):
        sys.exit("the Unreleased section is empty: describe the release there first")
    text = f"{head}## Unreleased\n\nNothing yet.\n\n## {version} — {today}\n\n{body.strip()}\n{separator}{older}"
    file.write_text(text, encoding="utf-8", newline="\n")


def main(argv):
    if len(argv) != 2 or not re.fullmatch(r"\d+\.\d+\.\d+", argv[1]):
        sys.exit("usage: python tools/release.py X.Y.Z")
    version = argv[1]
    today = datetime.date.today().isoformat()
    close_changelog(version, today)
    substitute("pyproject.toml", r'^version = "[^"]+"', f'version = "{version}"')
    substitute("src/hrcm/__init__.py", r'^__version__ = "[^"]+"', f'__version__ = "{version}"')
    substitute("README.md", r"\*\*Current version:\*\* \S+", f"**Current version:** {version}")
    substitute(
        "HYPOTHESIS.md",
        r"\*\*Version:\*\* \S+ · \*\*Date:\*\* \S+",
        f"**Version:** {version} · **Date:** {today}",
    )
    if (ROOT / "paper/paper.md").exists():
        substitute("paper/paper.md", r"^\*\*Version:\*\* \S+", f"**Version:** {version}")
    if (ROOT / "paper/supplement/paradoxes.tex").exists():
        substitute("paper/supplement/paradoxes.tex", r"^\\newcommand\{\\hrcmversion\}\{[^}]*\}",
                   "\\\\newcommand{\\\\hrcmversion}{" + version + "}")
    print(f"version {version}, dated {today}")


if __name__ == "__main__":
    main(sys.argv)
