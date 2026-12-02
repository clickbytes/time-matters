# Is the change of units exact for one quantum particle?

**D3-015: yes, for one particle, whenever its wave equation is conformally covariant, and with a computed residual when it is not.** The Hamiltonian of a particle with internal energy is the same function of position, momentum and internal energy before and after the change of units with $\Omega=1/N$. The scalar wave equation transforms into itself exactly for the conformal coupling $\xi_c=(n-2)/(4(n-1))$ ($0$ in two dimensions, $1/6$ in four); the massive Dirac equation in two dimensions does for every metric tried. A clock in two paths has the same interference visibility, $|\cos(\Delta E\,\Delta N\,T/2\hbar)|$, in both descriptions: for strontium and a height difference of 1 m it first vanishes at 10.68 s. For minimal coupling in four dimensions the residual is $(|\nabla N|^2-N\nabla^2N)\tilde\phi$, about $3\times10^{-76}$ J for a caesium atom at the Earth's surface. Quantum fields are not computed here and D3-014(b) stays open.

Core question named before the study: ARC-042 (quantum rules), ARC-052 (the time of matter), D3-007/D3-008 (observable content of the founding idea); outcome that would change HYPOTHESIS.md: a failure of the equivalence for one quantum particle would give the founding idea observable content.

## Results

| Item | Result | Checked by |
|:--|:--|:--|
| 1a Hamiltonian, $H=N\sqrt{M^2c^4+c^2h^{ij}p_ip_j}$ | The same function in both descriptions (lapse 1, spatial metric $h/N^2$, mass $MN$, $M$ including the internal energy). Not the same if the mass is left unscaled. | exact (sympy), general $N$ and $h^{ij}$ |
| 1b scalar, $n=2$ | $K[\tilde g,\tilde m]\tilde\phi=\Omega^{-2}K[g,m]\phi+\xi\,(\tilde R-\Omega^{-2}R)\tilde\phi$. Exact for every $\Omega(t,x)$ when $\xi=0=\xi_c$. | exact, general $\sigma(t,x)$, $\Omega(t,x)$, $\phi(t,x)$ |
| 1b scalar, $n=4$, static $N(x,y)$, $\Omega=1/N$ | The identity of the claim holds with $\xi_c=1/6$. $R=-2\nabla^2N/N$, $\tilde R=4N\nabla^2N-6|\nabla N|^2$. For $\xi=0$ the residual is $(|\nabla N|^2-N\nabla^2N)\tilde\phi=-N^2\nabla^2\ln N\,\tilde\phi$, $\tilde\phi=N\phi$. | exact, $\phi(t,x,y,z)$ general; cross-checked with $N(x)$ |
| 1c size of the residual | $\hbar^2\kappa^2/(2m)$, $\kappa=g/c^2=1.09\times10^{-16}$ m$^{-1}$: $3.0\times10^{-76}$ J for Cs-133, $1.5\times10^{-68}$ of $mc^2$, $1.4\times10^{-52}$ of $mg\cdot1\,$m $=2.2\times10^{-24}$ J. Order of magnitude only. | arithmetic with CODATA constants |
| 1d Dirac, $n=2$ | $(i\tilde{\not D}-\tilde m)\tilde\psi=e^{-3\lambda/2}(i\not D-m)\psi$ for $\tilde\psi=e^{-\lambda/2}\psi$, general $\sigma(t,x)$, $\lambda(t,x)$. | exact; zweibein and spin connection built, $\nabla\gamma=0$ checked |
| 1e clock in two paths | Visibility $|\cos(\Delta E\,(N_1-N_2)T/2\hbar)|$ in both descriptions; Sr 429.228 THz, 1 m, $g=9.80665$: first zero at $T=10.676$ s. | exact states, numeric visibility |

In vacuum the Laplacian of the Newtonian potential vanishes, so $\nabla^2N=0$ for a linear $N$, but the term $|\nabla N|^2$ of the residual does not.

## What the result says

The change of units moves the red shift from the geometry into the mass, $m\to mN$. For a single particle this is a rewriting of one phase-space function (1a), so any quantisation rule applied to that function agrees. The wave equation is a second step: it uses a rule, the curvature coupling $\xi$, that is part of the matter model. Where the equation is conformally covariant the two descriptions agree exactly, and where it is not (minimal coupling in four dimensions) they differ by a term proportional to the curvature of the rescaled metric. That term is a difference between two models of the particle, one with $\xi=0$ in the geometry description and one with $\xi=0$ in the matter description, not a difference between two descriptions of one model. It is also far below any measurement (1c). A clock in a superposition of two heights (1e) gives the same visibility in both descriptions; that visibility is the effect of Zych et al.

