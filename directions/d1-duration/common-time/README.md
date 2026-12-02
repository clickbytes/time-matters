# Do the processes of the walk share a common time?

**Follow-up D1-090.** D1-090 answers the tested D1-073 composite models, not general composition. Ion extrapolation needs a calibrated effective carrier. [Study and reproduction](../../../directions/d1-duration/common-time/contact-pair.md).

**D1-068 to D1-073, answering ARC-058.** The author's test of 2026-12-01
says that several processes share a common time when their rates under
several conditions factorise: one number for each process times one number
for each condition. In the walk the test has an exact answer in two parts.
Processes carried by one excitation share a common time exactly when every
one of them has the same share of internal energy without inertia. Carriers
of different gaps do not share one, and they miss it by a single term whose
size is fixed by their gaps.
[Proofs: D1-068](../../../proofs/D1-068.md), [D1-069](../../../proofs/D1-069.md).

## Question and decision

In which models of the programme does the matrix of rates have rank one,
and what breaks it (ARC-058)?

**Decision.** In the D1-007 walk a common time holds inside one carrier
under the assumption that every internal energy enters through the gap
(D1-059), and that assumption is equivalent to it (D1-068). Between
carriers of different gaps it fails (D1-069). The failure is the known
weakness of the walk, a limiting speed that depends on the gap (D1-047),
and it has an exact form: the squared rates are the special-relativistic
ones minus the product of a factor of the carrier and a factor of the
speed. Read through one lattice step for all matter (D1-071), this ties
measurements on different kinds of matter to each other by the square of
their masses (D1-072). The Dirac control has a common time in both cases.
None of this is a prediction of the hypothesis: the walk, the coupling and
the common step are inputs.

## Entities

| Entity | Definition |
|---|---|
| Process and condition | A process is the advance of the relative phase of internal levels of a carrier. A condition is a state of motion: a momentum for one carrier, a common speed for several. |
| Matrix of rates | $R_{ij}$, the rate of process $i$ under condition $j$ relative to rest. |
| Common time | $R_{ij}=\alpha_i\gamma_j$: every $2\times2$ minor vanishes, every cross ratio $K_{ik;jl}=R_{ij}R_{kl}/(R_{il}R_{kj})$ is one, and the matrix has one nonzero singular value. |
| Share | The number $b$ of D1-061: the part of a process that advances with the step whatever the motion. |
| Gap and limiting speed | The rest phase $\theta$ of a carrier per step, and $\cos\theta$, the largest speed it can have (D1-043). |
| Common step | One lattice for every carrier, with the gap equal to the rest energy times the step over $\hbar$ (D1-071). |

Preparation: a carrier on the positive branch of the walk at a momentum
$k$, in a superposition of two internal levels. Observable: the return
probability of the internal state, whose first minimum marks half a beat.
The rate is the rest half-beat step divided by the moving one.

## Proved

**One carrier (D1-068).** For processes that enter the step as
$e^{-ib_ix}W(k,\theta+a_ix)$, the rates at momenta $k_j$ are
$R_{ij}=b_i+a_iD_j$ to first order, and

$$R_{ij}R_{kl}-R_{il}R_{kj}=(b_ia_k-a_ib_k)(D_l-D_j).$$

On the line $a+b=1$ the minors are $(b_i-b_k)(D_l-D_j)$. A common time
exists exactly when all shares are equal. With every share zero, the common
factor is the rate of a moving clock.

**Different carriers (D1-069).** For gap-coupled processes on carriers of
gaps $\theta_i$ at common speeds $v_j$,

$$R_{ij}^2=(1-v_j^2)-v_j^2\tan^2\theta_i .$$

The matrix of squared rates has rank exactly two. The cross ratio of the
rates is one only for equal gaps or equal speeds, and the carrier with the
larger gap is always slowed more at the larger speed. For small gaps

$$\ln K_{ik;jl}=-\tfrac12\,(\theta_i^2-\theta_k^2)\Bigl(\frac{v_j^2}{1-v_j^2}-\frac{v_l^2}{1-v_l^2}\Bigr).$$

## Computed (D1-070)

`reproduce.py` builds both matrices for the benchmark and reads four of the
rates from returns. [rates.csv](rates.csv), [results.json](results.json).

| Matrix | Relative singular values |
|---|---|
| one carrier, gap 0.3, shares 0, 0, 0.1, 0.3, 1, five momenta | 1, 0.2268, below $10^{-15}$ |
| one carrier, equal shares | 1, below $10^{-15}$ |
| gaps 0.1, 0.3, 0.6, 0.9 at speeds 0.1, 0.2, 0.4, 0.6: rates | 1, 0.1099, $1.74\times10^{-3}$, $1.8\times10^{-6}$ |
| the same: squared rates | 1, 0.1314, below $10^{-15}$ |
| the same in the Dirac control | 1, 0 |

| Gap | Limiting speed | Rate at 0.1 | at 0.2 | at 0.4 | at 0.6 | From returns at 0.2 | at 0.6 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.1 | 0.9950 | 0.9949 | 0.9796 | 0.9156 | 0.7977 | 0.9782 | 0.8010 |
| 0.3 | 0.9553 | 0.9945 | 0.9778 | 0.9081 | 0.7782 | 0.9782 | 0.7792 |
| 0.6 | 0.8253 | 0.9926 | 0.9702 | 0.8747 | 0.6867 | 0.9691 | 0.6856 |
| 0.9 | 0.6216 | 0.9870 | 0.9468 | 0.7655 | 0.2614 | 0.9458 | 0.2623 |

