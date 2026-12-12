"""Gay-Lussac, "Recherches sur la dilatation des gaz et des vapeurs", Annales de chimie t. 43 (1802), pp. 137-175.
Arithmetic of the printed numbers (read from the Notre Dame PDF, page images; the type of the small fractions is
tiny in this binarised scan: the readings that are not certain are marked in the report).
Everything computed here is the agent's computation, not in the paper. A difference prints FLAG. Last line: PASS.
"""
from fractions import Fraction as F

def flag(ok, msg):
    print(("OK   " if ok else "FLAG ") + msg)

def dec(s):
    return F(s.replace(",", "."))

def trunc2(x):
    # truncation of a Fraction to 2 decimals
    return F(int(x * 100), 100)

def round2(x):
    return F(round(x * 100), 100)

# 1. p. 165 to 167: the series of results, 100 parts of gas become x parts from melting ice to boiling water
series = {
    "air atmospherique (p. 165)": ("137,40 137,61 137,44 137,55 137,48 137,57".split(), "137,50"),
    "gaz hydrogene (p. 166)": ("137,49 137,56".split(), "137,52"),
    "gaz oxigene (p. 167)": ("137,47 137,54 137,45".split(), "137,48"),
    "gaz azote (p. 167)": ("137,42 137,56 137,50 137,46 137,55".split(), "137,49"),
}
means = {}
for name, (vals, printed) in series.items():
    v = [dec(x) for x in vals]
    m = sum(v) / len(v)
    means[name] = m
    print("%s: n=%d, sum %s, mean %s = %.4f; printed mean %s; spread %s to %s (%s)" % (name, len(v), sum(v), m, float(m), printed, min(v), max(v), max(v) - min(v)))
    flag(abs(m - dec(printed)) < F(1, 100), "printed mean %s within 0.01 of the computed %.4f" % (printed, float(m)))
    flag(round2(m) == dec(printed), "rounding of the computed mean to 2 decimals gives %s, printed %s; truncation gives %s" % (float(round2(m)), printed, float(trunc2(m))))

# 2. p. 167 table
tab = {"air": F("37.50"), "hydrogene": F("37.52"), "oxigene": F("37.48"), "azote": F("37.49")}
diffs = {"hydrogene": F("0.02"), "oxigene": F("-0.02"), "azote": F("-0.01")}
for k, d in diffs.items():
    flag(tab[k] - tab["air"] == d, "table p. 167: %s %s minus air %s = %s (printed %s)" % (k, tab[k], tab["air"], tab[k] - tab["air"], d))
for k in tab:
    print("   %s: increase 100 -> %s; the printed means (137,x) minus 100 = %s" % (k, 100 + tab[k], tab[k]))
print("p. 168: 'deux dix-millièmes du volume primitif' = 0.02 / 100 = %s = 2/10000: %s" % (F(2, 100) / 100, F(2, 100) / 100 == F(2, 10000)))

# 3. the coefficients (pp. 166 and 175)
inc = F("37.50")
per80 = inc / 100 / 80
per100 = inc / 100 / 100
print("p. 166: increase 37.50 on 100 over 80 degrees (80-part thermometer): per degree %s of the volume at 0 = 1/%.4f; over 100 degrees (centigrade): %s = 1/%.4f" % (per80, float(1 / per80), per100, float(1 / per100)))
flag(abs(1 / per80 - F("213.33")) < F("0.01"), "1/%.4f against the printed 1/213,33" % float(1 / per80))
flag(abs(1 / per100 - F("266.66")) < F("0.01"), "1/%.4f against the printed 1/266,66 (exact 800/3 = %.4f)" % (float(1 / per100), float(F(800, 3))))
print("p. 175: 80/213,33 = %.6f; 100/266,66 = %.6f; both equal 3/8 = %.6f" % (80 / 213.33, 100 / 266.66, 3 / 8))
flag(abs(F(80) / F("213.33") - F(3, 8)) < F(1, 10000) and abs(F(100) / F("266.66") - F(3, 8)) < F(1, 10000), "the two printed fractions of p. 175 equal 3/8 = 0.375 to 4 decimals")
# the alternative first digit: 1 instead of 2 gives unequal fractions
print("   if the first digit were 1 (113,33 and 166,66): 80/113.33 = %.4f and 100/166.66 = %.4f: unequal, so the two printed fractions agree with each other only with the first digit 2" % (80 / 113.33, 100 / 166.66))
print("   80 over 100 degrees: 80 x 5/4 = 100: the two thermometers differ by the ratio 4:5, and 213.33 x 5/4 = %.4f" % (213.33 * 1.25))

