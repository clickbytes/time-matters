# Restricted local walks: exact exclusion of two mass-linear split steps

[Issue #16](https://github.com/clickbytes/time-matters/issues/16), programme
[#32](https://github.com/clickbytes/time-matters/issues/32). Claim D1-127,
release 0.10.66. Core questions D1-077, ARC-065, ARC-046 and ARC-044.

## Decision

Every member of the frozen continuous family fails to admit an exact common
rate `omega_m=F(omega_k)` on a nonempty two-dimensional regular open patch.
The family comprises two repository split steps with four nonnegative,
constant mass coefficients summing to one. The proof includes all faces
and vertices, not only generic coins. It uses no numerical parameter scan.

The [final proof](../../../proofs/D1-127.md) propagates the necessary Hessian
identity analytically, constructs a simple complex branch point near the
massless collision, and forces it onto `k=i*m/2`. The resulting entire trace
identity contradicts rest normalization and momentum periodicity. The two
independent proofs also give the planned finite-exponential independence
and harmonic-growth obstructions. The Taylor expansion only establishes the
simple-root premise; a low-order nonzero coefficient is not the family proof.

## Independence and reproduction

The [protocol](protocol.md) and [pre-freeze review](protocol-review.md) were
committed in `46ece1c` before new calculations. [A](derivation-a.md) and
[B](derivation-b.md) sealed their analytic arguments independently. A third
worker independently wrote the exact symbolic operator and tests, then
sealed the [symbolic report](symbolic-report.md) before reading either proof.
The [technical review](technical-review.md) found the trace formulas,
continuation, root simplicity and both contradictions consistent. All three
exact symbolic tests passed.

```text
uv run --locked context D1-127
uv run --locked check D1-127
uv run --locked pytest tests/test_local_product.py
```

There are no numerical tables to replay. The symbolic checks verify unitarity,
determinant, rest normalization, the complete Laurent half trace and the
fourth-order joint expansion, with exact boundary specializations. The proof,
not those specializations, covers the whole continuous family. Run the full
suite, registry/index check and offline book before the release.

## Consequence and next step

The result extends D1-089's three discrete two-step examples to this frozen
family. It does not show that locality alone forbids a common time: other
steps, mass dependences, higher-dimensional internal registers and approximate
laws remain outside the result. General D1-077 and spatial locality of the
field prescription `U^b` stay open. No hypothesis principle changes.

This completes the last bounded study in #32. The next step is its reviewed
source-rule proposal for #9, which compares a classical expectation field
with an operator coupling and recommends a limited test without adopting a
postulate. Any further local-walk search needs a separate frozen family and
must identify which premise of this obstruction it changes.
