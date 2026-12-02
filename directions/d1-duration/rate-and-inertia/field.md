# Acceleration and internal phase in a coin gradient

**D1-091 answers D1-067 in a one-dimensional walk with a prescribed
scalar field.** Archive 0.35 uses $\theta(x)=q b(x)$ and the Hamilton
equations for $\cos\omega=\cos k\cos\theta$. From rest,
$\ddot x=-\cot\theta\,\theta'=-(b'/b)\theta\cot\theta$.
At rest the clock response per unit increment of $q$ is $R=b$,
so the acceleration is $-(R'/R)\theta\cot\theta$, not an exact
carrier-independent $-R'/R$ at finite gaps. For the two tested gaps,
$\theta\cot\theta$ is about 0.987 and 0.946 at the centre.
At fixed speed $v$ the phase along the centre ray is
$\phi_\theta(v)=\omega-vk$. Expanding its relative difference
from $\theta\sqrt{1-v^2}$ gives
$-v^2\theta^2/[6(1-v^2)]+O(\theta^4)$. The acceleration correction
is $\theta\cot\theta-1=-\theta^2/3+O(\theta^4)$, so their ratio tends
to $v^2/[2(1-v^2)]=0.28125$ at $v=0.6$. The computed ratios
at $\theta=0.01,0.05,0.2,0.6$ are
0.28126175, 0.28154410, 0.28605296 and 0.33407896.
[Archive 0.35, §§7–7.2](../../../docs/HRCM_0_1-0_35_pelne_archiwum_prac.md).

For the full step, evolve a normalized rest packet with Gaussian
position width $1.5\sqrt L$, projected onto the positive homogeneous
branch at the centre, on a ring of $4L$ sites for $0.6L$ steps
(nearest integer). Use $b(x)=1+0.2\tanh(x/L)$ with $q=0.2,0.4$ and
$L=128,256,512$. Apply the local coin before the two opposite shifts,
without expanding the walk in gradients. Compare the packet centre
to the ray integrated from the same centre at zero momentum. Fit
both early trajectories over the first $L/8$ steps to measure the
finite-window acceleration. For the carried phase, evolve the same
initial state at $q\pm h/2$ with $h=2\,10^{-6}$ and divide the
negative argument of the overlap by $h$. Compare the phase
response to the integral of $b(x)\partial_\theta\omega$ along the
ray. This compares a phase **difference** produced by an assigned
energy perturbation, not an absolute global phase.

| $L$ | Early acceleration error, $q=0.2 / 0.4$ | Maximum centre error in sites | Maximum phase response error divided by total steps |
|---:|:---|:---|:---|
| 128 | 5.7% / 1.9% | 0.112 / 0.037 | 0.01012 / 0.00261 |
| 256 | 1.7% / 1.0% | 0.115 / 0.039 | 0.00516 / 0.00131 |
| 512 | 0.90% / 0.52% | 0.118 / 0.039 | 0.00261 / 0.000655 |

Acceleration tends towards the semiclassical prediction at the scales
tested. The absolute centre errors need not shrink when the elapsed
time and travel distance grow with $L$. The phase difference agrees
with the internal-energy derivative to increasing precision, with
finite-width corrections also present in the uniform-coin controls.
At $L=512$ the measured late rates are 0.98913 and 0.99104, versus
ray values of 0.99166 and 0.99165. With constant field the centres
remain at rest, and the late rates are 0.99728 and 0.99929.
For $q=0$ the coin is exactly the identity in either field. A
right-moving packet translates by one site per step, with no phase
change in this control. This is not a phase-rate measurement at a
gapless band crossing and does not model transverse light bending.

~~~sh
uv run --locked python -m hrcm.gradient_walk
uv run --locked pytest tests/test_gradient_walk.py
~~~

[All scales and field controls](../../../output/gradient-walk.json).
**Decision.** Motion and clock response track their respective ray
predictions for a slowly varying prescribed coin. The gapless sector
is unaffected by construction, and the scalar model neither produces
the field nor implies a gravitational theory. The next field question
is whether the same two observables follow from a dynamical coupling
instead of the imposed profile. The next iteration examines what
measurements on distinct carriers can presently resolve.
