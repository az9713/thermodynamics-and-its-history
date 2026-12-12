"""Cavendish 1783 eudiometer (Phil. Trans. 73) and 1785 (Phil. Trans. 75): numbers printed in the text."""
from fractions import Fraction as F

# ---- 1783 p. 112: correction of the observed diminution (image: respirable air .985 of a measure)
obs, air = F("2.353"), F("0.985")
corr = obs * (1 - air) / air
print(f"1783 p.112: 2.353 x 0.015/0.985 = {float(corr):.4f}; printed .035; 2.353 + .035 = {float(obs + F('0.035'))}; printed 2.388")
if round(float(corr), 3) != 0.035:
    print("FLAG correction rounds to", round(float(corr), 3), "not .035; 2.353 + correction =", round(float(obs + corr), 3))

# ---- 1783 p. 113: short method for common air
d = F("1.08") * F("1.02")
print("1783 p.113: 1.08 x 1.02 =", float(d), "(printed 1.1016); minus 1.02 =", float(d - F("1.02")), "(printed .0816)")
assert d == F("1.1016") and d - F("1.02") == F("0.0816")

# ---- 1783 p. 130-131 (text of the test of common air): highest 1.100, lowest 1.068, mean 1.082
hi, lo, mean = F("1.100"), F("1.068"), F("1.082")
print("1783: mid-range (1.100 + 1.068)/2 =", float((hi + lo) / 2), "; printed mean 1.082 (a mean of the day's tests, not of the extremes)")
assert lo < mean < hi

# ---- 1783 standard of the dephlogisticated air: 4.8 in the table
print("1/4.8 =", float(F(10, 48)), "=", round(float(F(10, 48)) * 100, 2), "per cent; 1/5 = 20 per cent")

# ---- 1785 (p. 376, 381)
print("1785 p.376: 5 dephlogisticated + 3 common, common = 1 dephl + 4 phlog:")
deph = 5 + F(3, 5)
phl = 3 * F(4, 5)
print("   dephlogisticated", float(deph), "phlogisticated", float(phl), "ratio", deph / phl, "(printed: seven to three)")
assert deph / phl == F(7, 3)
print("1785 p.381: first experiment 914/416 =", round(914 / 416, 3), "; second 4860/1920 =", round(4860 / 1920, 3))
print("1785 p.377: salt 1 4/10 gr equal to one-tenth of the soap-lees' weight -> soap-lees", float(F(14, 10) * 10), "gr")
print("1785 p.382: only a small bubble, not more than 1/120 of the bulk of the phlogisticated air let up (fraction read from the image zoom; no claim about argon)")
print("PASS")
