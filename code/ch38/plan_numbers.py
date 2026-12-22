"""Numbers and identities that CH38-PLAN.md states. Writes no file. Last line: PASS."""
from math import exp, isclose, log, log10, pi, sqrt
import sympy as sp

R = 1.985                       # cal/(K gram-atom), the value behind 3R = 5.955
BETA, C_UM = 4.86e-11, 3e14     # Einstein 1907: h/k in s K; light in micrometres per second


def near(name, value, target, rel=0.01):
    print(f"{name}: {value:.4g} (plan {target})")
    assert isclose(value, target, rel_tol=rel), name


def solve(f, lo, hi):
    assert f(lo) * f(hi) < 0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return lo


def g(u): return 1.0 if u < 1e-6 else u * u * exp(-u) / (1 - exp(-u))**2
def one(th, T, top=3 * R): return top * g(th / T)
def two(th, T): return 1.5 * R * (g(th / T) + g(th / (2 * T)))


# 38.1 Weber: heat per gram, difference quotient, midpoint -------------------------------
near("Weber C, group VI", 51.92 / (3.562 * 99.8), 0.1461)
near("gamma, last interval", (61.70 - 46.57) / 50.0, 0.3026)
near("its midpoint, deg C", (232.0 + 282.0) / 2, 257.0, 1e-9)
near("heat per gram, 232 deg", 165.78 / 3.562, 46.54, 1e-4)
near("12 gamma, 58.3 deg", 12 * 0.1532, 1.838, 1e-3)

# 38.2 The free constant and the two limits ----------------------------------------------
T, a, b, B, U0, k = sp.symbols("T a b B U0 k", positive=True)
U = U0 + a * T + b * T**2
A = U0 - a * T * sp.log(T) - b * T**2 + B * T
assert sp.simplify(A - U - T * sp.diff(A, T)) == 0
assert sp.limit(A - U, T, 0) == 0                                 # A meets U for every a and B
assert sp.limit(sp.diff(A, T), T, 0) == sp.oo                      # a > 0: slope of A diverges
A0, V0 = A.subs(a, 0), U.subs(a, 0)
assert sp.limit(sp.diff(A0, T) - sp.diff(V0, T), T, 0) == B        # so (8) says a = 0 and B = 0
F = sp.Function("F")(T)
E_of = lambda f: f - T * sp.diff(f, T)
assert sp.simplify(E_of(F - k * T) - E_of(F)) == 0                 # F -> F - kT: no trace in E or C
print("free constant, limits and counterexample: identities hold")
near("sulphur, A = 0 at T0, K", sqrt(1.57 / 1.15e-5), 369.5)

# 38.3 The gas equation and ammonia ------------------------------------------------------
x_eq = lambda K: -2625 / K + 1.75 * log10(K) + 1.3 - log10(0.325 / 1.2e-4)
near("ammonia, printed equation, x = 1.2e-4, K", solve(x_eq, 500, 1500), 871)
near("24000 / (2 * 4.571)", 24000 / (2 * 4.571), 2625, 2e-3)
near("sqrt(0.75^3 * 0.25)", sqrt(0.75**3 * 0.25), 0.325, 2e-3)

# 38.5 Ammonia, four numbers at 1000 deg C -----------------------------------------------
K1 = 1273.0
near("equation of 1906, volume percent", 32.5 * 10**(2625 / K1 - 1.75 * log10(K1) - 1.3), 0.00069, 0.03)
near("Jost's fit, volume percent", 100 * 10**(3065 / K1 - 6.918), 0.0031, 0.03)
near("Jost's fit, x = 1.2e-4, K", 3065 / (log10(1.2e-4) + 6.918), 1023)
near("Haber and Le Rossignol, Kp 1.48e-4, volume percent", 32.5 * 1.48e-4, 0.0048)
near("their pair 0.0048 / 0.0032", 0.0048 / 0.0032, 1.5)
near("0.012 / 0.0048", 0.012 / 0.0048, 2.5)

# 38.4 Einstein 1907 and the twelve points ------------------------------------------------
near("beta nu at 11.0 um, K", BETA * C_UM / 11.0, 1325.5)
near("beta nu from c = 1.838 at 331.3 K", solve(lambda t: one(t, 331.3, 5.94) - 1.838, 800, 2000), 1314)
D = [(222.4, .762), (262.4, 1.146), (283.7, 1.354), (306.4, 1.582), (331.3, 1.838), (358.5, 2.118),
     (413.0, 2.661), (479.2, 3.280), (520.0, 3.631), (879.7, 5.290), (1079.7, 5.387), (1258.0, 5.507)]
