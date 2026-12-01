"""Registry of claims: what HRCM assumes, derives, reproduces, leaves open or has refuted.

Claims live in registry/*.toml, one file per origin (archive.toml, core.toml,
d1.toml ... d5.toml), so that direction branches never edit the same file.

    uv run python -m hrcm.registry              # summary by direction and status
    uv run python -m hrcm.registry --list       # every claim
    uv run python -m hrcm.registry --direction d2 --list
    uv run python -m hrcm.registry --check      # validate, exit 1 on problems
"""

import argparse
import ast
import re
import sys
import tomllib
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

KINDS = ("assumption", "model", "theorem", "computation", "conjecture", "question")
STATUSES = (
    "assumed", "derived", "checked", "reproduced", "computed", "reported", "open", "answered", "refuted", "withdrawn",
)
# "derived" means a written proof exists in the repository; "checked" means tests only.
NEEDS_EVIDENCE = ("checked", "reproduced", "computed")
NOVELTY = ("known", "reformulation", "new", "unknown")
DIRECTIONS = ("core", "d1", "d2", "d3", "d4", "d5")
ORIGIN_PREFIX = {"archive": "ARC", "core": "CORE", **{f"d{k}": f"D{k}" for k in range(1, 6)}}
ID_PATTERN = re.compile(r"^(ARC|CORE|D[1-5])-\d{3}$")

ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Claim:
    id: str
    title: str
    statement: str
    kind: str
    status: str
    novelty: str
    direction: str
    since: str
    source: str = ""
    note: str = ""
    proof: str = ""
    assumes: tuple = ()
    evidence: tuple = ()
    file: str = ""


def load(root=ROOT):
    """All claims from registry/*.toml, in file order."""
    claims = []
    for path in sorted(Path(root, "registry").glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        for entry in data.get("claim", []):
            entry = dict(entry)
            try:
                claims.append(
                    Claim(
                        assumes=tuple(entry.pop("assumes", ())),
                        evidence=tuple(entry.pop("evidence", ())),
                        file=path.name,
                        **entry,
                    )
                )
            except TypeError as exc:
                raise ValueError(f"{path.name}: claim {entry.get('id', '?')}: {exc}") from None
    return claims


def _test_functions(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}


def validate(claims, root=ROOT):
    """List of problems; empty if the registry is consistent."""
    problems = []
    ids = Counter(c.id for c in claims)
    problems += [f"duplicate id {i}" for i, n in ids.items() if n > 1]
    known = set(ids)
    test_cache = {}
    for c in claims:
        where = f"{c.file}:{c.id}"
        if not ID_PATTERN.match(c.id):
            problems.append(f"{where}: malformed id")
        prefix = ORIGIN_PREFIX.get(Path(c.file).stem)
        if prefix is None:
            problems.append(f"{where}: unknown registry file {c.file}")
        elif not c.id.startswith(prefix + "-"):
            problems.append(f"{where}: ids in {c.file} must start with {prefix}-")
        for name, value, allowed in (
            ("kind", c.kind, KINDS),
            ("status", c.status, STATUSES),
            ("novelty", c.novelty, NOVELTY),
            ("direction", c.direction, DIRECTIONS),
        ):
            if value not in allowed:
                problems.append(f"{where}: {name} {value!r} not in {allowed}")
        if (c.kind == "assumption") != (c.status == "assumed"):
            problems.append(f"{where}: kind 'assumption' and status 'assumed' go together")
        if not re.fullmatch(r"\d+\.\d+(\.\d+)?", c.since):
            problems.append(f"{where}: since must be a hypothesis version such as 0.3 or 0.8.1")
        problems += [f"{where}: assumes unknown claim {a}" for a in c.assumes if a not in known]
        if c.status in NEEDS_EVIDENCE and not c.evidence:
            problems.append(f"{where}: status {c.status} needs at least one test in evidence")
        if c.status == "derived" and not c.proof:
            problems.append(f"{where}: status derived needs a written proof (field proof)")
        if c.status == "answered" and (c.kind != "question" or not c.note):
            problems.append(f"{where}: status answered is for questions and needs a note naming the claims that answer it")
        if c.status == "refuted" and not (c.evidence or c.proof):
            problems.append(f"{where}: status refuted needs a counterexample test or a written proof")
        if c.proof and not Path(root, c.proof.partition("#")[0]).is_file():
            problems.append(f"{where}: proof {c.proof!r} does not name an existing file")
        for ref in c.evidence:
            path, _, func = ref.partition("::")
            file = Path(root, path)
            if not func or not file.is_file():
                problems.append(f"{where}: evidence {ref!r} does not name an existing file::test")
                continue
            if file not in test_cache:
                test_cache[file] = _test_functions(file)
            if func not in test_cache[file]:
                problems.append(f"{where}: evidence {ref!r}: no function {func} in {path}")
    return problems


def summary(claims):
    """Markdown table of claim counts by direction and status."""
    counts = Counter((c.direction, c.status) for c in claims)
    used = [s for s in STATUSES if any(k[1] == s for k in counts)]
    lines = ["| direction | " + " | ".join(used) + " | total |", "|---" * (len(used) + 2) + "|"]
    for d in DIRECTIONS:
        row = [counts[(d, s)] for s in used]
        if sum(row):
            lines.append(f"| {d} | " + " | ".join(str(n or "") for n in row) + f" | {sum(row)} |")
    lines.append("| all | " + " | ".join(str(sum(counts[(d, s)] for d in DIRECTIONS)) for s in used) + f" | {len(claims)} |")
    return "\n".join(lines)


def listing(claims):
    return "\n".join(f"{c.id:9} {c.direction:5} {c.status:11} {c.novelty:14} {c.title}" for c in claims)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m hrcm.registry", description=__doc__.split("\n")[0])
    parser.add_argument("--root", default=ROOT, type=Path)
    parser.add_argument("--direction", choices=DIRECTIONS)
    parser.add_argument("--list", action="store_true", help="list every claim")
    parser.add_argument("--check", action="store_true", help="validate and exit with status 1 on problems")
    args = parser.parse_args(argv)
    claims = load(args.root)
    problems = validate(claims, args.root)
    if args.direction:
        claims = [c for c in claims if c.direction == args.direction]
    print(listing(claims) if args.list else summary(claims))
    if problems:
        print("\nproblems:", *problems, sep="\n  ", file=sys.stderr)
    return 1 if args.check and problems else 0


if __name__ == "__main__":
    sys.exit(main())
