"""Section 38.9: every computed number of the text. Writes no file. Last line PASS."""
from math import pi, sqrt, exp, log, expm1, sin, cos, gamma
from itertools import product

R = 1.985  # cal per degree and gram-atom


def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b, tol)


# ---- neighbors (E11b pp. 681-683)
cube = [v for v in product((-1, 0, 1), repeat=3) if any(v)]
assert len(cube) == 26
S_cube = sum(v[0] ** 2 / sum(c * c for c in v) for v in cube)
near(S_cube, 26 / 3, 1e-12)
S_print = 2 * 1 + 16 * 0.5
assert S_print == 10


def ratio(S):  # rms energy gain in half a period / mean energy
    return sqrt(S / 8) * pi / (S / 2)


near(ratio(10), pi / sqrt(20), 1e-12)
near(ratio(10), 0.70, 0.005)
near(ratio(S_cube), 0.75, 0.006)
print("sum cos2", S_print, round(S_cube, 4), "ratio", round(ratio(10), 3), round(ratio(S_cube), 3))

# the half-period integral: A A' (pi/2) sin(alpha), for any starting instant
A, Ap, al, nu = 1.3, 0.7, 2.1, 3.0
w = 2 * pi * nu
for t0 in (0.0, 0.11):
    n = 4000
    h = 1 / (2 * nu) / n
    I = sum(Ap * sin(w * (t0 + (i + .5) * h) + al) * w * A * cos(w * (t0 + (i + .5) * h)) * h for i in range(n))
    near(I, pi / 2 * A * Ap * sin(al), 1e-5)

# ---- frequencies (E11b p. 688)
for N in (6.3e23, 7e23):
    print("N^(1/3) for N", N, "=", f"{N ** (1 / 3):.3g}")
near(6.3e23 ** (1 / 3), 8.57e7, 5e4)
near(7e23 ** (1 / 3), 8.88e7, 5e4)
print("C from 2,8e7:", round(2.8 / 1.9, 2), "with printed 1,9;", round(2.8 / 8.57, 2), "with 8,57")
near(2.8 / 1.9, 1.47, 0.01)
near(2.8 / 8.57, 0.33, 0.01)
N13_689 = 0.77e12 / sqrt(8.3e7)
print("N^(1/3) implied by 0,77e12 on p. 689:", f"{N13_689:.3g}")
near(N13_689, 8.45e7, 5e4)
mean = (6.6 + 6.6 / 2) / 2
near(mean, 4.95, 1e-9)
print("copper mean of nu and nu/2:", mean, "geometric:", round(6.6 / sqrt(2), 2))
near(6.6 / sqrt(2), 4.67, 0.005)

# ---- distribution of frequencies (E11b p. 694)


def g(u):
    if u == 0:
        return 1.0
    if u > 700:
        return 0.0
    return u * u * exp(-u) / expm1(-u) ** 2


assert all(g(0.1 * k) > g(0.1 * (k + 1)) for k in range(400))  # g falls


def zeta(s, n=2000):
    return sum(k ** -s for k in range(1, n)) + n ** (1 - s) / (s - 1) + .5 * n ** -s


def K(s):
    return gamma(s + 3) * zeta(s + 2)


def moment(s, n=200000, top=60.0):  # integral of g(y) y^s, via y = z^(1/(s+1))
    p = s + 1
    Z = top ** p
    h = Z / n
    return sum(g(((i + .5) * h) ** (1 / p)) for i in range(n)) * h / p


for s in (-0.5, 1.0, 2.0):
    near(moment(s) / K(s), 1, 2e-3)
near(K(2), 4 * pi ** 4 / 15, 1e-6)
near(K(2), 25.976, 0.001)
print("K_2 =", round(K(2), 3), " 9 K_2 =", round(9 * K(2), 1))


def heat(tau, s, c, n=20000):  # C/3R for phi = c x^s on (0,1), substitution x = z^(1/(s+1))
    p = s + 1
    h = 1 / n
    return c / p * sum(g(((i + .5) * h) ** (1 / p) / tau) for i in range(n)) * h


# exercise: phi = 3x^2
assert abs(sum(3 * ((i + .5) / 1000) ** 2 for i in range(1000)) / 1000 - 1) < 1e-5
for tau in (0.05, 0.02):
    near(3 * heat(tau, 2, 3) / tau ** 3 / (9 * K(2)), 1, 3e-3)
