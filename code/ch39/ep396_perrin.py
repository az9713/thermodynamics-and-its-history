"""Section 39.6: every computed number of ch39/ep396.md. Writes no file."""
from math import erf, erfc, exp, pi, sqrt, log
import random
import statistics as st


def near(a, b, rel=0.005):
    assert abs(a - b) <= rel * abs(b), (a, b)


R = 83.2e6                       # erg/(K mol), p.157
F = 29e13                        # esu per gram-equivalent

# part 1: the table of p.249 (10^22), without the bound
table = [62, 68.3, 68.8, 65, 69, 75, 60, 64, 62.5, 64, 71, 60, 64]
assert len(table) == 13 and min(table) == 60 and max(table) == 75
near(max(table) / min(table), 1.25)
near(F / 4.65e-10, 62.4e22, 0.001)
near((45 + 75) / 2, 60)

# part 2: helium, radium, spectrum
atoms_year = 13.6e10 * 3.156e7


def helium(v_mm3):               # N from the annual volume, 22.4 liters per mole
    return atoms_year * 22.4e6 / v_mm3 / 1e22


assert [round(helium(v), 1) for v in (164, 154, 158)] == [58.6, 62.4, 60.9]
assert helium(158) < helium(154)
near(226.5 * 3.4e10 / 1.09e-11, 70.6e22)
near(log(2) / (2000 * 3.156e7), 1.09e-11, 0.01)
near((146 / 142) ** 3, 1.087, 0.001)
J = pi ** 4 / 15
u = 4 * 5.32e-5 / 2.998e10       # Kurlbaum's constant


def N_black(C):                  # C = second constant in cm K
    return R / (u * C ** 3 / (8 * pi * J))


near(N_black(1.44), 64e22)
assert [60 * 164, 64 * 154, round(62.4 * 158)] == [9840, 9856, 9859]
near(9856 / 9840, 1, 0.002)
near(9859 / 9840, 1, 0.002)
prod = atoms_year * 22.4e6 / 1e22
near(prod, 9614, 0.001)
near(9856 / prod, 1.025, 0.001)
near((59 + 69) / 2, 64, 1e-9)

# part 2: ethylene, critical temperature
assert 11.93 > 11.18

# part 3: preferred values and the charge
near((68.2 + 68.8) / 2, 68.5, 0.001)
near(F / 67e22, 4.33e-10, 0.001)
near(st.mean(table), 65.7, 0.001)
series = [80, 69.5, 55, 72.5, 78, 64, 68.8]        # p.206
near(max(series) / min(series), 1.45)

# part 4: scatter and shared inputs
m, mean, s = len(table), st.mean(table), st.stdev(table)
near(s, 4.5, 0.01)
assert round(s, 2) == 4.47 and round(s / sqrt(m), 2) == 1.24
assert round((mean - 60.2) / (s / sqrt(m)), 1) == 4.4
assert 67 * 0.97 > 60.2
near(sqrt((1 + (m - 1) * 0.2) / (1 - 0.2)), 2.06, 0.005)   # "2.1 times"

# (39.303) checked by simulation with a common error
random.seed(396)
rho, sig, runs = 0.2, 1.0, 100000
means, s2 = [], []
for _ in range(runs):
    c = random.gauss(0, sig * sqrt(rho))
    x = [c + random.gauss(0, sig * sqrt(1 - rho)) for _ in range(m)]
    means.append(sum(x) / m)
    s2.append((sum(v * v for v in x) - m * means[-1] ** 2) / (m - 1))
near(sum(v * v for v in means) / runs, sig ** 2 / m * (1 + (m - 1) * rho), 0.02)
near(sum(s2) / runs, sig ** 2 * (1 - rho), 0.02)

group = [62.5, 64, 71, 60]                                   # the four radioactivity lines
share = sum(group) / sum(table)
near(share, 0.30, 0.01)
d = 0.034
shifted = sum(table) / m - (sum(table) + d * sum(group)) / m
near(abs(shifted) / mean, share * d, 1e-9)
near(abs(shifted), 0.67, 0.02)
near(share * d, 0.0103, 0.01)
near(1 / sqrt(874), 0.034, 0.01)

