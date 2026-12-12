# ponytail: modern values for chapter 13, each from one cited table; prints PASS. Run from the book root.
# Table: NIST Special Publication 811 (Guide for the Use of the International System of Units), Appendix B.8 (conversion factors) and
# Appendix B.9 (temperature: K = degC + 273.15). Read 2026-12-12 at nist.gov/pml/special-publication-811. "exact" = printed in bold in B.8.
from fractions import Fraction as F
FT = F("0.3048")                                   # B.8: foot to metre, exact
G = F("9.80665")                                   # B.8: kilogram-force to newton, exact (also standard gravity, m/s2)
KCAL = {"IT": F(4186800, 1000), "th": F(4184000, 1000), "mean": F("4190.02")}   # B.8 kcal_IT and kcal_th exact; kcal (mean) not exact
T0 = F("273.15")                                   # B.9: 0 degC = 273.15 K
kgm = {k: v / G for k, v in KCAL.items()}          # one unit of heat (1 kg water, 1 degree) in kilogram-force metres
assert round(float(kgm["IT"]), 2) == 426.93 and round(float(kgm["th"]), 2) == 426.65 and round(float(kgm["mean"]), 2) == 427.26
# Carnot 1878 note: 1000 / 2,70 = 370,37 kg m per unit of heat (the 370 is H. Carnot's conversion, p. 69 of 1878)
c370 = F(1000) / F("2.70"); assert round(float(c370), 2) == 370.37
dev370 = {k: float(c370 / v - 1) * 100 for k, v in kgm.items()}
assert all(-13.4 < d < -13.0 for d in dev370.values())
# 1/C and the motive power of 1000 units of heat per degree: modern value J/T at 0 degC, in kg m per unit of heat per degree
mod_inv_c = {k: float(v / T0) for k, v in kgm.items()}
assert all(1.560 < v < 1.566 for v in mod_inv_c.values())
cl, ca, cl_re = 1.41, 1.395, 1.3968                # Clapeyron p. 181 (printed), Carnot p. 82 (air, printed), Clapeyron recomputed (clapeyron_checks.py)
dev = {n: {k: (x / v - 1) * 100 for k, v in mod_inv_c.items()} for n, x in (("clapeyron_1.41", cl), ("carnot_1.395", ca), ("clapeyron_recomputed_1.3968", cl_re))}
assert all(-10.5 < d < -9.5 for d in dev["clapeyron_1.41"].values()) and all(-11.0 < d < -10.4 for d in dev["carnot_1.395"].values())
# Clapeyron p. 185, t = 0: 1/C = 1,586 (printed, left column; read on the page image by the S6c agent)
d1586 = {k: (1.586 / v - 1) * 100 for k, v in mod_inv_c.items()}; assert all(1.3 < d < 1.7 for d in d1586.values())
# the coefficient of expansion: 1/0,00375 (Clapeyron p. 187) against 273.15
inv = F(1) / F("0.00375"); assert inv == F(800, 3) and round(float(inv), 2) == 266.67
d_inv = float(inv / T0 - 1) * 100; d_267 = float(F(267) / T0 - 1) * 100
assert -2.5 < d_inv < -2.3 and -2.4 < d_267 < -2.2
# the Cornish duty of Carnot p. 115: 56 million (lb raised one foot) per bushel of 88 lb; the pound cancels, only the foot is converted
duty = F(56_000_000) * FT / 88; assert round(float(duty)) == 193_964
assert round(float(duty) / 1000, 2) == 193.96                       # in units of 1 m3 of water raised 1 m (1000 kg m): Carnot prints 195
assert F(7 * 560) == 3920 and round(float(F(195, 3920)), 4) == 0.0497   # 1/20
assert round(float(duty / 3920), 2) == 49.48                         # kg m per unit of heat from 1 kg of coal, with Carnot's 3920 units
print("1 unit of heat in kgf m (kcal IT, th, mean):", {k: round(float(v), 2) for k, v in kgm.items()})
print("370,37 against modern, per cent:", {k: round(v, 2) for k, v in dev370.items()})
print("modern J/T at 0 degC in kg m per unit of heat per degree:", {k: round(v, 4) for k, v in mod_inv_c.items()})
print("deviation of 1,41 / 1,395 / 1,3968 from modern, per cent:", {n: {k: round(x, 2) for k, x in d.items()} for n, d in dev.items()})
print("1,586 (p. 185, t = 0) against modern, per cent:", {k: round(x, 2) for k, x in d1586.items()})
print("1/0,00375 =", round(float(inv), 2), "; against 273.15:", round(d_inv, 2), "per cent; 267 against 273.15:", round(d_267, 2), "per cent")
print("Cornish duty 56e6 ft lb per 88 lb:", round(float(duty)), "kg m per kg coal; per unit of heat (3920):", round(float(duty / 3920), 2))
print("PASS")
