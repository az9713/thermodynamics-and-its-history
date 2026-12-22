"""Recompute the numbers and formula checks of the Einstein source report (Chapter 35).

Inputs are the values as printed in Ann. d. Phys. 14 (1904), pp. 359-362.
Standard library only. Last line: PASS (exit 0) or FAIL (exit 1).
"""
import math

R, N, C_SB = 8.31e7, 6.4e23, 7.06e-15          # p. 359, p. 359, p. 361
KAPPA_PRINTED, LAM_V, LAM_EXP = 6.5e-17, 0.42, 0.293  # p. 359, p. 361, p. 362

failed = []


def check(name, got, want, rel):
    ok = abs(got - want) <= rel * abs(want)
    print(f"{'ok ' if ok else 'BAD'} {name}: got {got:.6g}, want {want:.6g}")
    if not ok:
        failed.append(name)


def integral(f, a, b, n=20000):
    """Simpson rule, n even."""
    h = (b - a) / n
    s = f(a) + f(b)
    s += 4 * sum(f(a + i * h) for i in range(1, n, 2))
    s += 2 * sum(f(a + i * h) for i in range(2, n, 2))
    return s * h / 3


# --- 1904, printed numbers ---------------------------------------------------
kappa = R / (2 * N)
check("kappa = R/2N agrees with 6.5e-17", kappa, KAPPA_PRINTED, 0.002)
for label, k in (("printed kappa", KAPPA_PRINTED), ("unrounded kappa", kappa)):
    check(f"2(kappa/c)^(1/3), {label}", 2 * (k / C_SB) ** (1 / 3), LAM_V, 0.005)
check("ratio 0.42/0.293", LAM_V / LAM_EXP, 1.43, 0.005)
# modern, not from the source
check("1904 kappa / modern k/2 (about 6 % low)", KAPPA_PRINTED / (1.380649e-16 / 2), 0.94, 0.005)

# --- 1904 fluctuation identity <eps^2> = 2 kappa T^2 dE/dT -------------------
# test density of states omega(E) = E^a; units with kappa = 0.5 (so 2 kappa = k = 1)
K, A = 0.5, 3.0


def moment(T, n):
    return integral(lambda e: e ** (A + n) * math.exp(-e / (2 * K * T)), 0.0, 60.0 * T)


def mean(T):
    return moment(T, 1) / moment(T, 0)


T, d = 1.7, 1e-4
var = moment(T, 2) / moment(T, 0) - mean(T) ** 2
check("fluctuation identity", var, 2 * K * T * T * (mean(T + d) - mean(T - d)) / (2 * d), 1e-6)

# radiation: <eps^2> = E^2 with E = c v T^4 gives v = 8 kappa/(c T^3)
T = 1000.0
v = 8 * kappa / (C_SB * T ** 3)
check("radiation volume solves E^2 = 2 kappa T^2 dE/dT",
      (C_SB * v * T ** 4) ** 2, 2 * kappa * T * T * 4 * C_SB * v * T ** 3, 1e-9)

# --- printed slips -----------------------------------------------------------
h, alpha = 0.8, 1.3


def gauss_ratio(weight, coef):
    """<coef x^2> with density exp(-weight x^2)."""
    lim = 12 / math.sqrt(weight)
    num = integral(lambda x: coef * x * x * math.exp(-weight * x * x), -lim, lim)
    return num / integral(lambda x: math.exp(-weight * x * x), -lim, lim)


# 1902 p. 427: exponent printed without the factor 1/2 of L
check("1902 p.427 exponent with 1/2 gives 1/(4h)", gauss_ratio(h * alpha, alpha / 2), 1 / (4 * h), 1e-9)
check("1902 p.427 exponent as printed gives 1/(8h)", gauss_ratio(2 * h * alpha, alpha / 2), 1 / (8 * h), 1e-9)
# 1903 p. 178: printed 1/(4h); three velocity components give 3/(4h)
check("1903 p.178 three components give 3/(4h)", 3 * gauss_ratio(h * alpha, alpha / 2), 3 / (4 * h), 1e-9)
# 1904 p. 358: weight exp(-m x^2/(4 kappa T)); printed ratio 3 int m x^2 .. / int .. lacks 1/2
m, T = 2.0, 1.5
w = m / (4 * K * T)
check("1904 p.358 correct ratio gives 3 kappa T", 3 * gauss_ratio(w, m / 2), 3 * K * T, 1e-9)
check("1904 p.358 ratio without 1/2 gives 6 kappa T", 3 * gauss_ratio(w, m), 6 * K * T, 1e-9)

# 1902 p. 423: y-slice ratio alpha^(n-2) z(y/alpha^2)/... exceeds 1 only for alpha > 1
n = 4
check("1902 p.423 alpha=2 ratio above 1", float(2.0 ** (n - 2) > 1), 1.0, 0)
check("1902 p.423 alpha=0.5 ratio below 1", float(0.5 ** (n - 2) < 1), 1.0, 0)

# 1902 p. 432: with E* = E + E0, the normalisation int exp(-2h(E+E0)) = 1 gives +2 kappa ln Z
T, E = 1.5, 2.0
h = 1 / (4 * K * T)
Z = integral(lambda x: math.exp(-2 * h * x * x), -30, 30)
e0_right = math.log(Z) / (2 * h)    # from exp(-2h(E+E0))
e0_printed = -math.log(Z) / (2 * h)  # from exp(-2h(E-E0))
want = E / T + 2 * K * math.log(Z)
check("1902 p.432 corrected sign", (E + e0_right) / T, want, 1e-9)
check("1902 p.432 printed sign gives minus ln Z", (E + e0_printed) / T, E / T - 2 * K * math.log(Z), 1e-9)

print("FAIL " + ", ".join(failed) if failed else "PASS")
raise SystemExit(1 if failed else 0)
