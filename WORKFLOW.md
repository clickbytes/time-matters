# Workflow

How the hypothesis is versioned, how work is split into branches, and how a
result moves from a branch into the main line.

## Working on one claim

From a checkout, start with the registry ID. The first command prints the claim, its assumptions, evidence and source. For studies with a replay recipe it also prints the next experiment, limits, protocol and test files.

~~~sh
uv run --locked context D3-010
uv run --locked check D3-010
uv run --locked check D3-010 --release
~~~

The middle command runs the study tests. Other claims with executable registry evidence can run those individual tests. Release recipes currently cover D1-093, D1-094, D3-010 and D3-012. To add one, register the result in the claim registry and add its files and short experimental handover to [tools/studies.toml](tools/studies.toml). The claim source points to the study note alongside the protocol and the two scripts.

Release mode runs the generator in a fresh directory, compares every named CSV with its saved table, runs the independent verifier against the **new** tables, then runs the full suite, registry checks and the offline book build (which checks the generated indexes). It reports the first mismatch by file, row and column. Each invocation keeps separate logs under `build/checks/`. Stage new book inputs before the build. Commits, identity checks and publication follow the release procedure below.

On a tag push, CI briefly waits for a simultaneous main push to appear. A successful main push for the exact checked-out commit and its downloadable book satisfy tag verification. The tag summary links to that artifact. Missing, unsuccessful, expired or timed-out evidence triggers full tests and a fresh book build on the tag.

### D3-010 replay benchmark

On 2 December 2026 the study note and next-experiment review at `hrcm-0.10.42` contained 1,456 tokens together (852 for the study note alone). The complete `context D3-010` output took 253 tokens with the same `o200k_base` tokenizer. These counts measure the text supplied to a reader. Conversation overhead depends on the client.

On one Windows workstation, seven manual validation commands in a fresh checkout of `hrcm-0.10.42` took 542.7 s after environment setup. One `check D3-010 --release` invocation took 432.0 s, including the 13 new tooling tests. Both sequential runs used one OpenBLAS thread and reproduced the same 40 settings and two pause controls. This single timing includes variable suite and book-build costs. The focused command ran four study tests in 1.0 s including startup. The independent coverage check differed from simulation by at most 0.000749.

## Three layers of versioning

| Layer | What it versions | Where |
|---|---|---|
| Git history | every change of text, code and data | commits on all branches |
| Hypothesis version `X.Y.Z` | the state of the hypothesis | `HYPOTHESIS.md`, `CHANGELOG.md`, `pyproject.toml`, tag `hrcm-X.Y.Z` |
| Registry of claims | the status of each individual claim | `registry/*.toml`, `proofs/*.md` |

### Hypothesis version numbers

- **Z (patch):** new results, claims or corrections, the formulation in
  `HYPOTHESIS.md` unchanged. Example: D5 records a lemma, so 0.8.1 → 0.8.2.
- **Y (minor):** the formulation changes. This covers a new or removed
  principle or postulate, a changed statement, or a refuted claim that the
  formulation relied on. Example: D3 shows that the strong "time in matter"
  version fails, and the statement is narrowed, so 0.8.x → 0.9.0.
- **X = 1:** reserved for the first formulation that has explicit axioms, all
  core claims derived, and at least one falsifiable prediction that was not put in by hand.

The package version in `pyproject.toml` equals the hypothesis version.

The research done in conversation numbers its own archive versions, 0.1 to
0.67 in steps of 0.01. Up to 0.8 they are the early versions of the
hypothesis. Above 0.8 they are not versions of this repository: archive 0.36
is later work than archive 0.35 and is unrelated to any release. The
[guide to the source documents](docs/README.md) relates the two.

## Branches

```
main ─────●──────────────●────────────●── hrcm-0.8.1 … hrcm-0.8.2 …
           \            / \          /
d5-subsystems ──●──●───●──●──●──●──────── (long-lived)
                 \   /
          d5/readings (short-lived)
```

- **`main`** is the index and the main line. It holds:
  - the current formulation and the changelog;
  - the registry of claims and the proofs;
  - the direction descriptions;
  - the shared code;
  - only results that are finished and tested.

  Every commit on `main` passes `uv run pytest`.
