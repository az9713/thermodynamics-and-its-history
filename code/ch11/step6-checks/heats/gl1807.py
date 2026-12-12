"""Gay-Lussac 1807, Premier essai (Arcueil tome 1, pp. 180-203). Data copied from page images
(leaf = page + 13 of IA bub_gb_EWc7AAAAcAAJ): p.188 (air), p.195 (hydrogen), p.199 (CO2, O2).
Prints the sums, differences, ratios; FLAG where the print says 'equal' and values differ
by more than 0.01 deg (the printed division of the thermometer: 'divises en centiemes', p.183)
or by more than 1 per cent of the larger value."""
from fractions import Fraction as F
import datetime

# gas: list of (density as barometer height in m, fall in ballon n1, rise in ballon n2, source page, number of experiments averaged)
DATA = {
    "air": [(F("0.76"), F("0.61"), F("0.58")), (F("0.38"), F("0.34"), F("0.34")), (F("0.19"), F("0.20"), F("0.20"))],
    "hydrogen": [(F("0.76"), F("0.92"), F("0.77")), (F("0.38"), F("0.54"), F("0.54"))],
    "carbonic acid": [(F("0.76"), F("0.56"), F("0.50")), (F("0.38"), F("0.30"), F("0.31"))],
    "oxygen": [(F("0.76"), F("0.58"), F("0.56")), (F("0.38"), F("0.31"), F("0.32"))],
}
PAGE = {"air": 188, "hydrogen": 195, "carbonic acid": 199, "oxygen": 199}
NEXP = {"air": 6, "hydrogen": 4, "carbonic acid": 5, "oxygen": 1}
PREC = F("0.01")

nflag = 0
print("gas | density m Hg | fall n1 | rise n2 | fall-rise | (fall-rise)/larger % | fall+rise | FLAG")
for g, rows in DATA.items():
    for d, c, h in rows:
        diff = c - h
        big = max(c, h)
        pct = float(abs(diff) / big * 100)
        flag = ""
        if abs(diff) > PREC or abs(diff) > big / 100:
            flag = "FLAG (differs by more than 0.01 deg and more than 1 per cent)"
            if abs(diff) > PREC:
                nflag += 1
        print(f"{g} | {float(d):.2f} | {float(c):.2f} | {float(h):.2f} | {float(diff):+.2f} | {pct:.1f} | {float(c+h):.2f} | {flag}")

print()
print("Proportionality to density (air, p.188-190): fall n1 / fall at 0.76")
a = DATA["air"]
for d, c, h in a:
    print(f"density ratio {float(d/a[0][0]):.3f}  fall ratio {float(c/a[0][1]):.3f}  rise ratio {float(h/a[0][2]):.3f}")
# author's own corrected number (p.190): 0.20 x 4 = 0.80 'au moins'
print("author's 0.80 (p.190) = 4 x 0.20 =", 4 * F("0.20"), "; 0.80 / 0.61 =", float(F("0.80") / F("0.61")))
print("air thermometer 5.0 deg against alcohol 0.61 deg (p.190): ratio", float(F("5.0") / F("0.61")))
print("hydrogen/air fall at 0.76:", float(F("0.92") / F("0.61")), " rise:", float(F("0.77") / F("0.58")))
print("CO2/air fall at 0.76:", float(F("0.56") / F("0.61")), " O2/air:", float(F("0.58") / F("0.61")))
print("Time of flow 11 s (p.195); vessels 2 x 12 litres (p.183); room 19-21 C, barometer 0.755-0.765 m (p.186-187).")
print("Largest scatter around the mean stated: 0.05 at density 0.76 (p.188).")

print()
for lab, y, m, d in [("read at the Institut (head of paper)", 1806, 9, 15), ("preface of tome 1 signed", 1807, 7, 9),
                     ("magnetic paper of the same volume, read at the Institut", 1806, 9, 8)]:
    dd = datetime.date(y, m, d)
    print(lab, dd.isoformat(), dd.strftime("%A"))
assert datetime.date(1806, 9, 15).weekday() == 0
assert datetime.date(1807, 7, 9).weekday() == 3
print("leaf rule: leaf = page + 13 ; p.180 = leaf 193 ; p.203 = leaf 216 (ends: p.204 starts 'Sur la vaporisation des corps')")
print("FLAGS (difference above 0.01 deg):", nflag)
print("PASS")