## Quantum fields: what the literature says

The six papers were read in full by an assistant reader from the arXiv texts. Section and equation numbers come from extracted text, and nothing of it is checked by a computation here.

- Calmet and Yang, [arXiv:1211.4217](https://arxiv.org/abs/1211.4217): a quantum scalar on a classical background. The partition functions of the two frames agree once the Jacobian of the measure and a boundary term are included. The Jacobian is proportional to the trace of the stress tensor (Fujikawa). "The presence of an anomaly is not an obstacle when changing frames."
- Kamenshchik and Steinwachs, [arXiv:1408.5769](https://arxiv.org/abs/1408.5769): dynamical metric, one loop. The divergent effective actions of the two frames differ off shell and agree on shell. This is attributed to the effective action not being covariant in field space.
- Falls and Herrero-Valea, [arXiv:1812.08187](https://arxiv.org/abs/1812.08187): dynamical metric. The path-integral measure transforms non-trivially; equality of the S-matrix needs a finite extra "frame discriminant" term.
- Herrero-Valea, [arXiv:1602.06962](https://arxiv.org/abs/1602.06962): a scale-invariant scalar-tensor theory. A symmetry that is exact in one frame is anomalous in the other when each frame is regularised on its own: "different frames lead to different theories".
- Pandey and Banerjee, [arXiv:1610.00584](https://arxiv.org/abs/1610.00584) and [arXiv:1611.07043](https://arxiv.org/abs/1611.07043): minisuperspace Wheeler-DeWitt. The frames are equivalent with a consistent operator ordering; "an inconsistent operator ordering is responsible for the illusion".

**Synthesis.** No paper treats exactly our case, a prescribed change of units on a fixed background with the masses rescaled as $m\to m/\Omega$; Calmet and Yang is the closest. The disagreement is about whether the measure, the regulator and the ordering are transported with the change of variables or fixed separately in each description. No observable difference is reported when they are transported. So, for quantum fields, the convention survives if the regulator and the measure are transformed too; this has not been shown for our exact case, and the papers with a dynamical metric disagree. D3-014 therefore stays open for fields.

## Limits

- One particle, or a classical field, on a fixed background. Loops, the path-integral measure, regulators and anomalies of quantum fields are not computed here.
- Ordering rules: part 1a shows that the function is shared, not that every quantisation rule gives the same operator. A rule tied to each description's own metric can differ.
- The coupling $\xi$ of a scalar is an input of the matter model; the result is that the descriptions agree for $\xi_c$ and differ by a stated term otherwise.
- The residual estimate (1c) is of order of magnitude; it assumes a slow particle in a weak uniform field.
- Textbook statements (conformal weights of the Dirac field in any $n$) are cited, not checked here.

## Literature

Conformal covariance of the scalar and Dirac equations, the value $\xi_c$ and the weights $\Omega^{(2-n)/2}$ and $\Omega^{(1-n)/2}$ are in Birrell and Davies, *Quantum Fields in Curved Space* (1982), sections 3.1 and 3.8 (cited, not checked). The phase of a clock in a superposition of heights is Zych, Costa, Pikovski and Brukner, Nature Communications 2, 505 (2011), [arXiv:1105.4531](https://arxiv.org/abs/1105.4531). Novelty: known. What this note adds is only the check, with the program's change of units and a mass that carries the lapse, that the single-particle statements hold in the matter description in the same way.

## Reproduce

~~~sh
uv run --locked context D3-015
uv run --locked check D3-015
~~~

## Co to dla nas znaczy

Dla jednej cząstki nie ma różnicy między opisem, w którym czas płynie wolniej przy ziemi, a opisem, w którym czas jest wszędzie taki sam, a wolniej „tyka” sama materia. Ta sama funkcja energii daje te same wyniki w obu opisach. Zegar rozdzielony na dwie wysokości gubi widoczność interferencji dokładnie tak samo w obu opisach. Dla stroncu i różnicy wysokości jednego metra stałoby się to po około 10,7 sekundy. Różnica pojawia się tylko wtedy, gdy równanie falowe nie ma szczególnej własności (tzw. sprzężenia konforemnego), ale jest ona niewyobrażalnie mała, około 10 do minus 52 razy energia związana z samym przesunięciem ku czerwieni. Pytanie o pola kwantowe pozostaje otwarte, bo literatura nie jest tu zgodna.
