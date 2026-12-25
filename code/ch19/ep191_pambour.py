"""ep191_pambour.py: checks of section 19.1 (Pambour's Equation A, Rankine's equation (50), the example of p. 183,
the tables of p. 197 to 198 of Pambour 1839, the Old Ford numbers of Pambour 1848, the table of p. 200 of Trans. RSE 20).
Run: python -X utf8 code/ch19/ep191_pambour.py   (from the book root).  The last line is PASS.
Sections: A dates; B the volume law and its constants; C Equation (A), (B), (1) by SymPy; D Rankine (50) and its brace;
E the example of pp. 182 to 183; F the table of pp. 197 to 198; G Pambour 1848 (Old Ford); H the table of p. 200;
I the introduction of Pambour 1839 (76,000,000 and 70,000,000).
A number is PRINTED when the evidence quotes it from a page image; a number that this script computes is RECOMPUTED;
an input that the print does not give is a TEST."""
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
d_read_vii, d_read_viii, d_read_ix = date(1850, 2, 4), date(1850, 12, 2), date(1851, 4, 21)
d_elect, d_patent = date(1853, 6, 2), date(1853, 6, 9)
d_jan54, d_mar56, d_apr65 = date(1854, 1, 19), date(1856, 3, 20), date(1865, 4, 24)
chk("A.1 weekdays of the readings", d_read_vii.strftime("%a") == "Mon" and d_read_viii.strftime("%a") == "Mon"
    and d_read_ix.strftime("%a") == "Mon")
chk("A.2 weekdays of the join", d_elect.strftime("%a") == "Thu" and d_patent.strftime("%a") == "Thu"
    and d_jan54.strftime("%a") == "Thu" and d_mar56.strftime("%a") == "Thu" and d_apr65.strftime("%a") == "Mon")
chk("A.3 days from 19 January 1854 to 24 April 1865 = 4113", (d_apr65 - d_jan54).days == 4113)
chk("A.4 days from 20 March 1856 to 24 April 1865 = 3322", (d_apr65 - d_mar56).days == 3322)
chk("A.5 the election and the patent are 7 days apart", (d_patent - d_elect).days == 7)
print("A: 4 Feb 1850 to 21 Apr 1851 =", (d_read_ix - d_read_vii).days, "days;",
      "21 Apr 1851 to 9 Jun 1853 =", (d_patent - d_read_ix).days, "days;",
      "4 Feb 1850 to 9 Jun 1853 =", (d_patent - d_read_vii).days, "days")
chk("A.6 days from 4 Feb 1850 to 21 Apr 1851 = 441", (d_read_ix - d_read_vii).days == 441)
chk("A.7 days from 4 Feb 1850 to 2 Dec 1850 = 301", (d_read_viii - d_read_vii).days == 301)

# ---------------------------------------------------------------- B the volume law (Pambour 1839 p. 80, Pambour 1848 p. 61)
# 1839 p. 80, condensing engines: mu = 10000/(.4227 + .00258 p); p in pounds per square foot (p. 81)
m39 = 10000 / 0.00258
n39 = 0.4227 / 0.00258
near("B.1 m of 1839 = 10000/.00258 = 3,875,969", m39, 3875969, 1)
near("B.2 n of 1839 = .4227/.00258 = 163.84", n39, 163.84, 0.01)
# non-condensing engines of the same page: mu = 10000/(1.421 + .0023 p)
near("B.3 non-condensing, m = 10000/.0023", 10000 / 0.0023, 4347826.1, 0.2)
# Liege 1848 p. 61: mu = 4,100,000/(250 + p) condensing; 4,548,000/(620 + p) non-condensing (English measures)
for p_ in (2549, 7200):
    mu39 = 10000 / (0.4227 + 0.00258 * p_)
    mu48 = 4100000 / (250 + p_)
    print("B: p = %d lb per sq ft: mu(1839) = %.1f, mu(1848) = %.1f, ratio %.4f" % (p_, mu39, mu48, mu48 / mu39))
near("B.4 ratio of the two volume laws at 7200 lb per sq ft (50 lb per sq in)",
     (4100000 / (250 + 7200)) / (10000 / (0.4227 + 0.00258 * 7200)), 1.0457, 5e-4)
