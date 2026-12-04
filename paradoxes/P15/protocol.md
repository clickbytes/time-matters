# P15 protocol: the grandfather paradox as a test of the record rule

Frozen before any number of this study is computed under it (an earlier exploration is disclosed below). Changes after the freeze are appended as dated addenda; the
original text stays. Issue: #30. Literature: `literature.md` (what was read, and how).

## Question of the hypothesis

D1-064 asks whether time is strictly tied to matter; principle 2 of `HYPOTHESIS.md` takes measurement as a physical
interaction; issue #8 asks when a reading becomes a fact. A closed causal loop, the grandfather paradox, puts all
three together: a history that undoes its own record. The study does not test time travel (that needs a closed
timelike curve, which nobody has produced). It asks, on the walk, with a rule added by hand:

**Q.** Which rule for closing a causal loop, Deutsch's fixed point or Lloyd's post-selection, agrees with the
principle that the clock carried by matter is a count of ticks that does not decrease? And does the walk itself
single out a number of records at which reversibility is lost, so that a reading becomes a fact without a rule
added by hand?

**The principle of the count** (this study's operational form of Q1 and Q2 of P01). The carried clock of a body
is a register `m` that increases by one at every tick of that body, and no operation of the model decreases it.
A loop on which the body returns to an earlier coordinate time after living `Delta >= 1` ticks therefore returns
with its register increased by `Delta`. A rule agrees with the principle if, for every `Delta` that does not wrap
the register, it either forbids such a loop or leaves the register with a definite value that is increased by
`Delta`. A rule that admits the loop only by giving the register a distribution that no longer counts (uniform,
say) does not agree with it.

An outcome that would change the text of the hypothesis is a rule under which a loop closes with the register back
at its earlier value and with no added rule. It is not expected; if found it goes to the author and is not entered
silently.

## Exploration before the freeze (disclosure)

On 2026-12-04, in a scratch directory outside the repository, before this protocol, the following was computed with
code that is not committed. These numbers are not results of this study; they chose its design, so a reader should
know them. All are recomputed under this protocol. The exploration used its own grids of `omega` and `k`, which were not
recorded; the grids below were fixed afterwards and may have been influenced by what was seen there.

1. The exact inverse of the step on a ring of 24 sites is the walk with the rest phase reversed, the components
   swapped and the conjugation by `S` (a shift by one site; matrix identity, checked at `theta = 0.5`).
2. Wave packets through a slab of reversed rest phase crossed with probability 0.31 to 0.63 (`theta = 0.5`, `k = 1`);
   a slab with `theta = 0` crossed with 0.75 to 0.92.
3. Exact single-interface reflection by mode matching, at `theta_0` in {0.1, 0.3, 0.5, 0.9} and several `omega`:
   a step `theta_0 -> -theta_0` reflected `1 - v^2`, and a step `theta_0 -> 0` reflected `(1 - v)/(1 + v)`, with `v`
   the group velocity, to 1e-12. **These two formulas were found in that exploration. Section E1 checks them at
   values of `theta_0` that were not used there (0.2, 0.4, 0.7, 1.1); it is a check of a conjecture, not a
   prediction made before looking.**
4. The grandfather circuit of `literature.md` under both rules, with and without a clock register: Deutsch's
   fixed point was the uniform state, Lloyd's weight was `cos^2(alpha/2)` of the case without a clock, and zero with a
   clock that does not wrap.
5. A walker with detectors that flip a memory bit at each visit (parity records) lost its echo smoothly with the
   number of detectors, with no threshold. That model was replaced by the tape of E3 because a flipped bit does not write a
   transition once, which is the property wanted of a record. The tape gave a lower echo, with the same smooth fall and no
   threshold, and the dependence on `theta` did not change when the ring was enlarged from 160 to 400 sites (a ring of 160
   may have wrapped at the longest times used there). Values of `M`, `k`, `n` were not kept. **The expected outcome of the
   E3 decision is therefore "neither step nor floor"; the test of E3 is weak by construction and is stated as such.**

The thresholds below were chosen from the definitions of the quantities and from round numbers (1e-9, 1e-12, a factor
ten, a factor 0.9), not by adjusting them to these numbers; but the reader should weigh E3's decision rule knowing
that item 5 suggested what it will find. The expectations of E2 follow from item 4 and from algebra (below), so E2 is a check of
the code and of the structure, not a discovery.

## Model and conventions

- **Walk.** As in `paradoxes/P01/protocol.md`: sites `x`, two components `(u, d)`; one tick is `U = S C(theta_x)`
  with `C(theta) = cos(theta) I - i sin(theta) X` (`hrcm.dispersion.coin`), `S` moving `u` one site to the right and
  `d` one site to the left. Plane waves: `cos(omega) = cos(k) cos(theta)`, positive band `omega` in
  `[|theta|, pi - |theta|]`, group velocity `v = sin(k) cos(theta) / sin(omega)`, flux `|u|^2 - |d|^2`.
- **Rules for a loop** (`literature.md`, section 2). A loop system `B` enters a unitary `U` on `B (x) A`, `A` a system
  that respects chronology, initially in `rho_A`.
  - **D (Deutsch)**: the state `rho_B` obeys `rho_B = Tr_A[ U (rho_B (x) rho_A) U^dagger ]`. The map
    `E(rho) = Tr_A[ U (rho (x) rho_A) U^dagger ]` is completely positive and trace preserving, so it has a fixed
    point (full text of [lloyd2011prl]).
  - **P (Lloyd et al.)**: `B` is closed by post-selected teleportation. Prepare `|Phi> = sum_j |j>_T |j>_B / sqrt(dim B)`
    on `T (x) B`, apply `U` on `A (x) B`, project `T (x) B` onto `<Phi|`. Derivation (the check of this protocol
    repeats it): for an input `|psi>` on `A` the amplitude after the projection is
    `(1/dim B) sum_{i,j} <i|j>_T <i|_B U |psi>|j>_B = (1/dim B) sum_j <j|_B U |j>_B |psi>`, so the amplitude operator on
    `A` is `K = Tr_B(U) / dim B`.
    The weight of the history is `w = || K |psi_A> ||^2`; if `w = 0` the history cannot happen, otherwise the
    output on `A` is `K |psi_A> / sqrt(w)`.
- **Count register.** `Z_d`: states `|m>`, `m = 0 ... d-1`; `Inc |m> = |m + 1 mod d>`. The model's register is not
  bounded; `d` is finite only because the theorem on the fixed point of D needs a finite space, and `d -> infinity`
  is the case of interest. A traversal of the loop that takes `Delta` ticks applies `Inc^Delta`. `Delta` is a multiple
  of `d` (a wrap) only in the controls.

## E1. What reversal is inside the walk, and what entering a reversed region costs

**E1a. Reversal.** On a ring of `N = 24` sites, for `theta` in {0.3, 0.5, 0.9}, with `Q` the swap of the components
`u <-> d` (no reflection of position):
`max |Q U^-1 Q - S^-1 U(-theta) S| <= 1e-12` (entrywise, `U(-theta) = S C(-theta)`). If it holds, the exact reversal of a
tick is the same walk with the rest phase of every site reversed, relabelled by `Q` and conjugated by `S`. If it fails
at any `theta`, the code or the identity is wrong and nothing of E1 is used.

**E1b. A step of the rest phase.** For a unit-flux wave of frequency `omega` from the region `theta_0` onto the
semi-infinite region `theta_b`, with the interface between sites -1 and 0, `R` is the reflected and `T` the
transmitted flux.
- Inputs: `theta_0` in {0.2, 0.4, 0.7, 1.1}; `theta_b` in {`-theta_0`, 0}; `omega = lo + f (hi - lo)`, `lo = theta_0`,
  `hi = pi - theta_0`, `f` in {0.1, 0.3, 0.45, 0.7, 0.9} (`f = 0.5` is avoided: `omega = pi/2` makes the round-trip phase of a slab take only two
  values). For negative `theta_b` the band and the wave number use `|theta_b|`, `k > 0`, `v > 0`. That is 40 cases.
  Interface convention: as in `scatter` of `paradoxes/P01/model.py`: the coin of site `x` is `C(theta_x)`, site 0 and the sites
  to the right carry `theta_b`, the sites to the left carry `theta_0`, and a state is taken before the coin.
- **Method 1 (direct matching).** The transmitted wave is the unit-flux eigenvector of the step of the `theta_b`
  region (the eigenvector of `diag(e^{-ik}, e^{ik}) C(theta_b)` for the eigenvalue `e^{-i omega}`, `k > 0`, normalised to
  flux 1). At `theta_b = 0` the eigenvector is `(1, 0)` (the `eigenvector` of P01 divides by zero there and is not used). It is carried
  one site back to the incident side by the same recursion as the closure `back` inside `scatter` (reimplemented in
  `paradoxes/P15/model.py`), and split into the right- and left-moving eigenvectors of the `theta_0` region. `R = |beta/alpha|^2`,
  `T = 1/|alpha|^2`.
- **Method 2 (slab).** `T_slab` from `paradoxes.P01.model.scatter` (its transmission amplitude `t`, squared) for a slab of
  `theta_b` in the `theta_0` region, lengths `L = 1 ... 400`: the two interfaces are identical, so the minimum over `L` of `T_slab` is
  `((1 - R_1)/(1 + R_1))^2`, hence `R_1 = (1 - sqrt(T_min))/(1 + sqrt(T_min))`.
- **Formulas under test (conjectures from item 3 of the disclosure).** `F_flip = 1 - v^2` for `theta_b = -theta_0`;
  `F_zero = (1 - v)/(1 + v)` for `theta_b = 0`, `v` the group velocity of the `theta_0` region at `omega`.
- **Decisions.** (i) Method 1: `|R + T - 1| <= 1e-12` in all 40 cases. (ii) `|R_method1 - F| <= 1e-9` in all 20 cases of each
  family. (iii) `|R_method1 - R_method2| <= 1e-3` in all 40 cases.
- **Outcomes**, per family (flip, zero) separately. (i) and (iii) hold and (ii) holds for the family: its formula is confirmed at
  these 20 cases (new values of `theta_0`); the claim states them as computed, not as proved. (i) and (iii) hold and (ii)
  fails in some cases: the failing cases are listed and that formula stays a conjecture; the other family is judged on its
  own. (i) or (iii) fails in any case: that family's rows are not used, whatever (ii) says, and the failing cases are
  listed.
- **Reading.** If (ii) holds for `theta_b = 0`, then `F_zero` equals the reflection of a unit absorber in D1-105, as
  a number: the same function of `v` (the check is the equality `F_zero = (1 - v)/(1 + v)` itself; whether it is the same
  mechanism is an interpretation, stated in the chapter as such). If (ii) fails or (iii) fails for `theta_b = 0`, no
  statement about D1-105 is made. E1 has no decision that feeds Q; it is reported as a result in its own right.

## E2. The grandfather circuit under the two rules, with a count register

The circuit of [lloyd2011prl] with a loop system `B = (c, m)`: a qubit `c` and the register `Z_d`; chronology-respecting
system `A = (A1, A2)`, two qubits in `|00>`. One traversal is
`U = (Inc^Delta on the register) . CNOT(c -> A2) . (G(alpha) on c) . CNOT(c -> A1)`, with
`G(alpha) = cos(alpha/2) I - i sin(alpha/2) X`. `alpha = pi` is the NOT of the paradox. "She kills her grandfather"
means `A1 != A2` (opposite values before and after `G`).

- **Order of factors.** `U` acts on the tensor order (register, `c`, `A1`, `A2`), `B = (register, c)`, `A = (A1, A2)`; the order
  of `Inc` relative to the two CNOTs does not matter (they commute). `dim B = 2d`.
- **Grid.** `alpha/pi` in {0, 0.5, 0.9, 1}; `(d, Delta)` in {(1, 0), (2, 1), (4, 1), (4, 2), (8, 3), (16, 5)} (no wrap)
  and, as controls, {(4, 4), (8, 8)} (wrap). 32 cases. For `d = 1` there is no register and `Delta = 0`.
- **Quantities for D.** `n_fix`: the dimension of the eigenvalue-1 space of `E` (as a linear map on `B x B` matrices);
  `r_unif`: `|| E(I/dim B) - I/dim B ||` (the uniform state is a fixed point for a cyclic shift); `p_kill`: the probability
  that `A1 != A2` for the uniform fixed point; `u_count`: over the fixed space, the largest deviation from a uniform
  distribution of `m` inside each orbit of `m -> m + Delta (mod d)`: for each basis element `X` of the fixed space take
  `p_m = sum_c <c, m| X |c, m>` and its spread (largest minus smallest value) inside each orbit; `u_count` is the
  largest spread over the basis and the orbits.
- **Quantities for P.** `w(alpha, d, Delta) / w(0, 1, 0)` and `p_kill_P`: the probability that `A1 != A2` among
  the consistent histories (`undefined` when `w = 0`).
- **Expectations, from the structure (shift invariance, trace of a cyclic shift), written before the run.**
  (a) `r_unif <= 1e-9` in all cases. (b) `u_count <= 1e-9` in all non-wrap cases with `gcd(Delta, d) = 1`. (c) with `w_0 = w(0, 1, 0)`: `|w/w_0 - cos^2(alpha/2)| <= 1e-9` if `Delta` is a multiple of `d` (wrap or `d = 1`), and
  `|w|/w_0 <= 1e-12` otherwise; also `p_kill_P = 0` whenever `w > 0` (only `|00>` and `|11>` survive). (d) at `alpha = pi`,
  `d = 1`: `p_kill = 1` for D to 1e-9 and `w = 0` for P (the statements of the full text of [lloyd2011prl]).
- **Controls.** (E2-C1) at `alpha = 0`, `d = 1`: `p_kill = 0` for D and for P. (E2-C2) the map `E` preserves trace to 1e-12
  and its fixed point of D is positive semidefinite (smallest eigenvalue `>= -1e-12`). (E2-C3) the amplitude vector computed
  from the definition (the projection onto `<Phi|`, built explicitly with `T`) equals `Tr_B(U)/dim B |00>` to 1e-12 at the four
  cases `(alpha/pi, d, Delta)` = (0.5, 4, 1), (0.5, 8, 8), (1.0, 1, 0), (0.9, 2, 1).
- **Decision rule for Q.** Let a *non-wrap case* have `1 <= Delta <= d - 1`.
  - **R1.** If `|w|/w_0 <= 1e-12` in every non-wrap case, P forbids the loop: P agrees with the principle of the count.
    Otherwise P admits it in a non-wrap case: P does not agree there (the cases are listed).
  - **R2.** If in every non-wrap case with `gcd(Delta, d) = 1` the register marginal of every fixed point of D is uniform
    (`u_count <= 1e-9`), D admits the loop only with the register not counting: D does not agree with the principle.
    If in some such case a fixed point has a definite increase of the register, D agrees there (listed).
  - **R2'.** The case `(d, Delta) = (4, 2)` has `gcd = 2`; it is reported but belongs to neither statement of R2. A mixed outcome
    of R2 (uniform in some coprime cases, not in others): D agrees exactly in the listed cases and the table says so.
  - **R3.** Any control of E2 fails, or any of expectations (a), (c), (d) fails while the controls pass: the code is wrong or
    the circuit is not that of the literature; nothing is concluded from E2 and the failing items are listed.
  - **Answer to Q**, when R3 does not apply: (R1 pass, R2 pass) P agrees with the count, D does not; (R1 pass, R2 fails
    somewhere) P agrees, D agrees only in the listed cases; (R1 fails) P does not agree in the listed cases and the
    statement about D is made separately. Each combination is stated as it is.
  - **Reading of the structure.** R1 and R2 are expected from algebra (`Tr Inc^Delta = d` if `d | Delta`, else 0; shift invariance of
    the fixed point). E2 checks the code against that and against the full text of [lloyd2011prl]; it is not a test of the
    walk. P forbids every non-wrap loop at all `alpha`, including `alpha = 0` where nothing paradoxical happens; the claim
    says so. At `d -> infinity` the register is unbounded and D has no normalisable fixed point there; nothing is claimed
    at the limit.

## E3. What a record costs in reversibility

The tape model. A walker on a ring of `N = 600` sites, initial state `|u>` at site `x0 = 300`, coin `theta`. After each
tick `U = S C(theta)`, each of `k` detector sites copies its occupation (0 or 1) into a fresh record cell that is never
read again and never touched (a record written once). Detector `j` (`j = 0 ... k-1`) sits at
`x0 + (+1 if j even else -1) * 7 * (floor(j/2) + 1)`. The dephasing is applied after every tick, the first included, by the Kraus operators `P_j` (projector on site `d_j`, both
components) and `P_rest` (all other sites). Tracing the cells out dephases the walker between the singletons
`{d_1}, ..., {d_k}` and the remaining sites as one class (coherence between components at one site is kept).
- **Echo.** `M(k, n, theta) = <phi_n| rho_n |phi_n>`, with `rho_n` the walker state after `n` ticks with records and
  `phi_n = U^n |psi_0>`: the probability that the exact reversal of the walker alone (`U^-n`, the records untouched)
  returns the initial state.
- **Grid.** `theta` in {0.1, 0.3, 0.5, 0.9}; `k` in {0, 1, 2, 4, 8, 16}; `n` in {30, 60, 120} (one run to `n = 120`
  with checkpoints). 24 runs.
- **Controls.** (E3-C1) `M(0, n, theta) = 1` to 1e-12. (E3-C2) `Tr rho_n = 1` to 1e-12 and `rho_n` Hermitian to 1e-12 in all
  runs. (E3-C3) for `n = 8`, `k = 2`, `theta` in {0.3, 0.9}: `M` from the density matrix equals the sum over every tape
  (every sequence of record cells, enumerated explicitly, each tape's amplitude vector overlapped with `phi_n`) to 1e-12.
  (E3-C4) the probability at sites farther than `n` from `x0` is below 1e-12 (the light cone;
  with `N = 600` and `n <= 120` the seam is never reached, so this holds trivially).
- **Decision (the number of records), on `n = 120`.** Let `r_k = M(k)/M(k_prev)` with `k_prev = 0, 1, 2, 4, 8` for
  `k = 1, 2, 4, 8, 16`.
  - If `M(k_prev) < 1e-10` the ratio is not computed and the step is `undefined` (not counted).
  - **Step at `k`**: `r_k < 0.1` for at least 3 of the 4 values of `theta`.
  - **Floor**: `M(16)/M(8) >= 0.9` for at least 3 of the 4 values of `theta` (further records cost almost nothing).
  - **Outcome.** The decision is taken on `n = 120` only; `n = 30, 60` are reported and, if they would give another outcome,
    that is stated. A count of 1 or 2 of 4 `theta` (below the 3 required) is `mixed`: reported as it is, no threshold claimed.
    Neither: **no intrinsic threshold**; reversibility falls with the number of records and the walk does not single
    out a number at which a reading becomes a fact; a rule for records is an addition. A step: the walk singles out
    a collapse at that `k` (recorded; it goes to the author as a candidate for #8). A floor: saturation (the same).
    Both: both recorded.
- **Reported without a decision.** `M` at `n = 30, 60, 120`; the `theta` at which `M(k = 4, n = 120)` is smallest; the dependence of `M`
  on `theta` is reported as it is. A statement that a heavier clock records more cheaply is made only if it holds at all
  `k >= 1` and all three `n`.

## What is checked by a second method (rule 4 of issue #24)

- E1b: Method 2 against Method 1 (decision (iii)).
- E2: the weight by the explicit teleportation construction (E2-C3); the fixed point of D by an independent iteration
  of the map from a random state (agreement of the uniform state's fixed-point property, E2 expectation (a)).
- E3: the density matrix against the tape enumeration (E3-C3). A second agent that has not seen the code recomputes
  `M` for `theta = 0.5`, `k` in {1, 4}, `n = 60`, the two reflections of E1b at one case each and the weights of E2 at
  `(alpha/pi, d, Delta) = (0.5, 4, 1)` and `(0.5, 8, 8)`.

## What the study does not claim

- It does not test or exclude time travel, and a closed timelike curve is not modelled: the loop is a rule added to a
  gate, with a count register.
- The register is finite only to apply the theorem on the fixed point; any statement at `d -> infinity` is a limit of
  the table, not a computation at infinity.
- Records are the tape of E3, one simple model of a record. Another (a counter that wraps, a parity bit) gives a different
  echo; the decision concerns this tape only.
- The reflections of E1b are computed for one-dimensional interfaces of the rest phase. Their novelty against the literature
  of the Dirac equation with a mass step is not searched (`literature.md`), so it is `unknown`.
- Verdict of the paradox, fixed now: **`known`** (the circuit with a count register reproduces the answers of Deutsch and of Lloyd
  et al., and the cost of records is the dephasing of [zurek2003]). `new` is not available to this session
  (rule 5 of issue #24): if a result looks beyond the literature, it is written on the issue with the label `needs-author` and
  the verdict stays `known`. `out-of-reach` is used only if the controls of E2 and E3 both fail. If only one part's controls fail, that part's
  results are dropped, the verdict stays `known` for the rest and the failure is stated. If expectation (d) of E2 fails, the
  statement "reproduces Deutsch and Lloyd" is withdrawn and the verdict is `out-of-reach` for that part. If a loop is found
  that closes with the register back at its earlier value, nothing is entered as a result: it goes to the author on #30 and
  the verdict stays `known` meanwhile. The study is of a circuit with a count register and of a tape on the walk; it is not
  a loop on the walk, and the text says so.

## Output

An English report (chapter), a standard-library-and-numpy script (`model.py`, `run.py`), a test (`test_p15.py`), tables
in `results/*.csv` (one per part and a `decisions.csv` with value, limit and pass for each decision above), and the claims
of the registry that follow.

## Addendum of 2026-12-04 (after the main run; not a decision of this protocol)

Item 5 of the disclosure said the dependence of the echo on `theta` did not change between rings of 160 and 400 sites, and
that the 160-site ring may have wrapped. To settle it, `grid_check.py` computes `M` at `n = 120`, `k` in {4, 16} and `theta`
in {0.1, 0.3, 0.5, 0.9} on rings of 261, 600 and 1200 sites (261 is the smallest ring without wrapping). The largest
difference between rings is at most 1e-12 (`test_echo_does_not_depend_on_the_ring_size`), and `M(k = 4)` falls from
about 0.72 at `theta = 0.1` to about 0.011 at `theta = 0.9`. So the dependence on `theta` is real, not a grid effect.
It is not monotone at `k = 16` (`theta = 0.5` is lower than `0.9`), so "a heavier clock records more cheaply" is not claimed.

## Addendum of 2026-12-04 (second; not a decision of this protocol): is the step to zero the absorber's boundary condition?

Question of issue #33. `same_condition.py` computes, on the 20 cases of E1b (`theta_0` in {0.2, 0.4, 0.7, 1.1}, five
frequencies), the complex reflection amplitude of (i) a unit absorber at one site (both components removed after every tick,
D1-105 with `gamma = 1`; stationary condition: zero lower component of the `theta_0` wave at site -1), (ii) the step to
`theta_b = 0`, (iii) the step to `theta_b = -theta_0`. Result: (ii) equals (i) to 3.2e-16 in amplitude (so also in phase) and
has lower component exactly 0 at site -1; (iii) differs from (i) by at least 0.099 and has lower component at least 0.10 there.
Reading: the step to rest phase 0 and the absorber impose the same condition on the wave that arrives, no incoming
left-mover from the right (an algebraic fact, here confirmed); the step to `-theta` does not. This links P15 to P02
(the absorber) and does not link the `-theta` reflection to it. Not tested: whether this explains the loss of a sharp arrival
tick for `theta > 0` (D1-122) or the carried moment of P01; those remain open on issue #33.