# two point weights, one at 1 and one at 1/2: falls like the lower frequency
for tau in (0.05, 0.02):
    two = .5 * (g(1 / tau) + g(.5 / tau))
    near(two / (.5 * (.5 / tau) ** 2 * exp(-.5 / tau)), 1, 1e-2)
assert .5 * (g(500) + g(250)) / (1 / 500) ** 20 < 1e-40
# a share at zero frequency survives
near(0.1 * g(0) + 0.9 * g(1 / 0.01), 0.1, 1e-12)

# integral of C/T need not converge: phi = 1/(x ln^2 x) on (0, 1/e) has total 1
# F(x<a) = 1/ln(1/a); C/3R at tau is close to 1/ln(1/tau), and the integral of dtau/(tau ln(1/tau)) diverges
lnln = lambda t: log(log(1 / t))
assert lnln(1e-200) - lnln(1e-2) > 4

# ---- heat conduction (E11b pp. 691-693)
near(9 / 13 * 6, 4, 0.2)
near(3 * 8.3e7 / 4.2e7, 6, 0.1)
N = 6.3e23
v = 74.4 / (2 * 2)
k1 = 4 * N ** (-2 / 3) * 3.5e12 * v ** (-1 / 3)
print("KCl k/alpha", f"{k1:.2e}", " 0,016/0,0007 =", round(0.016 / 0.0007, 1))
near(k1, 7e-4, 3e-5)
near(0.016 / 0.0007, 23, 0.2)
M = 74.4 / 2
k2 = N ** (-4 / 3) * M * v ** (1 / 3) * (3.5e12) ** 3 / (4.2e7 * 273)
print("KCl second formula", f"{k2:.2e}", " C from 0,0166:", round(0.0166 / 0.007, 1), round(0.0166 / k2, 1))
near(k2, 0.0068, 1e-4)
near(0.0166 / 0.007, 2.4, 0.05)

# ---- the correction of 1911 (II p. 269 against A11 pp. 407, 410)
E = 12.99
for rise, block, aw in ((1.195, 10.87, 5.61), (1.219, 10.66, 5.50)):
    near(E / rise, block, 0.0051)
    near((block - 0.13) / 1.916, aw, 0.0051)
near(E / 1.219, 10.656, 0.001)
near(10.52 / 1.916, 5.49, 0.001)
near(10.53 / 1.916, 5.50, 0.005)
near((E / 1.219 - 0.13) / 1.916, 5.494, 0.001)
near(1.219 / 1.195 - 1, 0.020, 0.0005)
print("lead block with 1,219:", round(E / 1.219, 3), " AW", round((E / 1.219 - 0.13) / 1.916, 4))

# lead, third block: E, WC, WCcorr, AW for 1910 and 1911
T = (82, 78, 76, 67, 65, 63, 61)
t = (-191, -195, -197, -206, -208, -210, -212)
for a, b in zip(t, T):
    assert abs((273 + a) - b) <= 0
o = [(10.88, 10.71, 5.66), (11.04, 10.87, 5.67), (11.15, 10.98, 5.73), (11.04, 10.90, 5.70),
     (10.97, 10.84, 5.67), (10.95, 10.82, 5.65), (10.87, 10.74, 5.61)]
n = [(11.00, 10.83, 5.66), (11.04, 10.87, 5.67), (11.15, 10.98, 5.73), (11.04, 10.90, 5.70),
     (10.86, 10.73, 5.60), (10.74, 10.61, 5.54), (10.66, 10.53, 5.50)]
m_pb = 396.3 / 206.9
near(m_pb, 1.915, 0.001)
assert [i for i in range(7) if o[i][2] != n[i][2]] == [4, 5, 6]
assert [i for i in range(7) if o[i][:2] != n[i][:2]] == [0, 4, 5, 6]
near(10.71 / m_pb, 5.59, 0.006)  # 1910 row at -191 does not give 5,66
near(10.83 / m_pb, 5.66, 0.006)  # 1911 row does
for i in (4, 5, 6):
    print("lead", T[i], "K", o[i][2], "->", n[i][2], f"{100 * (o[i][2] - n[i][2]) / o[i][2]:.1f} %")