- **`dN-name`** are long-lived direction branches, one per active or parked
  direction listed in `HYPOTHESIS.md`. Work freely there. Merge `main` into the
  branch regularly to pick up shared changes.
- **`dN/topic`** are short-lived branches for one task, taken off a direction
  branch and merged back into it.

### States of a direction

| State | Meaning | Branch |
|---|---|---|
| active | work is under way | kept |
| parked | worth doing later; no work planned now | kept |
| completed | exit criteria met and its own questions answered; kept in case follow-up tasks are taken up | kept |
| closed | refuted, abandoned, merged into another direction, or found to be known | removed; its last commit is tagged `closed/dN-name` |

A closed direction is never deleted from the record: its
`directions/dN-*/README.md` states why it was closed, and its claims stay in
the registry.

### What each branch may touch

To keep merges free of conflicts, a direction branch edits only:

- `directions/dN-*/` (notes, drafts, figures);
- `registry/dN.toml` (its own claims, ids `DN-nnn`);
- `proofs/DN-*.md`, and proofs of the archive claims assigned to that direction;
- new modules `src/hrcm/<name>.py` and new tests `tests/test_<name>.py`.

Changes to shared modules, `HYPOTHESIS.md`, `CHANGELOG.md` and
`registry/archive.toml` go through `main` first, and are then merged into the
direction branches. The one exception: when a proof of an archive claim lands,
the merge commit on `main` updates that claim's `status` and `proof` fields.

## Moving a result to main

1. On the direction branch, the result has a claim in `registry/dN.toml`. Its
   status is `derived` (with a proof), `checked`, `computed` or `refuted`.
2. Run `uv run pytest` and make sure it passes.
3. Merge into `main` with `git merge --no-ff dN-name`. Use a message such as
   `Merge D5: relative readings of clock networks (D5-001 to D5-006)`.
4. On `main`:
   - add the result under "Unreleased" in `CHANGELOG.md`;
   - update `HYPOTHESIS.md` if the formulation changed;
   - when releasing, bump the version in `HYPOTHESIS.md`, `README.md`,
     `pyproject.toml` and `src/hrcm/__init__.py`, move "Unreleased" to the new
     version and tag `hrcm-X.Y.Z`.

## Iterations

Work proceeds in iterations. One iteration takes one question from the
registry to a decision and ends with one release.

| Kind | What it does | When |
|---|---|---|
| Deciding | takes one open claim and ends it with a proof, a refutation, or a clear statement of why it is stuck | by default |
| Consolidating | turns `checked` claims into `derived` ones; searches the literature for claims whose novelty is `unknown` | about every third iteration |
| Reviewing | re-reads the whole programme for errors, drift and overclaims | before every change of the formulation, and about every five releases |
| Writing | assembles finished proofs into the text of a paper in `paper/` | when a direction has met its exit criteria |

Who decides what:

- **Patch releases** (new results, the formulation unchanged) are made without
  asking: commit, tag, push, report.
- **Minor releases** (a principle or the main statement of `HYPOTHESIS.md`
  changes) are prepared as a pull request and merged only after the author of
  the hypothesis has approved it.
- New intuitions and questions of the author are recorded in the registry as
  questions with an id, whenever they come, and each gets an issue.

The queue is the "What remains" section in `HYPOTHESIS.md`. Every
report after an iteration says what was decided, what it changes in the
hypothesis, and what it opens.

### Issues

