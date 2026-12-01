# D1 — Duration from change

**Branch:** `d1-duration` · **Status:** active · **Registry:** `registry/d1.toml` (ids `D1-nnn`)

## Question

Jacobi's principle reconstructs a duration from the path of the whole system
alone. If every subsystem can define its own duration in the same way, why do
different clocks agree? How large is their disagreement, and what controls it?

## Starting point on main

- ARC-003: configuration space, metric, potential and energy are assumed.
- ARC-023: the duration of a path is reconstructed without a time variable.
- ARC-024: a state and its binding share one dynamics; time is recovered from the path.

## First tasks

1. Define the local duration of a subsystem inside a closed Jacobi system.
2. Prove or refute the session conjecture: the local rate deviates from the
   global one by about δE_i / (2 T_i), the energy the subsystem exchanges with
   the rest divided by twice its kinetic energy.
3. Test the bound numerically on the coupled pair (ARC-024) and on a small N-body system.
4. Compare with Barbour's criterion that good clocks "march in step".

## Exit criteria

- **Result:** a theorem with an explicit bound and a numerical check.
- **Refutation:** a family where subsystems with small energy exchange still
  disagree at leading order.

## Out of scope

The arrow of time and the order of events (ARC-043). D1 concerns duration only.

## Literature

- J. Barbour, B. Bertotti, *Mach's principle and the structure of dynamical theories* (1982).
- J. Barbour, *The Nature of Time* (2009), [arXiv:0903.3489](https://arxiv.org/abs/0903.3489).
- *Jacobi's Principle and the Disappearance of Time*, [arXiv:0804.2900](https://arxiv.org/abs/0804.2900).
