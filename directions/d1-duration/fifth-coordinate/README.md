# Is the time carried by matter a fifth coordinate?

**D1-099: it can be read as one, and the reading adds no observable.** Let $\omega(k,m)$ be the eigenphase of a carrier, $k$ its momentum and $m$ its rest phase. The Fourier conjugate of $m$, the carried time $s$, behaves like a position: a packet has its centre at $(x,s)=t(\omega_k,\omega_m)$, so $|s|/t$ is the rate $R$ of a carried process (D1-065), and its covariance at time $t$ is exactly $\tfrac14\Sigma^{-1}+t^2\,\mathrm{Cov}_\Sigma(\nabla\omega)$, which is $\tfrac14\Sigma^{-1}+t^2H\Sigma H$ to second order in the widths ($H$ the Hessian of $\omega$). Hence a common time for all rest phases (D1-074, $\det H=0$) is the statement that the packet cannot spread in two independent directions of the $(x,s)$ plane. For the Dirac cone the smaller growth eigenvalue falls as the fourth power of the width ($5.9\times10^{-8}$ at width 0.01); for the walk it tends to $0.0162\,w^2$ and $\det H=-\sin^2k\sin^2m/\sin^4\omega$. Everything is a function of the same $\omega(k,m)$, so no new observable arises.

Core question named before the study: ARC-065 (do all processes need one time), ARC-080 (are matter, space and time independent foundations); outcome that would change HYPOTHESIS.md: an observable of the fifth coordinate that the four-dimensional description lacks.

## Results

| Item | Result | Checked by |
|:--|:--|:--|
| Centre | $(x,s)=t\langle\nabla\omega\rangle$; with the phase $+ims$, $s=+\omega_mt$. | direct quadrature of $\psi(x,s,t)$ on a grid, mean to $10^{-3}$ for a quadratic $\omega$ |
| Covariance | $C(t)=\tfrac14\Sigma^{-1}+t^2\,\mathrm{Cov}_\Sigma(\nabla\omega)$, exact; $=\tfrac14\Sigma^{-1}+t^2H\Sigma H$ for quadratic $\omega$. | grid quadrature, relative error below $10^{-4}$ for a correlated $\Sigma$ and an indefinite $H$ |
| Dirac, $\omega=\sqrt{k^2+m^2}$, $\det H=0$ | Growth in one direction, $\propto(m_0,-k_0)$. Smaller eigenvalue of $(C(t)-C(0))/t^2$ at $(0.45,0.3)$: $1.5\times10^{-5}$, $9.4\times10^{-7}$, $5.9\times10^{-8}$ for widths 0.04, 0.02, 0.01 ($w^4$); larger one $5.47\times10^{-3}$, $1.37\times10^{-3}$, $3.42\times10^{-4}$ ($w^2$). | exact $\det H=0$ (sympy); Gauss–Hermite quadrature; grid quadrature of the full packet |
| Walk, $\omega=\arccos(\cos k\cos m)$ | $\det H=-\sin^2k\sin^2m/\sin^4\omega\to-k^2m^2/(k^2+m^2)^2$ for small $k,m$; $-0.2444$ at $(0.45,0.3)$. Smaller eigenvalue$/w^2$: $0.0225$, $0.0177$, $0.0166\to0.0162$ (smaller eigenvalue of $H^2$); larger $\to3.692$. | closed form (sympy), series, quadrature |
| Resolution | $\sigma_s\sigma_m=\tfrac12$ at $t=0$ for a Gaussian with uncorrelated widths ($\ge\tfrac12$ otherwise). Clock with rest phases $m_0\pm\Delta/2$: overlap $|\cos(\Delta\,\Delta s/2)|$, orthogonal first at $\Delta s=\pi/\Delta$. | exact |

D1-065 and D1-074 as the repository states them: the rate of a carried process is $\partial\epsilon/\partial x$ with $x$ the eigenvalue of an internal generator, here the rest phase; $R=F(v)$ implies $\det H=0$ (necessity), and $\det H=0$ with $\omega_{kk}\ne0$ gives $R=F(v)$ locally (sufficiency). The "if and only if" of the question holds in that local sense.

## What the result says

The fifth coordinate is what the Fourier transform of the rest phase is called. It adds no parameter and no assumption: moments of the packet in $(x,s)$ are moments of the gradient of $\omega$ over the packet in $(k,m)$. Two things follow. First, D1-074 gets a picture: for the Dirac cone all packets spread along one line of the $(x,s)$ plane, the characteristic of the cone, while for the walk the plane is spread in two directions, with a determinant that is a function of direction only and never zero off the axes. Second, the width of the clock in carried time is limited by the uncertainty relation: a clock with a spread $\Delta$ of rest phases resolves a difference of carried times of order $\pi/\Delta$.

## Limits

- One band with a real Gaussian amplitude; the two-component structure of the walk is not included.
- Narrow packets: the quadratic order controls the rank statement, and the exact formula contains higher derivatives of $\omega$.
- No observable is added. A prediction would need a quantity that cannot be written as a function of $\omega(k,m)$; none is known here.
- The precedents below were read as abstracts only.

## Literature

Greenberger, J. Math. Phys. 11, 2329 (1970): proper time as an extra degree of freedom with mass as its conjugate. Wesson, space-time-matter theory, [arXiv:gr-qc/0302092](https://arxiv.org/abs/gr-qc/0302092): a fifth coordinate related to the rest mass. Bars, two-time physics, [arXiv:hep-th/0606045](https://arxiv.org/abs/hep-th/0606045): two times in $4+2$ dimensions. All three were read as abstracts only. Novelty: reformulation; the content is the Fourier pairing of $m$ and $s$ and the moments of a packet, applied to the criterion of D1-074.

## Reproduce

~~~sh
uv run --locked context D1-099
uv run --locked check D1-099
~~~

## Co to dla nas znaczy

Czas niesiony przez materię można potraktować jak dodatkową współrzędną, tak jak położenie, ale nie jest to nowa wielkość, tylko inny sposób patrzenia na tę samą zależność energii od pędu i masy. Paczka fal rozpływa się w tej dodatkowej współrzędnej tak samo, jak w zwykłej przestrzeni. Wspólny czas dla wszystkich mas oznacza, że paczka rozpływa się tylko w jednym kierunku, a w drugim nie. Tak dzieje się dla cząstki Diraca, ale nie dla naszego spaceru kwantowego. Z tego obrazu nie wynika żadna nowa przewidywana obserwacja, więc nie zmienia on hipotezy. Zegar z dwoma stanami masy może odróżnić dwa „czasy niesione” dopiero wtedy, gdy różnią się o około pi podzielone przez różnicę tych mas.