Every idea, piece of knowledge, study and follow-up has a
[GitHub issue](https://github.com/clickbytes/time-matters/issues), so that
nothing raised in a session is lost. The places divide as follows.

| Where | What it holds |
|---|---|
| Issue | one idea or study: the core question, what is known, the plan, a comment for each stage, and links to commits, claims and the release |
| `registry/*.toml` | claims, assumptions and questions with permanent ids |
| `TODO.md` | the order of the next iterations, each linked to its issue |
| `CHANGELOG.md` | what each release contains |

An issue starts as an `idea`, becomes a `study` when it is scheduled, and is
closed by the release that settles it, with the decision in the closing
comment. Commits name their issue. Follow-up questions are opened as new
issues before the old one is closed. [AGENTS.md](AGENTS.md) gives the
labels, the contents of an issue and the rules for the coordinator and the
worker agents.

Record each research iteration in the repository. State the question, define
the physical entities, preparation and observables, and register the assumptions
and claims with stable ids. Link mathematical results to written proofs and
computations to executable Python, tests, parameters and a reproduction command.
Report counterexamples and the limits of the evidence.

At the end of each completed iteration, push the research commits, release
tag and any finished accompanying papers. Verify the remote branch and tag
before reporting publication.

### Closing an iteration

End both the research note and the summary to the author with the decision
and its implications for the hypothesis. Say what the proof, computation or
measurement establishes and which assumption still limits that conclusion.

Set out distinct follow-up questions that arise from the result. For each,
name the first calculation, proof or measurement and the outcome that would
decide the question or change the research priority. Recommend one direction
for the next iteration and explain why it has priority over the others.
Link the relevant claim IDs so the reasoning behind that choice is traceable.

`uv run python tools/release.py X.Y.Z` bumps the version in every file that
states it and closes the "Unreleased" section of the changelog.

Before the tag is pushed, run `uv run --group book python tools/compile_book.py`.
It builds the offline book and checks every link of every page. The tests
and `build.py --check` do not: a formula such as a bracket followed by a
parenthesis is a link in Markdown, and release 0.10.56 failed on one
([#23](https://github.com/clickbytes/time-matters/issues/23)). Write such
formulas as code spans.

The paper [paper/paper.md](paper/paper.md) is part of every release. The
release tool stamps its version line, and a paper that does not reflect a
result changing the hypothesis is updated in the same release. Pushing the
tag `hrcm-X.Y.Z` runs the release workflow `.github/workflows/release.yml`.
That workflow checks that the tag, `pyproject.toml`, the paper and the
generated pages agree. It then publishes a GitHub release with the
changelog section as its notes, the paper as PDF, Markdown and HTML, the
supplement as PDF, and the offline book. The workflow `paper.yml` compiles
both documents on every push that touches `paper/`, so a tag never meets a
document that fails to build.

The [supplement on open paradoxes](paradoxes/README.md) is written in
LaTeX ([paradoxes/supplement.tex](paradoxes/supplement.tex)). Every paradox
has its own folder `paradoxes/<id>/` (P01, P02, ...) with these files, each
added when its stage is reached:

- `entry.toml`: the catalogue entry (id, name, literature, problem, model,
  question, verdict, order, claims). `build.py` builds the catalogue table and
  `paradoxes/README.md` from these files;
- `README.md`: a short note on the state of the folder;
- `literature.md` and `references.bib`: the literature and its BibTeX entries;
  every key starts with `<id>:` and keys are unique across folders;
- `protocol.md`: the quantities, the grid and the thresholds that decide the
  verdict, committed before any number exists;
- `model.py`, `run.py` (`uv run python -m paradoxes.Pxx.run`) and
  `test_pxx.py`: the calculation, its entry point and its tests;
- `results/*.csv`: what the run writes;
- `numbers.toml`: the cells of the CSV files that become LaTeX macros; each
  `[[number]]` has `name`, `csv` (relative to the folder), `where`, `column` and
  `format`. LaTeX macro names carry no digits, so the name is `num` + the id
  spelled in letters + a capital, e.g. `
umPABDwellTime` for P01 (P01 is PAB,
  P14 is PBE);
- `chapter.tex`: the chapter, with no number typed by hand.

A test checks that the protocol of a folder is committed before its first
result, that no chapter types a decimal number, and that every macro a chapter
uses is defined in some `numbers.toml`. `build.py` writes the generated files in
`paradoxes/generated/` and refuses a push while they are stale.

The top of [README.md](README.md) carries a status block generated by
`build.py` from the changelog and the registry. It shows the latest release,
the work on `main` not yet released, and the claim counts. Every push must
carry a current block. The hook `tools/hooks/pre-push` refuses a push while
`build.py --check` fails, and CI runs the same check. Enable the hook once
per clone with `git config core.hooksPath tools/hooks`. After editing the
changelog or the registry, run `uv run python build.py` and commit.

## Registry of claims

One file per origin: `archive.toml` (ids `ARC-nnn`), `core.toml` (`CORE-nnn`),
and `d1.toml` … `d5.toml` (`D1-nnn` … `D5-nnn`). Fields:

| Field | Meaning |
|---|---|
| `id` | permanent; never renumbered or reused |
| `title`, `statement` | the claim, precise enough to be checked |
| `kind` | `assumption`, `model`, `theorem`, `computation`, `conjecture`, `question` |
| `status` | see the table below |
| `novelty` | `known` (in the literature), `reformulation` (known content, new reading), `new` (not found in a literature search that the note records; this is not a claim of priority), `unknown` (no search made yet) |
| `direction` | `core` or `d1` … `d5` |
| `since` | hypothesis version in which the claim appeared |
| `assumes` | ids of the claims it depends on |
| `evidence` | tests as `tests/file.py::test_name` |
| `proof` | path to the written proof, `proofs/<ID>.md` |
| `source`, `note` | where it comes from; caveats and references |

| Status | Meaning | Requires |
|---|---|---|
| `assumed` | an input of a model, not a result | kind `assumption` |
| `derived` | proved: a written proof is in the repository | `proof` |
| `checked` | verified by tests, numerically or by exact symbolic computation; no written proof yet | `evidence` |
| `reproduced` | a number reported in the archive, recomputed | `evidence` |
| `computed` | a new numerical result | `evidence` |
| `reported` | stated in the archive or in a session, not verified | — |
| `open` | a question or conjecture without an answer here | — |
| `answered` | a question settled by other claims | kind `question`; `note` naming those claims |
| `refuted` | shown false | `evidence` or `proof` |
| `withdrawn` | removed from the programme without being refuted | — |

A claim that turns out wrong is not deleted. Its status changes to `refuted`
(with the counterexample as evidence) or `withdrawn`. `tests/test_registry.py`
enforces these rules. The layout of proof files is described in
[proofs/README.md](proofs/README.md).

## Reproducibility beyond git

The public reading order starts at [README.md](README.md). Edit claim and
question records in `registry/*.toml`. When integrating on `main`, run
`uv run python build.py` to refresh [claims](claims/README.md) and
[open questions](OPEN_QUESTIONS.md). Use `uv run python build.py --check`
to verify those pages without writing. Update the [decision index](decisions/README.md)
and [research queue](TODO.md) when a result changes the next test. Add new
observables to [entities](entities/README.md) and reproduction commands to
the [analysis guide](analysis/README.md) when they first enter a study.

Maintain the Markdown as a single mathematical record in every iteration.
Update the direction note, written proof, registry, manuscript reading guide,
decision, research queue and handover where the result changes their content.
Preserve dated source material and link it to subsequent results. Stage new
pages, regenerate the indexes, and compile the complete offline edition
before release. [Book build and reading order](manuscript/README.md).

- `uv.lock` pins the computational environment. Use `uv sync --locked`.
- Every random computation takes an explicit seed.
- Each hypothesis release can later be archived with a DOI (a GitHub release
  with Zenodo).

## Related repositories

The sibling projects of the clickbytes lab are git submodules under
`related/` ([#40](https://github.com/clickbytes/time-matters/issues/40)):

| Submodule | Relation to this programme |
|---|---|
| `related/theory-of-objectivity` | the parent proposal; it holds this repository as a submodule, and issues #35 to #37 come from its drafts |
| `related/mass-confusion` | takes its C-0001 from D3-001; its Q-0007 is the question of #35 |
| `related/seed` | the change of renormalisation scale that #36 relies on |
| `related/time-matters-paradox-studies` | a separate compendium on timing paradoxes (OPERA) |
| `related/dessert`, `related/quasars` | siblings through SEED; no direct link to HRCM |

~~~sh
git submodule update --init          # fetch the pinned versions, one level only
git submodule update --remote        # move every pointer to the sibling's latest main
~~~

Never use `--recursive`. SPECIAL-THEORY-OF-OBJECTIVITY holds time-matters, which holds
SPECIAL-THEORY-OF-OBJECTIVITY: a recursive clone nests one more level each time both
pointers move. One level is all the work here needs.

The submodules are read-only from this repository. A change to a sibling is
made in its own repository and then picked up here by moving the pointer, in a
commit that says so. Tests, `build.py` and the book do not read `related/`, and
CI does not check the submodules out, so a sibling can never turn `main` red.
A result of a sibling enters this programme only as a claim of its own here,
with the sibling's record named in `source`.

## Language

Everything in the repository is written in English. The Polish original of the
archive is kept unchanged as the source of record.