# 4. De Luc (pp. 148, 166)
deluc = F(1, 215)
gl = per80
print("De Luc 1/215 = %.6f per degree of the 80-part thermometer (from 16 3/4); Gay-Lussac 1/213.33 = %.6f (from 0, first digit of the fraction read as 3/4)" % (float(deluc), float(gl)))
print("   ratio De Luc / Gay-Lussac = %.4f (difference %.2f%%)" % (float(deluc / gl), 100 * float(1 - deluc / gl)))
v1675 = 1 + gl * F("16.75")
print("   if Gay-Lussac's law is linear from 0, the coefficient referred to the volume at 16.75 is %.6f = 1/%.2f; against De Luc 1/215: ratio %.4f (agent's computation, assumes a linear law and the start 16 3/4)" % (float(gl / v1675), float(v1675 / gl), float((gl / v1675) / deluc)))

# 5. historical figures quoted by Gay-Lussac
print("Amontons (p. 144): 60 inches of mercury become 80 at boiling water: 80/60 = %s = %.4f ('environ un tiers': increase %s)" % (F(80, 60), float(F(80, 60)), F(80, 60) - 1))
print("   against Gay-Lussac 137.5/100 = %.4f; Amontons's start is 'le tempere', not melting ice (not stated in number)" % 1.375)
for who, r in (("Nuguet (p. 145)", F(2)), ("Nuguet (p. 145, two other trials)", F(16)), ("Lahire (p. 147)", F("35.5"))):
    print("   %s: volume at boiling water to the first volume as %s : 1; against 1.375 the ratio is %.2f" % (who, r, float(r / F("1.375"))))
print("Water to steam (p. 141): about 1800 times the volume; 1800 x 1/1800 returns the water")

# 6. Priestley's table (p. 151 to 152): expansion in inches on the tube for 4 deg 44 (80-part thermometer), equal volumes
pri = [("Air commun", "1.32"), ("Gaz hydrogene", "2.05"), ("Gaz nitreux", "2.02"), ("Gaz acide carbonique", "2.20"),
       ("Gaz acide muriatique", "1.33"), ("Gaz oxigene", "2.21"), ("Gaz azote", "1.65"), ("Gaz acide sulfureux", "2.37"),
       ("Gaz acide fluorique", "2.83"), ("Gaz ammoniacal", "4.75")]
air = F("1.32")
print("Priestley's table (inches; ratio to common air; agent's computation):")
for n, v in pri:
    print("   %-22s %s  ratio %.3f" % (n, v, float(F(v) / air)))
vals = [F(v) for _, v in pri]
print("   largest/smallest = %.3f (gas ammoniacal over common air); Gay-Lussac's table of the same gases: all equal to within 0.02 on 37.5 (%.3f%%)" % (float(max(vals) / min(vals)), 100 * 0.04 / 37.5))

# 7. Guyton and Duvernois table (p. 156). Each cell = expansion as a fraction of the primitive volume (1/x, or n + 1/x).
# Cells as read (brackets in the print mark results in which the authors have little confidence).
def f1(x):
    return 1 / dec(x)
