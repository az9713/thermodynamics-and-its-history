"""ep186_thomson.py: checks of episode 18.6 (Thomson, On the Dynamical Theory of Heat, Part V, Trans. RSE 21, read Monday 1 May 1854).
Run: python -X utf8 code/ch18/ep186_thomson.py   (from the book root).  The last line is PASS.
Sections: A dates; B the chain of engines of section 101 and equations (1), (2); C the thermo-electric chain (13) to (19);
D the scale of 1848 against the scale of 1854 (the debt of chapter 16): the proof (16.5a) for general fixed readings, the table of readings,
the ratio of the rows of Table I; E the three divisors on one cycle from 0 to 100 degrees.
Evidence marks: IMG = read on the page image; the values of Table I and Table II are inputs taken from chapter 16 (printed in the Account of 1849)."""
import math
import random
from datetime import date
from fractions import Fraction as F

import sympy as sp

N = 0


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAIL: " + label


def near(label, a, b, tol):
    chk("%s: %r vs %r (tol %r)" % (label, a, b, tol), abs(a - b) <= tol)


# ---------------------------------------------------------------- A dates
d_read, d_ins, d_rev, d_p2, d_ran = date(1854, 5, 1), date(1854, 9, 15), date(1881, 11, 4), date(1854, 6, 15), date(1854, 1, 19)
for d, wd in ((d_read, "Mon"), (d_ins, "Fri"), (d_rev, "Fri"), (d_p2, "Thu"), (d_ran, "Thu")):
    chk("A.0 weekday of %s" % d, d.strftime("%a") == wd)
chk("A.1 19 Jan 1854 to 1 May 1854 = 102", (d_read - d_ran).days == 102)
chk("A.2 1 May 1854 to 15 Jun 1854 = 45", (d_p2 - d_read).days == 45)
chk("A.3 1 May 1854 to 15 Sep 1854 = 137", (d_ins - d_read).days == 137)
chk("A.4 4 Nov 1881 less 1 May 1854 is 27 years and 187 days", (d_rev - date(1881, 5, 1)).days == 187 and 1881 - 1854 == 27)
chk("A.5 1848 to 1854 is 6 years; 1854 to 1881 is 27 years", 1854 - 1848 == 6 and 1881 - 1854 == 27)
d_dec51 = date(1851, 12, 15)
chk("A.6 15 Dec 1851 is a Monday and 868 days before 1 May 1854", d_dec51.strftime("%a") == "Mon" and (d_read - d_dec51).days == 868)
chk("A.7 the note of 4 Nov 1881 is 33 years after 1848 and 27 years after 1854", 1881 - 1848 == 33 and 1881 - 1854 == 27)

# ---------------------------------------------------------------- B the chain of engines, section 101 (p. 126)
nloc = 6                      # temperatures t0 .. t5; the print's t, t', t'', ... t^(n)
tS = sp.symbols("t0:%d" % nloc, positive=True)
HS = sp.symbols("H0:%d" % nloc)


def S(j):
    return sum(HS[k] / tS[k] for k in range(j + 1))


# the print (p. 126): engine j (j = 0 .. n-2) takes in at t_(j+1) the heat t_(j+1) S_j, where S_j = H_0/t_0 + ... + H_j/t_j,
# and emits at t_j the heat t_j S_(j-1) + H_j (the heat H_j of the given system is added to what the engine below sent up).  Law II holds for each engine.
take = {j + 1: tS[j + 1] * S(j) for j in range(nloc - 2)}                # n = nloc - 1; engines j = 0 .. n-2, that is n-1 engines
emit = {j: (tS[j] * S(j - 1) if j > 0 else 0) + HS[j] for j in range(nloc - 2)}
for j in range(nloc - 2):
    chk("B.1 engine %d: taken in at t%d equals (t%d/t%d) times emitted at t%d (Law II for the engine)" % (j, j + 1, j + 1, j, j),
        sp.simplify(take[j + 1] - (tS[j + 1] / tS[j]) * emit[j]) == 0)
