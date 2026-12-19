"""ep227_clausius.py: Clausius 1862 on the conduction of heat (ch22/ep227.md): the split of Maxwell's (A), the profile T^(3/2), the numbers of K,
the comparison with lead, dates. Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep227_clausius.py   (sympy)"""
import datetime as dt
import math
import sympy as sp

N_ = 0


def ok(c, m=""):
    global N_
    N_ += 1
    if not c:
        import sys
        raise SystemExit("FAIL line %d: %s" % (sys._getframe(1).f_lineno, m))


D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d, w in [(D(1860, 4, 25), "Wed"), (D(1862, 4, 21), "Mon"), (D(1866, 5, 31), "Thu"), (D(1866, 5, 16), "Wed"), (D(1866, 12, 17), "Mon")]:
    ok(WD[d.weekday()] == w, d)
ok((D(1862, 4, 21) - D(1860, 4, 25)).days == 726)
ok((D(1866, 5, 31) - D(1862, 4, 21)).days == 1501)
ok((D(1866, 5, 31) - D(1866, 5, 16)).days == 15)

# ---- Maxwell's (A) and (B) as Clausius copies them; the split of (A)
x = sp.symbols("x")
k, m, N0, eps = sp.symbols("k m N0 epsilon", positive=True)
u = sp.Function("u")(x)
N = sp.Function("N")(x)
ell = N0 * eps / N                                                  # l = (N0/N) eps
A = -sp.Rational(1, 3) * sp.diff(sp.Rational(1, 2) * k * m * N * u ** 3 * ell, x)
ok(sp.simplify(A + sp.Rational(1, 2) * k * m * N0 * u ** 2 * sp.diff(u, x) * eps) == 0)       # (A) = -(1/2) k m N0 u^2 u' eps
B = -sp.Rational(1, 3) * sp.diff(m * N * u * ell, x)
ok(sp.simplify(B + sp.Rational(1, 3) * m * N0 * sp.diff(u, x) * eps) == 0)                    # (B): the mass that crosses is not zero when u' is not zero
simple = -sp.Rational(1, 3) * (N * u * ell) * sp.diff(sp.Rational(1, 2) * k * m * u ** 2, x)   # energy gradient only, no mass flow
ok(sp.simplify(simple + sp.Rational(1, 3) * k * m * N0 * u ** 2 * sp.diff(u, x) * eps) == 0)
ok(sp.simplify(A - simple - B * sp.Rational(1, 2) * k * u ** 2) == 0)                          # (A) = simple count + (mass flux B) x (energy per unit mass)
ok(sp.Rational(1, 3) < sp.Rational(5, 12) < sp.Rational(1, 2) and sp.Rational(5, 12) / sp.Rational(1, 2) == sp.Rational(5, 6) and sp.Rational(5, 12) / sp.Rational(1, 3) == sp.Rational(5, 4))

# ---- (XIII) to (56) and the temperature profile
T, T0, u0, C, C1, xx = sp.symbols("T T0 u0 C C1 xx", positive=True)
G13 = -sp.Rational(5, 12) * k * m * N0 * u ** 2 * sp.diff(u, x) * eps
uT = u0 * sp.sqrt(T / T0)
dGdT = sp.Rational(5, 12) * sp.Rational(1, 2) * k * m * N0 * u0 ** 3 * eps / T0 * sp.sqrt(T / T0)       # coefficient of -dT/dx
ok(sp.simplify(dGdT - sp.Rational(5, 24) * k * m * N0 * u0 ** 3 * eps / T0 * sp.sqrt(T / T0)) == 0)    # (56)
ok(sp.Rational(5, 12) * sp.Rational(1, 2) == sp.Rational(5, 24))
# u^2 du/dx = const  =>  u^3 linear  =>  T^(3/2) linear (u^2 proportional to T)
Cc, Dd = sp.symbols("Cc Dd", positive=True)
sol = (3 * Cc * xx + Dd) ** sp.Rational(1, 3)
ok(sp.simplify(sol ** 2 * sp.diff(sol, xx) - Cc) == 0)
ok(sp.simplify((sol ** 2) ** sp.Rational(3, 2) - (3 * Cc * xx + Dd)) == 0)

# ---- (45): the path for one speed, against the law of speeds
ok(abs((3 / 4) / (1 / math.sqrt(2)) - 1.0607) < 0.0001)              # eps = 3/(4 pi rho^2 N0) against 1/(sqrt2 pi s^2 N)
ok(abs((4 / 3) / math.sqrt(2) - 0.9428) < 0.0001 and abs(math.sqrt(2) / (4 / 3) - 1.0607) < 0.0001)
# ---- the numbers of K
ok(abs(5 / 12 * 485 - 202.08) < 0.01 and abs(202.1 * 0.21803 - 44.06) < 0.01 and abs(0.1686 * 1.2932 - 0.21803) < 1e-5)
ok(abs(44.06 / 16e6 / (11 / 4e6) - 1) < 0.0016, 44.06 / 16e6 / (11 / 4e6))          # 2.754e-6 against 2.75e-6
ok(abs(167.49 / 44.06 - 3.801) < 0.001)
ok(abs(25.4e-3 / 400000 - 6.35e-8) < 1e-12 and abs(1 / (25.4e-3 / 400000) - 15.748e6) < 1e3 and abs(16e6 / 15.748e6 - 1.016) < 0.001)
ok(abs(447000 / 400000 - 1.1175) < 1e-4 and abs(400000 / 389000 - 1.0283) < 1e-4)
ok(abs(11 * 3600 / 4e6 - 0.0099) < 1e-9 and abs(14 / 0.0099 - 1414.1) < 0.1)
ok(abs(1e7 / 7000 - 1428.6) < 0.1 and abs(7000 / 1400 - 5.0) < 1e-9)
ok(abs(0.4536 - 0.45359237) < 2e-5 and 4356 != 4536 and sorted(str(4356)) == sorted(str(4536)))   # "4356" of the machine text and .4536 of the print: same digits
# ---- stage R: p. 32 of Part II (the table of resistances) against the note of Niven
ok(abs(0.0198 / 0.0040 - 4.95) < 1e-9 and abs(1400 * 0.0198 / 0.0040 - 6930) < 1e-6)
ok(abs(1e7 / (3600 * 0.4536) - 6124) < 0.5 and abs(40000 / (0.0198 * 3600 * 0.4536) - 1237) < 0.5)
print("PASS (%d checks)" % N_)
