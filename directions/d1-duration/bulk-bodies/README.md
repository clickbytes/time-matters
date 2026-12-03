# Bulk bodies in the uneven field (issue #19, WP4 of #24): status

**Status: blocked at step 4 (protocol), waiting for the author (`needs-author`).** Nothing here is a claim yet. No bound on the collapse-type noise from bulk bodies has been computed, because the decision rule of #24 needs mechanical bounds that could not be checked against their sources.

## Core question

Does the uneven field of [#4](https://github.com/clickbytes/time-matters/issues/4) (D1-115 to D1-117) stay open once the published measurements on bulk bodies are used? Outcome that would change the text of the hypothesis: none by itself.

## What is done

1. **Literature (full texts, 2026-12-03)**: [literature-extract.md](literature-extract.md). The sources of the mechanical bounds were read. Three numbers quoted in [section A4 of the uneven-field note](../uneven-field/literature.md) did not hold against their sources, and that section carries a dated correction. The bulk heating value is 3.1e-11 s^-1 in its source; the cantilever value 2.0e-10 is not in its source (which gives a force-noise limit S_F <= 2.07e-36 N^2/Hz at 95% and f0 = 3532.7 Hz); the LISA value 3.8e-9 is in no source read.

2. **Derivation of the force spectrum, twice** (two independent derivations, Sonnet agents, different routes):
   - [derivation-a.md](derivation-a.md): Fourier route. `S_ij(omega) = (c^4/v) integral d^2k_perp k_i k_j |rho~(k)|^2 P(k)` at `k_par = omega/v`, with `P(k) = sigma^2 (2 pi)^(3/2) l^3 exp(-k^2 l^2/2)`. Point mass: `S_ij(0) = M^2 c^4 sigma^2 sqrt(2 pi)/(l v) (delta_ij - v_i v_j/v^2)`, which equals the momentum diffusion of D1-115 part 6 (residual 1e-16). Sphere: closed form in terms of the Dawson function and one quadrature; cuboid: one-dimensional closed forms for motion along an axis.
   - [derivation-b.md](derivation-b.md): real-space route, the same spectrum. Its sphere closed form is the same function as in A; both agree with direct quadrature to nine digits at R/l = 0.1, 1, 10.

3. **Checks of the closed forms** (scratch scripts, 2026-12-03): the sphere closed form matches 2-D quadrature; the cuboid factors `fx(a) = 2(1 - exp(-a^2/2l^2)) l^2/a^2` and `fy(b)` match the direct integrals to 1e-14, and the diagonal cuboid form matches a 2-D integral to 1e-14. For a sphere with `l << R` the constant of the logarithmic asymptote is `(gamma + 3 ln 2)/2 - 1 = 0.328329` (derivation A), confirmed by quadrature at R/l = 100 to 1000. Derivation B's sphere asymptote used a wrong constant (`ln(sqrt2 rho) + gamma/2 = ln rho + 0.635`); it is corrected in `derivation-b.md` to `ln rho + 0.328329`, which quadrature confirms. Its first cuboid printout lacked a factor `sqrt(2 pi)` in the printed closed values; the rerun agrees with quadrature to 7e-16 (aligned) and 8e-15 (diagonal).

## Where it stops

Step 4 of the plan (protocol) needs one decision the study cannot make: which mechanical bound counts, and whether the cantilever enters as a force-noise limit converted through the spectrum above. The options and their consequences are on [issue #19](https://github.com/clickbytes/time-matters/issues/19).

## Limits

- The sphere at non-zero frequency is not derived. For a cuboid moving along a face diagonal, the closed form is given for the in-plane component perpendicular to the motion (S_uu); the component along z is only a one-dimensional integral (S_vv).
- The yearly change of the velocity and the bulk heating of crystals (phonon frequencies) are not included; heating is reported only.
