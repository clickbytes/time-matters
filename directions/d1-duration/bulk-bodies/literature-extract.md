# Extract of experimental numbers for a collapse-noise bound (read 2026-12-03)

Reading method for every source: arXiv PDF downloaded (https://arxiv.org/pdf/<id>) and converted with pdftotext and with PyMuPDF (the latter keeps Greek letters). The ar5iv HTML copies were too short or incomplete for these papers, so the PDF text was used. Everything below is from full texts, except where marked. Nothing is computed here. "lambda" is the CSL collapse rate in s^-1, r_C = 1e-7 m unless stated. Raw text dumps are in `raw/` (same folder).

## Mismatches with the study's section A4 (stated first)

1. Bulk heating: the original source (Adler and Vinante 2018, arXiv:1801.06857, v1, v2, v3 all checked) says 3.1e-11 s^-1, not 3.3e-11 s^-1. Carlesso et al. 2022 prints 3.3e-11 and cites this paper (their ref 27). Source numbers differ; the cause is not stated anywhere I read.
2. Cantilever 2.0e-10: Carlesso 2022 prints it and cites Vinante 2020 (their refs 40, 41). The Vinante 2020 paper states NO numeric lambda at r_C = 1e-7 m; the bound exists only as the curve in its Fig. 4. The number 2.0e-10 appears in the review only. Also the review lists the paper as PRL 125, 100404 (2020); the task text and the study say 100401, which is wrong (arXiv journal-ref: PRL 125, 100404).
3. LISA Pathfinder 3.8e-9: Carlesso 2022 prints it and cites Armano 2016 and 2018 (their refs 44, 45). Neither Armano paper mentions collapse models at all (searched "collapse", "CSL": no hit). The number 3.8e-9 is not in Carlesso 2016 (PRD 94, 124036; gives 3e-8), nor in Helou 2017 (2.96e-8), nor in Dai, Miao, Ma 2024 (8.3e-11), nor in the 2025 rotational-noise paper. NOT FOUND in any full text I could read. Its derivation is not shown in the review.
4. Task text called Vinante PRL 125, 100401 "Upper bounds ... millikelvin-cooled nanocantilevers". That title belongs to a different, earlier paper: Vinante et al., PRL 116, 090402 (2016), arXiv:1510.05791. The 2020 paper is "Narrowing the parameter space of collapse models with ultracold layered force sensors", arXiv:2002.09782. Both are read below.
5. The study (A4, cold-atom row) writes the cantilever bound as "tailored setup of Vinante et al. 2020" and "1.9e-8 older". The review's 1.9e-8 is for the older cantilever tests (its refs 38, 39 = Vinante 2016, Vinante 2017); I found no sentence stating 1.9e-8 in either of those two papers (2017 paper says "10^-7.7 s^-1" for its excess noise read as CSL, and "at the level of 10^-8 s^-1" for earlier bounds).
6. LISA Pathfinder test-mass mass in the sources is 1.928 kg (not 1.96 kg).

---

## (a) Vinante et al. cantilever papers

### (a1) Vinante et al., PRL 125, 100404 (2020), arXiv:2002.09782v2 (3 Sep 2020, accepted version). Read: full text (main text and supplement) via PDF. APS page is behind a login, not used.

- Test mass: "cuboidal structure formed by 47 alternate layers of SiO2 and WO3". Multilayer mass "m = (7.1 ± 0.2) × 10^-10 kg".
- Multilayer base: supplement: "basis of dimensions 113 × 82 µm^2" with 47 layers of thickness "370 ± 4 nm" (24 layers density 7.17e3 kg/m^3 (WO3), 23 layers 2.2e3 kg/m^3 (SiO2)). Main text: "d = (370 ± 4) nm". (Chip cut size quoted elsewhere in the supplement: "approximate dimensions 80 × 110 µm".)
- Cantilever (silicon, Nanosensors TL-CONT-10): "density rho_C = 2.33 × 10^3 kg/m^3 and dimensions 450 × 57 × 2.5 µm^3" (length x width x thickness; the supplement writes the three numbers without labels, order as printed; the width 57 µm is also stated separately).
- Cantilever mass: NOT FOUND (not stated).
- Magnetic sphere: NdFeB-type powder, "density 7.43 × 10^3 kg/m^3 and radius R = 15.5 µm".
- Resonance: "The resonance frequency is f0 = 3532.7 Hz" (fundamental flexural mode); stiffness "k = (0.43 ± 0.01) N/m"; "maximum measured quality factor is Q = (2.83 ± 0.03) × 10^6 at the lowest operation temperature T = 30 mK".
- Fit window for the spectra: "[3515, 3550] Hz is chosen to be the same at all temperatures". Spectral resolution not stated as a number in the text read; sampling 100 kHz, 2^22 samples per dataset.
- Sensitive direction: the formula is for "the CSL force noise on the x direction"; x is the direction of the cantilever oscillation (the 2017 paper states: "x is the direction of the monitored oscillations"). The detected mode is the fundamental flexural (bending) mode.
- Measured non-thermal force noise: "S_F0 = (-1.51 ± 1.77) × 10^-36 N^2/Hz" in the main text; supplement gives "(-1.51 ± 1.44) × 10^-36 N^2/Hz" (the two printed uncertainties differ). Upper limit: "S_F0,CSL ≤ 2.07 × 10^-36 N^2/Hz at the 95% confidence level" (Feldman-Cousins). Data used: T >= 100 mK only. The force noise is read at the resonance peak (Lorentzian amplitude B), so it applies at f0 = 3532.7 Hz.
- Thermal noise formula used: "S_F^th = 4 k_B T m omega_0 / Q".
- Relation used to extract the non-thermal noise: "S_F0 = 4 k_B k B0 / (omega_0 B1)" (their Eq. 5).
- Published bound on lambda at r_C = 1e-7 m: NOT FOUND as a number. Only Fig. 4 shows the exclusion curve. Text sentences: abstract "we infer a new bound on the collapse rate at the characteristic length rC = 10^-7 m, which improves over previous mechanical experiments by more than one order of magnitude"; main text "improves ... by almost two orders of magnitude, the previous upper bounds from cantilever experiments at the correlation length rC = 10^-7 m" and "by more than one order of magnitude the bound from LISA Pathfinder". Adler's lower limit quoted at r_C = 1e-7 m in the supplement: "lambda = 4.4 × 10^-10 s^-1". Discussion: "reducing the probability that CSL effects will be found at lambda ≳ 10^-10 Hz".
- Formula convention (their Eq. 1): "the one-sided spectral density of the CSL force noise on the x direction ... S_F^CSL = (hbar^2 lambda r_C^3 / (pi^(3/2) m0^2)) ∫ d^3q q_x^2 e^(-q^2 r_C^2) |rho~(q)|^2", with rho~ the Fourier transform of the density and m0 the nucleon mass. (PyMuPDF extraction; the 3-dimensional integral measure is implied, the extracted text shows only "dq".) They state the force noise is "essentially insensitive" to shape for Diosi-Penrose but not for CSL.

### (a2) Vinante et al., PRL 116, 090402 (2016), arXiv:1510.05791v1. Read: full text via PDF. (This is the paper whose title the task gave.)

- Method: heating (equipartition temperature), not force noise. Cantilever: "length L = 100 µm, width w = 5 µm and thickness d = 0.10 µm", silicon density "rho_c = 2330 kg/m^3"; sphere NdFeB "density 7430 kg/m^3 with diameter 2R = 4.5 µm". Cantilever mass: NOT FOUND (not stated). Sphere or total mass: NOT FOUND.
- "The resonant frequency of the cantilever is f0 = 3084 Hz and the quality factor ... is Q = 38 × 10^3". Spectrum resolution "0.02 Hz".
- Result: "upper limit T_CSL ≲ 2.5 mK at 95% confidence level". Temperature range of the data used: bath temperature above 25 mK, up to about 1 K.
- Their conversion: "T_CSL = hbar^2 Lambda Q / (2 k_B m omega_0)" (Eq. 7, with Lambda from their Eq. 3: Lambda = (4 pi^(3/2) ... r_C^3 /(...)) ∫ d^3k k_z^2 e^(-k^2 r_C^2) |rho~(k)|^2; Greek symbols partly lost in extraction, so treat the exact prefactor as unread).
- Bound on lambda at r_C = 1e-7 m: NOT FOUND as a number in text (only Fig. 3). Text: "improves the bound coming from matter wave interferometry by 2 orders of magnitude" and "still 3 orders of magnitude away from the limit set by X-ray emission".

### (a3) Vinante et al., PRL 119, 110401 (2017), arXiv:1611.09776v3. Read: full text via PDF (only to check the review's "1.9e-8").
- "f0 = 8174.01 Hz"; excess force noise "S_F0 = 1.87 ± 0.16 ± 0.1(sys) aN^2/Hz" (pulse tube off, first data set); effective mass "of our cantilever is ~ 10^-10 kg" (supplement).
- "For the standard choice rC = 10^-7 m this would imply lambda = 10^-7.7 s^-1" (excess noise interpreted as CSL). No sentence with 1.9e-8 found.
- Same S_F formula: "S_F = (2 hbar^2 r_C^3 lambda / (pi^(3/2) m0^2)) ∫ dk k_x^2 e^(-k^2 r_C^2) |rho~(k)|^2" in extraction with a leading "2"; the fitz and pdftotext extractions disagree on a leading factor 2 for this 2017 supplement (not resolved; the 2020 paper's Eq. 1 has no leading 2).

---

## (b) LISA Pathfinder

### (b1) Armano et al., PRL 116, 231101 (2016) and PRL 120, 061101 (2018). Read: full text via APS open-access PDF.
- No collapse-model bound stated in either (searched "collapse", "CSL": no hit).
- Test mass (2016): "two quasicubic test masses, of size (46.000 ± 0.005) mm and mass M = (1.928 ± 0.001) kg, formed from a high-purity gold-platinum alloy". Same sentence in 2018.
- Acceleration noise 2016: "relative acceleration noise with a square root of the power spectral density of 5.2 ± 0.1 fm s^-2/√Hz ... for frequencies between 0.7 and 20 mHz".
- Acceleration noise 2018 (abstract): "(1.74 ± 0.05) fm s^-2/√Hz above 2 mHz and (6 ± 1) × 10 fm s^-2/√Hz at 20 µHz". Band stated in the 2018 text: 1 mHz to 30 mHz for the Brownian-dominated range ("frequencies 1 mHz <= f <= 30 mHz"), rising to 12 fm s^-2/√Hz at 0.1 mHz (first-run phrase in 2018 text: "increasing to 12 fm s-2/√Hz at f = 0.1 mHz").

### (b2) Helou, Slagmolen, McClelland, Chen, PRD 95, 084054 (2017), arXiv:1606.03637v3. Read: full text via PDF.
- Data used: "sqrt(S_a) = 5.2 ± 0.1 fm s^-2/√Hz for frequencies between 0.7 mHz and 20 mHz" (Armano 2016). Test mass "M = 1.928 kg", density "19881 kg/m^3", lattice constant "4.0 Å", side "b = 46 mm" (Table I).
- Bound: abstract "we bound the CSL collapse rate to be at most (2.96 ± 0.12) × 10^-8 s^-1"; with r_CSL = 100 nm. With a postulated 3.5 fm s^-2/√Hz it "reduces lambda_max to 1.34 × 10^-8 s^-1".
- Convention: force correlator "<F(t) F(z)> = D_C delta(t-z)"; "D_CSL = lambda_CSL (hbar / r_CSL)^2 alpha"; for a cube of side b >> r: "alpha ≈ 8 pi rho^2 r_CSL^4 b^2 / m0^2" (their Eq. 3). Link to acceleration: "S_a = 2 S_F / M^2, where S_F = 2 D_C is the single sided spectrum" (Eq. 5; the factor 2 is because the force acts independently on each of two test masses). Final: "lambda_max = m0^2 / (32 pi hbar^2 r_CSL^2) (M/rho)^2 (1/b^2) S_a" (Eq. 8).

### (b3) Carlesso, Bassi, Falferi, Vinante, PRD 94, 124036 (2016), arXiv:1606.04581v3. Read: full text via PDF.
- Test mass: "a cube of side L = 4.6 cm, made of an alloy of AuPt, with a mass m = 1.928 kg, and the distance between the two masses a = 37.6 cm".
- Acceleration noise: "minimum acceleration noise of S_gg(omega) = 2.7 × 10^-29 m^2 s^-4 Hz^-1" (their ref 25, Armano 2016 data); band not stated in that sentence.
- Bound: "At the standard characteristic length rC = 10^-7 m, the bound from LISA Pathfinder lambda < 3 × 10^-8 s^-1".
- Formulas (PyMuPDF text): relative-force noise for two equal masses at distance a: "S_FF^L(omega) = (hbar^2 lambda r_C^3 / (2 pi^(3/2) m0^2)) ∫ dk |mu~(k)|^2 (1 - e^(i a k_x)) k_x^2 e^(-r_C^2 k^2)" (their Eq. 11).
  LISA cube, Eq. (12b): "S_FF^LISA(omega) = 16 hbar^2 lambda m^2 / (L^2 m0^2) (r_C/L)^4 (1 - e^(-L^2/4r_C^2) + f_corr) (1 - e^(-L^2/4r_C^2) - sqrt(pi) (L/2r_C) erf(L/2r_C))^2", with "f_corr = (1/2) e^(-(a+L)^2/4r_C^2) (1 + e^(aL/r_C^2) - 2 e^(L(2a+L)/4r_C^2))" (Eq. 13).
  Conversion: "S_gg^LISA(omega) = (4/m^2) S_FF^LISA(omega)" (Eq. 16). Spectra "refer only to positive frequencies, one has to multiply the expressions in Eq. (12) and Eq. (14) by a factor 2" (two-sided to one-sided).
- Note: the PDF extraction of (12b) shows "(r_C/L)^4" as printed; check the exponent against the original if it is needed.

### (b4) Later LISA Pathfinder numbers found while searching (not asked, for the record)
- Dai, Miao, Ma, arXiv:2411.17588v1 (Nov 2024), full text read: with updated LISA Pathfinder data (Armano et al., PRD 110, 042004 (2024)) "lambda_CSL ≲ 8.3 × 10^-11 s^-1 at the mili-Hertz band when r_CSL = 10^-7 m" (abstract). Re-quotes Helou: "max = 2.96 × 10^-8 s^-1".
- Improved bounds from rotational noise of LISA Pathfinder, arXiv:2501.08971v2 (Jan 2025), full text read: translational LISA Pathfinder bound is cited from refs 13, 14 (Helou; Carlesso 2016, Armano). No numeric lambda at 1e-7 m was read from its text (only in figures).

---

## (c) Carlesso, Donadi, Ferialdi, Paternostro, Ulbricht, Bassi, "Present status and future challenges of non-interferometric tests of collapse models", Nature Physics 18, 243 (2022), arXiv:2203.04231v1. Read: full text via PDF.

Quoted sentences:
- Bulk heating (Sec. 2.1): "The most accurate modelling ... still leaves a residual heating of around P/m ≈ 10 pW/kg unaccounted. This in turn sets the bound27 lambda < 3.3 × 10^-11 s^-1 at rC = 10^-7 m". (ref 27 = Adler and Vinante, PRA 97, 052119.) Also "Low-temperature experiments30 can reach heating rates as low as P/m ≈ 100 pW/kg" (ref 30 = Pobell, a textbook). CUORE: "crystals of tellurium oxide weighting 340 g are cooled to around 10 mK" (ref 28).
- Cantilever (Sec. 2.3): "These tests constrained the CSL model to around lambda < 1.9 × 10^-8 s^-1 at rC = 10^-7 m. Recently, the setup40 was specifically tailored for testing the CSL model at rC = 10^-7 m41, yielding an upper bound lambda < 2.0 × 10^-10 s^-1". Refs: 38 Vinante 2016, 39 Vinante 2017, 40 Vinante 2020 (PRL 125, 100404), 41 Ferialdi and Bassi, PRA 102, 042213 (2020). Masses: "tens of ng" and "hundreds of ng" for the older systems.
- LISA Pathfinder (Sec. 2.3): "LIGO42 sets lambda < 1.0 × 10^-5 s^-1, AURIGA43 gives lambda < 4.6 × 10^-2 s^-1, while LISA Pathfinder44,45 provides lambda < 3.8 × 10^-9 s^-1." Refs 44, 45 = Armano 2016, Armano 2018 (not collapse papers). Refs 46-48 (Carlesso 2016, Helou 2017, Carlesso 2018 NJP) are cited for the exclusion plot of gravitational wave detectors in Fig. 2 only.
- Cold atoms (Sec. 2.2): "lambda < 10^(-7±1) s^-1" and "lambda < 5.1 × 10^-8 s^-1".
- Review's conversion formulas: heating power (their Eq. 3): "P_CSL = (3/4) hbar^2 lambda m / (m0^2 r_C^2)" with m the mass of the system. Diffusion in position (their Eq. 4): "<x^2>_t = <x^2>_t^QM + (hbar^2 lambda / (2 m0^2 r_C^2)) t^3" (extraction: second term is hbar^2 lambda t^3 over 2 m0^2 r_C^2 times a factor not fully legible; treat as unread). The review gives NO formula converting a force noise or acceleration noise into a collapse rate (its Eq. 5 only says the DNS gets an added term S_CM "proportional to lambda"). Conversion for force noise must come from (a1), (b2), (b3), (e).
- Sentence on white noise: "The CSL and DP models resort to a white noise, which is not physical".

---

## (d) Bulk heating

### Adler and Vinante, "Bulk heating effects as tests for collapse models", PRA 97, 052119 (2018), arXiv:1801.06857 (v1, v2, v3 compared). Read: full text via PDF.
- Heating formula: "For a body comprised of ... total mass M, the center-of-mass energy gain for white noise with mass-proportional coupling is given by the standard formula [5] dE/dt = (3/4) lambda hbar^2 M / (r_C^2 m_N^2)" (their Eq. 1; per unit mass Eq. 2). With m_N the nucleon mass, r_C = 1e-5 cm.
- Source of the number: "Since heating rates of 100pW/kg = 10^-10 W/kg are attained in low temperature experiments [6], with the limit accounted for by modeling energy deposition from radioactive decays and penetrating muons [7], the residual heating from unknown sources is limited to roughly 10^-11 W/kg. This means that the effective lambda for bulk heating is at most 3.1 × 10^-11 s^-1". Ref 6 = Pobell, "Matter and Methods at Low Temperatures"; ref 7 = the CUORE background paper. Same value in v1, v2, v3. So the number is 3.1e-11, NOT 3.3e-11.
- Mass and temperature of a specific crystal: NOT FOUND in this paper (no single experiment is named in the 3.1e-11 sentence; the CUORE collaboration is only referenced). The number is a bound on heating per unit mass, so mass drops out. The 340 g and 10 mK come from the review (c) only.
- Companion paper (Mishra, Vinante, Singh, PRD 98, 052121 (2018), arXiv:1807.03067v3, full text read): "cosmic ray muons and ambient radioactive decays provide a heating rate of about 10^-10 W/kg"; reference setup "cubic masses made of TeO2 with side 5 cm, mass m = 750 g, cooled down to a temperature T = 10 mK" (that paper's description of CUORE; the review says 340 g). It states no new lambda bound of the 3e-11 kind.
- Earth energy balance in the same paper: "6.4 × 10^-12 W/kg for Earth" and "a limit of ≈ 10^-11 s^-1 on the effective lambda".
- Spectrum caveat in the same paper: bound applies to white noise only; "if the noise is non-white, with a power spectrum cutoff" the effective lambda is "strongly reduced".

---

## (e) Collapse-induced force noise on a rigid sphere and a cuboid

### Bassi, Lochan, Satin, Singh, Ulbricht, RMP 85, 471 (2013), arXiv:1204.4325v3. Read: full text via PDF (searched for sphere, cube, cuboid, force noise, spectral density, cantilever, heating, diffusion).
- The RMP contains NO force-noise spectral density formula and NO sphere or cuboid result for it. NOT FOUND.
- What it does contain (quoted/identified):
  - Energy gain, Eq. (224): "the rate of energy increase is given by (Adler, 2007) dE/dt = (3/4) lambda hbar^2 M / (r_C^2 m_N^2)" (the lambda glyph is lost in the extraction of the equation; the sentence that follows says "upper bounds on lambda").
  - Decay function for rigid macroscopic bodies, Eq. (83): "Gamma(X, X') = lambda ∫ dx [D^2(x) - D(x) D(x + X' - X)]" in the extraction (prefactor and exact integrand not fully legible), with Eq. (84) "Gamma = lambda D n_OUT" for a homogeneous body. These give the superposition-collapse rate, not force noise.
  - Small-distance form, Eq. (82): "Gamma(x', x) ≈ lambda (x_i - x_i')^2 / (4 r_C^2) sum over i" (extraction).
- Sources that DO contain the formulas (full texts read):
  1. General rigid body (Vinante 2020 Eq. 1, quoted in (a1)): "S_F^CSL = (hbar^2 lambda r_C^3 / (pi^(3/2) m0^2)) ∫ d^3q q_x^2 e^(-q^2 r_C^2) |rho~(q)|^2", one-sided.
  2. Carlesso, Vinante, Bassi, "Multilayer test masses to enhance the collapse noise", PRA 98, 022122 (2018), arXiv:1805.11037v4, Appendix A (Eq. A1): "S_CSL = hbar^2 eta" where "eta_ij = (lambda r_C^3 / (pi^(3/2) m0^2)) ∫ d^3k e^(-r_C^2 k^2) k_i k_j |mu~(k)|^2" (their Eq. 4) and, for density mu = m/V, mass m:
     - sphere radius R: "eta(sphere) = (3 lambda m^2 r_C^2 / (m0^2 R^6)) (R^2 - 2 r_C^2 + e^(-R^2/r_C^2) (R^2 + 2 r_C^2))"
     - cuboid L x L x H: "eta(cuboid) = (32 lambda m^2 r_C^4 / (L^4 H^2 m0^2)) (1 - e^(-H^2/4r_C^2)) (1 - e^(-L^2/4r_C^2) - (L sqrt(pi) / (2 r_C)) erf(L/2r_C))^2" (the paper says all three geometries "can be computed analytically [31]", ref 31 = Nimmrichter, Hornberger, Hammerer, PRL 113, 020405 (2014)). Cuboid Fourier transform given as their Eq. (12). The cylinder form is also given. The text states the CSL contribution is "a temperature independent force noise equal to S_CSL = hbar^2 eta" for the DNS S_z(omega) = (2 M gamma_m k_B T + S_CSL) / (M^2 [(omega_0^2 - omega^2)^2 + gamma_m^2 omega^2]) (their Eq. 6).
     - The PDF extraction of the cuboid exponent on L and H was read from the clean (PyMuPDF) text; check against the original before use.
  3. Nimmrichter, Hornberger, Hammerer, PRL 113, 020405 (2014), arXiv:1402.5421 (read, main text): stochastic force "V_t = -hbar sqrt(Lambda) w_t q" with a delta-correlated w_t; homogeneous sphere radius R, mass m, their Eq. (5): "Lambda ≈ (3 gamma m^2 / (8 pi^(3/2) m0^2 r_C R^4)) (1 - e^(-R^2/r_C^2))" in the extraction, where their gamma is a rate-density parameter (gamma_GRW ≈ 1e-36 m^3 s^-1), not lambda in s^-1. The placement of the bracket was read from a typeset line; recheck in the original if used. Their relation of gamma to lambda: not read.
  4. LISA cube relative-motion form: (b3) Eq. (12b); equal-mass cube large-size limit with sphere-free form: (b2) Eq. (3).

---

## Files read in full (all via arXiv or APS-open PDF, text extracted)
2002.09782 (Vinante 2020), 1510.05791 (Vinante 2016), 1611.09776 (Vinante 2017), 2203.04231 (Carlesso 2022 review), 1606.03637 (Helou), 1606.04581 (Carlesso 2016), 1801.06857 (Adler and Vinante, three versions), 1807.03067 (Mishra et al.), 1204.4325 (RMP, searched, not read line by line), 1805.11037 (Carlesso multilayer), 1402.5421 (Nimmrichter et al., main text), 2006.09013 (Ferialdi and Bassi, searched only: reduction rate, no force noise; does not contain 2.0e-10), 2411.17588 (Dai et al.), 2501.08971 (rotational LISA, searched), Armano 2016 and 2018 (APS open access).
Not obtainable: Vinante PRL 125 on the APS site (login page); published PRA/PRL page versions generally (arXiv versions used).
