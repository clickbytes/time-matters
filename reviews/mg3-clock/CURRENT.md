# Does an electron cooler change two decay channels differently?

31 December 2026 · TM-MG3-R02c · [Exploratory plan and input table](CURRENT-PLAN.md) · [Calculation](current.py) · [Results](current.json)

**Inconclusive control at one nominal speed.** When cooler current rose from 50 to 250 mA, the hydrogen-like to helium-like rate ratio of promethium-142 decreased in the printed central values for both electron capture and positron emission. The comparison between the two changes is compatible with unity even allowing for printing precision alone. The table cannot establish a common scaling law or exclude a channel-specific response. This is a calculation on old data, with no second boost and no physical K.

## Data

[Winckler et al., Physics Letters B 679 (2009), 36–40](https://www.sciencedirect.com/science/article/pii/S0370269309008296), Fig. 2, Table 1 and text on p. 39. The experiment tracked parent Pm and daughter Nd populations and fitted partial rates and loss. Changing the cooler current changes electron pickup. The authors report higher mean losses at 250 mA, and enlarged fit uncertainties by 40–100% because the scatter exceeded the statistical errors. We use the quoted errors once. They are insufficient to reconstruct the full joint covariance among partial rates, currents and charge states.

H and He here label one and two bound electrons on **the same isotope**. EC consumes a bound electron. The positron channel does not require that initial bound electron, but can still respond to electronic screening. The cooler current is an operating condition, distinct from the number of electrons bound to the ion. Neither channel is an independent measure of detector gain. The common nominal Lorentz multiplier 1.43 cancels.

[D1-085](../../directions/d1-duration/stored-ion-rates/README.md) and the [STO source screen](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5220b139b6959369a3b0ad56db21306278891631/docs/material-time/evidence-screen.md) use the hydrogen-like Pm/Pr comparison. Here the two charge states of Pm are retained separately in each current and channel. The published paper treats the two currents as consistent. We add the explicit interaction calculation, without a novelty claim. Printed values were known when [the analysis plan was recorded](https://github.com/clickbytes/time-matters/commit/8a06a242020f0fe8214c9444697eba7d7fa01e84).

## Three factors and one interaction

Let $C_j=(H/He)_{250,j}/(H/He)_{50,j}$ for channel j. The interaction $I=C_{EC}/C_{\beta^+}$ cancels every multiplicative factor depending on at most two of charge state, current and channel. For example, a charge-dependent current effect identical in the two channels cancels. An effect depending jointly on all three survives. A physical interaction, a biased fit and a detector response of that form remain indistinguishable.

| Quantity | Central | Rounding envelope | log central | Independent log SD | Possible log SD, marginal errors only |
| --- | ---: | --- | ---: | ---: | --- |
| EC factor | 0.93464 | 0.89041–0.98103 | −0.06759 | 0.13595 | 0.01576–0.22667 |
| Positron factor | 0.92880 | 0.91475–0.94306 | −0.07386 | 0.15255 | 0–0.26631 |
| I from rates | 1.00629 | 0.94417–1.07246 | 0.00627 | 0.20433 | 0–0.49298 |
| I from printed EC shares | 1.00082 | 0.98979–1.01197 | 0.00082 | 0.26593 | 0–0.48021 |

The first two rounding intervals exclude unity, but their independent-input log standard deviations each exceed the magnitude of the corresponding log shift. A rounding interval is **not** a confidence interval. There is no covariance-calibrated rejection here. The proximity of I to one does not establish sub-percent precision.

If $f=EC/(EC+\beta^+)$, then $f/(1-f)=EC/\beta^+$. Applying the same four-cell contrast to the odds of the printed shares reconstructs I using different rounding of the **same fits**. It is not a second experimental observation. The calculation enumerates all endpoints of the half-last-digit boxes. Monotonicity in each input makes these extrema exact under nearest rounding. A post-plan consistency check finds every share-derived odds interval nested in the corresponding interval from the rate pair. Continuity of the ratio over positive rates makes the tighter share-based envelope attainable under the common unrounded-rate assumption.

## Uncertainty and control limits

For first-order log uncertainty the contribution lengths are $a_i=\sigma_i/r_i$ for rates, or $a_i=\sigma_{f_i}/[f_i(1-f_i)]$ for shares expressed as fractions. Independent inputs give the Euclidean norm. With unknown correlations, a positive semidefinite correlation matrix is a Gram matrix of unit vectors. Absorbing the signs of the contrast into those vectors gives the sharp interval for the linearized standard deviation:

$$
\left[\max(0,2\max_i a_i-\sum_i a_i),\ \sum_i a_i\right].
$$

The upper endpoint aligns all vectors. The lower endpoint either opposes the longest to all others or closes a polygon. Zero is a possible mathematical extreme for some rows under this large correlation class. It does not imply exact measurement. Each row uses only its own printed marginal errors, with no claim that row extrema occur simultaneously or agree with the unknown fit constraints.

The code cancels the common boost, current-only gains and arbitrary current-by-charge gains in the appropriate contrasts. Increasing only the H-like 250 mA EC input by 1% raises I by exactly 1%. A nonmultiplicative loss or charge-dependent selection bias needs a fitted response model. For a useful second experiment obtain the unrounded joint fit, full covariance and a crossed current scan replicated at independently measured speed settings with the same preparations.

## Replay

~~~sh
cd reviews/mg3-clock
python -B current.py > /tmp/mg3-current.json
cmp /tmp/mg3-current.json current.json
~~~

The supplied plan is also the numerical input. Python 3.12.16 and exact rational arithmetic are used for rates and rounding, with floating-point output for logs and norms.

A [separate reviewer implementation](current_replay.py) based on the frozen table alone reproduces the [central fractions, rounding and linearized uncertainty scales](current_replay.txt), plus the gain and positive controls. It checks the calculation, with no independent transcription of the original journal article or new observations. Run `python -B current_replay.py` from this folder to print its result.