rms = lambda f, pts: sqrt(sum((c - f(t))**2 for t, c in pts) / len(pts))
near("rms, 1325.2 K", rms(lambda t: one(1325.2, t, 5.94), D), 0.145)
near("rms, 1293 K", rms(lambda t: one(1293, t, 5.94), D), 0.123)
near("theory at 222.4 K", one(1325.2, 222.4, 5.94), 0.549)
u = sp.symbols("u", positive=True)
gs = u**2 * sp.exp(-u) / (1 - sp.exp(-u))**2
assert sp.series(gs, u, 0, 4).removeO() == 1 - u**2 / 12
assert sp.limit(gs * sp.exp(u) / u**2, u, sp.oo) == 1
e0, th = sp.symbols("e0 theta", positive=True)
osc = th / (sp.exp(th / T) - 1)
assert sp.diff(osc + e0, T) == sp.diff(osc, T)                     # heats do not see a constant energy
assert sp.simplify(sp.diff(osc, T) - gs.subs(u, th / T)) == 0
print("limits of the formula and the constant that heats do not see: identities hold")

# 38.6 The lead run -----------------------------------------------------------------------
near("energy, cal", (0.1510 - 0.0066) * 1.586 * 0.2388 * 240, 13.13, 1e-3)
for dT, target in ((1.195, 5.61), (1.219, 5.50)):
    near(f"lead, rise {dT}", (12.99 / dT - 0.13) / (396.3 / 206.9), target, 2e-3)

# 38.7 Two ways to a frequency (silver, copper) -------------------------------------------
lam = lambda M, rho, kap: 1.08e3 * M**(1 / 3) * rho**(1 / 6) * sqrt(kap) * 1e4       # micrometres
near("silver from elasticity, um", lam(107.9, 10.5, 0.92e-12), 73)
near("silver from heat, a = 162 K, um", BETA * C_UM / 162, 90)
N = 7e23
pre = 2 * pi / sqrt(6) * (6 / pi)**(1 / 3) * 3e10 / N**(1 / 3)
near("prefactor", pre, 1.08e3)
melt = lambda C, Ts, M, V: C * sqrt(Ts / (M * V**(2 / 3)))
near("melting formula, copper, 1e12/s", melt(2.12, 1357, 63.6, 7.1), 5.1)
near("melting formula, iodine (print 1,4)", melt(2.12, 386, 126.9, 25.6), 1.25)

# 38.8 The slower fall and two terms ------------------------------------------------------
Cu = [(88, 3.38), (87, 3.33), (33.4, .538), (27.7, .324), (23.5, .223)]
near("copper 23.5 K, one term, 240", one(240, 23.5), 0.023, 0.03)
near("copper 23.5 K, two terms, 320", two(320, 23.5), 0.155, 0.02)
near("copper rms, two terms", rms(lambda t: two(320, t), Cu), 0.042, 0.05)
near("local power of T, copper 33.4 to 23.5 K", log(.538 / .223) / log(33.4 / 23.5), 2.5)
near("same, one term 240", log(one(240, 33.4) / one(240, 23.5)) / log(33.4 / 23.5), 6.6, 0.02)
near("KCl 26.9 K (print 0,70)", (two(232.4, 26.9) + two(203.2, 26.9)) / 2, 0.95)
near("NaCl 83.4 K (print 3,61)", (two(265.2, 83.4) + two(309.3, 83.4)) / 2, 3.55)
near("diamond 92 K, two terms", two(1940, 92), 0.009, 0.1)
near("Cp - Cv, copper, 273 K, cal", 5.72**2 * 273 * 1.4e-5, 0.125, 0.02)
assert sp.simplify(sp.diff(sp.Rational(3, 2) * (osc + osc.subs(th, th / 2)), T)
                   - sp.Rational(3, 2) * (gs.subs(u, th / T) + gs.subs(u, th / (2 * T)))) == 0

# 38.9 No sharp frequency -----------------------------------------------------------------
near("Einstein's ratio, sum cos^2 = 10", sqrt(10 / 8) * pi / 5, 0.70)
S = 26 / 3
near("same with 26/3 (block)", sqrt(S / 8) * pi / (S / 2), 0.755)
near("sum cos^2 in the 3 x 3 x 3 block", sum(i * i / (i * i + j * j + l * l) for i in (-1, 0, 1)
     for j in (-1, 0, 1) for l in (-1, 0, 1) if (i, j, l) != (0, 0, 0)), S, 1e-9)
near("N^(1/3), N = 7e23", N**(1 / 3), 8.9e7)
# A share of frequencies ~ nu^2 near zero gives a power law, not an exponential
h = lambda t, n=4000: sum(3 * ((i + .5) / n)**2 * g((i + .5) / n / t) for i in range(n)) / n
near("power of T for a share ~ nu^2, T/theta 0.02 to 0.04", log(h(.04) / h(.02)) / log(2), 3.0)
print("PASS")
