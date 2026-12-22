"""Checks for section 38.3: from heats to gas equilibria. Writes no file."""
from math import log, log10

fails = []


def near(name, got, want, tol=1e-6):
    if abs(got - want) > tol * max(1.0, abs(want)):
        fails.append(name)
        print("FAIL", name, got, want)


def d(f, x, h=1e-4):
    return (f(x + h) - f(x - h)) / (2 * h)


def solve(f, lo=300.0, hi=5000.0):
    assert f(lo) * f(hi) < 0, "no sign change"
    for _ in range(100):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    return m


# ---- the structure, with made-up constants: two reactants, one product ----
R = 1.985
nu = [2.0, 1.0, -2.0]
al = [4.8, 4.9, 6.1]
be = [3e-4, 5e-4, 9e-4]
al0 = [3.0, 3.0, 4.5]
be0 = [1e-3, 2e-3, 4e-3]
lam0 = [200.0, 1700.0, 11000.0]
i = [0.7, 1.9, 2.4]
Q0, J = 114000.0, 5.3


def S(v):
    return sum(n * y for n, y in zip(nu, v))


def lnK(T):
    return -Q0 / (R * T) + S(al) / R * log(T) + S(be) / R * T + J


def Q(T):
    return Q0 + T * S(al) + T * T * S(be)


def lnxi(k, T):
    return (-lam0[k] / (R * T) + (al[k] - al0[k]) / R * log(T)
            + (be[k] - be0[k]) / R * T + i[k])


def lam(k, T):  # lambda - RT = lambda_0 + (al - al0) T + (be - be0) T^2
    return lam0[k] + (al[k] - al0[k]) * T + (be[k] - be0[k]) * T * T + R * T


def A(T):
    return R * T * (sum(n * lnxi(k, T) for k, n in enumerate(nu)) - lnK(T))


U0 = Q0 - S(lam0)
a, b = S(al0), S(be0)
for T in (40.0, 300.0, 1500.0):
    near("38.123", R * T * T * d(lnK, T), Q(T), 1e-6)
    for k in range(3):
        near("38.127", d(lambda t: lnxi(k, t), T), (lam(k, T) - R * T) / (R * T * T), 1e-5)
    U = Q(T) - sum(n * (lam(k, T) - R * T) for k, n in enumerate(nu))
    near("38.129", U, U0 + a * T + b * T * T, 1e-9)
    near("38.130", A(T), U0 - a * T * log(T) - b * T * T + R * (S(i) - J) * T, 1e-9)
    near("two laws", A(T) - U, T * d(A, T), 1e-6)

# pressures: (38.132) -> (38.134), with a = 0 and J = sum nu i
Rg = 0.082057
near("2.303 R", log(10) * R, 4.571, 2e-4)
near("3.5/R", 3.5 / R, 1.763, 3e-4)
al0b = [3.0, 3.0, 3.0]                       # 1.5 per atom: 2, 2 and 3 atoms
atoms = [2, 2, 3]
near("atoms conserved", S(atoms), 0.0)
near("a = 0", S([1.5 * n for n in atoms]), 0.0)
alr = [3.5 - R + 1.5 * n for n in atoms]     # R + alpha - alpha0 = 3.5
near("sum (alpha+R) = 3.5 sum nu", S([x + R for x in alr]), 3.5 * sum(nu))
T = 700.0
C = [(x + log(Rg)) / log(10) for x in i]
lnKp = (-Q0 / (R * T) + S(alr) / R * log(T) + S(be) / R * T + S(i)) + sum(nu) * log(Rg * T)
near("38.134", lnKp / log(10),
     -Q0 / (log(10) * R * T) + 3.5 / R * log10(T) * sum(nu)
     + S(be) / (log(10) * R) * T + S(C), 1e-12)
near("38.135", Q(T) + sum(nu) * R * T,
     Q0 + T * (S(al) + R * sum(nu)) + S(be) * T * T, 1e-12)

# solid (index 1 taken as the solid): its constant drops out
J_full = S(i)
lnK_full = -Q0 / (R * T) + S(al) / R * log(T) + S(be) / R * T + J_full
lnK_gas = lnK_full - nu[1] * lnxi(1, T)
Qh = Q0 - nu[1] * lam0[1]
alh, beh = S(al) + nu[1] * (al[1] - al0[1]) * -1, S(be) - nu[1] * (be[1] - be0[1])
near("38.136", lnK_gas, -Qh / (R * T) + alh / R * log(T) + beh / R * T
     + J_full - nu[1] * i[1], 1e-12)
near("38.136 constant", J_full - nu[1] * i[1], nu[0] * i[0] + nu[2] * i[2])

# ---- vapor curves ----
near("38.139 factor", 1 + 1 / 2.36, 1.424, 5e-4)
al_, pc, tau = 3.0, 40.0, 500.0
for t in (1e-3,):
    logp = log10(pc) - (1.75 * log10(tau / t) + al_ * (tau / t - 1) - al_ / 2.36 * (1 - t / tau))
    near("38.138 -> 38.139", logp + al_ * tau / t - 1.75 * log10(t),
         al_ * (1 + 1 / 2.36) + log10(pc) - 1.75 * log10(tau), 1e-5)

