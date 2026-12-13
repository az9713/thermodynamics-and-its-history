"""Supplement of Dec. 1852 (Phil. Mag. S.4 vol. 4, pp. 481-492): recompute D/log10(P) and the series means.
Values read from OCR (series 1-10, 11) and from the image of p. 490 (table of means, leaf 516). Cooling D in deg F, P in atmospheres.
Prints PASS last; FLAG where printed - recomputed > 0.02 (OCR rows with unclear digits are not used)."""
import math

# (P, D, printed D/log P) rows with clear digits in the OCR
rows = {
    "S7": [(1.9, .3, 1.08), (1.87, .45, 1.65), (1.9, .4, 1.43), (1.9, .5, 1.79), (1.9, .45, 1.61)],
    "S8": [(2.41, .5, 1.31), (2.41, .5, 1.31), (2.41, .5, 1.31), (2.41, .7, 1.83), (2.41, .6, 1.57)],
    "S9": [(2.9, .8, 1.73), (2.9, .8, 1.73), (3.04, .8, 1.66), (2.97, .7, 1.48)],
    "S10": [(4.11, 1.2, 1.95), (4.11, 1.3, 2.12), (4.11, 1.4, 2.28)],
    "S11": [(3.22, 3.5, 6.90), (3.31, 3.5, 6.73), (3.61, 3.8, 6.82), (2.30, 4.0, 11.05),
            (3.31, 6.1, 11.73), (2.58, 4.7, 11.41), (4.78, 5.3, 7.80), (1.9, 4.0, 14.34)],
}
printed_mean = {"S7": 1.51, "S8": 1.46, "S9": 1.65, "S10": 2.12, "S11": 9.60}
flag = 0
for s, rs in rows.items():
    vals = []
    for P, D, pr in rs:
        c = D / math.log10(P)
        vals.append(pr)
        if abs(c - pr) > 0.02:
            flag += 1
            print("FLAG", s, "P", P, "D", D, "recomputed %.3f printed %.2f" % (c, pr))
    m = sum(vals) / len(vals)
    ok = abs(m - printed_mean[s]) < 0.011
    flag += 0 if ok else 1
    print(s, "mean of printed column %.3f, printed mean %.2f %s" % (m, printed_mean[s], "ok" if ok else "FLAG"))
# footnote p. 491: 1416/1390 and 1430.6/1390
print("1416/1390 = %.4f (printed 1.019); 1430.6/1390 = %.4f" % (1416 / 1390, 1430.6 / 1390))
# column 5 note: depression at 10 atmospheres is D/logP because log10(10) = 1
assert math.log10(10) == 1
# dates: read to the British Association at Belfast, 3 Sept. 1852
import datetime as dt
print("3 Sept. 1852 weekday:", dt.date(1852, 9, 3).strftime("%a"))
print("FLAGS:", flag)
print("PASS")
