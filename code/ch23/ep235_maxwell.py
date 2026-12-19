# ponytail: numbers of episode 23.5 (Maxwell, Nature 8 pp. 298-300, 14 Aug 1873). Run from the book root: python -X utf8 code/ch23/ep235_maxwell.py ; prints PASS.
import math
from datetime import date
import numpy as np

def near(a, b, rel): return abs(a - b) <= rel * abs(b)

# (23.241) dates
d65, d70, d72, d73, d73e = date(1865, 10, 12), date(1870, 3, 31), date(1872, 10, 19), date(1873, 8, 14), date(1873, 8, 21)
assert d73.weekday() == 3 and d73e.weekday() == 3
assert (d73 - d65).days == 2863 and (d73 - d70).days == 1232 and (d73 - d72).days == 299 and (d73e - d73).days == 7

# (23.243) Table I: sigma12 = (d1+d2)/2; observed sigma from Loschmidt's D (cm2/s as printed on p. 441 of 25 Sept) in metre-hour
w = {"H": 1, "O": 16, "CO": 14, "CO2": 22}                 # hydrogen molecule = 1 (half the chemists' weights)
names = ["H", "O", "CO", "CO2"]
delta = dict(zip(names, (1.739, 2.283, 2.461, 2.775)))
pairs = [("H", "O", 0.7214, 2.011, 1.992), ("H", "CO", 0.6422, 2.100, 2.116), ("H", "CO2", 0.5558, 2.257, 2.260),
         ("O", "CO", 0.1802, 2.372, 2.375), ("O", "CO2", 0.1409, 2.529, 2.545), ("CO", "CO2", 0.1406, 2.618, 2.599)]
assert near(math.sqrt(3600 / 1e4), 0.6, 1e-12)             # the factor 0.6 of the note under Table I
sig_obs, A = [], np.zeros((6, 4))
for i, (a, b, D, calc, obs) in enumerate(pairs):
    assert abs((delta[a] + delta[b]) / 2 - calc) < 5.1e-4
    Dmh = D * 3600 / 1e4                                    # cm2/s -> m2/h
    s = math.sqrt(math.sqrt(1 / w[a] + 1 / w[b]) / Dmh)
    assert abs(s - obs) < 1.1e-3                            # observed column recomputes to 3 decimals (2.2606 against 2.260)
    sig_obs.append(s)
    A[i, names.index(a)] = A[i, names.index(b)] = 0.5
dev = [obs / calc - 1 for (_, _, _, calc, obs) in pairs]
assert [round(x * 100, 1) for x in dev] == [-0.9, 0.8, 0.1, 0.1, 0.6, -0.7]
# the four delta are the least-squares solution of the six sigma (normal equations A^T A d = A^T s)
x = np.linalg.solve(A.T @ A, A.T @ np.array(sig_obs))
assert all(abs(x[i] - delta[n]) < 6e-4 for i, n in enumerate(names)), x

# (23.244) eq. (2)-(4) and (7): l = sqrt12 / (sqrt(pi) V delta^2)
V = 185900.0
l_form = lambda d: math.sqrt(12) / (math.sqrt(math.pi) * V * (0.6 * d) ** 2)        # cm
l = {n: l_form(delta[n]) * 1e8 for n in names}                                       # tenth-metres
assert near(l["H"], 965.68, 1e-3) and near(l["CO"], 482.18, 1e-3)
assert near(l["O"], 560.30, 1e-3) and near(l["CO2"], 379.23, 1e-3)
assert near(500 / l["O"], 0.892, 2e-3) and near(430 / l["CO2"], 1.134, 2e-3)
# eq (7) from a^2 = V/(2 sqrt(6 pi) N) and s = a delta: N s^2 = V delta^2/(2 sqrt(6 pi))
Nn = 1.0
for d in (1.739, 2.775):
    a2 = V / (2 * math.sqrt(6 * math.pi) * Nn); s2 = a2 * (0.6 * d) ** 2
    assert near(1 / (math.sqrt(2) * math.pi * s2 * Nn), l_form(d), 1e-12)
assert near(4861 / 482, 10.09, 2e-3)

# (23.245) eq (8)-(10), Table IV, the mass, N
rho0 = 0.00008954                                           # g/cm3, density of hydrogen as printed in the lecture of 25 Sept (p. 438)
eps_prime = rho0 * 2.7
assert near(eps_prime, 2.4176e-4, 1e-3)
s_O = 6 * math.sqrt(2) * eps_prime * 500e-8 * 1e8           # tenth-metres, with l = 500 as printed
assert near(s_O, 1.026, 3e-3) and near(7.6 / s_O, 7.41, 5e-3)
s_print = {"H": 5.8, "O": 7.6, "CO": 8.3, "CO2": 9.3}
l_print = {"H": 965, "O": 500, "CO": 482, "CO2": 430}
eps_imp = {n: s_print[n] / (6 * math.sqrt(2) * l_print[n]) for n in names}
assert near(eps_imp["H"], 7.083e-4, 1e-3) and near(eps_imp["O"], 1.791e-3, 1e-3)
assert near(eps_imp["O"] / rho0, 20.0, 5e-3)                 # b needed for O: about 20 cm3 against 2.7
for n, Nexp in (("H", 6.93e18), ("O", 7.79e18), ("CO", 6.78e18), ("CO2", 6.05e18)):
    N = 1 / (math.sqrt(2) * math.pi * (s_print[n] * 1e-8) ** 2 * (l_print[n] * 1e-8))
    assert near(N, Nexp, 3e-3)
