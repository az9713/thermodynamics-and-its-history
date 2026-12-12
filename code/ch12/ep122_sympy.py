"""Episode 12.2: the symbolic identities of ch12/ep122.md. Run from ROOT:  python -X utf8 -I code/ch12/ep122_sympy.py
Every identity that the proof of the law of cooling in vacuum (12.43) uses is asserted here; no 'dsolve ... has(exp)' test is used,
because it would not prove the uniqueness of the solution. The uniqueness is the Cauchy step (12.43d) and is proved in the text;
this file asserts each algebraic identity of that proof and the counterexample for a single step h.
Sections: A the speed from readings (measurement equation, pp. 230 to 231); B the law in vacuum from F; C the functional equation;
D the Cauchy step; E the case of one step h; F the limit case (Richmann's law); G the time law (p. 263). Last line: PASS."""
import sys
import sympy as sp

FAILS = []
N = [0]


def ok(label, cond):
    N[0] += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


# local letters of the episode (declared in the text of 12.2)
th, t, h, x, lam, n = sp.symbols("theta t h x lambda n", positive=True)       # theta enclosure, t excess (the memoir's letter), h a step
a, m, M = sp.symbols("a m M", positive=True)
Fp0 = sp.symbols("Fp0", positive=True)                                        # F'(0), the slope at the origin

# A. measurement equation, pp. 230 to 231 (printed with the letters A, m, alpha, beta, t = time in minutes)
A_, m_, al, be, tm = sp.symbols("A m_ alpha beta tau", positive=True)
T = A_ * m_ ** (al * tm + be * tm ** 2)
dT = sp.diff(T, tm)
ok("A1: d/dt [A m^(alpha t + beta t^2)] = ln(m) T (alpha + 2 beta t)", sp.simplify(dT - sp.log(m_) * T * (al + 2 * be * tm)) == 0)
T0 = A_ * m_ ** tm
ok("A2: if B = A m, C = A m^2, ... then T = A m^t: T(t+1) / T(t) = m", sp.simplify(T0.subs(tm, tm + 1) / T0 - m_) == 0)
ok("A3: the fit with beta = 0, alpha = 1 is the geometric progression of Newton", sp.simplify(T.subs({al: 1, be: 0}) - T0) == 0)

# B. the law in vacuum from F(x) = m a^x (p. 252)
F = lambda y: m * a ** y
V = F(th + t) - F(th)
ok("B1: F(theta + t) - F(theta) = m a^theta (a^t - 1)", sp.simplify(V - m * a ** th * (a ** t - 1)) == 0)
ok("B2: V(theta + h, t) / V(theta, t) = a^h for every t", sp.simplify(V.subs(th, th + h) / V - a ** h) == 0)
ok("B3: n/ln(a) = m turns F'(theta) = n a^theta into F(theta) = m a^theta + constant", sp.simplify(sp.diff(F(th), th) - (m * sp.log(a)) * a ** th) == 0)
ok("B4: V with M = m a^theta is M (a^t - 1)", sp.simplify(V - (m * a ** th) * (a ** t - 1)) == 0)

# C. the functional equation y(x + h) = y(x) y(h) for y = F'/F'(0) with F' = Fp0 a^x
y = lambda z: a ** z
ok("C1: y(x + h) = y(x) y(h) for y = a^x", sp.simplify(y(x + h) - y(x) * y(h)) == 0)
ok("C2: F'(theta + h) F'(0) = F'(theta) F'(h) for F' = Fp0 a^x",
   sp.simplify((Fp0 * a ** (th + h)) * Fp0 - (Fp0 * a ** th) * (Fp0 * a ** h)) == 0)

# D. the Cauchy step: u = ln y is additive and continuous => u(x) = lam x ; written as y(x) = y(x/n)^n
yy = sp.exp(lam * x)
ok("D1: y(x) = y(x/n)^n for y = exp(lam x)", sp.simplify(sp.powsimp(yy.subs(x, x / n) ** n, force=True) - yy) == 0)
u = lambda z: lam * z
ok("D2: u(x + h) = u(x) + u(h) for u = lam x", sp.simplify(u(x + h) - u(x) - u(h)) == 0)
# n u(x/n) = u(x): the identity that the additivity gives after n steps
ok("D3: n u(x/n) = u(x) for u = lam x", sp.simplify(n * u(x / n) - u(x)) == 0)
# integration of F'(x) = Fp0 exp(lam x): F(x) - F(0) = Fp0 (exp(lam x) - 1)/lam
ok("D4: d/dx [Fp0 (exp(lam x) - 1)/lam] = Fp0 exp(lam x)", sp.simplify(sp.diff(Fp0 * (sp.exp(lam * x) - 1) / lam, x) - Fp0 * sp.exp(lam * x)) == 0)
ok("D5: with a = exp(lam) and m = Fp0/lam, F(x) - F(0) = m (a^x - 1)",
   sp.simplify((Fp0 * (sp.exp(lam * x) - 1) / lam).subs(Fp0, m * lam) - m * (sp.exp(lam * x) - 1)) == 0)
