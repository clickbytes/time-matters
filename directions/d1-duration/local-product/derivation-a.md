# Sealed derivation A for the mass-linear two-step product

[Issue #16](https://github.com/clickbytes/time-matters/issues/16) and
[frozen protocol](protocol.md), commit `46ece1c`. Written without
reading the other new derivations or checks.

**Decision.** No tuple in the frozen simplex admits the common-rate
law on a nonempty two-dimensional regular open patch. This follows
from a simple complex branch point near the massless collision and
independence of finitely many exponentials. No numerical search or
coefficient sampling is used.

## Half trace

Put $z=e^{ik}$. For a pair $(x,y)$ of coin coefficients let
$c_x=\cos(xm)$, $s_x=\sin(xm)$, and define
$p=c_xc_y$, $q=s_xs_y$, $r=s_xc_y$, $s=c_xs_y$.
Direct multiplication in the frozen order gives

$$
W_{xy}=
\begin{pmatrix}
p z^{-1}-q&-i(r z^{-1}+s)\\
-i(s+r z)&p z-q
\end{pmatrix}.
$$

Let subscripts 1 and 2 mean pairs $(a,b)$ and $(c,d)$,
respectively. The diagonal products of $W_2W_1$ contribute
$p_1p_2\cos(2k)-(p_2q_1+p_1q_2)\cos k+q_1q_2$ to the
half trace. The off-diagonal products contribute
$-(r_2s_1+r_1s_2)\cos k-r_2r_1-s_2s_1$. Thus

$$
u(k,m)=A_2(m)\cos(2k)+A_1(m)\cos k+A_0(m),
$$
$$
\begin{aligned}
A_2&=p_1p_2,\\
A_1&=-(p_2q_1+p_1q_2+r_2s_1+r_1s_2),\\
A_0&=q_1q_2-r_2r_1-s_2s_1.
\end{aligned}
$$

The coefficients are finite trigonometric sums with real frequencies
in $m$. In particular $A_2(0)=1$. All factors are unitary for real
parameters. The two shift determinants within each step cancel
and each coin has determinant one, so $\det U=1$. At $k=0$ the shifts
are identities and the commuting coins give $U=e^{-imX}$ by
$a+b+c+d=1$. Thus $u(0,m)=\cos m$. At $m=0$ the coins are identities,
and $u(k,0)=\cos(2k)$.

## Propagation of the necessary identity

If $\omega_m=F(\omega_k)$ on any frozen regular open patch, the
chain rule gives $\omega_{km}=F'\omega_{kk}$ and
$\omega_{mm}=F'\omega_{km}$, hence $\det D^2\omega=0$ there
([D1-074](../../../proofs/D1-074.md)). At a regular point the two
eigenvalues are distinct, $|u|<1$, and the eigenphase is locally
$\arccos u$ up to a sign and an additive multiple of $2\pi$.
Changing that sign does not change the Hessian determinant.

For $f=\arccos$, $D^2(f\circ u)=f' D^2u+f''\,Du(Du)^T$.
The rank-one term has zero determinant, and the cross term is
$f'f''Q$ where

$$
Q=u_{kk}u_m^2-2u_{km}u_ku_m+u_{mm}u_k^2.
$$

Using $f'^2=(1-u^2)^{-1}$ and $f'f''=u(1-u^2)^{-2}$ gives
the [D1-082](../../../proofs/D1-082.md) numerator

$$
N=(1-u^2)(u_{kk}u_{mm}-u_{km}^2)+uQ.
$$

It would vanish on the patch. The displayed half trace is entire
in both variables, so $N$ is real analytic on the entire connected
real $(k,m)$ plane. The real-analytic identity theorem gives $N=0$
on that plane. Now for each real $m$, the entire function
$k\mapsto N(k,m)$ vanishes identically by the one-variable identity
theorem. In particular $Q=0$ at any complex root of $u=1$ for real
$m$. The continuation is of the numerator, not of a real positive
eigenphase through a collision.

## A simple complex root and its forced affine motion

The half trace is separately even in $k$ and $m$. The exact
identities at $k=0$ and $m=0$ consequently give the leading
Taylor terms

$$
u(k,m)=1-2k^2-\frac{m^2}{2}
        +O\bigl((|k|+|m|)^4\bigr).
$$

For complex $y$ near $i/2$ the function
$G(y,m)=(u(my,m)-1)/m^2$ extends analytically to $m=0$ by
its convergent series, with $G(y,0)=-2y^2-1/2$.
Its zero $y=i/2$ is simple since $G_y(i/2,0)=-2i$.
The analytic implicit function theorem gives $y(m)$ near zero
with $G(y(m),m)=0$ and $y(0)=i/2$. Thus
$k_*(m)=m y(m)$ is a root of $u=1$, and for nonzero sufficiently
small real $m$ it is simple because
$u_k(k_*(m),m)=m G_y(y(m),m)\ne0$. At $m=0$ we make no
claim of a simple root of the original equation.

Differentiate $u(k_*(m),m)=1$ twice on the positive small-$m$
interval. Substituting $k_*'=-u_m/u_k$ yields
$Q+u_k^3 k_*''=0$. The necessary numerator identity would then
give $k_*''=0$. The limit $k_*(0)=0$ and the derivative
$k_*'(0)=i/2$ force $k_*(m)=im/2$ on the interval. This would
make the entire function $m\mapsto u(im/2,m)-1$ identically zero.
There is no need to continue the implicit root itself to large
$m$ or through a multiple root.

## The affine root is impossible

Substituting the forced line into the half trace gives

$$
u(im/2,m)-1=A_2(m)\cosh m + A_1(m)\cosh(m/2)+A_0(m)-1.
$$

Write each coefficient as a finite sum of $e^{i\alpha m}$ and
group coincident frequencies within each coefficient. The
exponents on the right have real parts $1,-1$ from the first
term, $1/2,-1/2$ from the second, and $0$ from the last two.
At least one coefficient in the real-part-$1$ group is
nonzero, because that group is exactly $e^m A_2(m)/2$ and
$A_2(0)=1$. No other group has an exponent with this real part.
Distinct complex exponentials are linearly independent: the
derivatives of orders $0$ through $n-1$ at zero give a Vandermonde
matrix for $n$ distinct exponents. The right-hand side therefore
cannot vanish identically, a contradiction.

This argument includes all faces and vertices directly. A zero
coin coefficient only replaces its cosine by one and sine by zero.
The two axis identities, simple rescaled root, and nonzero
real-part-$1$ group are unchanged. Coinciding frequencies, equal
coefficients, zero lower harmonics and isolated mass values at
which $A_2$ vanishes cause no gap in the proof. Neither the
implicit-function construction nor the exponential-independence
step divides by a coin coefficient.

## Scope and checks

The exclusion uses the Hessian condition only as a necessary
condition, without assuming $\omega_{kk}\ne0$ on the proposed
patch. It says nothing about a one-dimensional relation, a
nonsmooth branch, an approximate law, mass-nonlinear coins,
other products, or general finite-range walks. D1-077 remains
open. The Taylor terms locate the simple root but are not the
obstruction. The obstruction is an exact identity contradiction.
No tests or symbolic subprocesses were run by A before sealing.