# silver, second block: T 1910, E, WC, corr, AW
m_ag = 276.6 / 107.93
for wc, corr, aw in ((12.31, 9.61, 3.75), (12.24, 9.54, 3.72), (12.20, 9.37, 3.66), (12.00, 9.30, 3.63)):
    near(corr / m_ag, aw, 0.0051)
    print("silver", aw, "vessel", round(wc - corr, 2))
near(12.31 - 9.61, 2.70, 1e-9)
near(12.24 - 9.54, 2.70, 1e-9)
near(12.00 - 9.30, 2.70, 1e-9)
near(12.20 - 9.37, 2.83, 1e-9)  # does not recompute like the other rows
near((12.20 - 2.70) / m_ag, 3.71, 0.006)
near(100 * (3.72 - 3.63) / 3.72, 2.4, 0.05)
near(100 * (3.75 - 3.66) / 3.75, 2.4, 0.05)
near(100 * (5.61 - 5.50) / 5.61, 2.0, 0.05)

# ---- lowest printed points (A11 pp. 410-411)
near(0.223 / 5.955, 0.037, 0.001)
near(2.96 / 5.955, 0.50, 0.005)

# ---- entropy of one oscillator with weights (36.307)


def s_osc(u):
    q = exp(-u)
    return -log(-expm1(-u)) + u * q / -expm1(-u)


assert all(s_osc(u) > s_osc(u + 1) for u in range(1, 40))
assert s_osc(40) < 1e-15
q = exp(-1.7)
direct = -sum((1 - q) * q ** j * log((1 - q) * q ** j) for j in range(200))
near(direct, s_osc(1.7), 1e-12)
near(R * log(2), 1.376, 0.001)

# ---- counterexample: same heats, different dA/dT
s0 = 0.5
A_ = lambda T_, s: 100.0 + s * T_
near((A_(1e-3, s0) - A_(0, s0)) / 1e-3, s0, 1e-9)


# corner atoms stand at 54.7 degrees to the axis; the printed 1,9 is 4.5 times too small
from math import acos, degrees
near(degrees(acos(1 / sqrt(3))), 54.7, 0.05)
near(8.57 / 1.9, 4.5, 0.02)
# (38.507): s + 1 integrations of a vanishing derivative give o(T^(s+1)), but C/tau^(s+1) has a nonzero limit
near(3 * heat(0.02, 2, 3) / 0.02 ** 3, 9 * K(2), 1)
# silver, row at 66 K: the block's heat capacity that would fit the lead share 9,37
near(9.37 + 2.70, 12.07, 1e-9)
near(10.83 / (396.3 / 206.9), 5.65, 0.005)

# R^(1/2) N^(1/3) = 0,77e12 (p. 689) with R = 8.31e7
near(0.77e12 / sqrt(8.31e7), 8.45e7, 5e4)
# M/(rho T_s kappa) of p. 690 with Grueneisen's table 17 (p. 848): M g, rho g/cm^3, T_s K, kappa 1e-12 cm^2/dyn
metals = {"Al": (26.98, 2.70, 933, 1.36), "Fe": (55.85, 7.87, 1808, 0.62), "Ni": (58.7, 8.90, 1726, 0.57),
          "Cu": (63.55, 8.93, 1356, 0.74), "Pd": (106.4, 12.0, 1825, 0.57), "Ag": (107.9, 10.5, 1234, 0.92),
          "Cd": (112.4, 8.65, 594, 2.4), "Sn": (118.7, 7.29, 505, 1.9), "Pt": (195.1, 21.4, 2042, 0.40),
          "Au": (197.0, 19.3, 1336, 0.60), "Pb": (207.2, 11.34, 600, 2.0), "Bi": (209.0, 9.8, 544, 3.2)}
q = {k: M / rho / (Ts * ka * 1e-12) for k, (M, rho, Ts, ka) in metals.items()}
assert len(q) == 12 and min(q, key=q.get) == "Fe" and max(q, key=q.get) == "Sn"
near(q["Fe"], 6.3e9, 0.05e9)
near(q["Pb"], 15e9, 0.5e9)
near(q["Sn"], 17e9, 0.5e9)

print("PASS")