# part 5: the wall
n, D, tau = 7.9e8, 2.3e-11, 121 * 3600


def f(x, t):
    return n * erf(x / (2 * sqrt(D * t)))


x0, t0, hx, ht = 2e-3, 2e5, 2e-5, 20.0
ft = (f(x0, t0 + ht) - f(x0, t0 - ht)) / (2 * ht)
fxx = (f(x0 + hx, t0) - 2 * f(x0, t0) + f(x0 - hx, t0)) / hx ** 2
near(ft, D * fxx, 1e-3)
assert f(0, t0) == 0
near(f(1.0, t0), n, 1e-9)

# number stuck = number missing = 2 n sqrt(D tau/pi)
L = 8 * sqrt(D * tau)
K = 4000
h = L / K
missing = h * (sum(n * erfc((i + 0.5) * h / (2 * sqrt(D * tau))) for i in range(K)))
near(missing, 2 * n * sqrt(D * tau / pi), 1e-4)
xi = sqrt(2 * D * tau)
near((2 * n * sqrt(D * tau / pi)) / (n * xi / 2), 2 * sqrt(2 / pi), 1e-9)
near(sqrt(2 / pi), 0.80)
near(2 * sqrt(2 / pi), 1.60)
near((2 * sqrt(2 / pi)) ** 2, 8 / pi, 1e-9)
near(8 / pi, 2.55)
near(D / (8 / pi), 0.90e-11, 0.01)
near(69 * 8 / pi, 176, 0.005)
near((sum(table) - 69 + 69 * 8 / pi) / m, 73.9, 0.002)

# the print's data for D and N
zeta = 165 * 0.01002
N = R * (273.15 + 38.7) / (6 * pi * 0.52e-4 * zeta) / D
near(N, 69e22, 0.01)

# (39.308): net flux for a linear gradient, two laws with one mean square
g, f0 = 1.0, 10.0


def flux_two_point(xi_):
    k = 20000
    hy = xi_ / k
    return sum(2 * g * ((i + 0.5) * hy) * 0.5 * hy for i in range(k))


def flux_gauss(sigma):
    k = 20000
    hy = 10 * sigma / k
    return sum(2 * g * ((i + 0.5) * hy) * 0.5 * erfc((i + 0.5) * hy / (sigma * sqrt(2))) * hy
               for i in range(k))


near(flux_two_point(3.0), g * 9 / 2, 1e-6)
near(flux_gauss(3.0), g * 9 / 2, 1e-6)

# premises with the printed numbers
near(2 * sqrt(D * tau) * 10, 0.063, 0.01)        # mm
stuck = 2 * n * sqrt(D * tau / pi)
near(stuck, 2.8e6, 0.01)
near(stuck * pi * (0.52e-4) ** 2, 0.024, 0.02)
assert erfc(0.05 / (2 * sqrt(D * tau))) < 1e-20   # second glass at 0,5 mm

# one preparation: series VII, mass from volume and density (p.183, p.206)
near(206e-15 * 1.195, 246e-15, 0.005)

# the grains fill little of the liquid
filled = n * 4 / 3 * pi * (0.52e-4) ** 3
assert round(filled * 1e4, 1) == 4.7 and filled < 2 / 1000      # p.214

# part 6: the exponent of (39.311), with r = 6 pi a zeta D / theta
h_, c, lam, T, theta = 6.55e-27, 3e10, 5e-5, 1500.0, 300.0
a = 0.52e-4
r = 1.36e-16
Dg = r * theta / (6 * pi * a * zeta)
near(h_ * c / (lam * T) * theta / (6 * pi * a * zeta * Dg), h_ * c / (r * lam * T), 1e-9)

# part 7: recoil atoms
near(1 + 1 / 2, 1.5, 1e-9)
near(2 * (4.8 / 4.2 - 1), 0.29, 0.02)

# exercise: integral of erfc from 0 to infinity
k = 100000
near(sum(erfc((i + 0.5) * 8 / k) for i in range(k)) * 8 / k, 1 / sqrt(pi), 1e-6)
print("PASS")
