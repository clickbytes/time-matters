# Manuscript

The [draft paper](../paper/draft.md) develops the results on changes of
units and reference clocks through HRCM 0.9.7. Its abstract introduces the
two physical questions and the limits of each result.

The [current hypothesis](../HYPOTHESIS.md) also covers subsequent work on
moving excitations. The [D1 studies](../directions/d1-duration/README.md)
contain those derivations and computations. Use the [claims index](../claims/README.md)
to follow a permanent ID from either text to its assumptions and evidence.

## Compile the research record

From a Git checkout run `uv run --locked --group book python tools/compile_book.py`.
Extract `build/hrcm-book.zip` and open `index.html`. The edition includes
every tracked Markdown page in working-tree form, with local HTML links,
MathML equations and the accompanying proofs, data and executable sources.
Add a new page to Git before compiling. The compiler checks the generated
indexes first and replaces the previous archive only after a successful build.
GitHub Actions also builds the downloadable `hrcm-book` artifact on main.