Special relativity gives 0.9950, 0.9798, 0.9165 and 0.8000 in every row.
The cross ratio is 0.99865 for the gaps 0.1 and 0.3 at the speeds 0.1 and
0.2, 0.8894 for the gaps 0.3 and 0.6 at the speeds 0.2 and 0.6, and 0.3303
for the gaps 0.1 and 0.9 at the speeds 0.1 and 0.6. The returns are read at
whole steps over 1,200 steps, which limits them to about half a percent.

## Two measurements read through one step (D1-071, D1-072)

Assume one lattice step for all matter and a gap equal to the rest energy
times the step (D1-071). Then $\tan^2\theta$ is close to the squared rest
energy in units of $\hbar$ over the step, and the deviation of a clock from
special relativity at speed $v$ is $\tfrac12\theta^2v^2/(1-v^2)$. The
heavier the carrier, the larger the deviation, by the square of the mass.

| Measurement | Carrier | Speed | Agreement | Bound on the step |
|---|---|---:|---:|---:|
| optical clock on moving ions | lithium-7 ion, 6,535 MeV | 0.338 | $2.3\times10^{-9}$ | $1.90\times10^{-29}$ s, $5.70\times10^{-21}$ m |
| lifetime in a storage ring | muon, 105.7 MeV | Lorentz factor 29.33 | $2\times10^{-3}$ | $1.34\times10^{-26}$ s (D1-046) |

The ion clock bounds the step 706 times more tightly than the muon. On a
lattice with that step the muon lifetime at Lorentz factor 29.33 may
differ from the special-relativistic value by at most $4.0\times10^{-9}$,
five orders below what the muon experiment resolves. The same lattice has
no single excitation above $5.4\times10^{4}$ GeV, where the gap reaches
$\pi/2$.

## What this does not establish

- **No prediction of the hypothesis.** The walk, gap coupling and the
  common step are assumed. The square law is a property of this walk.
  ARC-044 stays open.
- **No mechanism for a common time.** Inside one carrier it holds by the
  assumption D1-059. Between carriers it fails, and the Dirac control,
  which has it, has it because Lorentz invariance is built in.
- **First order.** D1-068 holds for small internal energies. At fixed
  momentum unequal energies break rank one in proportion to the energies,
  in the Dirac control as well, because levels of different energy move at
  different speeds.
- **Composite carriers.** D1-072 treats an ion as one excitation with the
  gap of its total rest energy. Whether that is right is D1-073, and the
  bound changes by orders of magnitude if it is not. The later [contact-pair test](contact-pair.md) does not justify either single-gap recipe.
- **Finite counts.** How well count records establish equal shares is still
  D1-063.
- **A line, and quoted measurements.** The walk has one space dimension. The
  two measured values are quoted from abstracts and not recomputed.

## Literature and novelty

The criterion is the null test of metrology: the ratio of the rates of two
different clocks must not depend on position or motion (Will's review of
tests of general relativity; the clock comparisons of Ashby and others,
2007 and 2018). A limiting speed that depends on the species is the
standard form of Lorentz violation of Coleman and Glashow
(arXiv:hep-ph/9812418), and bounds on the spacing of quantum cellular
automata from such data are published and far stronger than D1-072
(Mlodinow and Brun, Phys. Rev. D 112, 074513, 2025). Apadula, Bisio,
D'Ariano and Perinotti (J. Math. Phys. 61, 082202, 2020) treat the mass of
a Dirac walk as a further degree of freedom; the paper is known here from
its abstract and bears on D1-047. D1-068 and D1-069 are marked
`reformulation`: known content stated for the walk and for the author's
test. The references were located by search and not read in full.

## Reproduce

```
uv run --locked python directions/d1-duration/common-time/reproduce.py
uv run --locked pytest tests/test_common_time.py
```

## Decision and next branches

Historical recommendations follow. D1-088, D1-090 and D1-091 address the count, pair and field tests below.

A common time is not explained by the walk. It is equivalent to an
assumption inside one carrier and false between carriers. What the test
adds is the exact form of the failure, and with it a way to state the
walk's weakness in the language of measurements.

| Question | First calculation | What would decide it |
|---|---|---|
| Is there a walk with a common time for all gaps? (D1-047) | The dispersion of split-step walks and of walks with a larger direction register; the construction of Apadula and others with the mass as a degree of freedom. Compute the squared-rate matrix of each. | A walk whose squared rates have rank one for all gaps removes the square law and the weakness. A proof that none exists with a finite register makes the square law a prediction of every such walk. |
| What is the gap of a composite? (D1-073) | Two excitations bound by an interaction: the limiting speed of the pair against the cosine of the summed gaps. | Whether D1-072 uses the right masses, and whether heavy bodies are inside the model at all. |
| How well do counts establish equal shares? (D1-063) | Members of the line $a+b=1$ through the delay-weighted rule of D1-039 on the 56 held-out records. | An interval for the share from data, in place of the ideal figure 0.0096. |
| Does the tie between rate and matter hold in a field? (D1-067) | Reproduce archive 0.35, then time a process at two places in a gap that rises along the line. | Whether the walk reproduces D3-002 for one excitation. |

**Recommendation.** Take D1-047 next. D1-069 shows that every result of
this direction about the rate of time holds for one kind of matter at a
time, and that the walk as it stands contradicts a common time for two
kinds. Either a walk without the defect exists, and the direction should
move to it, or it does not, and the square law is the one place where
models of this type meet measurement. The literature search that is owed
for D1-008 to D1-040 belongs to the same iteration, because the answer to
D1-047 may already be published.
