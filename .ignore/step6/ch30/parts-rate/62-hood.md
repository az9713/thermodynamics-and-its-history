### Hood 1885: the data and the formula behind table 1 (opened on the images)

Head (IMG, p. 323, leaf 337): "XXXVI. *On the Influence of Heat on the Rate of Chemical Change.* By John J. Hood, D.Sc. (Lond.)*." Footnote: "Communicated by the Author." Phil. Mag. (5) 20, pp. 323–328; article XXXVII (Bidwell) starts on p. 328. Issue: the sheet signature line on p. 321 (first page of sheet 2 A, leaf 335, IMG) reads "Phil. Mag. S. 5. Vol. 20. No. 125. Oct. 1885." No dateline and no receipt date are printed. Scan: https://archive.org/details/londonedinburg5201885lond (p. 323 = leaf 337, p. 328 = leaf 342; `_page_numbers.json`, tested on p. 323).

Access: all six pages 323–328 IMG (p. 321 for the signature).

**What he did (IMG, p. 325).** Ferrous sulphate oxidized by potassic chlorate: "·5637 gram iron (Fe″) as sulphate, ·2057 gram KClO₃, and 3·099 grams free hydric sulphate, made up to a volume of 260 cubic centims." Water bath; samples of 10 cm³ titrated with permanganate; fit of y(a+t) = b (y = cm³ permanganate, t = minutes). "Two, and in many cases four, experimental solutions were employed at each temperature, and the values for a and b that are given are the means of these." Negretti and Zambra thermometers divided to tenths; a run that fluctuated by ±·1° C was rejected. Measured by Hood; averaged by Hood. Range 10° to 32° C; outside it he found the results liable to error (slow runs: atmospheric oxidation; fast runs: inaccurate timing).

**Table I, p. 326 (IMG). Column heads: Temp. C°. | a. | b. | Ratio b_n/b_{n+1}.**

| t | a | b | ratio | t | a | b | ratio |
|---|---|---|---|---|---|---|---|
| 10 | 330·8 | 3327·8 | …… | 20 | 134·4 | 1325·4 | 1·096 |
| 11 | 301·6 | 3025 | 1·100 | 21 | 124 | 1216·8 | 1·089 |
| 12 | 274·7 | 2752·9 | 1·098 | 22 | 114·9 | 1123 | 1·083 |
| 13 | 250 | 2503 | 1·099 | 23 | 102·6 | 1002·3 | 1·120 |
| 14 | 227·5 | 2282·7 | 1·096 | 24 | 94·8 | 924·5 | 1·084 |
| 15 | 206·6 | 2055·7 | 1·110 | 25 | 89·9 | 869 | 1·064 |
| 16 | 194·3 | 1920·8 | 1·070 | 28 | 68·5 | 654·8 | 1·099 |
| 17 | 174·2 | 1733 | 1·109 | 30 | 58·7 | 551·2 | 1·090 |
| 18 | 159 | 1577·4 | 1·098 | 32 | 50·3 | 465·3 | 1·088 |
| 19 | 147·1 | 1452·6 | 1·086 | Mean | | | 1·093 |

**Table II, p. 327 (IMG). Heads: Temp. C°. | Rate of oxidation. | Calculated rate of oxidation.**

| t | rate | calc. | t | rate | calc. |
|---|---|---|---|---|---|
| 10 | 1·00 | …… | 20 | 2·51 | 2·43 |
| 11 | 1·10 | 1·09 | 21 | 2·73 | 2·66 |
| 12 | 1·21 | 1·19 | 22 | 2·96 | 2·91 |
| 13 | 1·33 | 1·31 | 23 | 3·32 | 3·18 |
| 14 | 1·46 | 1·43 | 24 | 3·59 | 3·47 |
| 15 | 1·62 | 1·56 | 25 | 3·83 | 3·80 |
| 16 | 1·73 | 1·70 | 28 | 5·08 | 4·96 |
| 17 | 1·92 | 1·86 | 30 | 6·04 | 5·92 |
| 18 | 2·11 | 2·04 | 32 | 7·15 | 7·07 |
| 19 | 2·29 | 2·23 | | | |

**His formula, word for word (IMG, p. 327).** "It would seem therefore that f(θ) may be written in an exponential form" and: "In this particular reaction, taking the mean value for α as given above, and the rate of oxidation at 10° C. as unity, the rate ρ at temperature θ° C. is represented by the equation ρ = (1·093)^{θ−10°}."

**His conclusion (IMG, p. 328).** "So far as these experiments go, it would seem probable that, for this reaction at least, the temperature function is of an exponential form." He also reports (IMG, pp. 327–328, Table III) that he had before suspected ρ ∝ θ² and tests ρ = x(θ+n)²: n falls from 10·5 to about 3 as θ rises, so he drops it. He proposes no formula in 1/T and no physical cause. pp. 323–324 (IMG) name the earlier work: Warder and Mills and Mackey (p. 323), Urech (at + a′t² + a″t³, p. 324), Menschutkin, Lemoine (A = α′α^θ), and his own Phil. Mag. (5) 6.

**Check (`code/ch30/step6-checks/rate/hood_tables.py`, PASS).**
- Table II rate = b₁₀/b_θ for all 19 rows within 0.27 %. The ratio column and the calculated column recompute. The mean of the 18 ratios is 1.0933.
- Arrhenius's table 1 takes 11 of the 19 rows (10, 12, 14, 16, 18, 20, 22, 24, 28, 30, 32) and omits the 8 rows 11, 13, 15, …, 25. All 11 rows and the "ber.2" column agree with Hood's Table II (1.0 … 7.15; 1.19 … 7.07).
- On all 19 rows: Arrhenius's (1) with his constants has rms ln(obs/calc) = 0.0098; Hood's formula 0.0250. A least-squares fit of (1) gives A = 7685 ± 30 K, rms 0.0091.
- **Flag (agent's analysis, not in any paper).** Hood's formula is pinned at the point θ = 10°. A least-squares exponential in t, with a free constant, gives a factor 1.0934 per degree (Hood's factor) and rms 0.0111, against 0.0091 for (1). So the advantage of (1) over "an exponential in t" on Hood's data is 0.0111 against 0.0091, not 0.0250 against 0.0098. Most of the gap on p. 230 comes from the anchor point of Hood's formula. These data alone do not decide between ln ρ linear in t and linear in 1/T with any large margin.

**Person.** Printed forms: "John J. Hood, D.Sc. (Lond.)" (p. 323); "Dr. J. J. Hood". For his life see `ch30-lives.md` (Hood, supporting).

Table III (p. 328, IMG) recomputes within 0.1 in n; it prints 1·33 at 13°, as Table II does.
