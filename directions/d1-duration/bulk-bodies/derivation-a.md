A. Force spectrum on a rigid extended body in a swept random field (route A, Fourier space)

0. Conventions (checked against D1-115 part 6)
 - D1-115 uses <eps(r) eps(r')> = sigma^2 exp(-|r-r'|^2/(2 l^2)): same here. D1-115 writes eps(r + w t)
   (lab moving through the pattern), the task writes eps(r - w t). Only the sign of w differs; every
   result below is even in w -> -w, so nothing changes (the force spectrum is even in omega, see 1.).
 - Fourier: eps(r) = Int d3k/(2pi)^3 e(k) exp(i k.r), <e(k) e*(k')> = (2pi)^3 delta(k-k') P(k),
   P(k) = Int d3r C(r) exp(-i k.r) = sigma^2 (2 pi)^(3/2) l^3 exp(-k^2 l^2 / 2).
   Check: Int d3k/(2pi)^3 P = sigma^2 (variance); Int d3k/(2pi)^3 k_x^2 P = sigma^2/l^2.
 - rho~(k) = Int rho(r) exp(-i k.r) d3r; rho real, so rho~(-k) = rho~*(k); rho~(0) = M.
 - Spectrum: <F_i(t) F_j(t')> = Int d omega/(2 pi) S_ij(omega) exp(-i omega (t - t')), two-sided, omega in (-inf,inf).
   Then S_ij(0) = Int d tau <F_i(tau) F_j(0)> and d<p_i p_j>/dt = S_ij(0) (long times).

