"""Episode 18.9: dates, the algebra of Clausius 1862, and the Earth numbers of Thomson 1862.

Self-contained: standard library and SymPy only. Prints PASS at the end.
A FLAG line asserts the printed value and the recomputed value, never that they are equal.
"""
from datetime import date
import math
import sympy as sp

N_CHECKS = 0


def chk(name, ok, detail=""):
    global N_CHECKS
    N_CHECKS += 1
    print(("ok   " if ok else "FAIL ") + name + (" " + detail if detail else ""))
    assert ok, name


def days(a, b):
    return (b - a).days


# ---------------- A. dates ----------------
d_reply = date(1856, 11, 16)    # reply of Clausius, Phil. Mag. 12 p. 463 (episode 18.8)
d_zurich = date(1862, 1, 27)    # Annalen 116 p. 73, head
d_edinb = date(1862, 4, 28)     # Trans. RSE 23 p. 157, head
d_samaden = date(1863, 8, 25)   # Annalen 120 p. 426, head
chk("27 Jan 1862 is a Monday", d_zurich.strftime("%A") == "Monday")
chk("28 Apr 1862 is a Monday", d_edinb.strftime("%A") == "Monday")
chk("25 Aug 1863 is a Tuesday", d_samaden.strftime("%A") == "Tuesday")
chk("16 Nov 1856 is a Sunday", d_reply.strftime("%A") == "Sunday")
chk("days reply -> Zurich = 1898", days(d_reply, d_zurich) == 1898)
chk("days Zurich -> Edinburgh = 91", days(d_zurich, d_edinb) == 91)
chk("days Edinburgh -> Samaden = 484", days(d_edinb, d_samaden) == 484)
chk("days Zurich -> Samaden = 575", days(d_zurich, d_samaden) == 575)
d_zuerich65 = date(1865, 4, 24)  # Annalen 125 p. 353, head
chk("24 Apr 1865 is a Monday", d_zuerich65.strftime("%A") == "Monday")
chk("days Zurich 1862 -> Zurich 1865 = 1183", days(d_zurich, d_zuerich65) == 1183)
chk("days Samaden -> Zurich 1865 = 608", days(d_samaden, d_zuerich65) == 608)
chk("Edinburgh reading is after the Zurich reading", d_edinb > d_zurich)

# ---------------- B. algebra of Clausius 1862 ----------------
T, X = sp.symbols("T X", positive=True)
H = sp.Function("H")(T, X)
M = sp.diff(H, T)
N = sp.diff(H, X)
# (18.487): mixed partials of H agree (premise P1, C2)
chk("(18.487) dM/dX = dN/dT", sp.simplify(sp.diff(M, X) - sp.diff(N, T)) == 0)
# (18.488) left minus right, with (18.487) used, leaves -N/T^2
lhs = sp.diff(M / T, X)
rhs = sp.diff(N / T, T)
diff_lr = sp.simplify(lhs - rhs)
chk("(18.488) lhs - rhs = +N/T^2 after (18.487), so lhs = rhs forces N = 0", sp.simplify(diff_lr - N / T**2) == 0)
# generic M, N with only the integrability condition imposed: solve for N
Mf = sp.Function("Mf")(T, X)
Nf = sp.Function("Nf")(T, X)
expr = sp.diff(Mf / T, X) - sp.diff(Nf / T, T)
expr_sub = sp.simplify(expr.subs(sp.diff(Mf, X), sp.diff(Nf, T)).doit())
chk("(18.489) integrability + (18.488) give lhs - rhs = Nf/T^2", sp.simplify(expr_sub - Nf / T**2) == 0)
# converse: H = H(T) gives N = 0 and a closed form dH/T
h = sp.Function("h")(T)
chk("H(T) alone gives N = 0", sp.diff(h, X) == 0)
# perfect gas, §6: p v = R T, J = 0, (14) (1/A) dZ = (dp/dT) dv  with Z = A R log v
R, A, v = sp.symbols("R A v", positive=True)
p = R * T / v
Z = A * R * sp.log(v)
chk("perfect gas: (1/A) dZ/dv = dp/dT", sp.simplify(sp.diff(Z, v) / A - sp.diff(p, T)) == 0)
# (28), (26), (29): body of mass m, constant c, no heat from outside
m, c, T0 = sp.symbols("m c T0", positive=True)
Tv = sp.symbols("Tv", positive=True)
int_dH_over_T = sp.integrate(m * c / Tv, (Tv, T0, T))          # (26)
Z_minus_Z0 = -int_dH_over_T                                     # (28) with dQ = 0
chk("(29) Z - Z0 = m c log(T0/T)", sp.simplify(Z_minus_Z0 - m * c * sp.log(T0 / T)) == 0 or
    sp.simplify(sp.expand_log(Z_minus_Z0 - m * c * sp.log(T0 / T), force=True)) == 0)