near("B.5 ratio at 2549 lb per sq ft (17.70 lb per sq in)",
     (4100000 / (250 + 2549)) / (10000 / (0.4227 + 0.00258 * 2549)), 1.0252, 5e-4)

# ---------------------------------------------------------------- C Equation (A), (B), (1)
a, l, lp, c, n, q, Pp, R, S, v, lam = sp.symbols("a l lp c n q Pp R S v lam", positive=True)
# premises: (V) the volume law mu = 1/(n + q p) at every pressure of the expansion (steam at maximum density);
#           (M) the steam of the expansion keeps its weight: a (lam + c)(n + q pi) is constant
pi_ = (n / q + Pp) * (lp + c) / (lam + c) - n / q                      # Pambour p. 102
chk("C.1 (M): a(lam + c)(n + q pi) = a(l' + c)(n + q P')",
    sp.simplify((lam + c) * (n + q * pi_) - (lp + c) * (n + q * Pp)) == 0)
W_exp = sp.integrate(pi_ * a, (lam, lp, l))
W_exp_p102 = a * (lp + c) * (n / q + Pp) * sp.log((l + c) / (lp + c)) - (n / q) * a * (l - lp)
chk("C.2 the work of expansion from l' to l (p. 102)",
    sp.simplify(sp.expand_log(W_exp - W_exp_p102, force=True)) == 0)
W_tot = Pp * a * lp + W_exp_p102                                       # add the admission work P' a l'
A_lhs = a * (lp + c) * (n / q + Pp) * (lp / (lp + c) + sp.log((l + c) / (lp + c))) - (n / q) * a * l
chk("C.3 Equation (A), left side = P'al' + work of expansion", sp.simplify(sp.expand_log(W_tot - A_lhs, force=True)) == 0)
chk("C.4 with l' = l, (A) reduces to P' = R",
    sp.simplify(sp.expand_log((A_lhs - R * a * l).subs(lp, l), force=True).subs(sp.log(1), 0)
                - a * l * (Pp - R)) == 0)
# (B): steam supplied per minute S/(n + q P') = steam expended per minute, K a (l' + c) with K = v/l
B_lhs, B_rhs = S / (n + q * Pp), v * a * (lp + c) / l
Psol = sp.solve(sp.Eq(B_lhs, B_rhs), Pp)[0]
chk("C.5 (B) solved for P' = (S l/(v a (l' + c)) - n)/q",
    sp.simplify(Psol - (S * l / (v * a * (lp + c)) - n) / q) == 0)
A_eq = sp.Eq(A_lhs, R * a * l)
v_sol = sp.solve(A_eq.subs(Pp, Psol), v)
v1 = (S / a) * (1 / (n + q * R)) * (lp / (lp + c) + sp.log((l + c) / (lp + c)))   # Equation (1)
chk("C.6 elimination of P' gives Equation (1)", any(sp.simplify(sp.expand_log(s_ - v1, force=True)) == 0 for s_ in v_sol))
# numeric round trip with the constants of 1839 (TEST: l, l', c, a, S, R are the book's)
vals = {n: 0.4227e-4, q: 0.258e-6, l: 6.0, lp: 2.0, c: 0.3, a: 10.0, S: 0.5, R: 3000.0}
v_num = float(v1.subs(vals))
P_num = float(Psol.subs(vals).subs(v, v_num))
resid = float((A_lhs - R * a * l).subs(vals).subs(Pp, P_num))
near("C.7 (A) holds at the P' that (B) gives, with v from (1)", resid, 0.0, 1e-6 * abs(vals[R] * vals[a] * vals[l]))
chk("C.9 with l' = l, (1) gives v = S l/(a (l + c)(n + q R)), the same as (B) with P' = R",
    sp.simplify(sp.expand_log(v1.subs(lp, l), force=True) - S * l / (a * (l + c) * (n + q * R))) == 0)
chk("C.8 the n/q of 1839 is 163.84 lb per sq ft and 10000/(n/q) ... p. 81", abs(n39 - 163.84) < 0.01)

