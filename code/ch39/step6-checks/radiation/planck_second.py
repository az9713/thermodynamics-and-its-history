"""Checks for Planck's second theory (Feb 1911, July 1911, Jan 1912) and report constants. Writes no files."""
from math import exp, log, pi


def close(a, b, tol=1e-6):
    assert abs(a - b) <= tol * max(abs(a), abs(b), 1e-30), (a, b)


def planck_u_over_eps(x):
    """Mean energy / (h nu) in the second theory, x = h nu / kT."""
    return 0.5 * (exp(x) + 1) / (exp(x) - 1)


# Feb 1911: entropy (18) gives 1/T = dS/dU, so (19); (16) then gives Planck's law.
def s_feb(y):  # S/k, y = U/(h nu)
    return (y + 0.5) * log(y + 0.5) - (y - 0.5) * log(y - 0.5)


for x in (0.1, 1.0, 5.0):
    y = planck_u_over_eps(x)
    d = 1e-6
    close((s_feb(y + d) - s_feb(y - d)) / (2 * d), x, 1e-5)  # dS/dU = 1/T
    close(y - 0.5, 1 / (exp(x) - 1))  # u ~ U - h nu/2 is the Planck factor

# July 1911 and Jan 1912: P_n = eta (1 - eta)^n.
for x in (0.3, 1.0, 3.0):
    eta = 1 - exp(-x)  # July (31)
    N = 2000
    P = [eta * (1 - eta) ** n for n in range(N)]
    close(sum(P), 1.0)
    u = sum(p * (n + 0.5) for n, p in enumerate(P))
    close(u, 1 / eta - 0.5)  # July (16), Jan (21)
    close(u, planck_u_over_eps(x))  # July (32), Jan (25)
    s = -sum(p * log(p) for p in P if p > 0)
    close(s, s_feb(u))  # July (28) = Feb (18)
    beta = 1 / (exp(x) - 1)  # July (30)
    close(u, 0.5 + beta)
    close((1 - eta) / eta, beta)  # Jan (19): p J = beta

# T -> 0 limit: U -> h nu/2 (all three papers).
close(planck_u_over_eps(60.0), 0.5)

# Feb (absorption coefficient) = Jan (18): sigma = 4 pi^2 nu / (3 c^3 L), agent's step.
c, L, nu = 3e10, 4e-9, 5e14
sigma_d = 4 * pi**2 * nu / (3 * c**3 * L)
close(3 * c**3 * sigma_d / (16 * pi**2 * nu), 1 / (4 * L))

# Jan 1912 numbers, p. 654-655. e/m = 1,77e7 c; e = 4,69e-10; k = 1,35e-16; h = 6,55e-27.
e, k, h = 4.69e-10, 1.35e-16, 6.55e-27
L = 1 / (1.77e7 * c * e)  # L = m/e^2
um = 1e-4
osc = 3 * c**2 * L * um / (8 * pi**2)  # (31) for lambda = 1 um, without exponential
rate = 8 * pi**2 / (3 * c * L * um**2)  # (29)
acc = 1 / rate  # (30)
close(h * c / k / um, 14600, 0.01)
close(osc, 1.37e7, 0.005)  # (33)
close(rate, 2.18e7, 0.005)  # (34)
close(acc, 4.58e-8, 0.005)  # (35)
p = 3 * c**3 / (32 * pi**2 * h * nu**3)  # (23)
x = h * nu / (k * 3000)
J = (1 / p) / (exp(x) - 1)  # (26)
u = 3 * J / (4 * pi)  # (27)
close(u, 8 * pi * h * nu**3 / c**3 / (exp(x) - 1))

# Report p. 107 constants from Kurlbaum's difference and lambda_max T.
sig = 7.31e5 / (373**4 - 273**4)
b = 4.9651 * 0.294 / c  # h/k
kB = sig * 15 * c**2 * b**3 / (2 * pi**5)
close(sig, 5.30e-5, 0.002)
close(kB, 1.346e-16, 0.002)
close(kB * b, 6.548e-27, 0.002)

# Report p. 109-110 absorption time (e^x - 1)/(2 sigma nu): equals h nu / mean absorbed power.
for x in (1.0, 10.0):
    h_, nu_, sd = 6.55e-27, 5e14, 1e-7
    uu = 8 * pi * h_ * nu_**3 / c**3 / (exp(x) - 1)
    power = 3 * c**3 * sd / (16 * pi**2 * nu_) * (4 * pi / 3) * uu
    close(h_ * nu_ / power, (exp(x) - 1) / (2 * sd * nu_))

print(f"sigma={sig:.4e} k={kB:.4e} h={kB * b:.4e} osc={osc:.3e} rate={rate:.3e} acc={acc:.3e}")
print("PASS")
