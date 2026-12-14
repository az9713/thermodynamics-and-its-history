"""ep196_pambour_numbers.py: checks for episode 19.6 (Clausius, Annalen 97 No. 4, pp. 513 to 558).
Run from ROOT: python -X utf8 code/ch19/ep196_pambour_numbers.py   (needs sympy). Prints PASS on the last line.
Printed values are values read on the page images of sim_annalen-der-physik_1856_97_4 (page = leaf + 513) unless marked COMPUTED.
Pages read on the image: 513 to 520, 528, 529, 535, 536, 538 to 543, 545 to 555.
Pages not read on the image: 521 to 527, 530 to 534, 537, 544, 556 to 558 (the table rows of pp. 556 to 558 are in the
typed copy gtable.csv; rows t = 40 to 56 were compared with p. 555 on the image).
Section numbers are the code anchors of the text: <!-- code: code/ch19/ep196_pambour_numbers.py §n -->."""
import csv
import datetime as dt
import math
import os
import sympy as sp

FAILS = []
N = 0
HERE = os.path.dirname(os.path.abspath(__file__))
GT = os.path.join(HERE, "step6-checks", "clausius", "gtable.csv")


def chk(name, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(name)
        print("FAIL", name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(got - want) <= tol)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


# ---------------------------------------------------------------- 1. the days (the letters of chapter 18, one line in the text)
d = dt.date
for name, day, wd in [("20 Mar 1856", d(1856, 3, 20), 3), ("12 May 1856", d(1856, 5, 12), 0),
                      ("20 Oct 1856", d(1856, 10, 20), 0), ("16 Nov 1856", d(1856, 11, 16), 6),
                      ("22 Mar 1857", d(1857, 3, 22), 6)]:
    chk("%s weekday" % name, day.weekday() == wd)
near("20 Mar to 12 May 1856", (d(1856, 5, 12) - d(1856, 3, 20)).days, 53, 0)
near("12 May to 20 Oct 1856", (d(1856, 10, 20) - d(1856, 5, 12)).days, 161, 0)
near("20 Mar to 20 Oct 1856", (d(1856, 10, 20) - d(1856, 3, 20)).days, 214, 0)
near("20 Oct to 16 Nov 1856", (d(1856, 11, 16) - d(1856, 10, 20)).days, 27, 0)
near("20 Mar 1856 to 22 Mar 1857", (d(1857, 3, 22) - d(1856, 3, 20)).days, 367, 0)

# ---------------------------------------------------------------- the typed g table (p. 555 to 558) and constants
TAB = {}
with open(GT) as f:
    for row in csv.DictReader(f):
        TAB[int(row["t"])] = (float(row["p_mmHg"]), float(row["g_mmHg_per_deg"]), float(row["T_g"]))
chk("161 rows, t = 40 to 200", sorted(TAB) == list(range(40, 201)) and len(TAB) == 161)


def pg(t):
    """p (cubic Hermite from p and g) and g (linear) at a non-integer t, from the table."""
    a = int(t)
    h = t - a
    p0_, g0_, _ = TAB[a]
    p1_, g1_, _ = TAB[a + 1]
    h00 = 2 * h ** 3 - 3 * h ** 2 + 1
    h10 = h ** 3 - 2 * h ** 2 + h
    h01 = -2 * h ** 3 + 3 * h ** 2
    h11 = h ** 3 - h ** 2
    return h00 * p0_ + h10 * g0_ + h01 * p1_ + h11 * g1_, g0_ + (g1_ - g0_) * h


def t_of_p(p):
    lo, hi = 40.0, 199.9
    for _ in range(60):
        mid = (lo + hi) / 2
        if pg(mid)[0] < p:
            lo = mid
        else:
            hi = mid
    return lo


k = 13.596
Ainv = 423.55
sig = 0.001
c = 1.0130
eps = 0.05
l = 1 / 0.95
p1 = 3800.0
p0 = 760.0


def r_of(t):
    return 607 - 0.708 * t


# ---------------------------------------------------------------- 2. Pambour's volume law, the numbers of p. 514 to 515
# (28) v = 1,696 * (10333/p) * (273 + t)/(273 + 100); v in m3 per kg, p in kg per m2.
v28 = lambda p_kgm2, t: 1.696 * (10333 / p_kgm2) * (273 + t) / (273 + 100)
near("(28) at 100 degrees and 10333", v28(10333, 100), 1.696, 1e-12)
# (29a) B = 20000, b = 1200 with a condenser; (29b) B = 21232, b = 3020 without; v = B/(b + p), p in kg per m2.
v29a = lambda p_kgm2: 20000 / (1200 + p_kgm2)
v29b = lambda p_kgm2: 21232 / (3020 + p_kgm2)
P5 = 5 * 10333.0                                   # 5 atmospheres in kg per m2
near("(29b) at p1 = 3800 mm of mercury = 3800 k kg/m2 gives the printed 0,3883 (p. 546)", v29b(p1 * k), 0.3883, 5e-5)
chk("5 atmospheres: 3800 mm * 13.596 = %.0f kg/m2, about 5 * 10333" % (p1 * k), abs(p1 * k - P5) / P5 < 5e-4)
t5 = t_of_p(p1)
near("boiling point at 3800 mm from the table (p. 545 prints 152,22)", t5, 152.22, 0.02)
v28_5 = v28(p1 * k, 152.22)
near("(28) at 5 atmospheres and 152,22 degrees", v28_5, 0.3867, 5e-4)
near("(29b) / (28) at 5 atmospheres", v29b(p1 * k) / v28_5, 1.004, 1e-3)
# Clausius: V = 0,3637 for epsilon = 0 includes l sigma = 0,001 of liquid, so the steam volume is 0,3627.
near("(28) over the volume of the steam in the print, 0,3637 - 0,001", v28_5 / (0.3637 - sig), 1.066, 2e-3)
near("(29b) over the print's 0,3637", v29b(p1 * k) / 0.3637, 1.0676, 1e-3)
# (29a) at one atmosphere, against (28) at 100 degrees ("am besten zwischen 2/3 und 3 1/2 Atmosphaeren")
near("(29a) at 1 atmosphere", v29a(10333), 1.734, 1e-3)
near("(29a) over (28), 1 atmosphere", v29a(10333) / 1.696, 1.0224, 2e-3)
near("(29a) at 3 atmospheres over (28) at the boiling point", v29a(3 * 10333) / v28(3 * 10333, t_of_p(2280)), 1.0, 0.03)
near("(29b) at 1 atmosphere (outside its range 1 1/3 to 10 atm.)", v29b(10333), 1.590, 1e-3)

# ---------------------------------------------------------------- 3. (31), (32), (33), (34), (35), (XII)
m, B, b, e_, ep, vp, p2s, p0s, p1s, M, sg, v = sp.symbols("m B b e epsilon vprime p2 p0 p1 M sigma v", positive=True)
p2_expr = m * B / (e_ * vp) - b                                    # (30): p2 from (29) at the volume e v'
W1 = p2_expr * (e_ - ep) * vp
chk("(31) W1 = m B (e - eps)/e - v'(e - eps) b", zero(W1 - (m * B * (e_ - ep) / e_ - vp * (e_ - ep) * b)))
W2 = sp.integrate(m * B / v - b, (v, e_ * vp, vp))
chk("(32) W2 = m B log(1/e) - v'(1 - e) b", zero(sp.expand_log(W2 - (m * B * sp.log(1 / e_) - vp * (1 - e_) * b), force=True)))
W3 = -vp * (1 - ep) * p0s
W4 = -M * sg * (p1s - p0s)
Wp = W1 + W2 + W3 + W4
W35 = m * B * ((e_ - ep) / e_ + sp.log(1 / e_)) - vp * (1 - ep) * (b + p0s) - M * sg * (p1s - p0s)
chk("(35) is the sum of (31) to (34)", zero(sp.expand_log(Wp - W35, force=True)))
V_, l_ = sp.symbols("V l", positive=True)
W_XII = (Wp / m).subs({vp: V_ * m, M: l_ * m})
XII = B * ((e_ - ep) / e_ + sp.log(1 / e_)) - V_ * (1 - ep) * (b + p0s) - l_ * sg * (p1s - p0s)
chk("(XII) from (35) with V = v'/m and l = M/m", zero(sp.expand_log(sp.simplify(W_XII) - XII, force=True)))
chk("(XII): dW/dV = -(1 - eps)(b + p0) < 0, so W is largest at the smallest V",
    zero(sp.diff(XII, V_) + (1 - ep) * (b + p0s)))
# the range of V (premise P6, p2 <= p1): p2 = B/(e V) - b with V = v'/m, so p2 = p1 at V = B/(e (b + p1))
Vmin = B / (e_ * (b + p1s))
chk("(19.321) p2 = B/(eV) - b equals p1 at V = B/(e(b + p1))", zero(B / (e_ * Vmin) - b - p1s))
chk("(19.321) p2 <= p1 exactly when V >= B/(e(b + p1)): p2 is a decreasing function of V",
    sp.simplify(sp.diff(B / (e_ * V_) - b, V_)).is_negative is True or zero(sp.diff(B / (e_ * V_) - b, V_) + B / (e_ * V_ ** 2)))


def XII_num(Bv, bv, ev, V, p0_kgm2):
    return (Bv * ((ev - eps) / ev + math.log(1 / ev)) - V * (1 - eps) * (bv + p0_kgm2) - l * sig * (p1 * k - p0_kgm2))


# the feed-pump term of (34) and (XII): l sigma (p1 - p0), per kilogram of steam, against the work
feed = l * sig * (p1 * k - p0 * k)
near("the feed-pump term l sigma (p1 - p0) at 5 atmospheres and 1 atmosphere, kgm per kg", feed, 43.5, 0.1)
chk("the feed-pump term is below 0,3 per cent of 14990 (p. 518: 'kaum der Beruecksichtigung verdient')", feed / 14990 < 0.003)


# ---------------------------------------------------------------- 4. the Pambour columns of pp. 546, 548 and 552 by (XII)
P0A = p0 * k                                       # 760 mm in kg/m2
# p. 546: epsilon = 0 and 0,05 at V = 0,3883
W_eps0 = 21232 * 1.0 - 0.3883 * (3020 + P0A) - 1.0 * sig * (p1 * k - P0A)
W_eps05 = XII_num(21232, 3020, 1.0, 0.3883, P0A)
near("p. 546 Pambour, epsilon = 0, V = 0,3883 (print 16000)", W_eps0, 16000, 15)
near("p. 546 Pambour, epsilon = 0,05, V = 0,3883 (print 15200)", W_eps05, 15200, 15)
rows548 = [(0.4, 15050), (0.5, 13780), (0.6, 12520), (0.7, 11250), (0.8, 9980), (0.9, 8710), (1.0, 7440)]
for V, Wp_ in rows548:
    near("p. 548 Pambour (XII) with (29b), V = %.1f" % V, XII_num(21232, 3020, 1.0, V, P0A), Wp_, 15)
# p. 547: V = 0,6 gives 12520 (the text; the table of p. 548 prints the same number)
# the condenser engine: e = 0,36667 (p. 549), p0 = 152 mm, (29a)
e_c = eps + (1 - eps) / 3
near("(56) e - eps = (1/3)(1 - eps), e = 0,36667", e_c, 0.36667, 5e-6)
P0C = 152 * k
rows552 = [(1.2, 33570), (1.5, 32640), (1.8, 31710), (2.1, 30780)]
for V, Wp_ in rows552:
    near("p. 552 Pambour (XII) with (29a), V = %.1f" % V, XII_num(20000, 1200, e_c, V, P0C), Wp_, 40)
near("p. 551 W = 32640 against (XII) with (29a), V = 1,5: the difference in kgm", XII_num(20000, 1200, e_c, 1.5, P0C), 32640, 40)
# Pambour's smallest volume with a condenser: (29a) at p1, divided by e
near("Pambour smallest V with condenser, (29a) at p1 over e (print 1,032)", v29a(p1 * k) / e_c, 1.032, 1e-3)
# Clausius's smallest V of the same table, 0,992 for epsilon = 0: 0,3637 over e (the same steam volume before expansion)
near("Clausius smallest V, no clearance, 0,3637 over e (print 0,992)", 0.3637 / e_c, 0.992, 1e-3)
near("p. 552 Pambour row 1, V = 1,032 and epsilon = 0 (print 36650)",
     20000 * ((e_c - 0) / e_c + math.log(1 / e_c)) - 1.032 * (1200 + P0C) - 1.0 * sig * (p1 * k - P0C), 36650, 60)
near("p. 552 Pambour row 2, V = 1,032 and epsilon = 0,05 (print 34090)", XII_num(20000, 1200, e_c, 1.032, P0C), 34090, 40)

# ---------------------------------------------------------------- 5. the two speed ratios of p. 547 and the choice of V
near("0,3883 x 1,275 = 0,495", 0.3883 * 1.275, 0.495, 5e-4)
near("0,3883 x 1,70 = 0,660", 0.3883 * 1.70, 0.660, 1e-3)
near("1,70 / 1,275", 1.70 / 1.275, 1.3333, 5e-5)
near("1,70 - 1,275", 1.70 - 1.275, 0.425, 1e-12)
chk("V = 0,6 lies between 0,495 and 0,660", 0.495 < 0.6 < 0.660)
near("V = 1,5 over the smallest V 1,010 (p. 550 says 'etwa im Verhaeltnisse von 3 : 2')", 1.5 / 1.010, 1.5, 0.02)
near("V = 1,5 over Pambour's smallest V 1,032", 1.5 / 1.032, 1.5, 0.06)
near("V = 0,6 over the smallest V 0,3690 (no condenser)", 0.6 / 0.3690, 1.626, 1e-3)

# ---------------------------------------------------------------- 6. r: 606,5 against 607 (pp. 542 and 543)
near("0,305 - 1,013 = -0,708", 0.305 - 1.013, -0.708, 1e-12)
near("r(100) from lambda = 636,67 and 100,5 (p. 542)", 636.67 - 100.5, 536.17, 1e-9)
near("r(100) = 536,2 by one decimal", round(636.67 - 100.5, 1), 536.2, 1e-12)
near("with the constant 606,5: 606,5 - 70,8", 606.5 - 0.708 * 100, 535.7, 1e-9)
near("with the constant 607: 607 - 70,8", 607 - 0.708 * 100, 536.2, 1e-9)
near("606,5 + 0,305 t at t = 100 is Regnault's lambda 637 (round number of fn. 1)", 606.5 + 0.305 * 100, 637.0, 1.0)
rrow = {0: (607.0, 606.5), 50: (571.6, 571.6), 100: (536.2, 536.5), 150: (500.8, 500.7), 200: (465.4, 464.3)}
for t, (pr, rg) in rrow.items():
    near("p. 543 r by (52) at t = %d" % t, r_of(t), pr, 0.05)
diffs = [round(pr - rg, 1) for pr, rg in rrow.values()]
chk("the differences (52) minus Regnault: %r" % diffs, diffs == [0.5, 0.0, -0.3, 0.1, 1.1])

# ---------------------------------------------------------------- 7. the typed table: T g = (273 + t) g, g = dp/dt
bad_Tg = [t for t in TAB if abs((273 + t) * TAB[t][1] - TAB[t][2]) > 1.01]
chk("T g column equals (273 + t) g to one unit in every row; rows that differ: %r" % bad_Tg[:5], not bad_Tg)
worst = 0.0
for t in range(41, 200):
    cd = (TAB[t + 1][0] - TAB[t - 1][0]) / 2
    worst = max(worst, abs(cd - TAB[t][1]) / TAB[t][1])
chk("g is dp/dt: the central difference of p is within 0,2 per cent of g in every row (worst %.4f)" % worst, worst < 0.002)
for t, pp_, gg in [(40, 54.906, 2.935), (45, 71.390, 3.683), (50, 91.980, 4.581), (56, 123.241, 5.886)]:
    chk("p. 555 row t = %d on the image" % t, TAB[t][0] == pp_ and TAB[t][1] == gg)
near("p at 60,46 degrees is about 152 mm (p. 549)", pg(60.46)[0], 152.0, 0.3)

# ---------------------------------------------------------------- 8. Clausius's own W of p. 548: V (54), W (XVIII)
g1 = pg(152.22)[1]
T1 = 273 + 152.22
r1 = r_of(152.22)
Aki = Ainv / k
near("(46) 1/(A k) = 31,1525", Aki, 31.1525, 5e-5)
p100, g100 = pg(100.0)
u0b = r_of(100.0) * Ainv / (373 * g100 * k)
V54_0 = r1 * Aki / (T1 * g1) + sig * 1.0
near("(54) with epsilon = 0 (print 0,3637)", V54_0, 0.3637, 3e-4)
den = T1 * g1 - eps * ((r_of(100.0) - c * (T1 - 373)) * Aki / u0b + p1 - p0)
V54_5 = (r1 * Aki + l * sig * T1 * g1) / den
near("(54) with epsilon = 0,05 (print 0,3690)", V54_5, 0.3690, 3e-4)
# W/k = V (1 - eps)(p2 - p0) - l sigma (p1 - p0), first of (XVIII)
near("(XVIII) first, V = 0,3637, p2 = p1, epsilon = 0 (print 14990)", k * (0.3637 * (p1 - p0) - sig * (p1 - p0)), 14990, 10)
near("(XVIII) first, V = 0,3690, p2 = p1, epsilon = 0,05 (print 14450)", k * (0.3690 * (1 - eps) * (p1 - p0) - l * sig * (p1 - p0)), 14450, 10)
t2rows = [(0.4, 149.12, 14100), (0.5, 140.83, 13020), (0.6, 134.33, 11960), (0.7, 129.03, 10910),
          (0.8, 124.55, 9880), (0.9, 120.72, 8860), (1.0, 117.36, 7840)]
for V, t2, W in t2rows:
    p2 = pg(t2)[0]
    near("p. 548 Clausius W, V = %.1f, t2 = %.2f" % (V, t2), k * (V * (1 - eps) * (p2 - p0) - l * sig * (p1 - p0)), W, 15)
# (47a) coefficients at V = 0,6 and the successive approximation of t2 (p. 547)
V = 0.6
C = (1 / (V - l * sig)) * (r1 * Aki + eps * V * ((r_of(100.0) - c * (T1 - 373)) * Aki / u0b + p1 - p0))
a_ = c * (l + eps * V / u0b) / (Aki ** -1 * (V - l * sig))
b_ = (eps * V - l * sig) / (V - l * sig)
near("(47a) b at V = 0,6 (print 0,0483 in (55))", b_, 0.0483, 5e-5)
near("(47a) C at V = 0,6 (print 26577 in (55))", C, 26577, 30)
near("(47a) a at V = 0,6 (print 56,42 in (55))", a_, 56.42, 0.3)


def Tg_of_t(t):
    return (273 + t) * pg(t)[1]


def t_of_Tg(target):
    lo, hi = 40.0, 199.9
    for _ in range(60):
        mid = (lo + hi) / 2
        if Tg_of_t(mid) < target:
            lo = mid
        else:
            hi = mid
    return lo


series = []
t_cur = 152.22
target = C                                          # (48) T'g' = C
t_cur = t_of_Tg(target)
series.append(t_cur)
for _ in range(5):
    target = C + a_ * (152.22 - t_cur) - b_ * (p1 - pg(t_cur)[0])
    t_cur = t_of_Tg(target)
    series.append(t_cur)
print("COMPUTED successive t2 at V = 0,6:", ["%.2f" % s for s in series])
near("successive t2 settles at the table value 134,33", series[-1], 134.33, 0.1)
chk("the print's t' = 133,01 is the first approximation (to 0,1)", abs(series[0] - 133.01) < 0.1)
chk("the print's t'', t''' = 134,43 and 134,32 (to 0,1)", abs(series[1] - 134.43) < 0.1 and abs(series[2] - 134.32) < 0.1)
chk("the fourth print value 133,33 differs from the settled value by about 1,00", abs(series[-1] - 133.33 - 1.0) < 0.1)
near("p. 547 p2 = 2308,30 at t2 = 134,33 (the table value)", pg(134.33)[0], 2308.30, 3.0)
near("p. 547 W = 11960 from t2 = 134,33", k * (0.6 * (1 - eps) * (pg(134.33)[0] - p0) - l * sig * (p1 - p0)), 11960, 15)

# ---------------------------------------------------------------- 9. the condenser rows of p. 552 and the (57) series of p. 550
t0c = 60.46
T0c = 273 + t0c
g0c = pg(t0c)[1]
r0c = r_of(t0c)
u0c = r0c * Ainv / (T0c * g0c * k)
pcond = 152.0
rows_c = [(1.2, 145.63, 108.38, 31870), (1.5, 137.43, 101.76, 31080), (1.8, 131.02, 96.55, 30280), (2.1, 125.79, 92.30, 29490)]
for V, t2, t3, W in rows_c:
    p3, g3 = pg(t3)
    T3 = 273 + t3
    Wc = ((r1 + l * c * (T1 - T3)) * Ainv - (V - l * sig) * (T3 * g3 - p3 + pcond) * k
          + eps * V * (r0c - c * (T3 - T0c)) * Ainv / u0c)
    near("p. 552 Clausius W (first of (XVII)), V = %.1f, t3 = %.2f" % (V, t3), Wc, W, 60)
# the table of p. 552: differences, Pambour minus Clausius, with a condenser
cond = [(0.992, 34300, 36650), (1.010, 32430, 34090), (1.2, 31870, 33570), (1.5, 31080, 32640), (1.8, 30280, 31710), (2.1, 29490, 30780)]
for Vv, Wc_, Wpb in cond:
    chk("with a condenser Pambour's number is the larger, V = %s" % Vv, Wpb > Wc_)
near("condenser, V = 1,5: 32640 - 31080", 32640 - 31080, 1560, 0)
near("1560 per cent of 31080", 100 * 1560 / 31080, 5.02, 0.005)
near("condenser, smallest V: 36650 - 34300 over 34300", 100 * (36650 - 34300) / 34300, 6.85, 0.005)
near("condenser, V = 2,1: 30780 - 29490 over 29490", 100 * (30780 - 29490) / 29490, 4.37, 0.005)

# ---------------------------------------------------------------- 10. without a condenser: where the two columns cross
nc = [(0.3637, 14990, 0.3883, 16000), (0.3690, 14450, 0.3883, 15200), (0.4, 14100, 0.4, 15050), (0.5, 13020, 0.5, 13780),
      (0.6, 11960, 0.6, 12520), (0.7, 10910, 0.7, 11250), (0.8, 9880, 0.8, 9980), (0.9, 8860, 0.9, 8710), (1.0, 7840, 1.0, 7440)]
pcts = [(Vc, (Wpb - Wcl) / Wcl * 100) for Vc, Wcl, Vp, Wpb in nc]
print("COMPUTED (Pambour - Clausius)/Clausius, per cent:", ["%s:%+.2f" % (a, b_) for a, b_ in pcts])
near("V = 0,3637: 16000 - 14990 over 14990", pcts[0][1], 6.74, 0.005)
near("V = 0,3690: 15200 - 14450 over 14450", pcts[1][1], 5.19, 0.005)
near("V = 0,4", pcts[2][1], 6.74, 0.005)
near("V = 0,8", pcts[6][1], 1.01, 0.005)
near("V = 0,9", pcts[7][1], -1.69, 0.005)
near("V = 1,0", pcts[8][1], -5.10, 0.005)
chk("the sign changes between V = 0,8 and V = 0,9", pcts[6][1] > 0 > pcts[7][1])
cross = 0.8 + 0.1 * pcts[6][1] / (pcts[6][1] - pcts[7][1])
near("crossing by linear interpolation of the two columns", cross, 0.84, 0.005)
near("V = 0,6: 12520 - 11960 over 11960", pcts[4][1], 4.68, 0.005)
chk("Pambour's W falls faster with V: 16000 - 7440 against 14990 - 7840", (16000 - 7440) > (14990 - 7840))

# ---------------------------------------------------------------- 11. case 1 of p. 552 and (XI): 50460
# no clearance, the cylinder pressure equals the boiler pressure, expansion down to p0 = 152 mm: (XI) per kg of steam
M_ = l
W_XI = Ainv * (r1 + M_ * c * (T1 - T0c) - T0c * (r1 / T1 + M_ * c * math.log(T1 / T0c)))
near("(XI) for 1 kg of steam, 5 atmospheres, p0 = 152 mm (print 50460)", W_XI, 50460, 60)
m3 = T0c * (r1 / T1 + M_ * c * math.log(T1 / T0c)) / r0c
Vend = m3 * u0c + M_ * sig
near("volume after the expansion (print 6,345)", Vend, 6.345, 0.04)
near("the pressure at the end of the expansion, 152 mm, is one fifth of an atmosphere", 152 / 760, 0.2, 1e-12)
near("(29b) is used down to 1/2 or 1/3 atm at most, here 1/5: ratio 0,2 against 1/3", 0.2 / (1 / 3), 0.6, 1e-12)
near("50460 over the largest value of the table without expansion, 14990", 50460 / 14990, 3.37, 0.005)
near("50460 over the condenser value 31080 at V = 1,5", 50460 / 31080, 1.62, 0.005)

# ---------------------------------------------------------------- 12. (44) of p. 529 and the loss that is not computed
Ts1, Ts0, Ts2, m1s, m2s, Ms, mus, mu0s, r1s, r2s, r0s, cs, As = sp.symbols("T1 T0 T2 m1 m2 M mu mu0 r1 r2 r0 c A", positive=True)
W44 = (1 / As) * (m1s * r1s - Ts0 / Ts1 * m2s * r2s + Ms * cs * (Ts1 - Ts0) - (Ms + mus) * cs * Ts0 * sp.log(Ts2 / Ts0) + mu0s * r0s)
# the p. 529 expression: (1/A)[m1 r1 + M c (T1 - T0) - T0 (m1 r1/T1 + M c log(T1/T0))] is (XI) with N = 0
XI = (1 / As) * (m1s * r1s + Ms * cs * (Ts1 - Ts0) - Ts0 * (m1s * r1s / Ts1 + Ms * cs * sp.log(Ts1 / Ts0)))
chk("(XI) is (44) when T0 m2 r2/T1 = T0 (m1 r1/T1 + M c log(T1/T0)) and mu = mu0 = 0, T2 = T0",
    zero(sp.expand_log(W44.subs({mus: 0, mu0s: 0, Ts2: Ts0, m2s: (m1s * r1s / Ts1 + Ms * cs * sp.log(Ts1 / Ts0)) * Ts1 / r2s}) - XI, force=True)))

# ---------------------------------------------------------------- 13. friction (58)
Rr, ff, dl, Vv_, epss = sp.symbols("R f delta V epsilon")
Wtot = (1 - epss) * Vv_ * ((1 + dl) * Rr + ff)                       # print p. 555: W = (1 - eps) V [(1 + delta) R + f]
Wuse = (1 - epss) * Vv_ * Rr                                          # print p. 555: (W) = (1 - eps) V R
chk("(58) (W) = [W - (1 - eps) V f]/(1 + delta)", zero(Wuse - (Wtot - (1 - epss) * Vv_ * ff) / (1 + dl)))
chk("with f = delta = 0 the useful work is the whole work", zero((Wuse - Wtot).subs({ff: 0, dl: 0})))

print("checks run: %d" % N)
if FAILS:
    print("FAILS:", len(FAILS))
    raise SystemExit(1)
print("PASS")
