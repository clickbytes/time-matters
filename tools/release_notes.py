"""Write the changelog section of one version as the notes of its GitHub release.

    uv run python tools/release_notes.py 0.10.52 build/release-notes.md

Relative links of the changelog are made absolute, so that they work on the
release page. Used by .github/workflows/release.yml.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/clickbytes/time-matters"


def section(changelog, version):
    """Body of the section '## <version> — <date>'."""
    match = re.search(rf"^## {re.escape(version)} — (\S+)\n(.*?)(?=^## |\Z)", changelog, flags=re.M | re.S)
    if not match:
        raise SystemExit(f"CHANGELOG.md has no section for {version}")
    return match.group(1), match.group(2).strip()


def absolute_links(text, ref):
    """Turn relative Markdown links into links to the files at the given git ref."""
    def repl(m):
        target = m.group(2)
        if re.match(r"[a-z]+:|#", target):
            return m.group(0)
        return f"{m.group(1)}({REPOSITORY}/blob/{ref}/{target})"
    return re.sub(r"(\[[^\]]*\])\(([^)\s]+)\)", repl, text)


def notes(changelog, version):
    date, body = section(changelog, version)
    tag = f"hrcm-{version}"
    head = (f"HRCM {version} of {date}. Attached: the paper as PDF, Markdown and HTML, the supplement "
            f"on open paradoxes as PDF (LaTeX), and the offline book as a zip. "
            f"[Changelog]({REPOSITORY}/blob/{tag}/CHANGELOG.md).")
    return head + "\n\n" + absolute_links(body, tag) + "\n"


def main(argv):
    if len(argv) != 3:
        raise SystemExit("usage: python tools/release_notes.py X.Y.Z OUTPUT")
    text = notes((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), argv[1])
    out = Path(argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main(sys.argv)
