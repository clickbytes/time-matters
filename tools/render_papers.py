"""Render the paper and the supplement into build/ for a release.

    uv run python tools/render_papers.py

Writes build/paper.md, build/paper.html, build/paper.pdf (pandoc with
pdflatex) and build/supplement-paradoxes.pdf (latexmk with bibtex). Needs pandoc,
latexmk and a TeX Live with the recommended and extra LaTeX packages; the
workflows install them. Used by .github/workflows/release.yml and paper.yml.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"


def run(*command, cwd=ROOT, env=None):
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=cwd, check=True, env=env)


def main():
    BUILD.mkdir(exist_ok=True)
    version = next(line.split('"')[1] for line in (ROOT / "pyproject.toml").read_text(encoding="utf-8").splitlines()
                   if line.startswith("version = "))
    shutil.copy(ROOT / "paper/paper.md", BUILD / "paper.md")
    common = ["pandoc", "paper/paper.md", "--standalone", "--resource-path=paper",
              "--metadata", f"pagetitle=HRCM {version}"]
    run(*common, "--mathml", "-o", "build/paper.html")
    run(*common, "--pdf-engine=pdflatex", "-V", "geometry:margin=2.5cm", "-V", "colorlinks=true",
        "-o", "build/paper.pdf")
    supplement = ROOT / "paradoxes"
    run("latexmk", "-pdf", "-bibtex", "-interaction=nonstopmode", "-halt-on-error", f"-outdir={BUILD / 'latex'}",
        "supplement.tex", cwd=supplement,
        env={**os.environ, "BIBINPUTS": f"{supplement}{os.pathsep}", "TEXINPUTS": f"{supplement}{os.pathsep}"})
    shutil.copy(BUILD / "latex/supplement.pdf", BUILD / "supplement-paradoxes.pdf")
    print("rendered", ", ".join(p.name for p in sorted(BUILD.glob("*.pdf"))))


if __name__ == "__main__":
    sys.exit(main())
