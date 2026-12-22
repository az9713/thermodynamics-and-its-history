"""Recomputes the numbers of the eight Chapter 32 worked solutions. Standard library only. Ends with PASS."""

from math import log, sqrt


def near(value, printed):
    """The value agrees with the printed number to half a unit of its last digit."""
    digits = len(printed.split(".")[1]) if "." in printed else 0
    assert abs(value - float(printed)) <= 0.5 * 10 ** -digits * (1 + 1e-9), (value, printed)


# 32.1 shrinkage term
dv = 0.00056 / 1.20 * 1000                                  # cm^3
near(dv, "0.47")
assert abs(1836.52 / dv - 3900) < 50
near(0.437 * 0.00122, "0.00053")
near(100 * 0.56 / 2.31, "24")
near(0.03 * 1.20e-3 * dv * 1000, "0.017")                   # mg, as (32.4) of the text

# 32.2 split molecules: two routes to the share of atoms
xi = 2.3102 / 2.2990 - 1
near(xi, "0.0049")
assert abs(1 / xi - 205) < 1
near(2 * xi / (1 + xi), "0.0097")

# 32.3 Cavendish
D = 1 + 120 * 0.00487
near(D, "1.58")
near(D * 14.003, "22.2")
D19 = 19.9 / 14.003
near(D19, "1.421")
near(0.00487 / (D19 - 1), "0.0116")
near(100 / 120, "0.83")

# 32.4 pipes
M_N, M_x, a0, W = 28.01, 39.9, 0.01156, 2.2990
e = sqrt(M_N / M_x) - 1
near(e, "-0.162")
for excess, ratio, f in ((0.0026, "1.236", "0.27"), (0.0035, "1.318", "0.18")):
    a = a0 + excess / (W * (D19 - 1))
    q = (a / (1 - a)) / (a0 / (1 - a0))
    near(q, ratio)
    near(q ** (1 / e), f)
a = a0 + 0.0026 / (W * (D19 - 1))
near(a - a0, "0.0027")
near(a, "0.0142")
near(log(1.23567) / e, "-1.31")

# 32.5 ratios
for g, beta, x in ((1.408, "0.612", "0.95"), (1.61, "0.915", "0.139"),
                   (1.644, "0.966", "0.053"), (1.659, "0.989", "0.017")):
    near(1.5 * (g - 1), beta)
    share = (5 - 3 * g) / (2 * g - 2)
    near(share, x)
    near(1 + 1 / (1.5 + share), f"{g:.3f}")                  # back from the share to the ratio

# 32.6 three atoms
w = (21 - 19.9) / 7
near(w, "0.157")
cv = w * 2.5 + (1 - w) * 3
near(cv, "2.92")
near(1 + 1 / cv, "1.342")
assert 1 + 1 / cv < 1.61 and 1.4 < 1.61

# 32.7 small sample
gamma = lambda air: 1.408 * (30 / air) ** 2 * 22.47 / 14.479
near(gamma(34.33), "1.669")
mean = (34.17 + 34.30 + 34.57) / 3
near(mean, "34.35")
near(gamma(mean), "1.667")
near(2.139 * 0.2 / 29.57, "0.0145")

# 32.8 low pressure
N0 = 28.005 * (1 - 0.00056) / (1 - 0.00094)
N1 = 28.005 * (1 - 0.00030) / (1 - 0.00076)
near(N0, "28.016")
near(N1, "28.018")
near(N0 / 2, "14.008")
near(N1 / 2, "14.009")
near((N1 - N0) / 2, "0.001")
near(14.05 - N1 / 2, "0.04")
assert 35 < (14.05 - N1 / 2) / ((N1 - N0) / 2) < 40
near(28.005 / 2, "14.0025")
near(N0 / 2 - 28.005 / 2, "0.005")
near(14.05 - N0 / 2, "0.042")
assert 7.5 < (14.05 - N0 / 2) / (N0 / 2 - 28.005 / 2) < 8.5     # "about eight times"

print("Chapter 32 solutions: PASS")
