# ep246_estar.py  -  episode 24.6. Run: python -X utf8 -I ep246_estar.py   (last line: PASS)
# E* of p. 367 (one-atom gas, normalised Maxwell form) and its relation to E.
import sympy as sp

m, T, V, N, h = sp.symbols('m T V N h', positive=True)
u, v, w = sp.symbols('u v w', real=True)
fs = sp.exp(-3 * m / (4 * T) * (u**2 + v**2 + w**2)) / (V * (4 * sp.pi * T / (3 * m)) ** sp.Rational(3, 2))   # f* of p. 367

def I3(e):
    return sp.integrate(sp.integrate(sp.integrate(e, (u, -sp.oo, sp.oo)), (v, -sp.oo, sp.oo)), (w, -sp.oo, sp.oo))

assert sp.simplify(V * I3(fs) - 1) == 0                                   # normalised: the integral of f* ds dsigma is 1 (dsigma gives the factor V)
assert sp.simplify(V * I3(fs * (u**2 + v**2 + w**2)) - 2 * T / m) == 0   # mean of c^2 is 2T/m: T is the mean vis viva m c^2/2
Estar1 = sp.simplify(V * I3(fs * sp.log(fs)))                             # N = 1
target = -sp.log(V * (4 * sp.pi * T / (3 * m)) ** sp.Rational(3, 2)) - sp.Rational(3, 2)
assert sp.simplify(sp.expand_log(Estar1 - target, force=True)) == 0
print("s1 N = 1: E* = integral of f* log f* = -log[V (4 pi T/3m)^(3/2)] - 3/2 (exact, sympy)")
# for N molecules: E* = N times that value (p. 367), and E = integral of f log f with f = N f*  gives E* - E = - N log N
Ncase = sp.simplify(N * Estar1)
E_of_f = sp.simplify(N * V * I3(fs * sp.log(N * fs)))                     # E = integral of f log f, f = N f*, integral over x of the volume V
assert sp.simplify(sp.expand_log(E_of_f - (Ncase + N * sp.log(N)), force=True)) == 0
assert sp.simplify(sp.expand_log((Ncase) - E_of_f + N * sp.log(N), force=True)) == 0
print("s2 E = N log N + E*, so E* - E = - N log N (exact, sympy)")
# (95)/(96) for r = 1, chi = 0, h = 3/(2T): E*/N = log A - 3/2 with A = 1/((2 pi/(m h))^(3/2) V)
A = 1 / ((2 * sp.pi / (m * h)) ** sp.Rational(3, 2) * V)
E96 = (sp.log(A) - sp.Rational(3, 2)).subs(h, 3 / (2 * T))
assert sp.simplify(sp.expand_log(E96 - target, force=True)) == 0
print("s3 (96) with r = 1, chi = 0, h = 3/(2T) gives the same value (exact, sympy)")
# sign: E* = -log(phase volume factor) - 3/2 falls when T grows or V grows: numeric check
import math
Ev = lambda Tv, Vv, mv=1.0: -math.log(Vv * (4 * math.pi * Tv / (3 * mv)) ** 1.5) - 1.5
assert Ev(1, 1) > Ev(2, 1) > Ev(4, 1) and Ev(1, 1) > Ev(1, 2)
print("s4 E* falls when T grows or V grows (m = 1): E*(T=1,V=1) = %.5f, E*(2,1) = %.5f, E*(4,1) = %.5f, E*(1,2) = %.5f" % (Ev(1, 1), Ev(2, 1), Ev(4, 1), Ev(1, 2)))
# s5: -E*/N has dT-coefficient 3/(2T) and dV-coefficient 1/V; for an ideal one-atom gas dQ = (3/2) N k dT + p dV with p V = N k T gives dS/(N k) = (3/2) dT/T + dV/V
dminus = -Estar1
assert sp.simplify(sp.diff(dminus, T) - sp.Rational(3, 2) / T) == 0 and sp.simplify(sp.diff(dminus, V) - 1 / V) == 0
print("s5 d(-E*/N)/dT = 3/(2T) and d(-E*/N)/dV = 1/V: the coefficients of dS/(N k) of an ideal one-atom gas (exact, sympy)")
print("PASS")
