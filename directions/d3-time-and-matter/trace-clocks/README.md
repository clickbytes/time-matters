# How much time survives in permanent records?

**D3-010 · 0.10.42.** Two snapshots from one history can be ordered whenever a new mark appears. Across 400,000 blinded histories, one marker type ordered 396,071 pairs and tied on 3,929. Both types together ordered 399,506 pairs and tied on 494. Neither reader ever reversed a pair. Inclusion of named marks supplies the direction.

## From order to duration

Start each bank with M blank, independent, irreversible markers. A marker of type j survives blank with probability exp(−H_j), where H_j is its cumulative hazard. With only the first type, activity 1 for 16 units and activity 2 for eight units both give H₁=1/4. Even an unlimited number of markers would give the same law for every possible endpoint set. A second channel at rate a²/64 distinguishes these cases. At either calibrated activity, 3a−a²=2, so the elapsed active time from preparation is T=32(3H₁−H₂), even when the activity changes. Replacing hazards by the observed negative log survivor fractions gives a finite-sample estimate.

The experiment used 10,000 fresh histories at each setting. A separate reader received only the shuffled midpoint and final marker IDs and the bank size. The scorer retained schedule, duration and order. The following demanding case illustrates the difference between identifying duration in principle and reading one history accurately.

| Markers per type, T=48 and a=2 | Finite estimates out of 10,000 | Mean error | Mean absolute error | Root mean square error | 95% interval coverage |
|---:|---:|---:|---:|---:|---:|
| 64 | 9,627 | −0.49 | 23.22 | 29.51 | 99.92% |
| 256 | 10,000 | −0.59 | 11.55 | 14.65 | 99.92% |

In 373 histories with the smaller bank the second population had fired completely. Finite-error summaries exclude these histories. Interval coverage includes every history and ranges from 99.62% to 99.95% across the 40 settings. The simultaneous binomial construction is conservative. Independent exact enumeration agreed with empirical coverage to within 0.00075 in each cell.

Inserting a 12-unit interval of zero activity between eight units at each active level produces the same two snapshots at corresponding active epochs. Across 20,000 paired controls the records agreed exactly. Any longer silent interval has the same property. The reader reports an unknown external duration and an infinite upper endpoint when silence is allowed. [Independent proof and exact calculation](verification.md)

[Protocol](protocol.md) · [Errors, saturation, coverage and ordering by setting](results.csv) · [Pause controls](pause-control.csv) · [Example](model-example.csv) · [Blinded reader](reader.py)

~~~sh
uv run --locked python directions/d3-time-and-matter/trace-clocks/reproduce.py
uv run --locked python directions/d3-time-and-matter/trace-clocks/verify.py
uv run --locked pytest tests/test_trace_clocks.py tests/test_trace_clock_verification.py tests/test_trace_clock_decision.py
~~~

## Co to dla nas znaczy

Nowy ślad pozwala wskazać późniejszą migawkę. Drugi rodzaj śladów pozwala również oszacować czas od przygotowania próbki, jeśli znamy reakcję obu rodzajów na aktywność. W najtrudniejszej próbie zwiększenie liczby znaczników z 64 do 256 zmniejszyło średni błąd bezwzględny z 23,22 do 11,55 jednostki. Podczas całkowitej ciszy nic się nie zapisuje. Wtedy te same migawki pasują zarówno do 16, jak i do 28 jednostek, a także do dowolnie dłuższej przerwy.
