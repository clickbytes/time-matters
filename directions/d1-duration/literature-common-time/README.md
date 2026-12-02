# What the literature says for the two readings of a common time

**Follow-up D1-089.** D1-089 excludes specified local families. The general existence question D1-077 remains open. [Study and reproduction](../../../proofs/D1-089.md).

**D1-081 to D1-084.** A consolidating iteration for D1-077 and D1-080.
Two papers were read in part, two more were located, and a search was made
for measurements. The reading produced one exact formula and one new
necessary condition. [Proofs: D1-081](../../../proofs/D1-081.md),
[D1-082](../../../proofs/D1-082.md), [D1-084](../../../proofs/D1-084.md).

**Follow-up in 0.10.31.** GSI measured electron-capture rates for two
species at one nominal speed. The later assessment found 3.4% relative
uncertainty on their moving ratio and no independent second condition
in the publications examined. The search now targets pairs with both
conditions and enough precision to resolve a model shift.
[Stored-ion assessment D1-085](../stored-ion-rates/README.md).

D1-092 subsequently screened primary pion and muon data. These are separate tests at different speeds, not a matched pair.
[Primary-data screen](../stored-ion-rates/pion-muon.md).

## Question and decision

Does the literature already contain a walk with a common time for all rest
phases (the exact reading), and are there measurements that tell the laws
of deviation of the two walks apart (the measured reading)?

**Decision.** No to both, as far as this search went.

- The paper most likely to settle the exact reading uses the walk of this
  repository and does not repair it. It makes the gap a variable and finds
  a symmetry that changes the gap along with the momentum.
- Every published test of time dilation that was found uses one kind of
  clock. None compares two kinds at one speed, which is what the measured
  reading needs.

## What was read

| Source | How it was read | What it states | Bearing |
|---|---|---|---|
| Apadula, Bisio, D'Ariano, Perinotti, *Symmetries of the Dirac quantum walk and emergence of the de Sitter group*, J. Math. Phys. 61, 082202 (2020), arXiv:1806.03940 | abstract, and about three fifths of the HTML text | The walk has $\cos\omega=\cos\mu\cos k$: it is the D1-007 walk. With a fixed mass its symmetry group is a non-linear Lorentz group whose action at small momenta is inconsistent with reading the wave-vector as momentum. The mass is therefore made a degree of freedom conjugate to a variable read as proper time, the extended walk lives on a lattice of position and proper time, and the symmetry group contains a non-linear realisation of the Poincaré group in 1+1 dimensions. $(\sin\omega,\cos\mu\sin k,\sin\mu)$ is a null vector. | Their proper time per step is the rate $\partial\omega/\partial\theta$ of D1-044. The paper gives no walk with a developable dispersion; D1-077 stays open. Its null vector gives D1-081. |
| Mlodinow, Brun, *Bounds on QCA lattice spacing from data on Lorentz violation*, Phys. Rev. D 112, 074513 (2025), arXiv:2506.20136 | abstract, and about half of the HTML text | A three-dimensional walk for massless bosons, with a correction to the speed of first order in the spacing that depends on direction. Data: arrival times of photons from a gamma-ray burst, and the isotropy of the speed of light in cavities. | No massive carrier and no test of time dilation in the part read. Its bounds are not bounds on the laws of D1-080. Earlier notes of the registry that called them stronger bounds for these walks are corrected. |
| Mallick, Chandrashekar, *Dirac cellular automaton from split-step quantum walk*, Sci. Rep. 6, 25779 (2016), arXiv:1509.08851 | located by search, not read | The split-step walk gives the Dirac automaton. | The model of D1-075 is known. |
| Botermann and others, Phys. Rev. Lett. 113, 120405 (2014) | abstract, through a search | Lithium-7 ions at speed 0.338; the relation of special relativity holds within $2.3\times10^{-9}$. It cites $8.4\times10^{-8}$ as the earlier bound on a test-theory parameter from ions at speeds 0.064 and 0.03. | One kind of clock at three speeds. |

The numerical bound of the second paper on the spacing, and the parts of
both papers beyond the fractions given, are known only from machine
summaries and are not used.

