"""The project's findings as one JSON document, for the clickbytes index. Standard library only.

    python tools/findings.py              print the findings as JSON
    python tools/findings.py --out FILE   write them to FILE

The index (github.com/clickbytes/clickbytes) runs this command on a fresh clone and compiles its README from
what it prints. Nothing is written into the repository, so the findings cannot drift from the registry they are
computed from. The shape is the index's contract, `clickbytes-findings/1`: a key is never removed or renamed
under that number.

Every claim of the registry is reported with the kind, status and novelty the registry gives it; nothing here
judges. A claim links to its entry on the generated page claims/README.md. The last decision is the newest
released section of the changelog, and the open questions are the registry's claims of kind `question` that are
still `open`.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from hrcm import registry  # noqa: E402

SCHEMA = "clickbytes-findings/1"
REPOSITORY = "https://github.com/clickbytes/time-matters"
STATEMENT_LIMIT = 400
OVERTURNED = ("refuted", "withdrawn")


def one_line(text, limit=0):
    text = " ".join((text or "").split())
    return text if not limit or len(text) <= limit else text[: limit - 1].rstrip() + "…"


def plain(text):
    """Markdown reduced to its words: links to their text, no emphasis marks, no quote marks of a block."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text or "")
    text = re.sub(r"^>\s?", "", text, flags=re.M)
    return one_line(re.sub(r"\*\*|(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)", "", text))


def section(text, name):
    match = re.search(r"^## %s[ \t]*\n(.*?)(?=^## |\Z)" % re.escape(name), text, re.S | re.M)
    return match.group(1).strip() if match else ""


def releases(changelog):
    """[(version, date, first entry)] of the released sections, newest first as written."""
    out = []
    parts = re.split(r"^## (.+)$", changelog, flags=re.M)
    for heading, body in zip(parts[1::2], parts[2::2]):
        match = re.match(r"^(\d+\.\d+\.\d+) — (\d{4}-\d{2}-\d{2})$", heading.strip())
        if match:
            first = body.strip().split("\n\n")[0]
            out.append((match.group(1), match.group(2), plain(re.sub(r"^- ", "", first))))
    return out


def version():
    match = re.search(r'^version\s*=\s*"([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M)
    return match.group(1) if match else ""


def claim(c):
    return {
        "id": c.id,
        "path": "claims/README.md#%s" % c.id.lower(),
        "title": one_line(c.title),
        "type": c.kind,
        "status": c.status,
        "novelty": c.novelty,
        # The registry does not record a comparison of each statement with its source.
        "statement_check": "not compared",
        "introduced": c.since,
        "statement": one_line(c.statement, STATEMENT_LIMIT),
    }


def collect():
    claims = registry.load()
    done = releases((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
    current = version()
    by_status = Counter(c.status for c in claims)
    last = None
    if done:
        number, date, entry = done[0]
        last = {"id": number, "path": "CHANGELOG.md", "title": "Release %s" % number, "question": "",
                "closed": date, "decision": one_line(entry, 400), "direction": None}
    return {
        "schema": SCHEMA,
        "title": "HRCM: the relational time of matter",
        "repository": REPOSITORY,
        "version": current,
        "state": "released" if done and done[0][0] == current else "in progress",
        "released": {"version": done[0][0], "date": done[0][1]} if done else None,
        "hypothesis": plain(section((ROOT / "HYPOTHESIS.md").read_text(encoding="utf-8"), "Statement")) or None,
        "counts": {"claims": {s: by_status[s] for s in registry.STATUSES},
                   "by_direction": dict(Counter(c.direction for c in claims))},
        "claims": [claim(c) for c in claims],
        "overturned": [c.id for c in claims if c.status in OVERTURNED],
        "last_iteration": last,
        "open_questions": [{"id": c.id, "title": one_line(c.title), "needs": []}
                           for c in claims if c.kind == "question" and c.status == "open"],
    }


def render():
    return json.dumps(collect(), indent=2, ensure_ascii=False) + "\n"


def main(argv):
    if argv == []:
        # Bytes, not text: a console on Windows may not encode every character a record holds.
        sys.stdout.buffer.write(render().encode("utf-8"))
        return 0
    if len(argv) == 2 and argv[0] == "--out":
        Path(argv[1]).write_text(render(), encoding="utf-8", newline="\n")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
