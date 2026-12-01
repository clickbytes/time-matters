# Proofs

One file per claim, named after its registry id: `proofs/<CLAIM-ID>.md`
(for example `proofs/D5-001.md`). A claim has status `derived` only when its
`proof` field points at a file here. Until then a verified claim is `checked`.

## Layout of a proof file

```
# <CLAIM-ID> — <title>

## Claim
The statement, with every symbol defined.

## Assumptions
Registry ids of the claims it relies on, and any extra hypotheses.

## Proof
The argument. Math is written in LaTeX ($...$ and $$...$$).

## Checked by
The tests that confirm the result numerically or symbolically.
```

## Rules

- A proof states its assumptions explicitly; nothing is taken from "standard physics" without a registry id or a citation.
- A computer-assisted proof says exactly which step is done by computation and names the test that performs it.
- A result from the literature is cited, not re-proved. The file then says so and gives the reference.
- A proof that turns out wrong is not deleted. The file gets a note at the top, and the claim's status changes to `refuted` or back to `checked`.
