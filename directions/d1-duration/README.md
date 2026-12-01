# D1 — Duration from change

**Branch:** `d1-duration` · **State:** active, secondary · **Registry:** `registry/d1.toml` (ids `D1-nnn`)

## Question

Jacobi's principle reconstructs a duration from the path of the whole system
alone. A subsystem can try to do the same with its own path and its own energy.
Which subsystems are good clocks, in the sense that their own duration agrees
with the duration of the whole?

## Starting point on main

- ARC-003: configuration space, metric, potential and energy are assumed.
- ARC-023: the duration of a path is reconstructed without a time variable.
- ARC-024: a state and its binding share one dynamics; time is recovered from the path.

## Findings of the review session (not yet in the registry)

- **Rate identity.** A subsystem with kinetic energy T and energy E(t), reading
  its own Jacobi time with a fixed nominal energy E0, runs at the rate
  (1 + (E0 − E)/T)^(−1/2) relative to the whole. To first order this is
  1 + δE/(2T), with δE = E − E0. The first-order formula was the original
  conjecture of this direction; it is an identity, not a result.
- **Turning points break it.** Where the subsystem stops and reverses, T → 0 and
  the first-order formula is useless. An oscillator whose energy is misjudged
  by a fraction ε loses the fraction (2/π)·sqrt(ε) of each period; a clock whose
  kinetic energy never vanishes loses only ε/2.
- **The local time can be undefined.** Where the nominal energy is below the
  potential, the local Jacobi time does not exist at all.

## Tasks

1. Record the findings above as claims with tests and proofs.
2. Characterise good clocks: state a condition on a subsystem (kinetic energy
   bounded away from zero, small energy exchange) under which its duration
   agrees with the whole to first order in the exchange, with an explicit bound.
3. Test the condition on the coupled pair (ARC-024) and on a small N-body system.
4. Compare with Barbour's criterion that good clocks "march in step", and with
   the proposals for which change a Machian time should be abstracted from.

## Exit criteria

- **Result:** a theorem with an explicit bound, a class of subsystems it applies
  to, and a numerical check.
- **Refutation:** a family where subsystems that satisfy the condition still
  disagree at leading order.

## Out of scope

The arrow of time and the order of events (ARC-043). D1 concerns duration only.

## Literature

- J. Barbour, B. Bertotti, *Mach's principle and the structure of dynamical theories* (1982).
- J. Barbour, *The Nature of Time* (2009), [arXiv:0903.3489](https://arxiv.org/abs/0903.3489).
- *Jacobi's Principle and the Disappearance of Time*, [arXiv:0804.2900](https://arxiv.org/abs/0804.2900).
- E. Anderson, *Machian time is to be abstracted from what change?*, [arXiv:1209.1266](https://arxiv.org/abs/1209.1266).
