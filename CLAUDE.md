# Notes for Claude

- Everything in this repository is written in English. The user writes to Claude in Polish.
- Work lives in GitHub issues. Start a session with `gh issue list`. Record every new idea, finding, question and follow-up as an issue before the session ends, so that nothing exists only in the conversation. Name the issue in commits, comment on it at each stage and close it with the release that settles it. AGENTS.md gives the labels, what an issue contains and how to coordinate worker agents.
- Read WORKFLOW.md before committing or branching: it defines the branch model, the hypothesis version numbers and the registry rules.
- `main` must stay green: run `uv run pytest` before every commit.
- Every new result gets a claim in `registry/<origin>.toml` with the tests that verify it. Keep assumed and derived claims apart. Never delete or renumber a claim; refuted claims stay with status `refuted`.
- Record novelty honestly: most mechanisms here have precedents in the literature.
- Do not introduce a parameter only to fit an expected result (HRCM 0.4 methodology).

Before and after research work, follow [AGENTS.md](AGENTS.md) and maintain the permanent [FINDINGS.md](FINDINGS.md) register.