trouton = [(213, 20.4, 10.4, 11.1), (1386, 77.5, 17.9, 16.1), (10540, 457, 23.1, 22.6)]
for lp, T0, q, f in trouton:
    near("Trouton quotient", round(lp / T0, 1), q)
    near("8.5 log T0", round(8.5 * log10(T0), 1), f)

T2 = dict(H2=1.23, N2=1.40, O2=1.54, CO2=1.71, HCl=1.55, NH3=2.10, H2O=2.41)
T10 = dict(H2=2.2, N2=2.6, O2=2.8, CO2=3.2, HCl=3.0, NH3=3.3, H2O=3.7, CO=3.6, NO=3.7, Cl2=3.0)
diff = [T10[k] - T2[k] for k in T2]
near("smallest difference", round(min(diff), 2), 0.97)
near("largest difference", round(max(diff), 2), 1.49)


# ---- the tests ----
def water(t, x, s=-0.2):
    return -25050 / t + 1.75 * log10(t) + 0.00013 * t + s + log10(2) - 3 * log10(x)


def co2(t, x):
    return -29600 / t + 1.75 * log10(t) - 0.00066 * t + 3.6 + log10(2) - 3 * log10(x)


def no(t, p, s=2.0):
    return -9450 / t + 0.00008 * t + s - log10(p * p / ((79.2 - p / 2) * (20.5 - p / 2)))


def nh3(t, s=2.6):
    return -2625 / t + 1.75 * log10(t) + s / 2 - log10(0.325 / 1.2e-4)


near("sum C water", 2 * T10["H2"] + T10["O2"] - 2 * T10["H2O"], -0.2, 1e-9)
near("sum C CO2", 2 * T10["CO"] + T10["O2"] - 2 * T10["CO2"], 3.6, 1e-9)
near("printed bracket", 7.2 - 2.8 - 6.4, -2.0, 1e-9)
near("sum C NO", 2 * T10["NO"] - T10["N2"] - T10["O2"], 2.0, 1e-9)
near("sum C NH3", 3 * T10["H2"] + T10["N2"] - 2 * T10["NH3"], 2.6, 1e-9)
near("sum C HCl", T10["H2"] + T10["Cl2"] - 2 * T10["HCl"], -0.8, 1e-9)
near("K' HCl", -44000 / 4.571 / 2, -4813, 1e-4)
# HCl: a dissociated fraction y gives K' = (y/2)^2, so x = sqrt(K') is y/2; the cell needs sqrt(K') only
y = 1e-3
near("x is half the fraction", ((y/2)*(y/2)/(1-y)**2)**0.5 / y, 0.5, 2e-3)
near("325", (0.75 ** 3 * 0.25) ** 0.5, 0.325, 1e-3)
near("2625", 24000 / 4.571 / 2, 2625, 2e-4)


def rows(name, got, want):
    near(name, round(got), want)


rows("water 1", solve(lambda t: water(t, 0.000189)), 1473)
rows("water 2", solve(lambda t: water(t, 0.00181)), 1760)
rows("co2 1", solve(lambda t: co2(t, 0.0000419)), 1369)
rows("co2 2", solve(lambda t: co2(t, 0.00029)), 1552)
rows("no 1", solve(lambda t: no(t, 0.37)), 1526)
rows("no 2", solve(lambda t: no(t, 1.0)), 1770)
rows("no 1.6 a", solve(lambda t: no(t, 0.37, 1.6)), 1629)
rows("no 1.6 b", solve(lambda t: no(t, 1.0, 1.6)), 1909)
rows("no 1.0", solve(lambda t: no(t, 1.0, 1.0)), 2162)
near("3.4 changes sum C by", 2 * (3.4 - 3.7), -0.6, 1e-9)

E = 0.0601 * (log10(750 / 0.52) + 4813 / 303 + 0.4)
near("cell", round(E, 3), 1.169)
near("RT ln10/F", 8.314 * 303 * log(10) / 96485, 0.0601, 1e-4)

rows("nh3", solve(nh3, 500, 1500), 871)
x893 = 0.325 / 10 ** (-2625 / 893 + 1.75 * log10(893) + 1.3)
near("x at 893", round(x893 * 1e4, 2), 0.97)
near("needed sum C", round(2 * (log10(0.325 / 1.2e-4) + 2625 / 1293 - 1.75 * log10(1293)), 2), 0.04)
rows("caco3", solve(lambda t: -42500 / 4.57 / t + 1.75 * log10(t) + 3.2, 500, 2000), 1092)

