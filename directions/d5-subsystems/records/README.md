# Readable and persistent basis-symbol records

[Issue #8](https://github.com/clickbytes/time-matters/issues/8), programme
[#32](https://github.com/clickbytes/time-matters/issues/32). Claim D5-014,
release 0.10.65. This tests the first operational step toward stable shared
records in ARC-042, ARC-047 and principle 2, using the physical-observable
conventions independently checked in D5-013. It does not derive quantum
formalism, a preferred basis or selection of one measurement outcome.

## Decision

Copying symbols 0 and 1 into two blank registers creates disjoint conditional
distributions. Diagonal storage preserves those supports, so the initially
calibrated physical decoders remain correct. On the specified transition grid,
all supported physical projectors meet the frozen leakage bound. Source
transitions can change agreement with the current source without losing the
original symbol stored in the registers.

Agreement alone is insufficient. Without copying, diagonal storage leaves
two blank agreeing registers with no information about the input. In the
description relative to C, copied coordinate bits are also both zero for
both source symbols: their total variation distance is zero and their
equal-prior decoding accuracy is one half. Transporting the original physical
effects instead retains the record. These are different observables; identity
flags compare their effect matrices independently of coincident probabilities.

The coherent source and its corresponding mixture retain global trace
distance one half under the joint unitary. A controlled full reversal returns
the original source coherence. Undoing only the copy at nonzero storage time
can leave phase evolution and correlations with S; the two reversals are
separate measurements. Neither is a causal loop or a unique-outcome rule.

## Model and evidence

The [reviewed protocol](protocol.md) was committed in `917b118` before any
calculation; [review](protocol-review.md). The four qubits are source C,
registers A,B and auxiliary S. The unit-time controlled-flip pulse acts while
storage is off. Source preparations are 0,1,+ and the equal mixture; S is
0,1 or +. Separate source and register transition modes use strengths
0,0.001,0.01 and storage times 0,0.25,1,4, with a no-copy control.

| Artifact | Inventory | Independent maximum difference |
|---|---:|---:|
| [Calibration](calibration.csv) | 60 fixed decoder rows | `4.45e-16` |
| [Conditional channels](channels.csv) | 2880 rows | `5.00e-15` |
| [Record observations](records.csv) | 5760 rows, from 576 physical cases | `1.00e-14` |

All required table checks pass. Within 2880 physical-description rows, the
original-A and original-B bounds each apply to 720 copied basis-input rows;
AB agreement applies to all 2880, and AC and BC agreement each to 1800.
That is 7920 eligible physical leakage checks. Other comparisons retain
ineligible labels. In particular no-copy original-record retention is
ineligible even if input 0 happens to match the blank registers, while
no-copy AB agreement has valid initial support. Coherent-source original-symbol
accuracy is not applicable; mixture scores average the matched current
conditional scores using the fixed calibration maps.

A uses matrix exponentials and density operators. B independently constructs
the copy truth table and spectral storage evolution, conditional channels and
observables. Both reports were sealed before comparison. The first comparison
caught a verifier metadata mismatch: it compared a physical effect with itself
instead of the coordinate effect. Independent review identified the same issue;
the corrected flag and regression checks pass without changing any probability
or threshold. See [primary report](primary-report.md),
[replication report](replication-report.md), independent
[derivation](derivation.md) and [technical review](technical-review.md).

## Reproduce and scope

```text
uv run --locked context D5-014
uv run --locked check D5-014
uv run --locked check D5-014 --release
uv run --locked python directions/d5-subsystems/records/reproduce.py --out build/record-replay
uv run --locked python directions/d5-subsystems/records/verify.py --data build/record-replay
```

Use one OpenBLAS thread. The scientific comparison tolerance is `1e-10` for
probabilities, trace distances and purities, with `1e-12` matrix and support
controls as detailed in the protocol. File replay uses the separate
`rtol=1e-9, atol=1e-10` contract. The verifier rejects missing/duplicate cases,
changed decoders, invented coherent-input symbol scores and unsupported
verdicts. Global coherent-versus-mixture and echo quantities are physical
controls repeated across the two observable-family rows, not coordinate
partial traces.

No hypothesis principle changes. The model copies orthogonal symbols in a
specified basis, not an arbitrary unknown quantum state. Stable information
and redundant agreement are established only under the stated preparation
and dynamics; outcome selection remains open. The next approved package is
the restricted locality test #16. The source proposal #9 will carry forward
the distinction between joint unitary coherence and one scalar clock reading;
no additional record-model tuning is queued.
