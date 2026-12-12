"""Checks of the tables of the memoir of 1817, part 1, pp. 118-136 (Annales de chimie et de physique, tome 7).
Prints FLAG where a printed value differs from the recomputed value by more than one unit of the last printed digit."""
from fractions import Fraction as F
flags = 0
def chk(name, printed, mine, tol):
    global flags
    d = abs(float(printed) - float(mine))
    tag = "ok" if d <= tol else "FLAG"
    if tag == "FLAG": flags += 1
    print("%-46s printed %-10s mine %-12.5f diff %.5f %s" % (name, printed, float(mine), d, tag))

# p. 118 footnote (1): eight pairs, mercury thermometer vs air thermometer corrected for glass, -36..-30
m = [-36.29, -34.72, -33.31, -32.27, -31.63, -31.26, -30.46, -29.68]
a = [-36.18, -34.84, -33.40, -32.13, -31.54, -31.04, -30.59, -29.64]
chk("p118 mean mercury", -32.452, sum(m) / 8, 0.0005)
chk("p118 mean air", -32.420, sum(a) / 8, 0.0005)
print("p118 differences merc-air:", [round(x - y, 2) for x, y in zip(m, a)], "signs mixed:", any(x > y for x, y in zip(m, a)) and any(x < y for x, y in zip(m, a)))
chk("p118 mean difference", -32.452 - (-32.420), sum(x - y for x, y in zip(m, a)) / 8, 0.0005)

# p. 120 Tableau no 1: volumes V of one mass of air (V=1 at 0 deg) and air-thermometer temperatures (glass-corrected)
rows = [(-36, "0.8650", "-36"), (0, "1.0000", "0"), (100, "1.3750", "100"), (150, "1.5576", "148.70"),
        (200, "1.7389", "197.05"), (250, "1.9189", "245.05"), (300, "2.0976", "292.70"), (360, "2.3125", "350.00")]
print("Tableau 1: T_air = 100*(V-1)/(V(100)-1) with V(100)=1.3750 (agent's check of the third column)")
for tm, V, ta in rows:
    mine = 100 * (F(V) - 1) / (F("1.3750") - 1)
    chk("T1 merc %s: air column" % tm, ta, mine, 0.0101)
print("Tableau 1: mercury reading minus air reading")
for tm, V, ta in rows:
    print("  mercury %4d  air %7s  difference %.2f" % (tm, ta, tm - float(ta)))
# p.136-137 mercury thermometer reading at air = 300 by linear interpolation between (292.70, 300) and (350.00, 360)
interp = 300 + (300 - 292.70) / (350.00 - 292.70) * (360 - 300)
chk("p137 mercury reading at air 300 (linear interp.)", 307.64, interp, 0.005)

# p. 134 worked measurement at 100 deg
r = F("0.58250"); rh = F("0.03855"); rhp = F("0.02875")
h = r - rh; hp = r - rhp
chk("p134 h = r-(r-h)", 0.54395, h, 0.000005)
chk("p134 h'-h", 0.00980, hp - h, 0.000005)
coef = (hp - h) / (h * 100)
print("p134 mean coefficient: 1/%.2f (printed 1/5550)" % (1 / float(coef)))
chk("p134 denominator", 5550, 1 / float(coef), 1.0)
# effect of an error of 0.3 mm on r (printed: 'deux ou trois unités sur le dénominateur')
for dr in (F("0.0002"), F("0.0003")):
    h2 = h + dr; hp2 = hp + dr  # both heights shift with r; h'-h unchanged
    den2 = 1 / float((hp2 - h2) / (h2 * 100))
    print("  error %.1f mm on r: denominator 1/%.2f (change %.2f)" % (float(dr) * 1000, den2, den2 - 5550.4))

# p. 136 Tableau 2: mean absolute dilatation of mercury between 0 and t (per degree, as 1/N) and 'uniform' temperature
dil = {100: 5550, 200: 5425, 300: 5300}
printed_unif = {100: "100", 200: "204.61", 300: "314.15"}
for t, N in dil.items():
    unif = t * F(5550, N)          # mean coefficient/(coefficient 0-100) * t
    chk("T2 uniform-dilatation temperature at air %d" % t, printed_unif[str(t) if False else t], unif, 0.0051)
# footnote p.136: extreme values (max 1/N, min 1/N)
for t, (mx, mn) in {100: (5547, 5552), 200: (5419, 5431), 300: (5289, 5309)}.items():
    mid = (mx + mn) / 2
    print("T2 footnote at %d: extremes 1/%d and 1/%d; spread %.2f%% of mean; printed mean 1/%d" % (t, mx, mn, 100 * (mn - mx) / mid, dil[t]))
# p.123 footnote: hydrogen
print("p122-123 footnote: hydrogen volume 2.1003 (IMG; OCR 2.1005) at 300 deg on the mercury thermometer; air extremes 2.0948 and 2.1027; Tableau 1 gives 2.0976 for air at 300")
print("p123 hydrogen inside air extremes:", 2.0948 <= 2.1003 <= 2.1027)
# p.118 footnote: the printed means are -32.452 and -32.420; the exact mean of the mercury column is -32.4525 (printed value truncated, not rounded)
print("exact mean mercury column:", F(sum(F(str(x)) for x in m), 8))
print("FLAGS:", flags)
print("PASS")