for k in range(1, nloc - 2):
    chk("B.2 net heat at t%d is zero: the engine below takes in t%d S%d and the engine above emits the same plus H%d, the given system supplies H%d" % (k, k, k - 1, k, k),
        sp.simplify(take[k] + HS[k] - emit[k]) == 0)
chk("B.3 net heat at t0 is zero", sp.simplify(HS[0] - emit[0]) == 0)
chk("B.3b the engines are n-1 in number (the print writes n-2) and the last takes in at t_(n-1)", len(emit) == nloc - 2 and max(take) == nloc - 2)
# the print's complex system keeps two temperatures, t_(n-1) and t_n
last = nloc - 1
tn1, tn = tS[last - 1], tS[last]
bracket = tn1 * S(last - 2) + HS[last - 1]
Hn = sp.symbols("Hn")
sol = sp.solve(sp.Eq(Hn / tn + bracket / tn1, 0), Hn)[0]
chk("B.4 Law II on the two remaining temperatures gives H_n = -(t_n/t_(n-1)) [ t_(n-1) S + H_(n-1) ] (the print's line, with its minus sign)",
    sp.simplify(sol + (tn / tn1) * bracket) == 0)
chk("B.5 and that is equation (1): the sum of H/t over all temperatures vanishes", sp.simplify(sol / tn + S(last - 1)) == 0)
random.seed(1854)
for _ in range(200):
    tv = [F(random.randint(200, 600), random.randint(1, 3)) for _ in range(nloc)]
    hv = [F(random.randint(1, 50), random.randint(1, 5)) * random.choice((-1, 1)) for _ in range(nloc - 1)]
    hv.append(-tv[-1] * sum(hv[k] / tv[k] for k in range(nloc - 1)))
    assert sum(hv[k] / tv[k] for k in range(nloc)) == 0
    Sj = F(0)
    for j in range(nloc - 2):
        Sj += hv[j] / tv[j]
        taken = tv[j + 1] * Sj
        emitted = (tv[j] * (Sj - hv[j] / tv[j]) if j > 0 else 0) + hv[j]
        assert taken == tv[j + 1] / tv[j] * emitted
N += 200
chk("B.6 the 200 trials ran (exact fractions)", True)
# the case of two temperatures: section 99 gives H1/t1 - H2/t2 = 0
h1, h2, t1, t2 = sp.symbols("h1 h2 t1 t2", positive=True)
chk("B.10 two temperatures: h1/h2 = t1/t2 is h1/t1 - h2/t2 = 0", sp.simplify(sp.solve(sp.Eq(h1 / h2, t1 / t2), h1)[0] / t1 - h2 / t2) == 0)
# equation (2), p. 127: W + J (H_t + H_t' + ...) = 0, with H the heat taken in by the system (positive) or given out (negative)
# and W the work spent on the system (this book's reading of the print's "work spent in producing the operations")
Tq, Tc = F(4000, 10), F(3000, 10)               # TEST: 400 and 300 on the scale of the print
H_hot = F(40)                                   # heat taken in at 400
H_cold = -H_hot * Tc / Tq                       # heat given out at 300 (negative): Law II / section 99
Jv = F(1)
W = -Jv * (H_hot + H_cold)                      # work spent on the system: negative, the system does work
chk("B.11 (2): W + J (sum of H) = 0 with H taken in positive, W spent on the system; and the sum of H/t is zero",
    W + Jv * (H_hot + H_cold) == 0 and H_hot / Tq + H_cold / Tc == 0 and W == -10)
near("B.12 efficiency of this engine = (400 - 300)/400", float(-W / (Jv * H_hot)), 0.25, 1e-12)