ok("D6: V(theta, t) = (F(theta + t) - F(theta)) = (Fp0/lam) exp(lam theta) (exp(lam t) - 1)",
   sp.simplify((Fp0 * (sp.exp(lam * (th + t)) - 1) / lam - Fp0 * (sp.exp(lam * th) - 1) / lam) - (Fp0 / lam) * sp.exp(lam * th) * (sp.exp(lam * t) - 1)) == 0)

# E. one step h only: y(x) = a^x p(x) with p of period h (here h = 20 and p = 1 + eps sin(2 pi x / 20)) also satisfies the equation
eps = sp.symbols("epsilon", positive=True)
h0 = 20
p = lambda z: 1 + eps * sp.sin(2 * sp.pi * z / h0)
yp = lambda z: a ** z * p(z)
d20 = sp.simplify(sp.expand_trig(yp(x + h0) - yp(x) * yp(h0)))
ok("E1: y = a^x (1 + eps sin(2 pi x / 20)) satisfies y(x + 20) = y(x) y(20)", sp.simplify(d20.rewrite(sp.exp)) == 0 or sp.simplify(d20) == 0)
d10 = sp.simplify(yp(x + 10) - yp(x) * yp(10))
ok("E2: the same y does NOT satisfy y(x + 10) = y(x) y(10)", sp.simplify(d10 + a ** (x + 10) * 2 * eps * sp.sin(sp.pi * x / 10)) == 0 and d10 != 0)
ok("E3: y(20) = a^20 for this y (the step 20 does not see eps)", sp.simplify(yp(h0) - a ** h0) == 0)

# E4. the same gap for the pressure: P(p) = p^chi (1 + eps sin(2 pi log2 p)) satisfies P(2p) = 2^chi P(p) and is not a power law
pp, chi = sp.symbols("p chi", positive=True)
Pf = lambda z: z ** chi * (1 + eps * sp.sin(2 * sp.pi * sp.log(z, 2)))
dP = sp.simplify(sp.expand_trig(sp.expand_log(Pf(2 * pp) - 2 ** chi * Pf(pp), force=True)))
ok("E4: P(2p) = 2^chi P(p) for P = p^chi (1 + eps sin(2 pi log2 p))", dP == 0 or sp.simplify(dP.rewrite(sp.exp)) == 0 or abs(complex(dP.subs({pp: 1.7, chi: 0.45, eps: 0.1}))) < 1e-12)
ok("E5: the same P does not satisfy P(3p) = 3^chi P(p) at p = 1.7, chi = 0.45, eps = 0.1",
   abs(float(Pf(sp.Float(5.1)).subs({chi: 0.45, eps: 0.1}) - 3 ** 0.45 * Pf(sp.Float(1.7)).subs({chi: 0.45, eps: 0.1}))) > 1e-3)

# F. limit case lambda -> 0 (Richmann's law, linear in the excess): V/t -> F'(0) at every theta
ok("F1: lim lam -> 0 of (exp(lam t) - 1)/lam = t", sp.limit((sp.exp(lam * t) - 1) / lam, lam, 0) == t)
ok("F2: the series of m a^theta (a^t - 1) in t starts with m a^theta ln(a) t",
   sp.simplify(sp.series(m * a ** th * (a ** t - 1), t, 0, 2).removeO() - m * a ** th * sp.log(a) * t) == 0)
ok("F3: the slope at theta = 0 is m ln a (printed 2.037 x 0.0076 = 0.0156)", sp.simplify(sp.diff(m * (a ** t - 1), t).subs(t, 0) - m * sp.log(a)) == 0)

# G. time law, p. 263: V = -dt/dx = M (a^t - 1)
X = sp.log((a ** t - 1) / a ** t) / (M * sp.log(a))
ok("G1: d/dt [ln((a^t - 1)/a^t) / (M ln a)] = + 1 / (M (a^t - 1))", sp.simplify(sp.diff(X, t) - 1 / (M * (a ** t - 1))) == 0)
ok("G2: the printed dx = - dt / (M (a^t - 1)) is the differential of - X, not of X", sp.simplify(sp.diff(-X, t) + 1 / (M * (a ** t - 1))) == 0)
ok("G3: V = - dt/dx gives dx/dt = - 1 / V = - 1 / (M (a^t - 1))", sp.simplify(-1 / (M * (a ** t - 1)) - sp.diff(-X, t)) == 0)
ok("G4: for t > 0, a > 1 the logarithm in X is negative: (a^t - 1)/a^t < 1", sp.simplify(sp.Integer(1) - (a ** t - 1) / a ** t - a ** (-t)) == 0)
# the small-t form: ln((a^t - 1)/a^t) with a^t - 1 ~ t ln a is Newton's law (p. 264)
ok("G5: for small t, M (a^t - 1) / t -> M ln a", sp.simplify(sp.limit(M * (a ** t - 1) / t, t, 0) - M * sp.log(a)) == 0)

if FAILS:
    print("FAILED:", FAILS)
    sys.exit(1)
print("checks:", N[0])
print("PASS")
