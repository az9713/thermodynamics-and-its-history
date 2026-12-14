"""Checks of Waterston's printed numbers (Phil. Trans. A vol. 183, 1892 print). Prints PASS last.
Page numbers are the printed pages; IMG = read on the page image, OCR = from the OCR text only."""
from fractions import Fraction as F
from math import sqrt

# p. 21 (IMG): A = 1/2 D^3 sqrt(v^2/3), w = sqrt(v^2/3), c = 1/2, n = (2/g) w^2 c D^3
# w^2 = v^2/3, so n = (2/g)(v^2/3)(1/2) D^3 = v^2 D^3 / (3 g)  -> v^2 D^3 = 3 g n (printed)
v2 = F(1)  # symbolic: take v^2 = 1, D^3 = 1, g = 1
w2 = v2 / 3
n = F(2) * w2 * F(1, 2)
assert n == F(1, 3) and v2 == 3 * n  # v^2 D^3 = 3 g n
# modern kinetic result p = (1/3) rho <v^2>: with p = n (weight per area), rho = D^3 w_mass/g -> v^2 D^3 = 3 g n. Agrees.

# p. 29 (IMG): the impact factor halves, A = g n / v instead of g n / 2v, and v^2 D^3 = 3 g n becomes 6 g n.
# This makes v^2 twice the p. 21 value. Test against the modern value.
R, T, M = 8.314462618, 273.15, 0.0289647          # SI; air, 0 C (NO: modern constants, not in the paper)
v_modern_fts = sqrt(3 * R * T / M) / 0.3048          # rms speed in ft/s
v_waterston = 2244                                    # p. 29 (IMG): 2244 feet per second
ratio = v_waterston / v_modern_fts
print("modern rms speed of air at 0 C: %.0f ft/s; Waterston 2244 ft/s; ratio %.3f (sqrt 2 = %.3f)" % (v_modern_fts, ratio, sqrt(2)))
assert abs(ratio - sqrt(2)) < 0.01

# p. 35 (OCR): v^2/g = 156,593 ft = H, "nearly 30 miles"
print("156593 ft in miles: %.2f" % (156593 / 5280))
assert round(156593 / 5280) == 30
print("implied g from 2244^2/156593: %.3f ft/s^2" % (2244 ** 2 / 156593))

# p. 41 (OCR): velocity of sound = v/2 = 1122 ft/s at 0 C
assert 2244 // 2 == 1122

# p. 11 (IMG): 480 cubic inches lose one inch per degree; zero at 480 deg below freezing = -448 F
assert 32 - 480 == -448

# Appendix II (IMG, p. 79): absolute zero 491 deg below the zero of Fahrenheit; modern 459.67
print("absolute zero printed 491 F below zero F; modern 459.67 F; difference %.2f" % (491 - 459.67))

# p. 25 (OCR): 14722 lb x 144 = 2120 lb; x 10,332 ft = 21,904,000 ft-lb; /521 = 42,043; /62.5 = 673
assert abs(14.722 * 144 - 2120) < 1  # OCR drops the decimal point: 14.722 lb per square inch
print("14.722*144 = %.1f" % (14.722 * 144))
print("2120 x 10332 = %d (printed 21,904,000)" % (2120 * 10332))
assert abs(2120 * 10332 - 21904000) < 1000
print("21,904,000 / 42,043 = %.2f; 42,043 / 62.5 = %.1f (printed 673)" % (21904000 / 42043, 42043 / 62.5))
assert abs(42043 / 62.5 - 673) < 1
# 1858 (Phil. Mag. 16, p. 491, OCR): Waterston says the manuscript has the velocity of sound of a fall through three-fourths of a uniform atmosphere.
# Manuscript after p. 29: v^2 = 6 g H (H = n / D^3, one uniform atmosphere); sound speed = v/2 (p. 41, OCR).
H = F(1)
c2 = F(6) * H / 4               # (v/2)^2 = 6 g H / 4, in units of g
assert c2 == F(3, 2)             # 1.5 g H
assert c2 == 2 * F(3, 4) * H     # v^2 = 2 g h with h = (3/4) H: the fall through three-fourths of H
H_ft = 156593 / 6                # p. 35 (OCR): v^2/g = 156,593 ft = 6 H
g = 2244 ** 2 / 156593
print("c^2 from 3/4 H fall: %.0f; 1122^2 = %d" % (2 * g * 0.75 * H_ft, 1122 ** 2))
assert abs(2 * g * 0.75 * H_ft - 1122 ** 2) < 1
print("PASS")
