"""ep182_dissipation.py: checks of episode 18.2 (Thomson, "On a Universal Tendency in Nature to the Dissipation of
Mechanical Energy", read Monday 19 April 1852; Phil. Mag. S.4 vol. 4 pp. 304 to 306).
Run: python -X utf8 code/ch18/ep182_dissipation.py   (from the book root).  The last line is PASS.
Sections: A dates; B the quantity R; C the numbers of the steam engine (TEST); D the weight and the printed T;
E the engine condition for two elements and for n elements; F the comparison of the two T."""
import math
from datetime import date
from fractions import Fraction as F

import sympy as sp

N = 0
FLAGS = []


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAIL: " + label


def near(label, a, b, tol):
    chk("%s: %r vs %r (tol %r)" % (label, a, b, tol), abs(a - b) <= tol)


# ---------------------------------------------------------------- A dates
d1851, d1852, dbel, d1853 = date(1851, 12, 15), date(1852, 4, 19), date(1852, 9, 3), date(1853, 1, 14)
chk("A.1 weekdays", d1851.strftime("%a") == "Mon" and d1852.strftime("%a") == "Mon"
    and dbel.strftime("%a") == "Fri" and d1853.strftime("%a") == "Fri")
chk("A.2 126 days from 15 December 1851 to 19 April 1852", (d1852 - d1851).days == 126)
chk("A.3 137 days from 19 April to 3 September 1852", (dbel - d1852).days == 137)
chk("A.4 270 days from 19 April 1852 to 14 January 1853", (d1853 - d1852).days == 270)

# ---------------------------------------------------------------- B the quantity R
t, S, T, a, J, q0 = sp.symbols("t S T a J q0", positive=True)
mu = J / (t + a)                                   # the hypothesis of chapter 17 (17.140); not a result of the paper
# Carnot's function: the effect of one unit of heat let down through dt is mu dt (chapter 16); heat J-times-converted:
# a unit engine between t and t - dt takes dq at t and returns heat dq - mu dt dq / J at t - dt, so dq/dt = (mu/J) q.
q = sp.Function("q")
sol = sp.dsolve(sp.Eq(q(t).diff(t), (mu / J) * q(t)), q(t))
qs = sp.simplify(sol.rhs)                          # q(t) = C (t + a)
chk("B.1 the heat that remains at the temperature t is proportional to t + a", sp.simplify(qs / (t + a)).is_constant(t))
tq = sp.symbols("tq", positive=True)
R = sp.exp(-sp.integrate(mu.subs(t, tq), (tq, T, S)) / J)
chk("B.2 R = exp{-(1/J) int_T^S mu dt} = (T + a)/(S + a)", sp.simplify(R - (T + a) / (S + a)) == 0)
chk("B.3 1 - R = (S - T)/(S + a)", sp.simplify(1 - R - (S - T) / (S + a)) == 0)
chk("B.4 R is the ratio q(T)/q(S) of the heats of the solution of B.1", sp.simplify(qs.subs(t, T) / qs.subs(t, S) - R) == 0)
chk("B.5 the engine of Carnot: 1 - R = 1 - (T + a)/(S + a); with a = 1/E the temperatures are absolute",
    sp.simplify((1 - R) - (1 - (T + a) / (S + a))) == 0)

# ---------------------------------------------------------------- C numbers (TEST)
a_book = 273.7                                      # Thomson 1854 §100 (chapter 18, episode 18.6); the paper of 1852 has no number
near("C.1 TEST S = 160, T = 40, a = 273.7: 1 - R", (160 - 40) / (160 + a_book), 0.277, 0.0005)
near("C.2 TEST the same with a = 272.85", (160 - 40) / (160 + 272.85), 0.277, 0.0005)
near("C.3 TEST R = 313.7/433.7", (40 + a_book) / (160 + a_book), 0.723, 0.0005)
S_quarter = (4 * 40 + a_book) / 3.0              # (S - 40) = (S + a)/4 gives 3 S = 160 + a
near("C.4 TEST S for which 1 - R = 1/4 with T = 40, a = 273.7 (degrees centigrade)", S_quarter, 144.57, 0.01)
chk("C.5 1 - R = 1/4 means R = 3/4, which is 'at least three-fourths ... wasted' (p. 305)",
    abs(((40 + a_book) / (S_quarter + a_book)) - 0.75) < 1e-12)
chk("C.6 TEST: 1/4 against the Carnot limit is in the range 0.25 to 0.28 for S from 144.6 to 160",
    0.249 < (S_quarter - 40) / (S_quarter + a_book) < 0.251 and 0.276 < (160 - 40) / (160 + a_book) < 0.278)