# ---------------------------------------------------------------- D Rankine (50) and its brace (Trans. RSE 20 pp. 179 to 180)
P1, V1, V, s, sig, cc, P3 = sp.symbols("P1 V1 V s sig cc P3", positive=True)
Pexp = P1 * (V1 / V) ** (1 / sig)                                     # P V^(1/sig) = constant
work_exp = sp.integrate(Pexp, (V, V1, s * V1), conds="none")
p45 = P1 * V1 * sig / (1 - sig) * (1 - s ** (1 - 1 / sig))            # (45)
sig_val = sp.Rational(6, 7)
chk("D.1 (45): work of expansion for sigma = 6/7",
    sp.simplify((work_exp - p45).subs(sig, sig_val)) == 0)
brace = P1 * V1 + work_exp
p46 = P1 * V1 * (1 / (1 - sig) - sig / (1 - sig) * s ** (1 - 1 / sig))   # (46)
chk("D.2 (46): the brace = P1 V1 (1/(1 - sig) - sig/(1 - sig) s^(1 - 1/sig))",
    sp.simplify((brace - p46).subs(sig, sig_val)) == 0)
chk("D.3 for sigma = 6/7 the coefficients are 7 and 6 and the exponent is -1/6",
    (1 / (1 - sig_val), sig_val / (1 - sig_val), 1 - 1 / sig_val) == (7, 6, sp.Rational(-1, 6)))
# (50) and (51): R + P3 = P1 (1/(1 - sig) - sig/(1 - sig) s^(1 - 1/sig) - c s)/((1 - c) s)
R_sym = sp.symbols("R_sym")
eq50 = sp.Eq(R_sym * (1 - cc) * s, P1 * (1 / (1 - sig) - sig / (1 - sig) * s ** (1 - 1 / sig) - cc * s) - P3 * (1 - cc) * s)
R51 = sp.solve(eq50, R_sym)[0] + P3
chk("D.4 (51) follows from (50) by division by (1 - c) s",
    sp.simplify(R51 - P1 * (1 / (1 - sig) - sig / (1 - sig) * s ** (1 - 1 / sig) - cc * s) / ((1 - cc) * s)) == 0)
# (53): the maximum useful effect at the expansion s = (P1/(P3 + f))^sigma: P2 = P3 + f where P2 = P1 s^(-1/sigma)
f_ = sp.symbols("f_", positive=True)
chk("D.5 (53): s = (P1/(P3 + f))^sig gives the final pressure P1 s^(-1/sig) = P3 + f",
    sp.simplify(P1 * ((P1 / (P3 + f_)) ** sig) ** (-1 / sig) - (P3 + f_)) == 0)

