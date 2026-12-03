B_derivation: force spectrum on a rigid body in a swept random field (real-space route)

0. Convention (confirmed against D1-115 part 6)
 D1-115 uses <eps(r) eps(r')> = sigma^2 exp(-|r-r'|^2/(2 l^2)) = C(r-r'); same here.
 Spatial spectrum: C(x) = int d3k/(2pi)^3 P(k) exp(i k.x), P(k) = sigma^2 (2pi)^(3/2) l^3 exp(-k^2 l^2/2).
 Time convention: <F_i(t) F_j(t')> = int dw/(2pi) S_ij(w) exp(-i w (t-t')), so S_ij(w) = int dtau exp(i w tau) <F_i(t+tau) F_j(t)>.
 (w = velocity magnitude; omega is written om below.)  Fourier of rho: rho~(k) = int rho(r) exp(-i k.r) d3r.

1. Real-space derivation
 F_i(t) = -c^2 int rho(r) d_i eps(r - w t) d3r.
 <F_i(t)F_j(t')> = c^4 int int rho(r) rho(r') d_i d'_j C(x - x'),  x = r - w t, x' = r' - w t'.
 d'_j acting on C(x-x') gives -d_j, so
 <F_i(t)F_j(t')> = - c^4 int int rho(r) rho(r') (d_i d_j C)(u),  u = (r - r') - w (t - t').
 Only tau = t - t' enters (stationary). Put s = r - r' and G(s) = int rho(r) rho(r-s) d3r (G(s) = G(-s), int G d3s = M^2):
 <F_i F_j>(tau) = - c^4 int d3s G(s) (d_i d_j C)(s - w tau).
 Spectrum: S_ij(om) = - c^4 int d3s G(s) int dtau exp(i om tau) (d_i d_j C)(s - w tau).      (R)
 Time integral done in real space: along the line s - w tau only the component s_par moves; for om = 0
 int dtau (d_i d_j C)(s - w tau) = (1/w) int dz (d_i d_j C)(s_perp, z).
 For i,j transverse this is d_i d_j of C~(s_perp) = int dz C = sigma^2 sqrt(2pi) l exp(-s_perp^2/(2 l^2)); for i = z (along w) it is
 an integral of a total derivative = 0 (check (d)).  Hence, with u = s_perp^2/(2 l^2), transverse i,j in {x,y}, w along z:
 S_ij(0) = (c^4 sigma^2 sqrt(2pi) l / w) int d3s G(s) exp(-s_perp^2/2l^2) (delta_ij/l^2 - s_i s_j/l^4).   (R0)

2. Fourier form (equivalent)
 Insert (d_i d_j C)(x) = - int d3k/(2pi)^3 k_i k_j P(k) exp(i k.x) into (R):
 int d3s G(s) exp(i k.s) = |rho~(k)|^2 (G is even and real, so this is real and even in k).
 int dtau exp(i (om - k.w) tau) = 2 pi delta(om - k.w) = (2 pi / w) delta(k_par - om/w).
 Result: S_ij(om) = (c^4 / w) int d2k_perp/(2pi)^2 k_i k_j |rho~(k)|^2 P(k) at k_par = om/w.     (F)
 Factors of 2pi: (2pi/w) * 1/(2pi)^3 = 1/(w (2pi)^2).  The sign k_par = -om/w of the brief corresponds to the opposite sign
 convention in exp(+-i k.x); it makes no difference because the integrand is even in k_par.
 Equivalence: (F) is the 2-D Fourier transform of (R) in s_perp (Parseval) after integrating G along s_par; (R0) is (F) at om = 0
 (check (c): both agree to 3e-16 for the sphere).  Closed forms below use (F) (they factorise there); (R0) is the check.
 Along w (i = j = par): the factor k_par^2 = om^2/w^2 appears in (F): S_par,par(0) = 0 exactly.  Mixed par-perp vanish at om = 0 too.

3. Point mass (rho~ = M).  With w along z, om = 0:
 S_xx(0) = (c^4 M^2/w) sigma^2 (2pi)^(3/2) l^3 /(2pi)^2 * int d2k kx^2 exp(-k^2 l^2/2),  int d2k kx^2 e^{-k^2 l^2/2} = 2pi/l^4
 => S_ij(0) = M^2 c^4 sigma^2 sqrt(2pi)/(l w) * (delta_ij - w_i w_j/w^2)  =: M^2 h * projector.
 D1-115: d<p_i p_j>/dt = (m c^2)^2 sigma^2 sqrt(2pi)/(l w) projector = S_ij(0) (two-sided int of <F F> dtau). EXACT agreement, no factor
 discrepancy (quadrature: relative residual 0.0).  Define P0 := c^4 M^2 sigma^2 sqrt(2pi)/(l w).