# sign change between the two conventions: dQ(1862, given out) = - dQ(1865, taken in)
dQ65, dHs, dZs = sp.symbols("dQ65 dHs dZs")
eq62 = (-dQ65 + dHs) / T + dZs          # (II)-form of 1862 with dQ_1862 = -dQ_1865
dZ_solved = sp.solve(sp.Eq(eq62, 0), dZs)[0]
chk("sum Y+Z has dS = dQ(taken in)/T", sp.simplify(dHs / T + dZ_solved - dQ65 / T) == 0)

# ---------------- C. Thomson 1862, Trans. RSE 23 pp. 160-163 ----------------
kappa = 400.0        # ft^2 / yr, p. 162
G = 1.0 / 50.0       # deg F per ft, p. 158 and p. 159


def age(V, g=G, k=kappa):
    return V * V / (math.pi * k * g * g)


t10 = age(10000.0)
t7 = age(7000.0)
print("age V=10000: %.4g yr (printed 200,000,000)" % t10)
print("age V=7000 : %.4g yr (printed 98,000,000)" % t7)
chk("V=10000 age within 1% of printed 200,000,000", abs(t10 / 2.0e8 - 1) < 0.01, "ratio %.4f" % (t10 / 2.0e8))
chk("V=7000 age within 1% of printed 98,000,000", abs(t7 / 9.8e7 - 1) < 0.01, "ratio %.4f" % (t7 / 9.8e7))
chk("ages stand as (10000/7000)^2", abs(t10 / t7 - (10000 / 7000) ** 2) < 1e-9)
chk("printed ages 200/98 = 2.0408", abs(200 / 98 - 2.0408) < 1e-4)

# FLAG 1: the limits 20 and 400 million are not given by one set of inputs
rows = {}
for label, g in [("1/15", 1 / 15), ("1/20", 1 / 20), ("1/50", 1 / 50), ("1/100", 1 / 100), ("1/110", 1 / 110)]:
    rows[label] = age(7000.0, g)
    print("  V=7000 G=%s: %.3g yr" % (label, rows[label]))
chk("FLAG limits: recomputed G=1/100 age is 3.9e8, printed limit is 4.0e8",
    abs(rows["1/100"] - 3.9e8) < 0.05e8)
chk("FLAG limits: recomputed G=1/20 age is 1.6e7, printed limit is 2.0e7",
    abs(rows["1/20"] - 1.6e7) < 0.05e7)
chk("FLAG limits: recomputed G=1/110 age is 4.7e8 (above the printed 4.0e8)",
    abs(rows["1/110"] - 4.7e8) < 0.05e8)
G_for_20m = math.sqrt(7000.0 ** 2 / (math.pi * kappa * 2.0e7))
print("  G that gives 2.0e7 yr at V=7000: 1/%.1f" % (1 / G_for_20m))
chk("G for 2.0e7 yr is 1/22.6, between 1/20 (1.6e7 yr) and 1/50 (9.7e7 yr)", abs(1 / G_for_20m - 22.6) < 0.1)
# notice of 28 Apr 1862 (Proc. RSE 4 pp. 610-611): 50 to 500 million; paper: 20 to 400 million
chk("ratio of lower limits 50/20 = 2.5", abs(50 / 20 - 2.5) < 1e-12)
chk("ratio of upper limits 500/400 = 1.25", abs(500 / 400 - 1.25) < 1e-12)

# Section 16: t = 1e8 yr, V = 7000
t = 1.0e8
V = 7000.0
scale = math.sqrt(math.pi * kappa * t)
print("sqrt(pi kappa t) = %.1f (printed 354000)" % scale)
chk("354000 within 0.2% of sqrt(pi*400*1e8)", abs(scale / 354000 - 1) < 0.002)
chk("160000000000 = 4 kappa t", 4 * kappa * t == 1.6e11)
g0 = V / scale
print("surface gradient 1/%.2f deg per ft (printed 1/51)" % (1 / g0))
chk("surface gradient is 1/50.6", abs(1 / g0 - 50.64) < 0.02)
g400 = g0 * math.exp(-(400000.0 ** 2) / (4 * kappa * t))
print("gradient at 400,000 ft: 1/%.1f (printed 1/141)" % (1 / g400))
chk("FLAG 1/141: recomputed 1/137.7, printed 1/141 (difference 2.4%)",
    abs(1 / g400 - 137.7) < 0.1 and abs(141 / (1 / g400) - 1.024) < 0.002)