# ---------------------------------------------------------------- E the example of pp. 182 to 183 (PRINTED)
P1n, P2n, P3n, fn, cn, V1n = 7200, 648, 576, 72, F(1, 21), 8.7825
chk("E.1 P1 = 50 x 144, P3 = 4 x 144, f = 0.5 x 144", (P1n, P3n, fn) == (50 * 144, 4 * 144, F(1, 2) * 144))
chk("E.2 P2 = P3 + f", P2n == P3n + fn)
sn = (P1n / P2n) ** (6 / 7)
near("E.3 s = (7200/648)^(6/7) = 7.877 (printed)", sn, 7.877, 5e-4)
near("E.4 P1 V1 = 63,234 (printed)", P1n * V1n, 63234, 1e-6)
space = V1n * (1 - float(cn)) * sn
near("E.5 V1 (1 - c) s = 65.886 (printed)", space, 65.886, 1e-3)
near("E.6 f V1 (1 - c) s = 4744 (printed)", fn * space, 4744, 0.5)
gross_75 = P1n * V1n * (7 - 6 * 7.877 ** (-1 / 6) - 7.877 / 21) - P3n * V1n * (1 - float(cn)) * 7.877
gross_ex = P1n * V1n * (7 - 6 * sn ** (-1 / 6) - sn / 21) - P3n * V1n * (1 - float(cn)) * sn
print("E: gross effect of one pound: printed 112,004; this book %.1f (s = 7.877) and %.1f (s exact)" % (gross_75, gross_ex))
near("E.7 gross effect 111,996 (this book, s = 7.877)", gross_75, 111996, 1)
near("E.8 gross effect 111,996 (this book, s exact)", gross_ex, 111996, 1)
chk("E.9 FLAG: printed 112,004 differs from this book by 8 (0.007 per cent)", round(112004 - gross_ex) == 8)
near("E.10 8/112,004 = 0.007 per cent", 100 * 8 / 112004, 0.007, 5e-4)
FLAGS.append("112,004 printed against %.1f" % gross_ex)
chk("E.11 112,004 - 4,744 = 107,260", 112004 - 4744 == 107260)
chk("E.12 107,260 x 62.5 = 6,703,750", F(107260) * F(125, 2) == 6703750)
chk("E.13 6,703,750 x 7/8 = 5,865,781.25 (printed 5,865,781)", F(6703750) * F(7, 8) == F(5865781) + F(1, 4))
ratio = 6277560 / 5865781.25
near("E.14 6,277,560/5,865,781.25 = 1.0702", ratio, 1.0702, 5e-5)
near("E.15 (6,277,560 - 5,865,781.25)/6,277,560 = 1/15.24", (6277560 - 5865781.25) / 6277560, 1 / 15.24, 5e-5)
near("E.16 (6,277,560 - 5,865,781.25)/5,865,781.25 = 1/14.24", (6277560 - 5865781.25) / 5865781.25, 1 / 14.24, 5e-5)
# the notation table of p. 182 prints c as c/(l' + c); the example has c = 1/21 for a clearance of one twentieth of the stroke
cl = F(1, 20)                                  # clearance as a fraction of the stroke l = 1 (printed: "one-twentieth of the stroke")
chk("E.17 c/(l + c) for c/l = 1/20 is 1/21", cl / (1 + cl) == F(1, 21))
lp_ = (1 + cl) / F(sn).limit_denominator(10**6) - cl      # l' from s = (l + c)/(l' + c)
print("E: c/(l' + c) for c/l = 1/20 and s = 7.877: %.4f (the example has 1/21 = %.4f)" % (float(cl / (lp_ + cl)), 1 / 21))
chk("E.18 the entry c/(l' + c) of the table is not 1/21 for this example", abs(float(cl / (lp_ + cl)) - 1 / 21) > 0.3)
FLAGS.append("p. 182 table prints c as c/(l'+c)")

# ---------------------------------------------------------------- F the table of pp. 197 to 198 of Pambour 1839 (PRINTED, IMG)
S39, N39 = 0.927, 6.71
cols = {  # l'/l: (v', ar', u.E., u.HP, uE/lb co, uE/ft wa, Q co/hp, Q wa/hp, HP/lb co, HP/ft wa)
    0.50: (74, 57247, 4238480, 128.44, 631670, 4572250, 0.052, 0.007, 19.14, 138.6),
    0.25: (136, 39465, 5356860, 162.33, 798350, 5778700, 0.041, 0.0057, 24.19, 175.1),
    0.11: (255, 22865, 5819300, 176.34, 867260, 6277560, 0.038, 0.005, 26.28, 190.2),
}
for key, (vv, arr, uE, hp, uElb, uEw, qco, qwa, hplb, hpw) in cols.items():
    near("F.1 u.E./ar' = v' at l'/l = %.2f" % key, uE / arr, vv, 0.5)
    near("F.2 u.E./33,000 = u.HP at %.2f" % key, uE / 33000, hp, 0.006)
    near("F.3 u.E./N = u.E. of 1 lb of coal at %.2f" % key, uE / N39, uElb, 25)
    near("F.4 u.E./S = u.E. of 1 cubic foot of water at %.2f" % key, uE / S39, uEw, 7)
    near("F.5 N/u.HP = Q coal for 1 hp at %.2f" % key, N39 / hp, qco, 0.0006)
    near("F.6 S/u.HP = Q water for 1 hp at %.2f" % key, S39 / hp, qwa, 0.0006)
    near("F.7 u.HP/N at %.2f" % key, hp / N39, hplb, 0.006)
    near("F.8 u.HP/S at %.2f" % key, hp / S39, hpw, 0.06)
