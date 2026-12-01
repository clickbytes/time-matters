"""Build the reader's indexes from the HRCM claim registry."""

import argparse
from pathlib import Path

from hrcm.registry import DIRECTIONS, ROOT, load, summary, validate


def pages(records):
    claims = ["# Claims and evidence", "Generated from the [claim registry](../registry). "
              "Use the permanent ID to link to a record.", summary(records)]
    questions = ["# Open questions", "Generated from the open records in the "
                 "[registry](registry). The [work queue](TODO.md) gives the next tests."]
    for direction in DIRECTIONS:
        group = [c for c in records if c.direction == direction]
        if not group:
            continue
        claims.append(f"## {direction.upper()}")
        for c in group:
            claims.extend([f"### {c.id}", f"**{c.title}** · {c.kind} · {c.status} · "
                           f"novelty {c.novelty} · since {c.since}", c.statement])
            if c.note:
                claims.append(c.note)
            if c.assumes:
                claims.append("Assumes " + ", ".join(f"[{i}](#{i.lower()})" for i in c.assumes))
            links = [f"[Record](../registry/{c.file})"]
            if c.proof:
                links.append(f"[Proof](../{c.proof})")
            for entry in c.evidence:
                path, _, name = entry.partition("::")
                links.append(f"[{name}](../{path})")
            if c.source.startswith("directions/"):
                links.append(f"[Study](../{c.source})")
            elif c.source:
                claims.append(f"Source · {c.source}")
            claims.append(" · ".join(links))
        open_records = [c for c in group if c.status == "open"]
        if open_records:
            questions.append(f"## {direction.upper()}")
            for c in open_records:
                questions.extend([f"### {c.title}", c.statement,
                                  f"[{c.id} and dependencies](claims/README.md#{c.id.lower()})"])
    return {Path("claims/README.md"): claims, Path("OPEN_QUESTIONS.md"): questions}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale pages without writing")
    args = parser.parse_args()
    records = load()
    problems = validate(records)
    if problems:
        raise SystemExit("\n".join(problems))
    stale = []
    for name, sections in pages(records).items():
        path = ROOT / name
        content = "\n\n".join(sections) + "\n"
        if path.exists() and path.read_text(encoding="utf-8") == content:
            continue
        if args.check:
            stale.append(str(name))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        raise SystemExit("Run uv run python build.py to update " + ", ".join(stale))


if __name__ == "__main__":
    main()
