"""Joule 1850 (Phil. Trans. 140, p. 62) test of the figure 1034 built from Rumford's 1798 numbers. Exact fractions. PASS on last line.
Page 62 read on the image (leaf 86 of philosophicaltra1401roya). Joule's own value on p.62 is 772 (image); the OCR reads '7/2'."""
from fractions import Fraction as F
hp = 33000                      # foot-pounds per minute, Watt, as Joule prints it
t = 150                         # minutes (2 h 30 min)
W = hp * t
print("33000 x 150 =", W, "(printed 4,950,000)"); assert W == 4950000
for lbs, label in ((F("26.58"), "printed total 26.58"), (F("27.00"), "total with the 15.625 water row (agent: 15.625+10.37+1.01=27.005)"),
                   (F("15.625") + F("10.37") + F("1.01"), "exact 15.625+10.37+1.01")):
    print(f"{label}: {W} / ({float(lbs):.4f} x 180) = {float(F(W) / (lbs * 180)):.2f} ft-lb per lb-degree F")
v = F(W) / (F("26.58") * 180)
print("exact fraction for 26.58:", v, "=", float(v), "; Joule prints 1034 (truncated, not rounded to 1035)")
assert int(v) == 1034
print("with two horses at 33000 each (Rumford: two horses were used):", float(2 * v))
print("Joule's own value on p.62: 772; ratio 1034.61/772 =", float(v / 772), "(Joule: the excess is such as might be expected from the unestimated heat)")
print("modern figure 778 is not in the paper; not used.")
# Rumford prints no force of the horses: the 33000 is Watt's figure as used by Joule; the 150 minutes is Rumford's.
print("PASS")