## Proved

**The single-step rate in one line (D1-081).** With $E=\sin\omega$,
$P=\cos\theta\sin k$ and $M=\sin\theta$: $E^2=P^2+M^2$, $v=P/E$ and

$$R=\sqrt{1-v^2}\,\cos k .$$

The walk is exactly relativistic in $(E,P,M)$, with one speed for all gaps.
A carried process is slow against special relativity by $\cos k$, that is
by $1-\cos(pa/\hbar)$ for a carrier of momentum $p$ on a lattice of spacing
$a$. The deviation depends on the momentum alone.

**Branch points (D1-082).** For two bands, $\cos\omega=u(k,m)$,

$$(1-u^2)^2H_\omega=(1-u^2)H_u+u\,Q,\qquad Q=u_{kk}u_m^2-2u_{km}u_ku_m+u_{mm}u_k^2 .$$

If the dispersion is developable, the complex momenta at which $u=\pm1$
move along straight lines as the rest phase changes. The Dirac cone has
$k=\pm im$. The walk has $k=\pm i\operatorname{arcosh}(1/\cos m)$ and fails.

**An exact common time with hops of unlimited range (D1-084).** The step
$\exp(-i(P(k)Z+mX))$ has $\omega=\sqrt{m^2+P^2}$ and
$R^2+v^2/P'(k)^2=1$. All rest phases are slowed alike exactly when $P$ is
linear in $k$. On a lattice that is $P=ck$ on the zone: Lorentz's law for
every rest phase, with a step that hops to every distance $n$ with the
amplitude $c/n$. A local step of this family has a periodic differentiable
$P$ and no common time.

## Computed (D1-083)

| Test | Agreement of the rate | Spacing of the single-step walk | Step times $\tan\varphi$ of the split-step walk |
|---|---:|---:|---:|
| lithium-7 ions, speed 0.338 | $2.3\times10^{-9}$ | $5.70\times10^{-21}$ m | $1.80\times10^{-33}$ s |
| lithium-7 ions, speed 0.064 | $3.4\times10^{-10}$ | $1.23\times10^{-20}$ m | $8.4\times10^{-33}$ s |
| muons, Lorentz factor 29.33 | $2\times10^{-3}$ | $4.03\times10^{-18}$ m | $1.45\times10^{-29}$ s |

The second agreement is the quoted bound on the test-theory parameter
times the squared speed, a reading made here. The ions at the higher speed
bound both laws most tightly.

## What this does not establish

- **The search is small.** Four queries and two partial readings. A paper
  with a developable walk, or an experiment with two kinds of clocks at
  one speed, may exist and was not found.
- **Nothing about larger registers.** D1-082 is for two bands.
- **Later follow-up.** The [claim-by-claim screen](screen.md) covers D1-008 to D1-040 and the later handover items.
- **Second-hand numbers.** The bound of 2007 and everything from the unread
  parts of the two papers.

## Reproduce

```
uv run --locked pytest tests/test_dispersion.py
```

## Decision and next branches

| Question | First calculation | What would decide it |
|---|---|---|
| Exact reading: a strictly local walk with a developable dispersion (D1-077) | Use D1-082 as a filter: for a candidate with higher powers of $e^{ik}$, follow the roots of $u=\pm1$ in the rest phase. Then a four-component register. | A candidate that passes the filter and the full condition, or a proof that none does. |
| Measured reading: two kinds of clocks at one speed | A wider search: storage rings with two ion species, lifetimes of different unstable particles at one Lorentz factor. | An existing datum that separates the first power of the rest energy from the second. |
| The literature for D1-008 to D1-040 | The bibliography of archive 0.36–0.40 on decay in flight. | Every novelty field of D1 set. |

**Recommendation at release 0.10.30.** Take the measured reading next, with a wider search
for two kinds of clocks at one speed. The exact reading now has its two
ends: no common time but an absolute one for the simplest local steps
(D1-079), and an exact one for steps of unlimited range (D1-084). What
lies between is a longer piece of mathematics (D1-077), while the measured
reading lacks only data that may already exist.
