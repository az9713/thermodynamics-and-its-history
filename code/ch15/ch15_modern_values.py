# ponytail: modern values for chapter 15, each from one cited table; prints PASS. Run from the book root.
# Table: NIST Special Publication 811 (Guide for the Use of the International System of Units), Appendix B.8 (conversion factors).
# The constants are the ones that code/ch14/ch14_modern_values.py repeats (read at nist.gov/pml/special-publication-811 on 2026-12-12);
# this file adds none and does not read the table again. "exact" = printed in bold in B.8.
# Chapter 15 compares the equivalent of heat of Mayer (1842, 1845), Joule (1843 to 1878), Holtzmann (1845) and Helmholtz (1847).
# Joule prints foot-pound-force per pound per degree Fahrenheit; the others print kilogram-force metre per kilogram per degree Celsius.
# The one conversion factor between the two is 0.3048 x 1.8 = 0.54864 (foot to metre exact; 1 degC interval = 1.8 degF interval exact).
# NO modern steam table, no modern specific heat of air and no modern ratio of specific heats is used in chapter 15: none is in SP 811.
from fractions import Fraction as F
FT = F("0.3048")                                   # B.8: foot to metre, exact
G = F("9.80665")                                   # B.8: kilogram-force to newton, exact
KCAL = {"IT": F(4186800, 1000), "th": F(4184000, 1000), "mean": F("4190.02")}   # B.8 kcal_IT and kcal_th exact; kcal (mean) not exact
kgm = {k: v / G for k, v in KCAL.items()}          # 1 kilocalorie in kilogram-force metres
assert round(float(kgm["IT"]), 3) == 426.935 and round(float(kgm["th"]), 2) == 426.65 and round(float(kgm["mean"]), 2) == 427.26
# Joule's unit: foot-pound per pound of water per degree Fahrenheit. In kg-force m per kg per degC the number is multiplied by FACTOR:
# (1 ft)(1 lb weight / 1 lb mass) / (1 degF) = 0.3048 m x 1 kgf/kg / (1/1.8 degC)  ->  0.3048 x 1.8 kgf m per kg per degC per unit.
FACTOR = FT * F(18, 10)
assert FACTOR == F("0.54864")
conv = lambda joule_number: F(joule_number) * FACTOR
assert round(float(conv(838)), 2) == 459.76 and round(float(conv(798)), 2) == 437.81
assert round(float(conv("772.55")), 2) == 423.85 and round(float(conv("772.692")), 2) == 423.93 and round(float(conv(772)), 2) == 423.55
# modern value in Joule's unit: 426.935 / 0.54864 = 778.17 ft lbf per lb per degF (kcal_IT)
modern_joule_unit = {k: v / FACTOR for k, v in kgm.items()}
assert round(float(modern_joule_unit["IT"]), 2) == 778.17
# deviations of the printed values from the modern one (kcal_IT): [comparison by this book]
dev = lambda x, ref: float(F(x) / ref - 1) * 100
devs = {
    "Mayer 1845, 367": dev(367, kgm["IT"]),
    "Mayer 1842, 365": dev(365, kgm["IT"]),
    "Holtzmann 1845, 374": dev(374, kgm["IT"]),
    "Helmholtz/Joule 1843, 838 as 459.76": dev(conv(838), kgm["IT"]),
    "Joule 1850, 772.692 as 423.93": dev(conv("772.692"), kgm["IT"]),
    "Joule 1850, 773.762 (series 2, mercury, in air; x 0.998775 = 772.814) as 424.52": dev(conv("773.762"), kgm["IT"]),
    "Joule 1878, 772.55 as 423.85": dev(conv("772.55"), kgm["IT"]),
    "Regnault 1870, 436.08": dev("436.08", kgm["IT"]),
}
assert -14.05 < devs["Mayer 1845, 367"] < -14.03 and -14.52 < devs["Mayer 1842, 365"] < -14.50
assert -12.41 < devs["Holtzmann 1845, 374"] < -12.39 and 7.68 < devs["Helmholtz/Joule 1843, 838 as 459.76"] < 7.70
assert -0.71 < devs["Joule 1850, 772.692 as 423.93"] < -0.70 and -0.73 < devs["Joule 1878, 772.55 as 423.85"] < -0.71
assert 2.13 < devs["Regnault 1870, 436.08"] < 2.15
print("1 unit of heat (1 kg water, 1 degC) in kgf m (kcal IT, th, mean):", {k: round(float(v), 3) for k, v in kgm.items()})
print("factor ft lbf per lb per degF -> kgf m per kg per degC:", float(FACTOR))
print("modern value in Joule's unit (kcal IT): %.2f ft lbf per lb per degF" % float(modern_joule_unit["IT"]))
for k, v in devs.items():
    print("%s against %.3f: %+.2f per cent" % (k, float(kgm["IT"]), v))
print("PASS")
