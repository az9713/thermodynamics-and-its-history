"""code/ch08/ep89_sympy.py  --  chapter 8, episode 8.9: SymPy checks of the algebra of (8.361), (8.365), (8.366), (8.367).
Run:  python -X utf8 -I code/ch08/ep89_sympy.py      (last line PASS)
The numbers are the printed inputs of Joule, Phil. Trans. 140, p. 62 (33,000 foot-pounds a minute; 2 h 30 min; 26.58 lb; 180 degrees)."""
import sys
import sympy as sp

N = 0
FAILS = []


def ok(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


# symbols: all positive
P, T, X, D = sp.symbols("P T X D", positive=True)             # P: foot-pounds a minute; T: minutes; X: pounds; D: degrees
W, Wm, Qg, Qc, Ko = sp.symbols("W W_m Q_g Q_c K_o", positive=True)

# (8.361) the quotient and its exact value
K = P * T / (X * D)
val = K.subs({P: 33000, T: 150, X: sp.Rational(2658, 100), D: 180})
ok("quotient is 1375000/1329", val == sp.Rational(1375000, 1329))
ok("numerator is 4,950,000", sp.Rational(33000) * 150 == 4950000)
ok("denominator is 4784.4", sp.Rational(2658, 100) * 180 == sp.Rational(23922, 5))
ok("1375000/1329 is reduced", sp.gcd(1375000, 1329) == 1)
ok("1329 = 3 * 443", sp.factorint(1329) == {3: 1, 443: 1})
ok("the quotient lies between 1034 and 1035", 1034 < val < 1035)
ok("the quotient less 1034 lies between 1/2 and 1", sp.Rational(1, 2) < val - 1034 < 1)

# (8.365) K is increasing in P and T, decreasing in X and D (so the extremes over a box are at corners)
ok("dK/dP > 0", sp.diff(K, P).is_positive is True)
ok("dK/dT > 0", sp.diff(K, T).is_positive is True)
ok("dK/dX < 0", sp.diff(K, X).is_negative is True)
ok("dK/dD < 0", sp.diff(K, D).is_negative is True)
hP, hT, hX, hD = sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(6, 100), sp.Rational(1, 2)
subs0 = {P: 33000, T: 150, X: sp.Rational(2658, 100), D: 180}
lo = K.subs({P: 33000 - hP, T: 150 - hT, X: sp.Rational(2658, 100) + hX, D: 180 + hD})
hi = K.subs({P: 33000 + hP, T: 150 + hT, X: sp.Rational(2658, 100) - hX, D: 180 - hD})
ok("bound 2 low is 1025.98 (to 0.005)", abs(float(lo) - 1025.98) < 0.005)
ok("bound 2 high is 1043.32 (to 0.005)", abs(float(hi) - 1043.32) < 0.005)
ok("1034 is inside bound 2", lo < 1034 < hi)
ok("772 is outside bound 2", not (lo < 772 < hi))
lo3 = K.subs({P: 33000 - hP, T: 150 - hT, X: sp.Rational(2658, 100) + hX, D: 180})
hi3 = K.subs({P: 33000 + hP, T: 150 + hT, X: sp.Rational(2658, 100) - hX, D: 180})
ok("bound 3 low is 1028.83 (to 0.005)", abs(float(lo3) - 1028.83) < 0.005)
ok("bound 3 high is 1040.43 (to 0.005)", abs(float(hi3) - 1040.43) < 0.005)
ok("1018.52 (total 27.00) is outside bound 3", not (lo3 < sp.Rational(4950000) / (sp.Rational(2700, 100) * 180) < hi3))

# (8.366) Layer 2: if 0 < W <= Wm and Qg >= Qc > 0 then W/Qg <= Wm/Qc.
# Wm/Qc - W/Qg = (Wm*Qg - W*Qc)/(Qc*Qg), and Wm*Qg - W*Qc = Wm*(Qg - Qc) + Qc*(Wm - W).
lhs = Wm * Qg - W * Qc
rhs = Wm * (Qg - Qc) + Qc * (Wm - W)
ok("identity Wm*Qg - W*Qc = Wm*(Qg-Qc) + Qc*(Wm-W)", sp.expand(lhs - rhs) == 0)
ok("identity Wm/Qc - W/Qg = (Wm*Qg - W*Qc)/(Qc*Qg)", sp.simplify(Wm / Qc - W / Qg - lhs / (Qc * Qg)) == 0)
# the two summands are non-negative when Wm - W >= 0 and Qg - Qc >= 0 (set Wm - W = a, Qg - Qc = b, a, b >= 0)
a, b = sp.symbols("a b", nonnegative=True)
expr = (Wm * b + Qc * a).subs({})
ok("Wm*b + Qc*a is non-negative for a, b >= 0", sp.simplify(expr).is_nonnegative is True)
# equality only if a = b = 0: Wm*b + Qc*a = 0 with Wm, Qc > 0 gives a = b = 0
sol = sp.solve([sp.Eq(Wm * b + Qc * a, 0)], [a], dict=True)
ok("Wm*b + Qc*a = 0 gives a = -Wm*b/Qc", sol and sp.simplify(sol[0][a] + Wm * b / Qc) == 0)
ok("with a >= 0 and b >= 0 that forces b = 0 and a = 0", sp.simplify(sol[0][a].subs(b, 0)) == 0)
# no lower bound: with Qg = Qc and W -> 0, K -> 0
ok("limit of W/Qc as W -> 0+ is 0", sp.limit(W / Qc, W, 0, "+") == 0)

# (8.367) reconstructions for K_o = 772
Wm_v, Qc_v = sp.Rational(4950000), sp.Rational(23922, 5)
Qg_v = Wm_v / 772
ok("heat that Wm gives at 772 is 6411.917", abs(float(Qg_v) - 6411.9171) < 5e-5)
ok("uncounted heat is 1627.517", abs(float(Qg_v - Qc_v) - 1627.5171) < 5e-5)
sym = sp.simplify((Wm / Ko - Qc) / Qc - (Wm / Qc / Ko - 1))
ok("uncounted share of the counted heat = K1/K_o - 1 (identity)", sym == 0)
ok("K1/772 - 1 = 0.34017", abs(float(val / 772 - 1) - 0.34017) < 5e-6)
Wn = 772 * Qc_v
ok("work that gives 772 with the counted heat is 3,693,556.8", Wn == sp.Rational(36935568, 10))
ok("that work over 150 minutes in horses is 0.7462", abs(float(Wn / 150 / 33000) - 0.7462) < 5e-5)
ok("that fraction equals 772/K1 (identity)", sp.simplify(Wn / Wm_v - 772 / val) == 0)

print(N, "checks")
if FAILS:
    print("FAILED:", FAILS)
    sys.exit(1)
print("PASS")