g800 = g0 * math.exp(-(800000.0 ** 2) / (4 * kappa * t))
chk("at 800,000 ft the factor is below 1/50 (0.0183)", math.exp(-4) < 0.02 and abs(math.exp(-4) - 0.0183) < 0.0001)
chk("at 800,000 ft the gradient is below 1/2550 (recomputed 1/%.0f)" % (1 / g800), g800 < 1 / 2550.0)
# Section 17: 10,000 yr, V = 7000
g_1e4 = V / math.sqrt(math.pi * kappa * 1.0e4)
print("gradient after 10,000 yr: %.3f deg per ft (printed 2)" % g_1e4)
chk("gradient after 10,000 yr is 1.975 (printed 2)", abs(g_1e4 - 1.975) < 0.005)
# Section 18 table: gradient goes as 1/sqrt(t)
for tt, gg in [(1e4, 2.0), (4e4, 1.0), (1.6e5, 0.5), (4e6, 0.1), (1e8, 0.02)]:
    chk("table t=%.3g yr gives %.3g deg/ft" % (tt, gg), abs(2.0 * math.sqrt(1e4 / tt) - gg) < 1e-12)
chk("96,000,000 = 100,000,000 - 4,000,000", 100000000 - 4000000 == 96000000)
chk("sqrt(4e6/1e8) = 1/5", abs(math.sqrt(4e6 / 1e8) - 0.2) < 1e-12)
# Section 10, Poisson: excess V = G sqrt(pi kappa t) for 1250 and 5000 yr
v1250 = G * math.sqrt(math.pi * kappa * 1250)
v5000 = G * math.sqrt(math.pi * kappa * 5000)
print("Poisson excess: %.2f and %.2f deg F (printed 25 to 50)" % (v1250, v5000))
chk("Poisson excess 25.07 and 50.13", abs(v1250 - 25.07) < 0.01 and abs(v5000 - 50.13) < 0.01)

# The PDE and the Fourier solution (p. 161-162)
x, tt_, K, VV = sp.symbols("x t K V", positive=True)
vsol = sp.erf(x / (2 * sp.sqrt(K * tt_)))   # v - v0 = V erf(...), unit V
chk("Fourier equation dv/dt = K d2v/dx2 holds",
    sp.simplify(sp.diff(vsol, tt_) - K * sp.diff(vsol, x, 2)) == 0)
dvdx = sp.diff(vsol, x)
chk("dv/dx = (1/sqrt(pi K t)) exp(-x^2/(4Kt))",
    sp.simplify(dvdx - sp.exp(-x**2 / (4 * K * tt_)) / sp.sqrt(sp.pi * K * tt_)) == 0)
z = sp.symbols("z")
chk("integral of exp(-z^2) from 0 to oo is sqrt(pi)/2",
    sp.simplify(sp.integrate(sp.exp(-z**2), (z, 0, sp.oo)) - sp.sqrt(sp.pi) / 2) == 0)

# ---------------- D. Clausius 1863 p. 452: sense of the non-decrease, contact heating ----------------
# (18.496): sum of Verwandlungswerthe changes by m c [log(T1/T0) - (T1 - T0)/Ts], Ts >= T1 > T0
u = sp.symbols("u", positive=True)
f = sp.log(u) - 1 + 1 / u
chk("f(1) = 0", f.subs(u, 1) == 0)
chk("f'(u) = 1/u - 1/u^2", sp.simplify(sp.diff(f, u) - (1 / u - 1 / u**2)) == 0)
for uu in [1.0001, 1.1, 1.5, 2.0, 10.0]:
    chk("f(%.4g) > 0" % uu, float(f.subs(u, uu)) > 0)
T0v, T1v, Tsv = 273.15, 373.15, 373.15
bracket = math.log(T1v / T0v) - (T1v - T0v) / Tsv
print("bracket for 273.15 -> 373.15 K with Ts = 373.15 K: %.4f" % bracket)
chk("bracket is 0.0440", abs(bracket - 0.0440) < 0.00005)
# raising Ts above T1 raises the bracket's subtracted term down: the bracket grows with Ts
chk("bracket grows with Ts", math.log(T1v / T0v) - (T1v - T0v) / 500.0 > bracket)
# The 1854 and 1862 sum is a sum over terms of 1/T2 - 1/T1 > 0 for T1 > T2 > 0 (p. 108)
chk("1/T2 - 1/T1 > 0 for T1 > T2 > 0", (1 / 300.0 - 1 / 400.0) > 0)

print("PASS (%d checks)" % N_CHECKS)
