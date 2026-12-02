"""Short claim context, focused tests and reproducible release checks."""
import argparse
import csv
import math
import os
import subprocess
import sys
import tempfile
import time
import tomllib
from itertools import zip_longest
from pathlib import Path

from hrcm.registry import ROOT, load


def select(description, release=False):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("claim", type=str.upper, help="registry ID, for example D3-010")
    if release:
        parser.add_argument("--release", action="store_true", help="replay and validate the full release")
    args = parser.parse_args()
    claims = {c.id: c for c in load()}
    if args.claim not in claims:
        parser.error(f"unknown claim {args.claim}")
    studies = tomllib.loads((ROOT / "tools/studies.toml").read_text(encoding="utf-8"))
    return args, claims, studies.get(args.claim)


def context():
    args, claims, study = select("Read a single claim and its next experiment.")
    claim = claims[args.claim]
    if study:
        print(study["next"])
    print(f"{claim.id} [{claim.status}] {claim.title}\n{claim.statement}")
    if study:
        print("Preparation:", study["preparation"])
        print("Limit:", study["limit"])
    elif claim.note:
        print(claim.note)
    for dependency in claim.assumes:
        print("Depends on:", dependency, claims[dependency].title)
    print("Registry:", f"registry/{claim.file}")
    if claim.source:
        print("Source:", claim.source)
    if claim.proof:
        print("Proof:", claim.proof)
    if study:
        print("Protocol:", (Path(claim.source).parent / "protocol.md").as_posix())
        print("Model:", study["module"])
    tests = study["tests"] if study else claim.evidence
    if tests:
        print("Tests:", " ".join(tests))
        print("Run:", f"uv run --locked check {claim.id}")


def equal_cell(saved, actual):
    if saved == actual:
        return True
    # Counts and keys are exact. Floating outputs can vary across BLAS builds.
    if saved.lstrip("+-").isdigit() and actual.lstrip("+-").isdigit():
        return False
    try:
        return math.isclose(float(saved), float(actual), rel_tol=1e-9, abs_tol=1e-10)
    except ValueError:
        return False


def compare_table(saved, replay):
    with saved.open(encoding="utf-8", newline="") as a, replay.open(encoding="utf-8", newline="") as b:
        left, right = csv.reader(a), csv.reader(b)
        header = next(left, None)
        if not header or header != next(right, None):
            raise ValueError(f"{saved.name}: missing or different header")
        rows = 0
        for rows, (expected, observed) in enumerate(zip_longest(left, right), 1):
            if expected is None or observed is None or len(expected) != len(header) or len(observed) != len(header):
                raise ValueError(f"{saved.name}: row {rows} missing or wrong width")
            for key, x, y in zip(header, expected, observed):
                if not equal_cell(x, y):
                    raise ValueError(f"{saved.name}: row {rows}, {key}: saved {x!r}, replay {y!r}")
        return rows


def run_step(command, directory, label):
    path = directory / (label + ".log")
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", PYTHONIOENCODING="utf-8")
    with path.open("wb") as stream:
        result = subprocess.run(command, cwd=ROOT, env=env, stdout=stream, stderr=subprocess.STDOUT)
    lines = path.read_text(encoding="utf-8", errors="replace").strip().splitlines()
    if result.returncode:
        raise RuntimeError(f"{label} exited {result.returncode}\n" + "\n".join(lines[-8:]))
    if label == "verify":
        return " ".join(line.strip() for line in lines[-3:])
    return lines[-1] if lines else ""


def check():
    args, claims, study = select("Run study tests or reproduce the complete release.", release=True)
    claim = claims[args.claim]
    tests = study["tests"] if study else claim.evidence
    if args.release and not study:
        sys.exit(f"{claim.id}: no release recipe in tools/studies.toml")
    if not tests:
        sys.exit(f"{claim.id}: no executable evidence recorded")
    root = ROOT / "build" / "checks"
    root.mkdir(parents=True, exist_ok=True)
    out = Path(tempfile.mkdtemp(prefix=claim.id + "-", dir=root))
    started = time.monotonic()
    try:
        if args.release:
            command = ["uv", "run", "--locked", "--group", "book"]
            for group in study.get("groups", []):
                command.extend(["--group", group])
            python = [*command, "python"]
            source = (ROOT / claim.source).parent
            replay = out / "replay"
            run_step([*python, source / "reproduce.py", "--out", replay], out, "reproduce")
            seen = {p.name for p in replay.glob("*.csv")}
            if seen != set(study["tables"]):
                raise ValueError(f"CSV inventory: expected {study['tables']}, found {sorted(seen)}")
            for table in study["tables"]:
                count = compare_table(source / table, replay / table)
                print(f"{table}: {count}/{count} rows matched")
            print(run_step([*python, source / "verify.py", "--data", replay], out, "verify"))
            print(run_step([*python, "-m", "pytest"], out, "pytest"))
            run_step([*python, "-m", "hrcm.registry", "--check"], out, "registry")
            # The compiler checks generated indexes before building and validating the ZIP.
            print(run_step([*python, "tools/compile_book.py"], out, "book"))
        else:
            print(run_step([sys.executable, "-m", "pytest", *tests], out, "pytest"))
    except (OSError, RuntimeError, ValueError) as exc:
        (out / "failure.txt").write_text(str(exc), encoding="utf-8")
        sys.exit(f"{claim.id}: {exc}\nLogs: {out}")
    print(f"{claim.id} OK in {time.monotonic()-started:.1f}s. Logs: {out.relative_to(ROOT)}")
