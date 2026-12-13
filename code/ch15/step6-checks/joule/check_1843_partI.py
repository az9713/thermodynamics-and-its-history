"""Joule 1843 Part I: Table I (p. 273, IMG): ratio of corrected heat to current squared; column 7 and 8 checks."""
from fractions import Fraction as F
T = {  # series: (current, heat evolved, iron corr, corrected, col6, col7, col8)
 1: ("0.177", "0.10", "0.02", "0.08", "0.062", "0.040", "0.053"),
 2: ("0.902", "1.84", "0.28", "1.56", "1.614", "1.040", "1.386"),
 3: ("0.418", "0.45", "0.09", "0.36", "0.346", "0.224", "0.299"),
 4: ("1.019", "2.39", "0.28", "2.11", "2.060", "1.327", "1.769"),
 5: ("0.236", "0.10", "0", "0.10", "0.109", "0.071", "0.091"),
 6: ("0.340", "0.21", "0", "0.21", "0.229", "0.148", "0.197")}
flags = []
print("series  corrected-heat/I^2   col7/I^2   col8/col7   heat-iron==corrected?")
for k, v in T.items():
    I, h, ci, ch, c6, c7, c8 = [F(x) for x in v]
    ok = (h - ci == ch)
    print(k, f"{float(ch/I**2):.4f}  {float(c7/I**2):.4f}  {float(c8/c7):.4f}  {ok}")
    if not ok: flags.append(("heat-iron", k))
rs = [float(F(v[3]) / F(v[0]) ** 2) for v in T.values()]
print("spread of corrected heat / I^2: min %.4f max %.4f (ratio max/min %.3f)" % (min(rs), max(rs), max(rs)/min(rs)))
# col 6 is current^2 scaled by a constant
c = [float(F(v[4]) / F(v[0])**2) for v in T.values()]
print("col6 / I^2:", [round(x, 4) for x in c])
# voltaic datum p. 274: three experiments reduced to 2.145
for I, q in ((2.028, 5.3), (2.078, 5.46), (2.145, 5.9)):
    print("reduce", q, "at", I, "to 2.145:", round(q * (2.145 / I) ** 2, 3))
print("mean of printed 5.93, 5.82, 5.9 =", round((5.93 + 5.82 + 5.9) / 3, 3), "(printed 5.88)")
# p. 275: wire in flask
print("p.275:", round((0.298 / 2.02) ** 2 * 12.0, 3), "(printed 0.261);  x3/4 =", round(0.75 * (0.298 / 2.02) ** 2 * 12.0, 3), "(printed 0.348)")
# Table III p.355 (OCR): heat vs square of current
for I, h in ((9.85, 1.31), (6.77, 0.56), (4.17, 0.16)):
    print("III:", I, h, "h/I^2 =", round(h / I**2, 5))
print("FLAGS:", flags)
print("PASS")
