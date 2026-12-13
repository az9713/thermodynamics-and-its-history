# ponytail: modern values for chapter 14, each from one cited table; prints PASS. Run from the book root.
# Table: NIST Special Publication 811 (Guide for the Use of the International System of Units), Appendix B.8 (conversion factors) and
# Appendix B.9 (temperature: K = degC + 273.15). The constants are the ones that code/ch13/ch13_modern_values.py read at
# nist.gov/pml/special-publication-811 on 2026-12-12 (this file adds none and does not read the table again; it repeats them and asserts them).
# "exact" = printed in bold in B.8. NO modern steam table, no modern speed of sound and no modern heat of vaporisation is used in
# chapter 14: none is in SP 811. A writer who needs one adds it here with its table, its page and its read date, and prints it.
from fractions import Fraction as F
FT = F("0.3048")                                   # B.8: foot to metre, exact
G = F("9.80665")                                   # B.8: kilogram-force to newton, exact (also standard gravity, m/s2)
KCAL = {"IT": F(4186800, 1000), "th": F(4184000, 1000), "mean": F("4190.02")}   # B.8 kcal_IT and kcal_th exact; kcal (mean) not exact
T0 = F("273.15")                                   # B.9: 0 degC = 273.15 K
kgm = {k: v / G for k, v in KCAL.items()}          # one kilocalorie (the unit of heat of 1 kg of water, 1 degree) in kilogram-force metres
assert round(float(kgm["IT"]), 2) == 426.93 and round(float(kgm["th"]), 2) == 426.65 and round(float(kgm["mean"]), 2) == 427.26
# 1/alpha for the modern gas law: alpha = 1/273.15 per degree, so 100 alpha = 0.366098
alpha_modern = 1 / T0
assert round(float(alpha_modern), 7) == 0.0036610 and round(float(100 * alpha_modern), 6) == 0.366099
# Regnault's two coefficients and the inverse of each, against 273.15 (the inverse is the "T of zero" of the book's comparison)
inv = {"0,003665": F(1) / F("0.003665"), "0,003670": F(1) / F("0.003670"), "0,00375 (Gay-Lussac)": F(1) / F("0.00375")}
assert round(float(inv["0,003665"]), 3) == 272.851 and round(float(inv["0,003670"]), 3) == 272.480 and round(float(inv["0,00375 (Gay-Lussac)"]), 2) == 266.67
dev_inv = {k: float(v / T0 - 1) * 100 for k, v in inv.items()}
assert -0.12 < dev_inv["0,003665"] < -0.10 and -0.25 < dev_inv["0,003670"] < -0.23 and -2.4 < dev_inv["0,00375 (Gay-Lussac)"] < -2.3
# Regnault's equivalent, tome 3 (1870), p. 574: E = 436,08 kgf m per unit of heat (print)
E1870 = F("436.08")
devE = {k: float(E1870 / v - 1) * 100 for k, v in kgm.items()}
assert all(2.0 < d < 2.3 for d in devE.values())  # 2.21 (th), 2.14 (IT), 2.06 (mean)
print("1 unit of heat (1 kg water, 1 degree) in kgf m (kcal IT, th, mean):", {k: round(float(v), 2) for k, v in kgm.items()})
print("1/alpha modern = 273.15; Regnault 1/0,003665 = %.3f, 1/0,003670 = %.3f, Gay-Lussac 1/0,00375 = %.2f" % tuple(float(inv[k]) for k in inv))
print("those three against 273.15, per cent:", {k: round(v, 3) for k, v in dev_inv.items()})
print("436,08 (1870) against the modern kgf m per unit of heat, per cent:", {k: round(v, 2) for k, v in devE.items()})
print("PASS")