# ---------------------------------------------------------------- C the thermo-electric chain, pp. 135 and 136
Tt, Tp, x_ = sp.symbols("T Tp x", positive=True)
Pi = sp.Function("Pi")
s1, s2 = sp.Function("sigma1"), sp.Function("sigma2")
Js, tau_ = sp.symbols("J tau", positive=True)
lhs14 = Pi(Tt) / Tt - Pi(Tp) / Tp + sp.Integral((s1(x_) - s2(x_)) / x_, (x_, Tp, Tt))
chk("C.1 (14) differentiated in T is (15): d(Pi/t)/dt + (s1 - s2)/t = 0", sp.simplify(sp.diff(lhs14, Tt).doit() - (sp.diff(Pi(Tt) / Tt, Tt) + (s1(Tt) - s2(Tt)) / Tt)) == 0)
Ss = sp.symbols("S")
sol16 = sp.solve(sp.diff(Pi(Tt) / Tt, Tt) + Ss / Tt, Ss)[0]
chk("C.2 (15) solved for s1 - s2 is (16): Pi/t - dPi/dt", sp.simplify(sol16 - (Pi(Tt) / Tt - sp.diff(Pi(Tt), Tt))) == 0)
F13 = Js * (Pi(Tt) - Pi(Tp) + sp.Integral(Pi(x_) / x_ - sp.diff(Pi(x_), x_), (x_, Tp, Tt)))
chk("C.3 (13) with (16) is (17): F = J int Pi/t dt", sp.simplify(F13.doit() - Js * sp.Integral(Pi(x_) / x_, (x_, Tp, Tt)).doit()) == 0)
F18 = Js * (sp.diff(Pi(Tt), Tt) + Ss) * tau_
chk("C.4 (18) with (16) is (19): F = J Pi tau / t", sp.simplify(F18.subs(Ss, Pi(Tt) / Tt - sp.diff(Pi(Tt), Tt)) - Js * Pi(Tt) / Tt * tau_) == 0)
cc = sp.symbols("c", positive=True)
chk("C.5 section 120: s1 = s2 in (16) gives Pi proportional to t (Pi = c t satisfies it); F = J c tau by (19)",
    sp.simplify((cc * Tt / Tt - sp.diff(cc * Tt, Tt)) - 0) == 0 and sp.simplify(Js * (cc * Tt) / Tt * tau_ - Js * cc * tau_) == 0)
dsol = sp.dsolve(sp.Eq(sp.diff(Pi(Tt) / Tt, Tt), 0), Pi(Tt))
chk("C.6 and only that: d(Pi/t)/dt = 0 gives Pi = const * t", sp.simplify(dsol.rhs / Tt).is_constant(Tt))
# the integral of (13) for a worked Pi (TEST): Pi = c t + d t^2, then (16) gives s1 - s2 = -d t and (17) gives F = J (c ln(T/T') + 2 d (T - T'))
dd = sp.symbols("d", positive=True)
PiX = cc * Tt + dd * Tt**2
sig = sp.simplify(PiX / Tt - sp.diff(PiX, Tt))
chk("C.7 TEST Pi = c t + d t^2: s1 - s2 = -d t", sp.simplify(sig + dd * Tt) == 0)
F17 = sp.integrate(Js * PiX / Tt, (Tt, Tp, Tt)) if False else None
Fa = Js * sp.integrate((cc * x_ + dd * x_**2) / x_, (x_, Tp, Tt))
Fb = Js * (PiX - PiX.subs(Tt, Tp) + sp.integrate(sig.subs(Tt, x_), (x_, Tp, Tt)))
chk("C.8 TEST: (17) and (13) give the same F for this Pi", sp.simplify(Fa - Fb) == 0)
chk("C.8b TEST: that F is J [c (T - T') + d (T^2 - T'^2)/2]", sp.simplify(Fa - Js * (cc * (Tt - Tp) + dd * (Tt**2 - Tp**2) / 2)) == 0)
# the table of neutral points, section 134, p. 145 (IMG): 15 columns
cols = [-14, -12.2, -1.5, 8.2, 36, 38, 44, 44, 64, 99, 121, 130, 162.5, 237, 280]
chk("C.9 the table of section 134 has 15 columns from -14 to 280", len(cols) == 15 and min(cols) == -14 and max(cols) == 280 and cols == sorted(cols))

