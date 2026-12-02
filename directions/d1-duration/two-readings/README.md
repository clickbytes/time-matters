# Is a common time exact, or only as exact as it has been measured?

**D1-078 to D1-080.** On 2026-12-02 the author objected that relativity
assumes a spacetime and speaks through observers, that every confirmation
of it has finite precision, that observers do not occur naturally, and
that what can be observed is limited by light and by perception. For the
test of a common time this leaves two readings, and the author asked for
both to be analysed. [Proof: D1-079](../../../proofs/D1-079.md).

## Question and decision

Is the common time of different kinds of matter an exact fact, which a
model has to reproduce exactly, or an agreement of the processes of matter
that is known only as far as it has been measured (D1-078)?

**Decision.** The question is not decided, and each reading now has a
result.

- *Exact.* In every two-band walk of degree one the only common time is an
  absolute one, untouched by motion (D1-079). A slowing by motion comes
  with a dependence on the rest phase.
- *As measured.* Both walks studied so far pass every measurement if their
  step is short enough. They deviate from Lorentz's law in opposite
  directions and with different powers of the rest energy (D1-080).

The test itself does not depend on light or on an observer. It is built
from comparisons of two clocks at one place.

## What the test needs, and what it does not

The cross ratio of ARC-058 is

$$K=\frac{R_{ij}}{R_{kj}}\Big/\frac{R_{il}}{R_{kl}} .$$

$R_{ij}/R_{kj}$ compares clock $i$ with clock $k$ while both are in the
condition $j$, side by side. No signal travels and nobody has to watch:
the two processes are compared with each other, as in D1-050. $K$ compares
that local ratio in two conditions. So whether a common time holds is a
fact about matter that neither the speed of light nor perception limits.

Light enters at one point only. To say *how* $K$ depends on the conditions
they must be given numbers, speeds, and a speed is measured against
something. Here it is measured against the gapless excitation of the same
lattice (D1-071). This is an assumption about the model, not an observer.

The precision of a measurement limits what is known about $K$, not what
$K$ is. That is the content of the second reading: nothing measured so far
says that $K$ is exactly one.

## First reading: an exact common time (D1-079)

Every two-component step with the powers $e^{-ik}$, $1$, $e^{ik}$ has

$$\omega=\alpha(m)+\tfrac n2k+\Omega(k-q(m),m),\qquad\cos\Omega=A(m)\cos\kappa-B(m).$$

The rate is a function of the speed alone only if $A$ and $B$ are constant
and $\alpha$, $q$ are affine. Then $R=\alpha'-q'(v-\tfrac n2)$: for $q'=0$
the rate does not depend on the motion. This is the independent coupling
of D1-044, energy without inertia. In this class a time shared by all
kinds of matter can only be a Newtonian one.

## Second reading: a common time as far as measured (D1-080)

With speeds in units of the speed of gapless excitations and
$g=\beta^2/(1-\beta^2)$:

| | Single-step walk | Split-step walk, fixed coin $\varphi$ |
|---|---|---|
| Rate against Lorentz's law | slow by $\tfrac12\theta^2g$ | fast by $m\tan\varphi\,g$ |
| Growth with rest energy | second power | first power |
| Free parameters | the step | the step and $\varphi$ |
| Bound from the ion clock, $2.3\times10^{-9}$ at speed 0.338 | step below $1.90\times10^{-29}$ s | step times $\tan\varphi$ below $1.80\times10^{-33}$ s |
| Then allowed for the muon lifetime at Lorentz factor 29.33 | $4.0\times10^{-9}$ | $2.5\times10^{-7}$ |
| Precision of that measurement | $2\times10^{-3}$ | $2\times10^{-3}$ |

For $\varphi=0.3$, 0.6 and 1.0 the step of the split-step walk is bounded at
$5.8\times10^{-33}$, $2.6\times10^{-33}$ and $1.2\times10^{-33}$ s. The
figure allowed for the muon does not depend on $\varphi$, and the two
figures stand in the ratio of the rest energies of ion and muon.

One kind of matter at several speeds cannot tell the two laws apart: both
depend on speed through $g$. Two kinds at one speed can, by the sign of the
deviation and by the ratio of their deviations, which is the ratio of the
rest energies in one walk and its square in the other.

## What this does not establish

- **Which reading is right.** Nothing here decides it, and no measurement
  has found a deviation.
- **An exact common time is not excluded in general.** D1-079 covers two
  bands of degree one. Larger registers and longer steps are D1-077.
- **The deviations are not predictions of the hypothesis.** The walks, gap
  coupling and the common step are assumed, and the measured values are
  quoted from abstracts. The later literature review found that the cited
  photon bounds apply to a different walk for massless particles.
  [Literature review D1-083](../literature-common-time/README.md).
- **Composite carriers.** The ion is treated as one excitation (D1-073).
- **Relativity does not need human observers.** Its content can be put as
  relations between processes. The author's objection bears on what is
  known, and it is right there: the agreement of clocks is known to a few
  parts in a billion and not exactly.

## Literature and novelty

That clocks of different kinds must agree whatever the conditions is the
null test of metrology, a local comparison by construction. No search was
made for D1-079; it is marked `unknown`. D1-080 is a conditional reading of
two published measurements, marked `reformulation`.

## Reproduce

```
uv run --locked pytest tests/test_dispersion.py
```

## Decision and next branches

| Question | First calculation | What would decide it |
|---|---|---|
| Exact reading: can a strictly local walk beyond two bands of degree one have a common time? (D1-077) | Two bands with higher powers of $e^{ik}$; a four-component register, with the condition tested on the characteristic polynomial. Read Apadula and others first. | An example, or a proof that only an absolute time is possible. |
| Measured reading: which published comparisons of two kinds of clocks at one speed exist, and what do they bound? | A search for tests of time dilation with two species, and the bound each gives on the two laws. | Whether any existing data separate a first power from a second. |
| Is the composite one carrier? (D1-073) | A bound pair and its limiting speed. | Which rest energy enters both laws. |

The [subsequent literature review](../literature-common-time/README.md)
examined the Dirac walk and left D1-077 open. For the measured reading,
the next search should focus on a pair with independent rate measurements
in two speed conditions and sufficient moving precision.
[Assessment of the GSI pair](../stored-ion-rates/README.md).