chk("F.9 P = 50 x 144 = 7200 lb per sq ft (p. 197)", 50 * 144 == 7200)
# page 197, the table at l'/l = .25: v = 250, 200, 136; ar = 17337, 23909, 39465; u.E. = 4334210, 4781800, 5356860
for vv, arr, uE in ((250, 17337, 4334210), (200, 23909, 4781800), (136, 39465, 5356860)):
    near("F.10 u.E./ar = v on p. 197 (v = %d)" % vv, uE / arr, vv, 0.5)

# ---------------------------------------------------------------- G Pambour 1848 pp. 321 to 324 (Old Ford; Watt single-acting engine)
near("G.1 17.70 lb per sq in = 2549 lb per sq ft", 17.70 * 144, 2549, 0.5)
near("G.2 1.57 lb per sq in = 226 lb per sq ft", 1.57 * 144, 226, 0.5)
near("G.3 0.483 + 0.104 + 0.019 = 0.606", 0.483 + 0.104 + 0.019, 0.606, 1e-9)
near("G.4 0.606 x 144 = 87 lb per sq ft (f')", 0.606 * 144, 87, 0.5)
near("G.5 (0.483 + 1.388) x 144 = 269 lb per sq ft (f'')", (0.483 + 1.388) * 144, 269, 0.5)
near("G.6 2.120 x 144 = 305 lb per sq ft (counterweight)", 2.120 * 144, 305, 0.5)
near("G.7 39,901 strokes of 7.91 ft in 58.5 hours = 89.92 ft per minute", 39901 * 7.91 / (58.5 * 60), 89.92, 0.005)
near("G.8 5 ft of 7.91 ft = 0.63 (cut-off)", 5 / 7.91, 0.63, 0.005)
near("G.9 .813 x 19/20 = .772", 0.813 * 19 / 20, 0.772, 0.0005)
near("G.10 182,307 lb of water in 58.5 hours at 8.301 lb of water per lb of coal: 6.257 lb of coal per minute",
     182307 / (58.5 * 60) / 8.301, 6.257, 0.0005)
area_full = math.pi / 4 * 60**2 / 144
print("G: area of a 60 inch piston %.3f sq ft; printed %.3f (rod deducted)" % (area_full, 19.507))
chk("G.11 the printed piston area is below the area of a 60 inch circle", 19.507 < area_full)
assert round(9.663 * 144 * 19.507, 1) == 27143.4
near("G.12 ar = 9.663 x 144 x 19.507 = 27,143", 9.663 * 144 * 19.507, 27143, 1.5)
near("G.13 E.u. = 90 x 27,143 = 2,442,870", 90 * 27143, 2442870, 0)
near("G.14 E.u./33,000 = 74", 2442870 / 33000, 74, 0.05)
near("G.15 E.u./N: printed 390,430, this book 390,422 (1 lb of coal)", 2442870 / 6.257, 390422, 0.5)
FLAGS.append("Pambour 1848 p. 323: 390,430 printed against %.0f" % (2442870 / 6.257))
near("G.16 E.u./S = 3,164,300 printed (1 cubic foot of water; within the rounding of S)", 2442870 / 0.772, 3164300, 100)
near("G.16b E.u./S = 3,164,339 (this book)", 2442870 / 0.772, 3164339.4, 0.5)
near("G.17 S/u.HP = .0104 (water per horse-power)", 0.772 / 74, 0.0104, 0.0001)
near("G.18 u.HP/N = 11.83", 74.03 / 6.257, 11.83, 0.01)
near("G.19 9.663 - 9.235 = 0.428", 9.663 - 9.235, 0.428, 1e-9)
near("G.20 0.428/9.235 = 4.63 per cent", 100 * 0.428 / 9.235, 4.63, 0.005)
near("G.21 0.428/9.663 = 4.43 per cent", 100 * 0.428 / 9.663, 4.43, 0.005)
near("G.22 90 ft per minute against 89.92: 0.09 per cent", 100 * (90 - 89.92) / 89.92, 0.09, 0.005)