# ---------------------------------------------------------------- D the scale of 1848 against the scale of 1854
T0, T1, Tx, c1, rr = sp.symbols("T0 T1 Tx c1 r", positive=True)
# (16.5a), reading 1: T_{n+1}/T_n = r for every n, T_0 = T0, T_100 = T1: r^100 = T1/T0
n_ = sp.log(Tx / T0) / sp.log(rr)
rr_val = (T1 / T0) ** sp.Rational(1, 100)
th1 = sp.simplify(n_.subs(rr, rr_val))
th2 = 100 * sp.log(Tx / T0) / sp.log(T1 / T0)                     # reading 2: effect of one unit of heat is dT/T, so Phi = ln T + const and (16.3d)
chk("D.1 (16.5a) for any fixed readings T0 and T1: the two readings give theta = 100 ln(T/T0) / ln(T1/T0)", sp.simplify(th1 - th2) == 0)
chk("D.2 the formula gives 0 at T0 and 100 at T1", sp.simplify(th2.subs(Tx, T0)) == 0 and sp.simplify(th2.subs(Tx, T1) - 100) == 0)


def theta(T, a=273.7, b=373.7):
    return 100 * math.log(T / a) / math.log(b / a)


tt = [0, 50, 100, 150, 200, 230]
TabII = {50: 53.291, 150: 141.875, 200: 180.442, 230: 202.405}              # chapter 16 (16.4), IMG of the Account of 1849 via chapter 16
F1881 = {50: 53.886, 150: 140.305, 200: 176.101, 230: 195.804}               # chapter 16 (16.5), the formula of the note of 4 Nov 1881, 273 and 373
for t in TabII:
    near("D.3 formula of 1881 at t=%d recomputed from 273 and 373" % t, theta(273 + t, 273, 373), F1881[t], 0.0006)
th54 = {t: theta(273.7 + t) for t in tt}
print("scale of 1854 (273.7, 373.7) read as theta of 1848:", {t: round(v, 3) for t, v in th54.items()})
near("D.4 theta at 0 and 100", th54[0] + th54[100], 100.0, 1e-9)
diff_vs_1881 = {t: th54[t] - F1881[t] for t in TabII}
diff_vs_II = {t: TabII[t] - th54[t] for t in TabII}
print("1854 reading less 1881 formula:", {t: round(v, 3) for t, v in diff_vs_1881.items()})
print("Table II less 1854 reading:", {t: round(v, 3) for t, v in diff_vs_II.items()})
chk("D.5 the change from 273 and 373 to 273.7 and 373.7 moves the reading by less than 0.3 degree at the four rows", all(abs(v) < 0.3 for v in diff_vs_1881.values()))
chk("D.6 Table II less the 1854 reading: negative at 50 and positive and growing at 150, 200, 230",
    diff_vs_II[50] < 0 < diff_vs_II[150] < diff_vs_II[200] < diff_vs_II[230])
# the size of a degree: a degree of the scale of 1848 in degrees of the scale of 1854
lnr = math.log(373.7 / 273.7)
near("D.7 ln(373.7/273.7) = .31142", lnr, 0.31142, 5e-6)
deg0, deg100 = lnr * 273.7 / 100, lnr * 373.7 / 100
near("D.8 one degree of the scale of 1848 at the ice point is .8524 degree of 1854", deg0, 0.8524, 5e-5)
near("D.9 and at the boiling point 1.1638 degrees of 1854", deg100, 1.1638, 5e-5)
near("D.10 the ratio of the two is 373.7/273.7", deg100 / deg0, 373.7 / 273.7, 1e-12)
# the two sizes in the chapter 16 reading (T = 273 + t): .852 and 1.164 for comparison, and the Table II values 0.877 and 1.137 of chapter 16 (16.4)
near("D.11 with 273 and 373 the same two sizes are %.4f and %.4f" % (math.log(373 / 273) * 273 / 100, math.log(373 / 273) * 373 / 100),
     math.log(373 / 273) * 273 / 100, 0.8521, 5e-5)
