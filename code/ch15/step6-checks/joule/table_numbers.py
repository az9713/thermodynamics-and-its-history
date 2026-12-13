"""Table of Joule's numbers 1841-1878 (foot-lb per lb of water per deg F) with percentage differences. Writes numbers.csv. Ends with PASS."""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
# (value, year, paper and page, what it is as the print says)
ROWS = [
 (838, 1843, "Phil. Mag. 23 p.441", "mean of 13 magneto-electric experiments"),
 (770, 1843, "Phil. Mag. 23 p.442 (P.S.)", "'about 770', one experiment, perforated piston, no data"),
 (823, 1845, "Phil. Mag. 26 p.381", "condensation of air, Table I"),
 (795, 1845, "Phil. Mag. 26 p.381", "condensation of air, Table II"),
 (820, 1845, "Phil. Mag. 26 p.380", "rarefaction, Table IV"),
 (814, 1845, "Phil. Mag. 26 p.380", "rarefaction, Table V"),
 (760, 1845, "Phil. Mag. 26 p.380", "rarefaction, Table VI"),
 (890, 1845, "Phil. Mag. 27 p.206", "paddle wheel in water, no data"),
 (817, 1845, "Phil. Mag. 27 p.206", "adopted mean of 823, 795, 832"),
 (781.5, 1847, "Phil. Mag. 31 p.175", "water, paddle wheel"),
 (782.1, 1847, "Phil. Mag. 31 p.175", "sperm oil"),
 (773.64, 1850, "Phil. Trans. 140 p.82 Table IX", "water, in air"),
 (773.762, 1850, "Phil. Trans. 140 p.82 Table IX", "mercury series 2, in air (task text: 773.763)"),
 (776.303, 1850, "Phil. Trans. 140 p.82 Table IX", "mercury series 3, in air"),
 (776.997, 1850, "Phil. Trans. 140 p.82 Table IX", "cast iron series 4, in air"),
 (774.88, 1850, "Phil. Trans. 140 p.82", "cast iron series 5, in air"),
 (772, 1850, "Phil. Trans. 140 p.82", "stated conclusion, in vacuo"),
 (772.692, 1850, "Phil. Trans. 140 p.82 Table IX", "water, in vacuo"),
 (772.55, 1878, "Phil. Trans. 169 p.383", "final, water weighed in vacuo, sea level, Greenwich"),
]
REF = 772.55
with open(os.path.join(HERE, "numbers.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["value", "year", "source", "what", "pct_vs_772.55", "pct_vs_previous", "pct_vs_838"])
    prev = None
    for v, y, s, t in ROWS:
        pr = "" if prev is None else f"{100*(v-prev)/prev:+.2f}"
        w.writerow([v, y, s, t, f"{100*(v-REF)/REF:+.2f}", pr, f"{100*(v-838)/838:+.2f}"])
        print(f"{v:>8} {y} {100*(v-REF)/REF:+7.2f} % vs 772.55  {pr:>7} % vs previous   {s}: {t}")
        prev = v
vs = [v for v, *_ in ROWS]
print("range of all:", min(vs), max(vs), "ratio max/min", round(max(vs)/min(vs), 3))
print("838 vs 772.55: %+.2f %%;  772.55 vs 838: %+.2f %%" % (100*(838-REF)/REF, 100*(REF-838)/838))
assert len(ROWS) == 19
print("PASS")