# ---------------------------------------------------------------- H the table of p. 200 (Trans. RSE 20), Cornish pumping engine, trials B to F
rows = {  # trial: (boiler lb/in2, cut-off l'/l, s, max P lb/in2, steam/stroke theory, expt, diff, duty theory, expt, diff)
    "B": (30.45, 0.603, 1.605, 14.27, 7.781, 7.536, -0.245, 71530, 73860, 2330),
    "C": (33.20, 0.477, 1.988, 15.59, 6.963, 6.463, -0.500, 79936, 86123, 6187),
    "D": (39.2, 0.397, 2.342, 16.9, 6.236, 6.200, -0.036, 89275, 89776, 501),
    "E": (41.2, 0.352, 2.605, 17.89, 5.905, 5.985, 0.085, 94258, 93002, -1256),
    "F": (45.7, 0.313, 2.882, 18.93, 5.626, 5.470, -0.156, 98940, 101756, 2816),
}
for k, (pb, co, ss, pm, th, ex, d1, dt, de, d2) in rows.items():
    if abs((ex - th) - d1) > 0.0006:
        FLAGS.append("p. 200, trial %s, column (8): printed %+.3f against %+.3f" % (k, d1, ex - th))
        print("H: FLAG trial %s column (8): printed %+.3f, this book %+.3f" % (k, d1, ex - th))
    chk("H.1 column (11) = (10) - (9), trial " + k, de - dt == d2)
    chk("H.2 the boiler pressure is more than twice the maximum pressure in the cylinder, trial " + k, pb > 2 * pm)
chk("H.3 only trial E has a printed column (8) that differs from (7) - (6)",
    [k for k, r in rows.items() if abs((r[5] - r[4]) - r[6]) > 0.0006] == ["E"])
near("H.4 E column (8): this book +0.080 against printed +0.085", rows["E"][5] - rows["E"][4], 0.080, 1e-9)
# the Cornish bushel of 94 lb: 9.493 lb of water per lb of coal at the pressure of trial F
near("H.5 theory: 98,940 x 9.493 x 94 = 88,288,000", 98940 * 9.493 * 94, 88288000, 2000)
near("H.6 experiment: 101,756 x 9.493 x 94 = 90,801,000", 101756 * 9.493 * 94, 90801000, 2000)
chk("H.7 90,801,000 - 88,288,000 = 2,513,000", 90801000 - 88288000 == 2513000)
near("H.8 2,513,000/88,288,000 = 2.85 per cent", 100 * 2513000 / 88288000, 2.85, 0.005)
ratios = [round(r[0] / r[3], 2) for r in rows.values()]
chk("H.9 boiler pressure over maximum cylinder pressure: 2.13, 2.13, 2.32, 2.30, 2.41", ratios == [2.13, 2.13, 2.32, 2.30, 2.41])
rel = {k: 100 * abs(r[5] - r[4]) / r[4] for k, r in rows.items()}
near("H.10 largest difference of the steam per stroke, fraction of theory: trial C 7.2 per cent", rel["C"], 7.2, 0.05)
near("H.11 smallest: trial D 0.6 per cent", rel["D"], 0.6, 0.05)
chk("H.12 C is the largest and D the smallest", max(rel, key=rel.get) == "C" and min(rel, key=rel.get) == "D")
near("H.13 duty per lb of coal, theory, trial F", 88288000 / 94, 939234, 1)
near("H.14 duty per lb of coal, experiment, trial F", 90801000 / 94, 965968, 1)
print("H: the cells of column (4) for trials E and F and of column (9) for trial D are not recomputed here")

# ---------------------------------------------------------------- I Pambour 1839 p. vii (PRINTED, IMG)
near("I.1 76,000,000/70,000,000 = 1.0857", 76e6 / 70e6, 1.0857, 5e-5)
near("I.2 70,000,000/76,000,000 = 0.9211", 70e6 / 76e6, 0.9211, 5e-5)
near("I.3 per lb of coal: 76,000,000/84 = 904,762", 76e6 / 84, 904762, 1)
near("I.4 per lb of coal: 70,000,000/84 = 833,333", 70e6 / 84, 833333, 1)
near("I.5 Rankine p. 200: 88,288,000/94 = 939,234 and 90,801,000/94 = 965,968 per lb of coal",
     90801000 / 94 - 88288000 / 94, 26734, 1)

print("N checks:", N, "; flags:", "; ".join(FLAGS))
print("PASS")
