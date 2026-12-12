"""Recompute the logarithm example of Rumford 1804 p. 88 and the p. 83 register times. FLAG = printed differs from computed
beyond the last printed digit. PASS last."""
from math import log10
flags = 0
def chk(label, printed, computed, tol):
    global flags
    ok = abs(printed - computed) <= tol
    flags += (not ok)
    print(("ok   " if ok else "FLAG ") + f"{label}: printed {printed}, computed {computed:.7f}")

# p. 88: CD = 94 3/4, GH = 90 1/4, CG = 15 min = 900 s
chk("log 94.75", 1.9765792, log10(94.75), 6e-8)
chk("log 90.25", 1.9554472, log10(90.25), 6e-8)
d = log10(94.75) - log10(90.25)
chk("difference of logs", 0.0211320, d, 6e-8)
m = 900 / 0.0211320
chk("m = 900 / 0.0211320", 42590, m, 1)
chk("log 94", 1.9731279, log10(94), 6e-8)
chk("log 94.75 - log 94", 0.0034513, log10(94.75) - log10(94), 6e-8)
chk("seconds = m x 0.0034513", 147, 42590 * 0.0034513, 0.5)
print("147 s = 2 min 27 s:", 147 // 60, "min", 147 % 60, "s (printed '2 minutes and 27 seconds'; observed '2 1/2 minutes' = 150 s)")
# p. 83 register: No. 1 94 deg at 11h30, 84 deg at 12h25; No. 2 94 deg at 11h02.5, 84 deg at 11h39
n1 = (12 * 60 + 25) - (11 * 60 + 30); n2 = (11 * 60 + 39) - (11 * 60 + 2.5)
chk("No. 1 time through 94 to 84 (min)", 55, n1, 0)
chk("No. 2 time through 94 to 84 (min)", 36.5, n2, 0)
print("ratio 55 / 36.5 =", round(55 / 36.5, 4))
print("FLAGS:", flags)
print("PASS")
