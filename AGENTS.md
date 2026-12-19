# Notes for agents

For every agent that works in this repository: Claude Code and its subagents,
and any other coding agent. [CLAUDE.md](CLAUDE.md) holds the short rules and
[WORKFLOW.md](WORKFLOW.md) the full procedure.

## Issues hold the work

Every idea, piece of knowledge, study and follow-up has a
[GitHub issue](https://github.com/clickbytes/time-matters/issues). The issue is
the container: it holds the intent, what is known, the plan and the progress,
and it links to the commits, claims and releases that carry it out. The
repository holds the results. Nothing discussed in a session may exist only in
the session.

~~~sh
gh issue list                               # what is open
gh issue list --label status:in-progress    # what is running
gh issue view 4 --comments                  # one issue with its history
~~~

| Label | Meaning |
|---|---|
| `idea` | an intuition or proposal that has no protocol yet |
| `study` | one iteration: a question taken to a decision and a release |
| `knowledge` | analysis or literature that other issues cite |
| `follow-up` | a gap left open by a released result |
| `infra` | tooling, workflow and documents |
| `needs-author` | a decision that only the author of the hypothesis can take |
| `status:proposed`, `status:approved`, `status:in-progress`, `status:blocked` | where the issue stands |
| `d1`, `d3`, `d4`, `d5`, `paradoxes`, `paper` | the part of the programme |

### What an issue contains

1. **Core question.** The open question of the registry or the principle of
   [HYPOTHESIS.md](HYPOTHESIS.md) it bears on, and the outcome that would
   change the text of the hypothesis (the rule of 0.10.45 in
   [TODO.md](TODO.md)). An idea that can name neither stays an `idea`.
2. **Idea.** In plain words, with who raised it and when.
3. **What is known.** Results of the repository by claim id, and literature
   with a mark for what was verified and what is quoted from memory.
4. **First step.** The first calculation, proof or reading.
5. **Execution.** A checklist: literature verified, protocol frozen,
   calculation, replication, claims, release.
6. **Links.** Claims, files and related issues.

### Life of an issue

- A new intuition, finding or question is recorded as an issue when it comes
  up, with the labels `idea` and `status:proposed`. A question of the author
  also becomes a question in the registry.
- When it is scheduled it becomes a `study` with `status:approved`, and
  [TODO.md](TODO.md) gives its place in the order.
- While work runs (`status:in-progress`) each stage is a comment on the issue:
  the commit of the frozen protocol, the result of the calculation, the
  replication, the claims, the release tag. A requirement that failed is
  reported as it is.
- Commits name the issue, as in `Freeze the protocol of the uneven field (#4)`.
  The study note links the issue.
- The release that settles an issue closes it. The closing comment states the
  decision, what it changes in the hypothesis and what it opens. Follow-up
  questions become new issues before the old one is closed.
- An issue that is set aside is closed as not planned, with the reason. It is
  never deleted.

## Coordinator and workers

One agent coordinates. It owns the issues, the protocols, the registry, the
merges and the releases. It hands calculations, literature reading,
replications and write-ups to worker agents, each fitted to its task, and it
verifies what they return.

A worker agent:

- is given an issue number and reads the issue first;
- is given a closed list of files it may create or edit, and touches nothing
  else;
- follows the frozen protocol and reports a disagreement literally; it does
  not change a protocol, a threshold or a test to make a result pass;
- does not commit, push or tag, and does not create, edit or close issues,
  unless its brief says so;
- runs only the tests of its own files, with `OPENBLAS_NUM_THREADS=1`;
- ends with a report: what was done, which requirements passed and which
  failed, and what is uncertain.

Workers share one checkout and work on disjoint files. A replication is
written by a worker that has not seen the first implementation.

## Rules that hold for everyone

- Everything in the repository and in the issues is written in English.
- `main` stays green: `uv run pytest` before every commit and
  `uv run python build.py --check` before every push.
- A protocol is committed before any number it decides. Later changes are
  dated addenda.
- Every result gets a claim in `registry/<origin>.toml` with the tests that
  verify it. Assumed and derived claims are kept apart. A claim is never
  deleted or renumbered.
- Novelty is recorded honestly. No parameter is introduced only to fit an
  expected result.
- No private data of the author goes into an issue, a commit or a request to
  an outside service.
- The sibling projects under `related/` are submodules and read-only here. Read
  them for context; change them only in their own repositories. Fetch them with
  `git submodule update --init`, never with `--recursive`
  ([WORKFLOW.md](WORKFLOW.md#related-repositories)).

## Permanent findings register

The author requires every research project to maintain a root `FINDINGS.md` or, where a findings directory is the established source of records, a discoverable `findings/README.md`. A register is an append-only index of significant findings and their canonical evidence. Existing claim registries, native issue records and generated findings exports remain the authoritative sources where they exist.

For every significant finding, append a dated, stable identifier, precise statement, evidence status, assumptions and domain, why it matters, source and protocol references, data/code revision or hash, reproduction method or command, uncertainty and negative controls, limitations and the next unresolved question. Reference the immutable source commit or evidence manifest for transferred results. Record failed, negative, inconclusive, blocked and superseded outcomes explicitly, distinguishing them from unperformed measurements. A correction adds a dated entry referring to the original; retain the earlier evidence and identifiers.

Update the register in the same research checkpoint as the evidence, including cross-project handoffs within the authorized scope. Before finishing, check links and source hashes, update the existing project summary, run applicable native validators, commit, push and merge to the designated integration branch. A source intake does not count as an independent replication or native claim promotion. Do not edit generated coordinator findings caches by hand.
