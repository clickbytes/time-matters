# How many kinds of record does a duration need?

**D3-013 · 0.10.44.** A duration can be read from irreversible marker records exactly when some combination of the marker responses is the same at every admissible activity. For the power-law banks of D3-010 this needs as many banks as there are activity levels. With fewer, two histories of different length leave records with identical laws. [Proof](../../../proofs/D3-013.md)

This answers the experiment queued after D3-012 without sampling. With a third bank of rate a³/64 and the levels 1, 1.5 and 2, the reader is (13/6)S₁ − (3/2)S₂ + (1/3)S₃, where S_j = 64 H_j is the integrated j-th power of the activity. It returns 32 for 32 units at activity 1.5 and 36 for 24 units at activity 1 with 12 at activity 2. The first two integrated powers of these histories are equal, 48 and 72. The third is 108 against 120.

## Activity anywhere in a range

If the activity may take any value between two bounds, no finite number of power-law banks identifies the duration. The best possible reading still has a known worst-case relative error, 1/T_J(κ) with κ = (β+α)/(β−α) for J banks on the range [α, β], and T_J the Chebyshev polynomial.

| Banks on the range [1, 2] | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Smallest worst-case relative error | 1/3 | 1/17 | 1/99 | 1/577 | 1/3363 |

Each further bank divides the error by about 5.83 on this range, and in general by (√β+√α)/(√β−√α). No reading can do better: two histories on J+1 levels have equal hazards and durations in the ratio (1+ε)/(1−ε). For two banks these are the two histories of D3-012, 36 units against 32. The two-level reader of D3-011 errs between 0 and +12.5% on this range. Divided by 17/16 it becomes the best reader and errs by at most 5.9% either way.

## Silence and unconditional processes

Every bank considered so far has zero rate at zero activity. No combination of such responses equals one at zero activity, so a silent interval is invisible however many banks are added. The elapsed time including silence is identifiable only with a process whose rate does not vanish when nothing else happens. A bank with a constant rate is an ordinary clock, and the criterion then holds trivially.

## Limits

The responses are prescribed and known exactly. The theorem is about the laws of the records, that is, about the limit of many markers. With finite banks a further bank removes bias and adds noise: on 32 units at activity 1.5 with 256 markers per bank, the large-bank standard deviation of one reading is 6.97 units for the two-bank reader and 12.91 for the three-bank reader. The proof covers power-law responses for parts 3 and 4; the criterion and the statement on silence hold for any responses.

## Literature

The mathematics is known. The best reader and its error are Chebyshev's polynomial of least maximum on an interval with a fixed value at an outside point, familiar from the convergence bound of the conjugate-gradient method. The two extremal histories are the extremal measures of the Chebyshev–Markov moment problem ([Krein and Nudelman](https://doi.org/10.1090/mmono/050); [Pinelis](https://arxiv.org/abs/1107.3493)).

The physical idea of several integrating records with different responses is also established. The sources below were read as abstracts and index records only.

| Source | Content | Relation to D3-010 to D3-013 |
|---|---|---|
| [Stoforos and Taoukis, Food Control 9 (1998)](https://iifiir.org/en/fridoc/a-theoretical-procedure-for-using-multiple-response-time-temperature-112375) | Time–temperature integrators with several components of different activation energy. Triple-response devices performed better than double-response ones. | Several records with different responses to an unknown, changing condition. Arrhenius responses in place of powers. No count of responses against levels was found in the abstract. |
| [Patent EP0382980](https://data.epo.org/publication-server/rest/v1.2/patents/EP0382980NWA2/document.pdf) | Two or more thermal calibration materials with different activation energies; the readouts form integral equations inverted for the time–temperature curve. | The same inverse problem, posed for the whole history. |
| Granger and Muzikar, Earth Planet. Sci. Lett. 188 (2001) 269–281, as summarised by [Dehnert and Schlüchter (2008)](https://egqsj.copernicus.org/articles/57/210/2008/) | Burial dating with ²⁶Al and ¹⁰Be: two nuclides with different decay constants separate exposure from burial time. | Two records identify a duration that one cannot. The decays run unconditionally, which is what makes the buried, silent interval measurable. |

**Novelty: reformulation.** Known mathematics and a known measurement idea, stated for the marker model of D3-010.

~~~sh
uv run --locked context D3-013
uv run --locked check D3-013
~~~

## Co to dla nas znaczy

Żeby z trwałych śladów odczytać, ile czasu minęło, trzeba mieć tyle rodzajów znaczników, ile różnych intensywności mogło wystąpić w otoczeniu. Gdy rodzajów jest mniej, istnieją dwie historie o różnej długości, które zostawiają dokładnie taki sam zapis, i żadna liczba znaczników tego nie naprawi. Gdy intensywność może być dowolna w pewnym zakresie, każdy kolejny rodzaj znacznika zmniejsza najgorszy możliwy błąd około sześciokrotnie (dla zakresu od 1 do 2), ale nigdy do zera. Cisza pozostaje niewidoczna, chyba że istnieje proces, który biegnie także wtedy, gdy nic się nie dzieje. Planowana próba z trzecim znacznikiem ma więc wynik znany z góry: odczyty 32 i 36. Matematyka tego wyniku jest znana od dawna; nowe jest tylko zastosowanie do naszego modelu.
