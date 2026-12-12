"""Cavendish 1784 (Phil. Trans. 74), p. 127 table, and the water ratios.
Printed values read on the page image (jstor-106582, pdf index 9).
Manuscript values read on Harcourt 1840 lithograph, MS p. 119 (leaf n102)."""
from fractions import Fraction as F

# printed p. 127: inflammable, diminution, remaining, test (1st method), standard
printed = [
    ("1.241", "0.686", "1.555", "0.055", "0"),
    ("1.055", "0.642", "1.413", "0.063", "0"),
    ("0.706", "0.647", "1.059", "0.066", "0"),
    ("0.423", "0.612", "0.811", "0.097", "0.03"),
    ("0.331", "0.476", "0.855", "0.339", "0.27"),
    ("0.206", "0.294", "0.912", "0.048", "0.58"),   # print reads ,048
]
for i, (inf, dim, rem, test, std) in enumerate(printed, 1):
    inf, dim, rem, test, std = map(F, (inf, dim, rem, test, std))
    calc = 1 + inf - dim
    print(f"row {i}: 1 + {float(inf)} - {float(dim)} = {float(calc)}; printed {float(rem)}",
          "ok" if calc == rem else "FLAG remaining differs")
    fit = test - F("0.067")          # empirical fit, rows 4 and 5 and MS row 6
    ok = abs(max(fit, 0) - std) <= F("0.011")
    print(f"   standard printed {float(std)}; test - 0.067 = {float(fit):.3f}",
          "ok" if ok else "FLAG standard not on the line test - 0.067")

# row 6 with the manuscript value .648 instead of the printed .048
t = F("0.648")
print("row 6 with MS test .648: test - 0.067 =", float(t - F("0.067")), "printed standard .58")
assert abs((t - F("0.067")) - F("0.58")) <= F("0.011")

# manuscript columns (MS p. 119): globe holds 24705 grains
glob = 24421 + 284
assert glob == 24705
ms = [(13680, 11025, 7564), (4220, 20485, 6014)]
for inf, com, ab in ms:
    print(f"MS: inf {inf}/{com} = {inf/com:.4f}; abs {ab}/{com} = {ab/com:.4f}")
print("MS: 13680/24705 =", round(13680 / 24705, 4))
assert round(13680 / 11025, 3) == 1.241 and round(7564 / 11025, 3) == 0.686
assert round(4220 / 20485, 3) == 0.206 and round(6014 / 20485, 3) == 0.294

# p. 128: 423 of inflammable air to 1000 of common air; remaining .811
inf, dim = F(423, 1000), F(612, 1000)
print("remaining 1 + .423 - .612 =", float(1 + inf - dim), "(printed .811, 'very little more than four-fifths')")
print("four-fifths = 0.8; .811 - .8 =", float(F(811, 1000) - F(4, 5)))
# ratios of the two airs (derived, not printed as a ratio)
r1 = inf / F(5, 24)       # with 1/4.8 = 0.208333 of the common air taken as the dephlogisticated part
r2 = inf / (dim - inf)    # volume of inflammable air to volume of common air condensed
print(f"ratio A (inflammable / 0.2083 of common) = {float(r1):.3f}")
print(f"ratio B (.423 / (.612 - .423)) = {float(r2):.3f}")
assert round(float(r1), 2) == 2.03 and round(float(r2), 3) == 2.238
print("1/4.8 =", float(F(10, 48)), "per cent", float(F(10, 48)) * 100, "; 1/5 =", 0.2)

# 1/17 residue: 16/17 turned into water
print("16/17 =", float(F(16, 17)), "; 1/17 =", float(F(1, 17)))
# 1/30 residue and standard 4.8
print("5 x 29/30 =", float(5 * F(29, 30)), "printed 4.8", "FLAG 4.833 against 4.8" if 5 * F(29, 30) != F("4.8") else "")
print("119/37 =", float(F(119, 37)), "(text: about three times) FLAG 3.2" if abs(F(119, 37) - 3) > F(1, 10) else "")
print("PASS")