# the ratio of the rows of Table I at 0 and 100 (chapter 16 (16.7): 4.967 and 3.833) against a function proportional to 1/T
r_tab = 4.967 / 3.833
r_T = 373.7 / 273.7
near("D.12 Table I: mu(0)/mu(100) = 1.2958", r_tab, 1.2958, 5e-4)
near("D.13 a function proportional to 1/T gives 1.3654", r_T, 1.3654, 5e-4)
near("D.14 the table is lower by 5.1 per cent of the 1/T ratio", 1 - r_tab / r_T, 0.0509, 5e-4)
near("D.15 with 273 and 373 the ratio is 1.3663", 373 / 273, 1.3663, 5e-4)
# the corrected function J/T: its ratio to the function of Table I at the two ends, with the same J (TEST: the ratio only)
near("D.16 the ratio of mu(100) as measured to mu(100) from a 1/T law fitted at 0: 1.0536 (cf. 5.4 per cent in chapter 16)",
     3.833 / (4.967 / r_T), 1.0536, 5e-4)
# the footnote of p. 124 says the scale of 1848 differed "very" widely from the air thermometer between the fixed points: sizes
dev54 = {t / 10: theta(273.7 + t / 10) - t / 10 for t in range(0, 1001)}
tmax = max(dev54, key=lambda k: dev54[k])
print("largest theta - t between 0 and 100 (scale of 1854 read as theta):", tmax, round(dev54[tmax], 3))
near("D.17 largest reading minus air reading between 0 and 100 is 3.9 degrees (formula, 273.7 and 373.7)", dev54[tmax], 3.9, 0.05)
chk("D.18 it occurs near t = 50 (within 5 degrees)", abs(tmax - 50) < 5)
near("D.19 Table II at 50 less 50 is 3.291", TabII[50] - 50, 3.291, 1e-9)
near("D.20 Table II at 230 less 230 is -27.595", TabII[230] - 230, -27.595, 1e-9)
near("D.21 formula (273.7, 373.7) at 230 less 230 is -34.14", th54[230] - 230, -34.14, 0.005)
near("D.22 Table II size of a degree near 0 over the 1854 size: 0.877/0.8524 = 1.029 (the sizes differ by 2.9 per cent)", 0.877 / deg0, 1.0289, 5e-4)
near("D.23 and near 100: 1.137/1.1638 = 0.977 (by 2.3 per cent)", 1.137 / deg100, 0.9770, 5e-4)
# the footnote of p. 124: the new scale and the air thermometer differ by a few hundredths of a degree between 0 and 100 (print); nothing is computed from it

# ---------------------------------------------------------------- E the three divisors on one cycle from 0 to 100
Hin = F(10000)
eR = F(2725, 10) / (F(100) + F(2725, 10))            # Rankine, kappa = 272.5 below melting ice (p. 584)
eT = F(2737, 10) / (F(100) + F(2737, 10))            # Thomson, 273.7 (p. 125)
H2R, H2T = Hin * eR, Hin * eT
print("heat given out per 10000 taken in: Rankine %s = %.2f, Thomson %s = %.2f" % (H2R, float(H2R), H2T, float(H2T)))
near("E.1 Rankine: 10000 x 272.5/372.5 = 7315.44", float(H2R), 7315.44, 0.005)
near("E.2 Thomson: 10000 x 273.7/373.7 = 7324.06", float(H2T), 7324.06, 0.005)
near("E.3 the difference is 8.62 in 10000, 0.118 per cent of the heat rejected", float(H2T - H2R), 8.62, 0.005)
near("E.4 relative: 0.1177 per cent", float((H2T - H2R) / H2T) * 100, 0.1177, 5e-4)
chk("E.5 the sum H/T vanishes with the divisor of each scale taken for its own zero",
    Hin / (F(100) + F(2725, 10)) - H2R / F(2725, 10) == 0 and Hin / (F(100) + F(2737, 10)) - H2T / F(2737, 10) == 0)
chk("E.6 but the sum with the divisor of the other scale does not vanish",
    Hin / (F(100) + F(2725, 10)) - H2T / F(2725, 10) != 0)
near("E.7 1.2 degrees between the two zeros", 273.7 - 272.5, 1.2, 1e-9)
print("PASS %d checks" % N)
print("PASS")