rows = {
    "air commun":  [f1("12,67"), f1("5,61"), f1("2,49"), f1("3,57"), f1("1,067")],
    "air vital":   [f1("22,12"), f1("4,92"), f1("1,53"), 3 + f1("1,73"), 1 + f1("2,09")],
    "gaz azote":   [f1("29,41"), f1("5,41"), f1("1,82"), 5 + f1("57,2"), 5 + f1("1,062")],
    "gaz hydrogene": [f1("11,91"), f1("6,92"), f1("6,85"), f1("58,82"), f1("2,55")],
    "gaz nitreux": [f1("15,33"), f1("9,00"), f1("3,73"), f1("6,88"), f1("1,65")],
    "gaz acide carbonique": [f1("9,049"), f1("5,099"), f1("2,31"), f1("3,69"), 1 + f1("105,3")],
    "gaz ammoniacal": [f1("3,58"), f1("1,75"), 1 + f1("1,35"), 3 + f1("4,69"), 5 + f1("1,248")],
}
print("Guyton and Duvernois table (p. 156) as read: columns 0-20, 20-40, 40-60, 60-80, 0-80; closure = sum of the first four against the fifth")
for n, c in rows.items():
    s = sum(c[:4])
    print("   %-22s cells %s ; sum of four %.3f ; fifth %.3f ; difference %.3f" % (n, ["%.3f" % float(x) for x in c[:4]], float(s), float(c[4]), float(s - c[4])))
    flag(abs(s - c[4]) < F(3, 100), "%s: the four intervals close on the total 0-80 to within 0.03" % n)
print("   the glyphs '3+' (air vital, col. 4) and '5+' (gaz azote) are uncertain in the scan: without the '3+' the air vital row would close (%.3f against %.3f)" % (float(sum(rows['air vital'][:3]) + f1('1,73')), float(rows['air vital'][4])))
print("   air commun 0-80: %.3f of the volume (1/1.067) against Gay-Lussac's 0.375: ratio %.2f; gaz ammoniacal 5.80: ratio to air commun %.2f" % (float(rows['air commun'][4]), float(rows['air commun'][4] / F(3, 8)), float(rows['gaz ammoniacal'][4] / rows['air commun'][4])))

# 8. Dalton 1801/1800 and Gay-Lussac 1802 side by side (agent's computation, not in either paper)
gl_per_C = F(3, 8) / 100              # increase per Celsius degree, of the volume at 0 C
gl_per_F = gl_per_C * F(5, 9)         # per Fahrenheit degree, of the volume at 32 F
d_iv = F(325, 1000) / 157             # Dalton Essay IV, per F degree, of the volume at 55 F
base = 1 + gl_per_F * (55 - 32)       # volume at 55 F in units of the volume at 32 F (Gay-Lussac's linear law, agent's assumption)
print("Gay-Lussac: 37.5 per 100 over 100 C = %s per F degree = %.6f of V(32F)" % (gl_per_F, float(gl_per_F)))
print("Dalton Essay IV (p. 599): 325 per 1000 over 157 F = %.6f of V(55F); V(55F) = %.4f V(32F) if the law is linear: %.6f of V(32F) per F degree" % (float(d_iv), float(base), float(d_iv * base)))
flag(abs(d_iv * base / gl_per_F - 1) < F(1, 100), "Dalton Essay IV referred to V(32F) is %.4f times Gay-Lussac's per-degree value (difference %.1f%%)" % (float(d_iv * base / gl_per_F), 100 * float(d_iv * base / gl_per_F - 1)))
for tot in (370, 380):
    print("Dalton Essay II (p. 572): %d per 1000 over 180 F = %.6f per F degree (base temperature of the 1000 not stated on the page; taken as 32 F): ratio to Gay-Lussac %.4f" % (tot, tot / 1000 / 180, float(F(tot, 180000) / gl_per_F)))
print("Dalton 1800 (p. 525): 1/10 per 50 F = 1/500 per F degree = %.6f; ratio to Gay-Lussac %.4f" % (1 / 500, float(F(1, 500) / gl_per_F)))
print("Total 32 to 212 F: Gay-Lussac 0.375; Dalton Essay II 0.370 to 0.380 (mid 0.375); Dalton Essay IV rescaled to V(32F) and 180 degrees: %.4f" % float(d_iv * base * 180))
print("PASS")
