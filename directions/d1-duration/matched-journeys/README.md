# Does the same clock reading predict survival after different journeys?

**D1-093 · 0.10.40.** The sharpest acceleration produced the largest failure of the resting calibration. After the single-plateau trip at g=0.022 the clock read 64.126 steps and retained contrast 0.867. The surviving fraction was 37.49%. A sample left at rest until that reading would give 46.78%. The phase reading alone missed 9.29 percentage points.

| Steps in each ramp | Largest absolute error against rest, percentage points | Eligible moving-route comparisons across both couplings | Largest upper difference including allowances, percentage points |
|---|---:|---:|---:|
| 1 | 9.291 | 0 | — |
| 8 | 0.769 | 6 | 0.651 |
| 32 | 0.139 | 14 | 0.158 |

Eighteen of the 36 clock selections met both criteria. Two copies of each pair comparison, one per coupling, gave 20 eligible comparisons and 52 with missing matches. At the sharpest ramp, each accepted target had only one eligible moving route. With smoother ramps, every eligible pair stayed within the predeclared one-point resolution. The strongest adjusted difference was 0.3440 points, for the single and reverse routes at target 256, ramp 8 and g=0.014. The raw difference was −0.3901 points, with 0.0460 points of age mismatch and 0.000088 points of bath refinement. Different sets of routes qualify at each ramp. The trend supports a switching disturbance in this preparation.

## Measurement and independent check

Both copies start in the positive X spinor. The clock reads the continuously unwrapped argument of the overlap of its two evolved spinors, divided by the rest slope 0.01. The 704-step rest control passes the first full turn. In the sample copy, each parent spectral mode follows the same momentum schedule at its own gap. Summing its weighted spinors before squaring gives the final parent probability. The control with decay tied to lattice steps produces a detectable 16.4-point discrepancy against rest-age survival on the accepted sharp single route at g=0.014 and 160 levels. The independent solver obtained the star spectrum from its secular equation and checked every selected trajectory and adjusted pair difference. Maximum discrepancies were below 5e-10 steps in age and 5.1e-13 in survival.

![Rest prediction residuals among accepted clock readings](journey-residuals.png)

[Precomputed selection and decision rules](protocol.md) · [Clock-only selections, including misses](clock-matches.csv) · [Survival and rest curves](results.csv) · [Pair differences and resolution](pairs.csv) · [Controls](controls.csv) · [Example](model-example.csv)

~~~sh
uv run --locked --group plot python directions/d1-duration/matched-journeys/reproduce.py
uv run --locked python directions/d1-duration/matched-journeys/verify.py
uv run --locked pytest tests/test_journey_clock.py tests/test_matched_journey_verification.py
~~~

## Co to dla nas znaczy

Po gwałtownym rozpędzeniu zegar pokazał wiek około 64 kroków. W próbce przetrwało 37,49%, choć dla takiego wieku w spoczynku oczekiwaliśmy 46,78%. Przy rampie 32-krokowej największy błąd spadł do 0,14 punktu procentowego. Dwie różne trasy, które udało się dopasować, zawsze dawały zgodność w granicy jednego punktu. Przy gwałtownym rozpędzaniu zabrakło par do takiego porównania. Następny test powinien zmienić kształt rampy i sprawdzić, czy duży błąd względem spoczynku podąża za sposobem rozpędzania.
