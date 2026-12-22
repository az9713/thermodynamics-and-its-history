"""Checks for ch36 task quanta: Einstein 1905 (Ann. 17) and Lenard 1902 (Ann. 8).
R and c are NOT printed by Einstein; the values here are modern, not from the source."""
from math import pi, sqrt, exp, lgamma, log
import sympy as sp

R, c = 8.31e7, 3.0e10                      # erg/(mol K), cm/s (not from the source)
beta, alpha_print = 4.866e-11, 6.10e-56    # as printed, p. 136
alpha = 6.10e-57                           # value that the print's own N needs
fails = []

def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)

# Section 2: N
N_print_alpha = beta / alpha_print * 8 * pi * R / c**3
N = beta / alpha * 8 * pi * R / c**3
ok(abs(N_print_alpha / 6.17e22 - 1) < 0.005, f"printed alpha gives N={N_print_alpha:.3e}: 10 times below the printed 6,17e23")
ok(abs(N / 6.17e23 - 1) < 0.005, f"alpha=6.10e-57 gives N={N:.3e}")
ok(abs(1 / 6.17e23 / 1.62e-24 - 1) < 0.005, f"1/N={1/6.17e23:.3e} g")
h = R * beta / 6.17e23
ok(abs(h / 6.55e-27 - 1) < 0.003, f"h=R beta/N={h:.3e} erg s")
ok(abs(8 * pi * h / c**3 / alpha - 1) < 0.005, f"8 pi h/c^3={8*pi*h/c**3:.3e}")
ok(abs(6.55e-27 / 1.346e-16 / beta - 1) < 0.001, "beta=h/k with Planck 1901 h, k")

# Section 4: entropy from Wien's law
rho, nu, al, be, E, v, v0, dnu = sp.symbols("rho nu alpha beta E v v0 dnu", positive=True)
phi = -rho / (be * nu) * (sp.log(rho / (al * nu**3)) - 1)
invT = -sp.log(rho / (al * nu**3)) / (be * nu)
ok(sp.simplify(sp.diff(phi, rho) - invT) == 0, "d phi / d rho = 1/T")
ok(sp.limit(phi.subs({al: 1, be: 1, nu: 1}), rho, 0, "+") == 0, "phi -> 0 for rho -> 0")
S = lambda V: V * phi.subs(rho, E / (V * dnu)) * dnu
dS = sp.expand_log(S(v) - S(v0), force=True) - E / (be * nu) * sp.expand_log(sp.log(v / v0), force=True)
ok(sp.simplify(dS) == 0, "S-S0 = E/(beta nu) ln(v/v0)")

# Section 6: mean size of the quantum (Wien's law over 0..infinity)
x = sp.symbols("x", positive=True)
T = sp.symbols("T", positive=True)
I3 = sp.integrate(x**3 * sp.exp(-be * x / T), (x, 0, sp.oo))
I2 = sp.integrate(x**2 * sp.exp(-be * x / T), (x, 0, sp.oo))
RN = sp.symbols("RN", positive=True)
ok(sp.simplify(RN * be * I3 / I2 - 3 * RN * T) == 0, "mean quantum = 3 (R/N) T")

# Section 8: volts
F = 9.6e3                                   # printed E, emu per gram equivalent
Pi_emu = R * beta * 1.03e15 / F
volts = Pi_emu * 1e-8
ok(abs(volts - 4.3) < 0.06, f"Pi*1e-8 = {volts:.3f} V; the print says Pi*1e7 (misprint), Pi*1e7 = {Pi_emu*1e7:.2e}")

# Section 9: ionisation
rbn = R * beta * c / 1.9e-5
ok(abs(rbn / 6.4e12 - 1) < 0.01, f"R beta nu at 1.9e-5 cm = {rbn:.3e} erg")
J = 10 * 1e8 * F
ok(abs(J / 9.6e12 - 1) < 1e-9, f"Stark 10 V -> J <= {J:.2e} erg")

# Lenard 1902
volt = lambda vel: vel**2 / (2e8 * 1e7)     # footnote p.164 with eps/mu = 1e7 (p.184)
for vel in (4e7, 8e7, 12e7):
    print(f"     v={vel:.0e} cm/s -> {volt(vel):.2f} V")
ok(abs(volt(8e7) - 3.2) < 0.01, "8e7 cm/s = 3.2 V (Lenard: '3 Volt')")
cols = {"C": (0.000, 0.049, 0.67, 0.28), "Pt": (0.000, 0.155, 0.65, 0.21), "Al": (0.004, 0.151, 0.49, 0.35)}
half = 0.0005 + 0.0005 + 0.005 + 0.005
for k, col in cols.items():
    print(f"     Table XVIII {k}: sum {sum(col):.3f}; rounding limit {half}")
ok(abs(sum(cols["C"]) - 1) <= half and abs(sum(cols["Al"]) - 1) <= half, "C and Al sums agree with 1,00")
ok(abs(sum(cols["Pt"]) - 1) > half, "Pt sum 1.015 does not agree with printed 1,00")

ratio = 2.76 / 0.041
ok(abs(ratio - 70) < 5, f"Table X carbon arc intensity ratio {ratio:.0f}:1 (Lenard: about 70:1)")

def zero(x1, u1, x2, u2):
    return x1 + (x2 - x1) * u1 / (u1 - u2)
z8 = zero(-1.10, 0.000189, -1.20, -0.00138)
z9 = zero(-0.825, 0.00172, -0.91, -0.000136)
ok(-1.13 < z8 < -1.10, f"Table VIII zero (linear interpolation) {z8:.3f} V")
ok(-0.91 < z9 < -0.89, f"Table IX zero (linear interpolation) {z9:.3f} V")

# Modern, not from the source: Bose counts in M modes tend to Poisson in the Wien limit
def negbin(n, M, nbar):
    return exp(lgamma(n + M) - lgamma(n + 1) - lgamma(M) + n * log(nbar / (1 + nbar)) - M * log(1 + nbar))
def poisson(n, mean):
    return exp(n * log(mean) - mean - lgamma(n + 1))
mean, M = 5.0, 10**6
tv = 0.5 * sum(abs(negbin(n, M, mean / M) - poisson(n, mean)) for n in range(60))
ok(tv < 1e-5, f"total variation negbin vs Poisson (nbar={mean/M:.0e}) = {tv:.1e}")

assert not fails, fails
print("PASS")