4. Homogeneous sphere (R, M).  rho~(k) = M A(kR), A(x) = 3 (sin x - x cos x)/x^3 = 3 j1(x)/x.  Put q = k l, rho = R/l, s = 2 rho.
 S_xx(0) = S_yy(0) = P0 r(rho), S_zz(0) = 0, off-diagonals 0, with
 r(rho) = (1/2) int_0^inf q^3 A(rho q)^2 exp(-q^2/2) dq.        (r(0) = 1)
 Closed form.  (sin x - x cos x)^2 =: N; dN-integrand: d/ds of N(q,s) = (s/4) q^2 (1 - cos s q) - (s^2/8) q^3 sin s q, so with
 D(s) = int_0^inf sin(s q) e^{-q^2/2} dq = sqrt2 * Dawson(s/sqrt2),  Lam(s) = int_0^inf (1 - cos s q) e^{-q^2/2} dq/q = int_0^s D(t) dt,
 using D' = 1 - s D and integrating by parts:
   r(rho) = (9 / (2 rho^6)) * I(2 rho),   I(s) = (s^2 - 2) Lam(s)/8 - s^2/8 + s D(s)/4.
 Lam(s) = sum_{n>=1} (-1)^(n+1) 2^(n-1) (n-1)! s^(2n)/(2n)! (entire; a 2F2 function).  Numbers: r(0.1) = 0.992040981,
 r(1) = 0.489948112, r(10) = 5.88717736e-4.
 Limits: rho -> 0: r = 1 - O(rho^2) (point mass; also the coherent limit l >> R, acceleration noise S_a = S_F/M^2 = P0/M^2 x r -> point value).
 Real-space equivalent: G(s) = rho0^2 (pi/12)(4R + s)(2R - s)^2 for s < 2R, rho0 = 3M/(4 pi R^3), inserted in (R0).

5. Cuboid, sides a (x), b (y), c_s (z), rho~ = M sinc(kx a/2) sinc(ky b/2) sinc(kz c_s/2), sinc t = sin t / t.  l = 1 units below (restore a -> a/l).
 Gaussian P factorises.  Define
 fx(a) = 2 (1 - e^{-a^2/2l^2}) l^2 / a^2            (from int k^2 sinc^2 e^{-k^2 l^2/2})
 fy(b) = (sqrt(2pi) l / b^2) [ b erf(b/(sqrt2 l)) + sqrt(2/pi) l (e^{-b^2/2l^2} - 1) ]    (from int sinc^2 e^{-k^2 l^2/2})
 both -> 1 as size -> 0 (fx for the k^2 integral, fy for the plain integral, each normalised to the point value).
 (i) w along the c_s axis (z): S_xx(0) = P0 fx(a) fy(b), S_yy(0) = P0 fy(a) fx(b), S_xy = 0, S_zz = 0.
 (ii) w along (1,1,0)/sqrt2: k_perp = u e1 + v z, e1 = (1,-1,0)/sqrt2, kx = -ky = u/sqrt2.
   |rho~|^2 = M^2 g(u) sinc^2(v c_s/2), g(u) = sinc^2(u a/(2 sqrt2)) sinc^2(u b/(2 sqrt2)).
   S_uu(0) = P0 fy(c_s) (1/sqrt(2pi)) int du u^2 g(u) e^{-u^2/2}   [l=1]
          = P0 fy(c_s) (1/sqrt(2pi)) (16/(a^2 b^2)) [ J(p) + J(q) - J(p+q)/2 - J(|p-q|)/2 ],  p = a/sqrt2, q = b/sqrt2,
     J(s) = pi [ s erf(s/sqrt2) + sqrt(2/pi) (e^{-s^2/2} - 1) ]   (l = 1; closed form, from sin^2 sin^2 = (1/4)(1-cos2A)(1-cos2B)).
   S_vv(0) (z component, transverse) = P0 fx(c_s) (1/sqrt(2pi)) int du g(u) e^{-u^2/2}   (1-D integral; the u^-4 analogue of J not done).
   Cartesian: S_xx = S_yy = S_uu/2, S_xy = -S_uu/2, S_zz = S_vv, S along w = 0.
 All verified against 2-D quadrature of (F) (see B_check.py, items (e), (f)).

6. Power laws at om = 0
 l >> R (rho -> 0): r = 1 - c1 rho^2, coherent; point-mass value, independent of R.
 l << R (rho -> inf): Lam(s) ~ ln s + const dominates, I ~ s^2 Lam/8 (the constant is fixed by quadrature below):
   r(rho) ~ (9/(4 rho^4)) [ ln rho + (gamma + 3 ln 2)/2 - 1 ] = (9/(4 rho^4)) [ln rho + 0.328329]: exponent -4 with a logarithm, i.e. r ~ (R/l)^-4 ln(R/l).
  CORRECTED 2026-12-03: the earlier constant ln(sqrt2 rho) + gamma/2 = ln rho + 0.635 was wrong. 1-D quadrature of the spectrum agrees with the closed form to 9 digits at rho = 0.1, 1, 10, and gives the constant 0.326118 at rho = 30, 0.328069 at 100, 0.328294 at 300, 0.328325 at 1000; derivation A gives the same closed constant. Exact/asymptote ratio at rho = 30, 100, 300: 0.999407, 0.999947, 0.999994. The earlier 'slow approach' (0.923, 0.941, 0.952) came from the wrong constant and is withdrawn.
   Origin: |rho~|^2 ~ 9 M^2/(2 (kR)^4) averaged (surface term of the sharp edge), int dk k^3 k^-4 cut at k ~ 1/R and 1/l gives ln(R/l).
 Cuboid for comparison (l << sides): fx ~ 2 (l/a)^2, fy ~ sqrt(2pi) l/b: aligned S_xx/P0 ~ 2 sqrt(2pi) l^3/(a^2 b): exponent -3 in size
 (flat faces perpendicular to the transverse axes lose less than the sphere's smooth surface).  (cuboid numbers are analytic only.)

7. Not derived: closed form of the cuboid S_vv u-integral in the diagonal case; om != 0 closed forms (the formula (F) holds,
 factor exp(-om^2 l^2/(2 w^2)) multiplies P for the point mass); any sub-leading term of the large-rho series of the sphere.