N_print = 19e18
assert near(N_print / 6.933e18, 2.74, 3e-3)
assert near(N_print ** (-1 / 3) * 1e8, 37.47, 1e-3)
s_from_N = math.sqrt(1 / (math.sqrt(2) * math.pi * N_print * 965e-8)) * 1e8
assert near(s_from_N, 3.5, 1e-2) and near(5.8 / s_from_N, 1.66, 5e-3)
eps_8 = math.pi / 6 * N_print * (5.8e-8) ** 3
assert near(eps_8, 1.941e-3, 2e-3) and near(eps_8 / eps_imp["H"], 2.74, 3e-3)
assert near(N_print * 4.6e-24, 8.74e-5, 1e-3) and near(rho0 / (N_print * 4.6e-24), 1.0245, 1e-3)
assert near(rho0 / 4.6e-24, 1.946e19, 1e-3)
# modern values for comparison only
n0 = 2.68678e19
assert near(N_print / n0, 0.707, 2e-3)
m_mod = 2.016 / 6.02214e23
assert near(4.6e-24 / m_mod, 1.37, 5e-3)
assert near(n0 * m_mod, 8.99e-5, 2e-3)
assert [round(s / 3.65, 2) for s in (5.8, 9.3)] == [1.59, 2.55]

# (23.250) eq. (1): the form and the constant; random walk D = l v /6 in three dimensions
# isotropic step of length l: <x^2> per step = l^2/3; steps in time t: v t / l; <x^2> = 2 D t  ->  D = l v / 6
assert near((1 / 3) * (1 / 2), 1 / 6, 1e-12)
c_max = 1 / (2 * math.sqrt(6 * math.pi))
c_ce = 3 / (8 * math.sqrt(6 * math.pi))                      # first Chapman-Enskog approximation for hard spheres, in Maxwell's variables (modern, comparison only)
assert near(c_max / c_ce, 4 / 3, 1e-12) and near(c_max, 0.11515, 1e-3)
# dependence on masses: reduced mass
m1, m2 = 3.0, 5.0
assert near(1 / (m1 * m2 / (m1 + m2)), 1 / m1 + 1 / m2, 1e-12)

# (23.251) eq. (6) against eq. (1) with (4), (5)
def d1(a, b): return math.sqrt(1 / w[a] + 1 / w[b]) / (((delta[a] + delta[b]) / 2) ** 2)           # D12 / a^2
def d6(a, b): return 0.5 * (math.sqrt(2 / w[a]) / delta[a] ** 2 + math.sqrt(2 / w[b]) / delta[b] ** 2)  # (mu1/rho1 + mu2/rho2)/2 / a^2
for a, b, r in (("H", "O", 1.0504), ("H", "CO2", 1.2625), ("O", "CO2", 1.0413)):
    assert near(d6(a, b) / d1(a, b), r, 1e-3)
for a in names:
    assert near(d6(a, a), d1(a, a), 1e-12)                  # equal gases: an identity
# viscosity column of Table II as a ratio
assert near(0.000134 / 0.000116, 1.155, 1e-3) and near(0.000097 / 0.000116, 0.836, 1e-3)

# (23.252) Loschmidt's relation in Maxwell's form and in Loschmidt's form
assert near(6 * math.sqrt(2) / 8, 1.06066, 1e-4)
# priority ratios against the number of the abstract of 1865 (8.66e17 per cm3)
assert near(N_print / 8.66e17, 21.94, 1e-3)
# the two independent tests that the four delta leave in the six sigma: disjoint pairs have equal sums
tests = (sig_obs[0] + sig_obs[5], sig_obs[1] + sig_obs[4], sig_obs[2] + sig_obs[3])   # (H,O)+(CO,CO2), (H,CO)+(O,CO2), (H,CO2)+(O,CO)
assert [round(t, 3) for t in tests] == [4.591, 4.661, 4.636] and near(max(tests) / min(tests) - 1, 0.0152, 2e-2)
assert near(sum(delta.values()) / 2, 4.629, 1e-3)                                        # the common sum of the calculated column
# differences in D itself (printed calculated and observed columns of the table of 25 Sept)
Dc = (0.7086, 0.6519, 0.5575, 0.1807, 0.1427, 0.1386); Do = (0.7214, 0.6422, 0.5558, 0.1802, 0.1409, 0.1406)
assert [round((o / c - 1) * 100, 1) for c, o in zip(Dc, Do)] == [1.8, -1.5, -0.3, -0.3, -1.3, 1.4]
# Table II, hydrogen, with the density of hydrogen printed in the lecture (p. 438)
assert near(rho0 * math.sqrt(2) / (0.6 * 1.739) ** 2, 0.000116, 3e-3)
# (23.246) the proof of s = 6 sqrt2 eps l from (7) and (8): eps * (sqrt2 pi N s^2 l) = (pi/6) N s^3 / ... numerical identity
for N_, s_ in ((1e19, 3e-8), (2e18, 7e-8)):
    l_ = 1 / (math.sqrt(2) * math.pi * N_ * s_ ** 2); e_ = math.pi / 6 * N_ * s_ ** 3
    assert near(6 * math.sqrt(2) * e_ * l_, s_, 1e-12) and near(6 * e_ / (math.pi * s_ ** 3), N_, 1e-12)
print("PASS")