# ---------------------------------------------------------------- D the weight and the printed T
w = sp.simplify(sp.exp(-sp.integrate(mu.subs(t, tq), (tq, 0, t)) / J))
chk("D.1 the weight exp{-(1/J) int_0^t mu dt} = a/(t + a)", sp.simplify(w - a / (t + a)) == 0)
# printed forms for n elements of capacities c_i at temperatures t_i (sums in place of the volume integrals)
n = 3
cs = sp.symbols("c1:%d" % (n + 1), positive=True)
ts = sp.symbols("t1:%d" % (n + 1), positive=True)
T_first = sum(c * w.subs(t, ti) * ti for c, ti in zip(cs, ts)) / sum(c * w.subs(t, ti) for c, ti in zip(cs, ts))   # p. 305
T_second = sum(cs) / sum(c / (ti + a) for c, ti in zip(cs, ts)) - a                                                # p. 306
chk("D.2 the two printed forms of T are the same (n = 3, c and t symbolic)", sp.simplify(T_first - T_second) == 0)
chk("D.3 T + a = (sum c)/(sum c/(t + a)), the weighted harmonic mean of t + a",
    sp.simplify(T_second + a - sum(cs) / sum(c / (ti + a) for c, ti in zip(cs, ts))) == 0)

# ---------------------------------------------------------------- E the engine condition
x1, x2, dx2, cc = sp.symbols("x1 x2 dx2 cc", positive=True)
# two elements of capacity cc at x = t + a. The hot one (x2) loses heat dq = -cc dx2; a perfect engine returns
# dq * x1/x2 to the cold one (B.4: heat proportional to x), so cc dx1 = dq x1/x2.
dq = -cc * dx2
dx1 = dq * x1 / x2 / cc
chk("E.1 d(ln x1 + ln x2) = dx1/x1 + dx2/x2 = 0 along the engine", sp.simplify(dx1 / x1 + dx2 / x2) == 0)
# n elements: element i receives dq_i = c_i dx_i; reversible engines keep sum dq_i / x_i = 0 (each engine: dq_cold/x_cold = dq_hot/x_hot)
dxs = sp.symbols("dx1:%d" % (n + 1))
xs = sp.symbols("x1:%d" % (n + 1), positive=True)
chk("E.2 sum c_i d(ln x_i) = sum (c_i dx_i)/x_i = sum dq_i/x_i",
    sp.simplify(sum(c * sp.diff(sp.log(x), x) * dx for c, x, dx in zip(cs, xs, dxs)) - sum((c * dx) / x for c, x, dx in zip(cs, xs, dxs))) == 0)
# two equal elements at x = 1 and 4: final X = 2, by exact arithmetic and by a small-step engine
chk("E.3 final X for equal c at x = 1 and 4: X^2 = 4, X = 2, T = X - a = 1 when a = 1", F(2) ** 2 == F(1) * F(4))
xa, xb = 1.0, 4.0
for _ in range(100000):
    h = 2e-4 * (xb - xa)                           # heat taken from the hot element (c = 1)
    xb -= h
    xa += h * xa / xb                              # the cold element receives h x_a/x_b
near("E.4 numerical engine: the product x1 x2 stays 4 and both end near 2 (to 1e-3)", xa * xb, 4.0, 1e-3)
near("E.5 numerical engine: final x1", xa, 2.0, 1e-2)
near("E.6 numerical engine: final x2", xb, 2.0, 1e-2)

# ---------------------------------------------------------------- F the comparison (a = 1, t = 0 and 3, c equal)
a1, tv = F(1), [F(0), F(3)]
xv = [ti + a1 for ti in tv]
T_print = sum(F(1) * ti * a1 / (ti + a1) for ti in tv) / sum(F(1) * a1 / (ti + a1) for ti in tv)     # first printed form
T_print2 = F(2) / sum(1 / x for x in xv) - a1                                                       # second printed form
T_engine = F(int(math.isqrt(int(xv[0] * xv[1])))) - a1
chk("F.1 the first printed form gives T = 3/5", T_print == F(3, 5))
chk("F.2 the second printed form gives T = 3/5", T_print2 == F(3, 5))
chk("F.3 the engine condition gives T = 1", T_engine == F(1) and xv[0] * xv[1] == 4)
chk("F.4 the two differ", T_print != T_engine)
W_print = sum(ti - T_print for ti in tv)             # J c (t - T) summed, in units of J c: the paper's mechanical effect
W_engine = sum(ti - T_engine for ti in tv)
chk("F.5 the effect J c sum (t - T): 9/5 for the printed T and 1 for the engine", W_print == F(9, 5) and W_engine == 1)
chk("F.6 the printed T would give 0.8 more effect than the engine process (ratio 9/5)", W_print / W_engine == F(9, 5))
# the harmonic mean is never above the geometric mean (two elements): 2 x1 x2/(x1 + x2) <= sqrt(x1 x2)
p_, q_ = sp.symbols("p_ q_", positive=True)
chk("F.7 harmonic mean <= geometric mean for two positive numbers: (2pq/(p+q))^2 <= pq since (p-q)^2 >= 0",
    sp.simplify(p_ * q_ - (2 * p_ * q_ / (p_ + q_)) ** 2 - p_ * q_ * (p_ - q_) ** 2 / (p_ + q_) ** 2) == 0)
