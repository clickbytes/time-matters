# Workflow

How the hypothesis is versioned, how work is split into branches, and how a
result moves from a branch into the main line.

## Three layers of versioning

| Layer | What it versions | Where |
|---|---|---|
| Git history | every change of text, code and data | commits on all branches |
| Hypothesis version `X.Y.Z` | the state of the hypothesis | `HYPOTHESIS.md`, `CHANGELOG.md`, `pyproject.toml`, tag `hrcm-X.Y.Z` |
| Registry of claims | the status of each individual claim | `registry/*.toml` |

### Hypothesis version numbers

- **Z (patch):** new results or claims, the formulation in `HYPOTHESIS.md` unchanged.
  Example: D2 proves a limit theorem, so 0.8.0 → 0.8.1.
- **Y (minor):** the formulation changes. This covers a new or removed
  principle or postulate, a changed statement, or a refuted claim that the
  formulation relied on. Example: D3 shows that the strong "time in matter"
  version fails, and the statement is narrowed, so 0.8.x → 0.9.0.
- **X = 1:** reserved for the first formulation that has explicit axioms, all
  core claims derived, and at least one falsifiable prediction that was not put in by hand.

The package version in `pyproject.toml` equals the hypothesis version.

## Branches

```
main ─────●──────────────●────────────●── hrcm-0.8.0 … hrcm-0.8.1 …
           \            / \          /
d2-quantum-clocks ──●──●───●──●──●──●──── (long-lived)
                     \   /
              d2/limit-theorems (short-lived)
```

- **`main`** is the index and the main line. It holds:
  - the current formulation and the changelog;
  - the registry of claims;
  - the direction descriptions;
  - the shared code;
  - only results that are finished and tested.

  Every commit on `main` passes `uv run pytest`.
- **`dN-name`** are long-lived direction branches, one per direction listed in
  `HYPOTHESIS.md`. Work freely there. Merge `main` into the branch regularly to
  pick up shared changes.
- **`dN/topic`** are short-lived branches for one task, taken off a direction
  branch and merged back into it.
- **Closing a direction:** a direction that is refuted, abandoned or fully
  merged is never deleted. Tag its last commit `closed/dN-name`, set its status
  in `directions/dN-*/README.md`, and keep its claims in the registry.

### What each branch may touch

To keep merges free of conflicts, a direction branch edits only:

- `directions/dN-*/` (notes, drafts, figures);
- `registry/dN.toml` (its own claims, ids `DN-nnn`);
- new modules `src/hrcm/<name>.py` and new tests `tests/test_<name>.py`.

Changes to shared modules, `HYPOTHESIS.md`, `CHANGELOG.md` and
`registry/archive.toml` go through `main` first, and are then merged into the
direction branches.

## Moving a result to main

1. On the direction branch, the result has a claim in `registry/dN.toml`. Its
   status is `derived`, `computed` or `refuted`, and its evidence points at tests.
2. Run `uv run pytest` and make sure it passes.
3. Merge into `main` with `git merge --no-ff dN-name`. Use a message such as
   `Merge D2: rate distribution limit theorems (D2-001 to D2-003)`.
4. On `main`:
   - add the result under "Unreleased" in `CHANGELOG.md`;
   - update `HYPOTHESIS.md` if the formulation changed;
   - when releasing, bump the version in `HYPOTHESIS.md` and `pyproject.toml`,
     move "Unreleased" to the new version and tag `hrcm-X.Y.Z`.

## Registry of claims

One file per origin: `archive.toml` (ids `ARC-nnn`), `core.toml` (`CORE-nnn`),
and `d1.toml` … `d5.toml` (`D1-nnn` … `D5-nnn`). Fields:

| Field | Meaning |
|---|---|
| `id` | permanent; never renumbered or reused |
| `title`, `statement` | the claim, precise enough to be checked |
| `kind` | `assumption`, `model`, `theorem`, `computation`, `conjecture`, `question` |
| `status` | `assumed` (input), `derived` (proved), `reproduced` (archive number recomputed), `computed` (new numerical result), `reported` (stated, not checked), `open`, `refuted`, `withdrawn` |
| `novelty` | `known`, `reformulation`, `new`, `unknown`. Record honestly whether the claim is already known physics. |
| `direction` | `core` or `d1` … `d5` |
| `since` | hypothesis version in which the claim appeared |
| `assumes` | ids of the claims it depends on |
| `evidence` | tests as `tests/file.py::test_name`; required for `derived`, `reproduced`, `computed` and `refuted` |
| `source`, `note` | where it comes from; caveats |

A claim that turns out wrong is not deleted. Its status changes to `refuted`
(with the counterexample as evidence) or `withdrawn`. `tests/test_registry.py`
enforces these rules.

## Reproducibility beyond git

- `uv.lock` pins the computational environment. Use `uv sync --locked`.
- Every random computation takes an explicit seed.
- When the work becomes public, each hypothesis release can be archived with a
  DOI (a GitHub release with Zenodo).

## Language

Everything in the repository is written in English. The Polish original of the
archive is kept unchanged as the source of record.