1. General result
 F_i(t) = -c^2 Int d3r rho(r) d_i eps(r - w t)
        = -c^2 Int d3k/(2pi)^3 (i k_i) e(k) rho~*(k) exp(-i k.w t).
 <F_i(t) F_j(t')> = c^4 Int d3k/(2pi)^3 k_i k_j |rho~(k)|^2 P(k) exp(-i k.w (t - t')).
 Put k = k_par w^ + k_perp, omega = k.w = w k_par, d3k = d^2k_perp dk_par = d^2k_perp d omega / w:
 <F_i F_j> = Int d omega/(2 pi) exp(-i omega (t-t')) { (c^4/w) Int d^2k_perp/(2pi)^2 k_i k_j |rho~|^2 P }
 so   S_ij(omega) = (c^4/w) Int d^2k_perp/(2pi)^2 k_i k_j |rho~(k)|^2 P(k),  at k_par = +omega/w.
 (the delta function is 2 pi delta(omega - k.w); its 2 pi cancels one (2pi) of d3k/(2pi)^3, leaving (2pi)^2 and 1/w.)
 Sign: with exp(-i omega tau) and eps(r - w t) one gets k_par = +omega/w (the task's -omega/w belongs to the
 other sign of the Fourier kernel). The integrand is even under k -> -k (|rho~|^2 even for real rho), and the
 k_perp integral is symmetric, so S_ij(omega) = S_ij(-omega): the sign is immaterial.
 Check: Int d omega/(2pi) S_xx for a point mass = c^4 M^2 sigma^2 / l^2 = <F_x^2>  (numerically exact, A_check.py a2).
 Gaussian P: P(k) = sigma^2 (2pi)^(3/2) l^3 exp(-l^2 (k_perp^2 + omega^2/w^2)/2).

2. Point mass, rho~ = M, omega = 0, w along z
 S_xx = (c^4 M^2/(w (2pi)^2)) sigma^2 (2pi)^(3/2) l^3 Int d^2k k_x^2 exp(-k^2 l^2/2).
 Int d^2k k_x^2 exp(-a k^2) = pi/(2 a^2) = 2 pi / l^4 (a = l^2/2).
 S_xx = c^4 M^2 sigma^2 (2pi)^(3/2) l^3 2 pi / ((2pi)^2 l^4 w) = c^4 M^2 sigma^2 sqrt(2 pi) / (l w) = S_yy,
 S_zz = S_xy = ... = 0 (k_z = 0 at omega = 0). In covariant form
 S_ij(0) = (m c^2)^2 sigma^2 (sqrt(2 pi)/(l w)) (delta_ij - w_i w_j/w^2), with m = M.
 This is exactly D1-115 part 6: AGREES, prefactor and projector, no discrepancy (factor 1.0).
 Heating per unit mass: S_a = S_F/M^2 -> trace/(2) /M: h = c^4 sigma^2 sqrt(2 pi)/(l w) per transverse component.
 Numerical (oblique w, full 3x3 tensor, k_perp quadrature vs D1-115 real-space line integral): residual 1.4e-16.

3. Homogeneous sphere, omega = 0
 rho~ = M 3 j1(kR)/(kR), k = |k_perp|. With k_x = k cos(phi), Int dphi cos^2 = pi:
 S_perp = (c^4 M^2 sigma^2 sqrt(2 pi) l^3 / (2 w)) Int_0^inf k^3 [3 j1(kR)/(kR)]^2 exp(-k^2 l^2/2) dk
        = (c^4 M^2 sigma^2 sqrt(2 pi)/(l w)) (9 / (2 rho^4)) J(z),   rho = R/l, z = sqrt(2) rho = sqrt(2) R/l,
 J(beta) = Int_0^inf x j1(x)^2 exp(-beta x^2) dx, beta = l^2/(2 R^2) = 1/z^2.
 Derivation of J: J'' = Int x (sin x - x cos x)^2 exp(-beta x^2) dx (exact, by computer algebra)
   = -1/(4 beta^3) + (beta + 2) F(z) / (4 beta^(7/2)),  F = Dawson function F(z) = exp(-z^2) Int_0^z exp(t^2) dt.
 Using F' = 1 - 2 z F, integrate twice from beta = inf (J, J' -> 0), all log terms cancel:
   J = F(z)/z - 1/2 + (1 - 1/z^2) G(z),   G(z) = Int_0^z F(t) dt   (= (z^2/2) 2F2(1,1;3/2,2;-z^2)).
 So the closed form is in terms of the Dawson function and its integral G (G itself is not elementary;
 it is one smooth 1-D quadrature or a 2F2). Everything else is elementary.
 S_xx = S_yy = S_perp;  S_zz = S_xz = S_yz = 0 at omega = 0 (the factor k_z = 0).
 Small z (rho < 0.05) the formula suffers cancellation (J ~ z^4/18); use S_perp ~ S_pt (1 - (4/5) rho^2 + ...).
 Numerics (units c = M = sigma = l = w = 1): rho = 0.1: 2.48667797; rho = 1: 1.22811779; rho = 10: 1.47569652e-3.
 Residual closed/2-D quadrature - 1: 1.9e-11, 6.7e-16, 9.9e-15.

4. Homogeneous cuboid a x b x c_s, M, w along the z axis (side c_s)
 rho~ = M sinc(k_x a/2) sinc(k_y b/2) sinc(k_z c_s/2), sinc u = sin u/u. With k_z = omega/w the
 k_z factors leave the integral, and P factorises, so the 2-D integral FACTORISES into two 1-D integrals, both closed:
 S_xx(omega) = K A_x(a) A_y(b) sinc^2(omega c_s/(2w)) exp(-l^2 omega^2/(2 w^2)),  K = c^4 M^2 sigma^2 (2pi)^(3/2) l^3/(4 pi^2 w),
 A_x(a) = Int dk k^2 sinc^2(k a/2) exp(-l^2k^2/2) = (2/a^2) (sqrt(2 pi)/l) (1 - exp(-a^2/(2 l^2))),
 A_y(b) = Int dk sinc^2(k b/2) exp(-l^2k^2/2) = (2/b^2) [ pi b erf(b/(sqrt(2) l)) - sqrt(2 pi) l (1 - exp(-b^2/(2 l^2))) ].
 (From sinc^2 = 2(1 - cos kb)/(k b)^2 and d^2/db^2 of Int (1-cos kb)/k^2 exp(-alpha k^2) = sqrt(pi/alpha) exp(-b^2/4 alpha).)
 S_yy: swap a <-> b.  S_zz(omega) = K (omega/w)^2 A_y(a) A_y(b) sinc^2 exp(...)  ->  0 at omega = 0.
 The side along w (c_s) drops out at omega = 0.  Limits: a, b << l: A_x -> sqrt(2pi)/l^3, A_y -> sqrt(2pi)/l: point mass.
 Numerics (random sides, closed vs 2-D quadrature in k_x,k_y): relative residual <= 2e-16 (xx, yy at omega = 0; xx, zz at omega != 0).
 w along a body diagonal (1,1,1)/sqrt3: k_par = 0 is the plane k_x + k_y + k_z = 0 and the product of three sincs
 does not factorise; I leave it as the 2-D integral of section 1, not reduced (not derived).

5. Limits
 (i) R -> 0 at fixed M: rho~ -> M, J -> z^4/18, S_perp -> c^4 M^2 sigma^2 sqrt(2pi)/(l w): point mass (checked: S/S_pt = 1 - 0.8 rho^2 at rho = 0.1).
 (ii) Force along w at omega = 0: S_ij has the factor k_i k_j; the plane of integration is k_par = 0 so
      w^.k = 0 and S_ww = S_wperp = 0 for EVERY rho(r) (also non-spherical, nonconvex, rotating no): numerics 4e-18 / 0.
      Physically F.w^ = -c^2 Int rho w d_par eps = d/dt of a bounded quantity (potential energy / (w)), a total time derivative.
 (iii) l >> R (coherent): |rho~| = M over the support of P, S_a = S_F/M^2 = c^4 sigma^2 sqrt(2pi)/(l w) per transverse component
      (independent of the body; acceleration noise falls as 1/l and 1/w, = h of D1-115). Correction -(4/5)(R/l)^2.
      l << R: S_a = h (9/(2 rho^4)) J(sqrt2 rho) ~ h (9/(4 rho^4)) [ ln rho + (gamma + 3 ln 2)/2 - 1 ],  rho = R/l >> 1,
      gamma = Euler constant (asymptote of J checked numerically: error 6e-4 at z = 60, decaying like 1/z).
      So S_a ~ (R/l)^(-4) up to a logarithm, i.e. S_a ~ l^3/R^4.  Correction to the premise "only k <~ 1/R contributes":
      the sharp sphere edge gives |rho~|^2 ~ M^2 cos^2/(kR)^4 for kR > 1, and k^3 dk over 1/R < k < 1/l adds ln(R/l);
      the part k < 1/R alone gives the pure R^-4 term. A body with a smooth edge would give pure (R/l)^-4.
 Also: at omega != 0 the spectrum carries exp(-l^2 omega^2/(2 w^2)): the noise is white below omega ~ w/l.

6. Not derived / caveats
 - G(z) (integral of the Dawson function) has no elementary closed form; the sphere is closed form in F and G only.
 - Cuboid with w oblique to the axes: only the 2-D integral. Sphere at omega != 0: not done (k_perp integral then has k^2 = k_perp^2 + omega^2/w^2 in rho~; same method, not carried out).
 - Rigid, non-rotating body, static field; quantum spread of the body ignored (D1-115 part 6 holds for point particles smaller than l).
 Check script: A_check.py (cd D:\Git\time-matters && OPENBLAS_NUM_THREADS=1 uv run python <path>).