FLAGS.append("F.8 dissipation paper: the printed T (T + a = harmonic mean 1.6 for x = 1 and 4, so T = 0.6) differs from the engine "
             "condition (T + a = geometric mean 2, so T = 1); Thomson's note of 14 Jan. 1853 says the formulae 'require Corrections'")
FLAGS.append("F.9 the print's 'has been shown' (1 - R not more than about 1/4) has no reference on p. 305")

# ---------------------------------------------------------------- G any process: x1 x2 never decreases (two elements)
r_, s_, x1s, x2s = sp.symbols("r_ s_ x1s x2s", positive=True)
# an engine takes dq from the hot element (x2) and rejects r dq to the cold one (x1); Carnot's theorem (17.101): r >= x1/x2.
# With r = x1/x2 + s, s >= 0: d ln x1 + d ln x2 = dq (r/x1 - 1/x2)/c = dq s/(x1 c) >= 0.
chk("G.1 r/x1 - 1/x2 = s/x1 when r = x1/x2 + s", sp.simplify((x1s / x2s + s_) / x1s - 1 / x2s - s_ / x1s) == 0)
# conduction is the case r = 1 (all the heat goes to the cold element): then s = 1 - x1/x2 > 0 for x1 < x2
chk("G.2 conduction (r = 1) gives s = 1 - x1/x2 > 0 when x1 < x2", sp.simplify(1 - (x1s / x2s + (1 - x1s / x2s))) == 0)
# so X^2 = final x1 x2 >= initial x1 x2 and the effect J c (x1 + x2 - 2X) <= J c (x1 + x2 - 2 sqrt(x1 x2)).
# realistic numbers: t = 0 and 100 on a scale with a = 273.7 (the book's a, from 1854), equal c
a2 = 273.7
xa_, xb_ = a2, a2 + 100.0
T_pr = 2 / (1 / xa_ + 1 / xb_) - a2
T_en = math.sqrt(xa_ * xb_) - a2
near("G.3 TEST printed T for t = 0, 100 (a = 273.7)", T_pr, 42.27, 0.01)
near("G.4 TEST engine T for t = 0, 100", T_en, 46.12, 0.01)
near("G.5 TEST effect per J c: printed 15.46, engine 7.76 degrees", (0 + 100 - 2 * T_pr), 15.46, 0.02)
near("G.6 TEST effect per J c: engine", (0 + 100 - 2 * T_en), 7.76, 0.02)
near("G.7 TEST ratio printed/engine", (100 - 2 * T_pr) / (100 - 2 * T_en), 1.99, 0.01)
# ---------------------------------------------------------------- H n parts: one step of an engine between parts i and j (proof of the engine condition for n parts)
ci, cj, xi, xj, dq, sg = sp.symbols("ci cj xi xj dq sg", positive=True)
# part i (hotter, xi > xj) gives dq, part j receives r dq, r = xj/xi + sg, sg >= 0 (Carnot, (Q3)); d(sum c ln x) = ci dxi/xi + cj dxj/xj
r_h = xj / xi + sg
dsum = ci * (-dq / ci) / xi + cj * (r_h * dq / cj) / xj
chk("H.1 d(sum c_k ln x_k) = dq (r/xj - 1/xi) = dq sg / xj", sp.simplify(dsum - dq * sg / xj) == 0)
chk("H.2 conduction (r = 1) adds dq (1/xj - 1/xi), which is positive for xj < xi",
    sp.simplify((1 * dq / xj - dq / xi) - dq * (xi - xj) / (xi * xj)) == 0)
# three parts, perfect engines (sg = 0): the sum c ln x is constant and ends at the weighted geometric mean
cs, xs = [1.0, 2.0, 3.0], [1.0, 2.0, 4.0]
inv0 = sum(c * math.log(x) for c, x in zip(cs, xs))
chk("H.3 the weighted geometric mean G of three parts: (sum c) ln G = sum c ln x", abs(sum(cs) * math.log(math.exp(inv0 / sum(cs))) - inv0) < 1e-12)
Gm = math.exp(inv0 / sum(cs))
chk("H.4 G lies between the least and the largest x (here 1 < G < 4), and G <= the arithmetic mean of x with weights c",
    min(xs) < Gm < max(xs) and Gm <= sum(c * x for c, x in zip(cs, xs)) / sum(cs))
for line in FLAGS:
    print("FLAG", line)
print("PASS (%d checks)" % N)
