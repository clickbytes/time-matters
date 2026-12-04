# Rest energy and inertia of a finite-range bound pair

Study [#14](https://github.com/clickbytes/time-matters/issues/14), first package
of [programme #32](../../../reviews/quantum-time/programme.md).
Core questions: ARC-041 and ARC-044. The question is whether a bound pair's
rest-energy/inertia mismatch comes from the lattice, the chosen interaction,
or both. The result can qualify the candidate model's composite equivalence;
it does not decide the equivalence principle for nature or reinstate atom
bounds.

## Frozen design

The [protocol](protocol.md) and [independent review](protocol-review.md) were
committed in `cbce6d4` before new calculations. They preserve the even relative
sector, two unequal constituent masses, a smooth fixed-range potential and six
lattice spacings. The three reference objects are deliberately different:

1. A relativistic composite with dispersion `E(P)=sqrt(E0*E0+P*P)` has
   `E0*E''(0)=1`.
2. The continuum limit of this exact interaction has its own computed
   `Q_cont=E0*E''(0)`, which must not be assumed equal to one.
3. The discrete walk has `Q_lambda=w0*w''(0)`, with derivatives in total
   lattice momentum K and physical momentum `P=K/lambda`.

The [source and control pack](../../../reviews/quantum-time/baseline-controls.md)
fixes the factor two in `r_j=2*a*j`, step ordering, two distinct free-pair
curvatures and historical contact controls. The
[relativistic benchmark](../../../reviews/quantum-time/relativity-sources.md)
states the weak-field and internal-energy approximations explicitly.

## Decision: unresolved within the frozen execution limits

**D1-126.** Neither range meets the complete acceptance contract. The two
discrete methods agree on all eight replicated larger-ring cases within the
comparison thresholds: maximum Q difference `5.32e-8`, physical rest-energy
difference `8.76e-14`. That agreement does not enclose the highest level,
spectral gap or amplified numerical error. The fixed cut-tail cap fails on
17 of 24 primary rings. Both continuum uncertainty indicators exceed `1e-7`.
No order or nonunit continuum-offset verdict is licensed; equality to one is
not established either.

| R | Rings failing tail checks | Finest larger-ring Q (exploratory) | Q_cont (exploratory) | Continuum empirical Q uncertainty |
|---:|---:|---:|---:|---:|
| 8 | 11 of 12 | 0.9643707575 | 0.9644086137 | 9.30e-6 |
| 16 | 6 of 12 | 0.9359499696 | 0.9359864400 | 4.60e-6 |

The [decision table](decisions.csv) separately records `1-Q_lambda`,
`Q_cont-Q_lambda` and `1-Q_cont` as diagnostics, with unresolved orders and
continuum offsets. No order is fitted through failed points. Small diagnostic
budgets on the larger R=16 rings do not certify their gaps or erase their
smaller-ring tail failures.

The [primary](primary-report.md), [replication](replication-report.md) and
[continuum](continuum-report.md) reports were independently sealed before
comparison. The [technical review](technical-review.md) checked gauge changes,
moving thresholds, phase-count conditions and numerical limits. The
[transfer](transfer-derivation.md) and [continuum](continuum-derivation.md)
derivations give exact counting routes; floating endpoint/integration
evaluations remain uncertified. Formal symmetric splitting is not a proof of
spectral convergence.

All cases retain parameters, estimates, errors, status and reason:
[24 primary rings](results.csv), [8 transfer cases](replication.csv),
[36 continuum samples](continuum.csv). Each method completed one independent
attempt. A fresh primary replay matched all rows after numeric diagnostic
columns replaced compound floating strings. Repeating the same search cannot
supply a spectral certificate or change the rings' fixed physical extent.
No scientific grid or threshold was expanded. This is the documented
execution boundary of this iteration.

## Reproduce and inspect

From the repository root with `OPENBLAS_NUM_THREADS=1`:

```text
uv run --locked python directions/d1-duration/ranged-pair/reproduce.py --out DIR
uv run --locked python directions/d1-duration/ranged-pair/verify.py --data DIR
uv run --locked context D1-126
uv run --locked check D1-126
uv run --locked check D1-126 --release
```

The generator runs all three sealed methods and writes four tables. The
verifier independently recomputes transfer values against the fresh primary
table and audits inventories and unresolved decisions. Artifact verification
does not imply the physical acceptance criteria passed. Replay uses existing
`rtol=1e-9, atol=1e-10`, with exact counts and keys. Unit tests use small
controls; the full study is a separate replay.

## Implication and next calculation

The hypothesis and the physical question of #14 remain unchanged. A future
continuation needs a new protocol: first bound exterior cut contributions for
both ranges and validate phase/root enclosures and their curvature
amplification. Only then can accepted data distinguish discretization from the
continuum interaction's inertia. Enlarging rings or altering tolerances here
would change the frozen design. The programme proceeds to independent study
#17; #14 remains open with this execution limit.

Interpretation as falling uses the D1-102 effective centre-ray Hamiltonian.
This study does not simulate full two-particle motion in a varying field and
does not establish the locality of spatially varying `U^b`.