# water coefficient by the memoir's (33)
beta = (2 * 6.9 + 6.9 - 2 * 8.02 - 3.5) / (2 * 450)
near("beta water", round(beta, 4), 0.0013)
near("beta CO2", round((3 * 6.9 - 2 * 10.05 - 3.5) / (2 * 473), 4), -0.0031)
Q0w = 116000 - 3.5 * 373 - beta * 373 ** 2
for x, want in ((0.000189, 1455), (0.00181, 1730)):
    rows("water beta", solve(lambda t: -Q0w / 4.571 / t + 1.75 * log10(t) + beta / 4.571 * t
                             - 0.2 + log10(2) - 3 * log10(x)), want)

# short form (38.121)
short = []
for Qp, s, x, want in ((116000, -0.2, 0.000189, 1508), (116000, -0.2, 0.00181, 1809),
                       (136000, 3.6, 0.0000419, 1323), (136000, 3.6, 0.00029, 1483)):
    t = solve(lambda t: -Qp / 4.571 / t + 1.75 * log10(t) + s + log10(2) - 3 * log10(x))
    rows("short", t, want)
    short.append(round(t))
shift = [abs(p - q) for p, q in zip(short, (1473, 1760, 1369, 1552))]
near("shift lo", min(shift), 35)
near("shift hi", max(shift), 69)
gap = [abs(p - q) for p, q in zip((1473, 1760, 1369, 1552), (1480, 1802, 1300, 1478))]
near("gap lo", min(gap), 7)
near("gap hi", max(gap), 74)

# constants of (38.139) in place of Table 10
s = 2 * T2["H2"] + T2["O2"] - 2 * T2["H2O"]
rows("water T2 a", solve(lambda t: water(t, 0.000189, s)), 1525)
rows("water T2 b", solve(lambda t: water(t, 0.00181, s)), 1834)
rows("nh3 T2", solve(lambda t: nh3(t, 3 * T2["H2"] + T2["N2"] - 2 * T2["NH3"]), 500, 1500), 1118)

# equation (26) of the print: sign of the last term
eps, l0, T1, pi_ = 0.012, 6000.0, 250.0, 30.0
p = lambda t: 1e-3 * 2.718281828 ** (l0 / R * (1 / 250.0 - 1 / t))
lm = lambda t: l0 + 3.5 * t - eps * t * t - l0 * p(t) / pi_
corr = l0 / pi_ * d(p, T1)
near("26 minus", (3.5 - d(lm, T1) - corr) / (2 * T1), eps, 1e-6)

# exercise
f = lambda t: 1.75 * log10(t) + 1.3 - 2625 / t - log10(0.325 / 1.2e-4)
near("ex root", round(solve(f, 500, 1500), 1), 871.3)
for t, v in ((850, -0.0944), (900, 0.1206), (871, -0.0014), (872, 0.0030)):
    near("ex f(%d)" % t, round(f(t), 4), v, 2e-4)

# numbers added in the text: differences, short form against observation, classes
for t, obs, v in ((1508, 1480, 28), (1809, 1802, 7), (1323, 1300, 23), (1483, 1478, 5)):
    near("short gap", abs(t - obs), v)
near("NO printed gaps", 1825 - 1624, 201)
near("NO printed gaps 2", 2205 - 1898, 307)
near("NO recompute diff", 1624 - 1526, 98)
near("NO recompute diff 2", 1898 - 1770, 128)
near("NO 3.4", round(solve(lambda t: no(t, 1.0, 1.4))), 1987)
near("NO 3.4 diff", 2162 - 1987, 175)
# equation (26) used on p. 16: ammonia, eps*T1 = 7,6 needs the minus sign
last = 5265 * 6580 * 4.21 / (R * 273 ** 2 * 113)
near("p16 minus", (3.5 + 20.2 - last) / 2, 7.6, 2e-2)
assert abs((3.5 + 20.2 + last) / 2 - 7.6) > 5

# After review: the chemical potential in (38.126), and the sizes of the differences
mu0 = [1000.0, -400.0, 2500.0]                   # any mu0 that obeys the gas equilibrium with ln c
lnc = [-1.3, 0.4, 0.9]
T = 800.0
shift = (-R * T * S(lnc) - S(mu0)) / nu[0]
mu0[0] += shift                                  # now sum nu (mu0 + RT ln c) = 0
near("gas equilibrium", S([m + R * T * c for m, c in zip(mu0, lnc)]), 0.0, 1e-9)
xi = [-6.0, -7.5, -9.0]
near("38.126 from mu", S([m + R * T * x for m, x in zip(mu0, xi)]), R * T * (S(xi) - S(lnc)), 1e-12)
near("NH3 printed gap", 1293 - 893, 400)
near("NH3 gap, recomputed", 1293 - round(solve(nh3, 500, 1500)), 422)
near("NO gap, recomputed 1", 1825 - round(solve(lambda t: no(t, 0.37))), 299)
near("NO gap, recomputed 2", 2205 - round(solve(lambda t: no(t, 1.0))), 435)

print("FAILED " + ", ".join(fails) if fails else "PASS")
