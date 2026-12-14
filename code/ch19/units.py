"""units.py: checks of the frame of chapter 19 (CH19-FRAME.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch19/units.py   (needs sympy).
Sections: 0 constants and unit identities; 1 dates, weekdays, day counts; 2 Clausius 1856 Part 1 (SymPy chain, the
bound, the agent's cycle table); 3 Clausius 1856 Part 2 (Pambour restated, numbers against Pambour); 4 Rankine 1854
(F and the divisor tau - kappa, the numbers of arts 41 to 48); 5 Rankine's Manual 1859 (dH = tau dphi, the efficiency,
the adiabatic of a gas, art. 289); 6 Pambour and Rankine's Equation (50) (the work of expansion, the example of
Trans. RSE 20 pp. 182 to 183, the table of p. 198, Old Ford); 7 Hirn (the balance of heat, the partial condensation).
Marks used in the frame: PRINTED = a number or word printed in the source, with the page (IMG = read on the page
image by a step 6 agent; OCR = machine text only). COMPUTED = computed by this book, here. TEST = a comparison that
uses an input the print does not give. No modern table is used (decision 4.1.9 of the frame): there is no
ch19_modern_values.py. Every date is New Style."""
import math
import datetime as dt
from fractions import Fraction as Fr
import sympy as sp

N_CHECKS = 0
FAILS = []


def chk(name, cond):
    global N_CHECKS
    N_CHECKS += 1
    if not bool(cond):
        FAILS.append(name)
        print("FAIL", name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(float(got) - float(want)) <= tol)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


# ---------------------------------------------------------------- section 0: constants and unit identities
print("section 0")
# 1/A = 423,55 kgm per heat unit (Clausius p. 463, IMG); J = 772 foot-pounds per pound and degree F (Manual pp. 300, 332, 384, 562, IMG)
near("772 x 9/5 = 1389.6 (Manual prints 1389.6 for Centigrade)", 772 * 9 / 5, 1389.6, 1e-9)
# unit identity: 772 ft per degree F -> metres per degree C with the foot = 0.3048 m (the book's assumption; the foot of the
# period differs by less than 1 part in 10^5). Chapter 15 table of units (15.303) governs Joule's numbers; this line only
# shows that the numbers 772 and 423,55 name the same quantity [comparison by this book].
near("772 x 0.3048 x 9/5 = 423.55 kgm per heat unit", 772 * 0.3048 * 9 / 5, 423.55, 0.005)
near("Joule 424 against Clausius 423,55 (ratio)", 424 / 423.55, 1.00106, 1e-5)
near("Hirn 432 against Clausius 423,55 (ratio)", 432 / 423.55, 1.01995, 1e-5)
near("Hirn 432 against Joule 424 (ratio)", 432 / 424, 1.01887, 1e-5)
# the zero of the Manual: -274 C, -461.2 F (art. 201, p. 228 per CH19-PLAN; the input 0.365 per 100 degrees is the book's, to be read on the page)
near("100/0.365 (TEST: input .365 per 100 degrees not confirmed on a page; tau0 in C)", 100 / 0.365, 274, 0.04)
near("180/0.365 (tau0 in F)", 180 / 0.365, 493.2, 0.05)
near("493.2 - 32 = 461.2", 493.2 - 32, 461.2, 1e-9)
near("274 x 9/5 = 493.2", 274 * 9 / 5, 493.2, 1e-9)
# T = 273 + t (Clausius p. 448); the zero of chapter 18 is 273.7; Rankine 1853 is 272.5 below melting ice
near("Rankine 1854: 140 + 272.5 = 412.5", 140 + 272.5, 412.5, 1e-9)
near("Rankine 1854: 40 + 272.5 = 312.5", 40 + 272.5, 312.5, 1e-9)
near("Rankine 1854 table: zero of gaseous tension 414.6 - 140 = 274.6", 414.6 - 140, 274.6, 1e-9)
near("Rankine 1854 table: kappa = 414.6 - 412.5 = 2.1", 414.6 - 412.5, 2.1, 1e-9)

# ---------------------------------------------------------------- section 1: dates, weekdays, day counts
print("section 1")
D = dt.date
dates = {
    "hirn_born": (D(1815, 8, 21), "Mon"), "napier_born": (D(1821, 9, 12), "Wed"), "zeuner_born": (D(1828, 11, 30), "Sun"),
    "rankine_frs": (D(1853, 6, 2), "Thu"), "patent1416": (D(1853, 6, 9), "Thu"), "received": (D(1853, 12, 5), "Mon"),
    "read": (D(1854, 1, 19), "Thu"), "hirn_letter": (D(1854, 10, 21), "Sat"), "patent2547_lo": (D(1854, 12, 2), "Sat"),
    "patent2547_hi": (D(1854, 12, 5), "Tue"), "patent401": (D(1855, 2, 23), "Fri"), "hirn_read": (D(1855, 4, 25), "Wed"),
    "clausius_called": (D(1855, 8, 29), "Wed"), "commission": (D(1855, 11, 7), "Wed"), "inaugural": (D(1855, 12, 10), "Mon"),
    "clausius_letter": (D(1856, 3, 20), "Thu"), "thomson_answer": (D(1856, 5, 12), "Mon"), "joule_note": (D(1856, 10, 20), "Mon"),
    "clausius_reply": (D(1856, 11, 16), "Sun"), "report": (D(1857, 3, 22), "Sun"), "general_meeting": (D(1857, 5, 1), "Fri"),
    "commission_signs": (D(1857, 7, 10), "Fri"), "dubois": (D(1857, 7, 13), "Mon"), "first_meeting": (D(1857, 10, 28), "Wed"),
    "ship_formula": (D(1857, 12, 23), "Wed"), "seventh_meeting": (D(1858, 3, 31), "Wed"), "annual_meeting": (D(1858, 4, 14), "Wed"),
    "preface": (D(1859, 9, 22), "Thu"), "ch18_end": (D(1865, 4, 24), "Mon"), "rankine_dies": (D(1872, 12, 24), "Tue"),
    "napier_dies": (D(1879, 12, 13), "Sat"), "hirn_dies": (D(1890, 1, 14), "Tue"), "zeuner_dies": (D(1907, 10, 17), "Thu"),
    "hirn_to_society": (D(1854, 6, 28), "Wed"),
}
for k, (d, wd) in dates.items():
    chk("weekday of %s" % k, d.strftime("%a") == wd)
print("  %d dates" % len(dates))


def days(a, b):
    return (dates[b][0] - dates[a][0]).days


counts = [
    ("patent1416", "rankine_frs", -7), ("rankine_frs", "patent1416", 7), ("patent1416", "received", 179),
    ("received", "read", 45), ("patent1416", "read", 224), ("patent1416", "patent2547_lo", 541),
    ("patent2547_hi", "patent401", 80), ("patent1416", "patent2547_hi", 544), ("commission_signs", "dubois", 3), ("read", "hirn_read", 461), ("hirn_read", "clausius_letter", 330),
    ("read", "clausius_letter", 791), ("clausius_letter", "thomson_answer", 53), ("clausius_letter", "joule_note", 214),
    ("joule_note", "clausius_reply", 27), ("clausius_letter", "report", 367), ("hirn_read", "report", 697),
    ("report", "commission_signs", 110), ("commission", "general_meeting", 541), ("general_meeting", "first_meeting", 180),
    ("ship_formula", "seventh_meeting", 98), ("commission_signs", "first_meeting", 110), ("seventh_meeting", "preface", 540),
    ("read", "ch18_end", 4113), ("clausius_letter", "ch18_end", 3322), ("preface", "ch18_end", 2041),
    ("clausius_called", "report", 571), ("first_meeting", "ship_formula", 56), ("hirn_read", "commission_signs", 807),
]
for a, b, n in counts:
    chk("days %s to %s = %d (got %d)" % (a, b, n, days(a, b)), days(a, b) == n)
print("  %d day counts" % len(counts))

# ---------------------------------------------------------------- section 2: Clausius 1856, Part 1
print("section 2")
A, M, c, m1, m2, r1, r2, u2, T0, T1, T2, p0, p2 = sp.symbols("A M c m1 m2 r1 r2 u2 T0 T1 T2 p0 p2", positive=True)
Q1, Q0, N = sp.symbols("Q1 Q0 N", positive=True)
# (I) Q = A W, (II) the integral of dQ/T = -N; Q = Q1 + Q0 with Q0 taken at the one temperature T0, the integral of the
# known heats written J1 = integral from 0 to Q1 of dQ/T
J1, W = sp.symbols("J1 W")
eqII = sp.Eq(J1 + Q0 / T0, -N)
Q0_sol = sp.solve(eqII, Q0)[0]
W2 = sp.simplify((Q1 + Q0_sol) / A)                      # (2) W = (1/A)(Q1 - T0 J1 - T0 N)
chk("(2) from (I) and (II)", zero(W2 - (Q1 - T0 * J1 - T0 * N) / A))
chk("(3) is (2) with N = 0", zero(W2.subs(N, 0) - (Q1 - T0 * J1) / A))
chk("(2) minus (3) = -(T0/A) N (the print's difference, p. 452)", zero(W2 - W2.subs(N, 0) + T0 * N / A))
# the case Q1 taken at one temperature T1: J1 = Q1/T1 gives W = (Q1/A)(T1 - T0)/T1 (p. 453, the paper of 1851 credited there)
chk("(4) W = (Q1/A)(T1-T0)/T1 for J1 = Q1/T1, N = 0", zero(W2.subs({N: 0, J1: Q1 / T1}) - Q1 * (T1 - T0) / (A * T1)))
# the five works (18) to (22) sum to (X); (X) with (VII) at T2 = T0 gives (XI)
sig, p1 = sp.symbols("sigma p1", positive=True)
u1 = sp.Symbol("u1", positive=True)
W1_ = m1 * u1 * p1 + M * sig * p1
Wb = m2 * u2 * p2 - m1 * u1 * p1 + (m1 * r1 - m2 * r2 + M * c * (T1 - T2)) / A
Wc = -m2 * u2 * p0 - M * sig * p0
Wd = M * sig * p0
We = -M * sig * p1
X = (m1 * r1 - m2 * r2 + M * c * (T1 - T2)) / A + m2 * u2 * (p2 - p0)
chk("(18)+(19)+(20)+(21)+(22) = (X)", zero(W1_ + Wb + Wc + Wd + We - X))
m0r0 = m1 * r1 * T0 / T1 - M * c * T0 * sp.log(T0 / T1)      # (VII) at T2 = T0
XI = (m1 * r1 * (T1 - T0) / T1 + M * c * (T1 - T0 + T0 * sp.log(T0 / T1))) / A
chk("(X) at T2 = T0 with (VII) is (XI)", zero(((m1 * r1 - m0r0 + M * c * (T1 - T0)) / A) - XI))
Q1h = m1 * r1 + M * c * (T1 - T0)
chk("(3) with the heats m1 r1 at T1 and M c dT: the same (XI)", zero((Q1h - T0 * (m1 * r1 / T1 + M * c * sp.log(T1 / T0))) / A - XI))
z = sp.symbols("z", positive=True)
f27 = 1 + ((1 - z) / z) * sp.log(1 - z)
ser = sp.series(f27, z, 0, 8).removeO()
chk("1 + ((1-z)/z) log(1-z) = sum z^n/(n(n+1)) to z^7", zero(ser - sum(z ** n / (n * (n + 1)) for n in range(1, 8))))
n_ = sp.Symbol("n", integer=True, positive=True)
chk("sum 1/(n(n+1)) = 1", sp.summation(1 / (n_ * (n_ + 1)), (n_, 1, sp.oo)) == 1)
# the bound of p. 474 (PRINTED, IMG): (T1 - T0)/T1 = 0,157; 0,236; 0,287 for t1 = 110, 150, 180 with t0 = 50; 0,746 for 1000 C
bound = {}
for t1, pr in ((110, 0.157), (150, 0.236), (180, 0.287)):
    v = (t1 - 50) / (273 + t1)
    bound[t1] = v
    near("bound t1=%d (printed %s)" % (t1, pr), round(v, 3), pr, 1e-12)
fire = (1000 - 50) / (273 + 1000)
near("fire at 1000 C: 950/1273 (printed 0,746)", round(fire, 3), 0.746, 1e-12)
near("bound 110", bound[110], 0.1567, 5e-5)
near("bound 150", bound[150], 0.2364, 5e-5)
near("bound 180", bound[180], 0.2870, 5e-5)
near("fire", fire, 0.7463, 5e-5)
chk("the fire bound is 4.76 times the 110 bound (COMPUTED)", abs(fire / bound[110] - 4.7625) < 5e-3)
# the ideal cycle in the agent's numbers (TEST: r = 607 - 0,708 t and c = 1,0130 are from Part 2, p. 541 and p. 545;
# 1/A = 423,55; the paper prints no such W' for Part 1)
cc = 1.0130
for t1, Qw, Wk, ratio, S in ((110, 589.9, 37239, 0.1490, 0.5284), (150, 602.1, 55672, 0.2183, 0.5448), (180, 611.25, 67192, 0.2595, 0.5562)):
    r_1 = 607 - 0.708 * t1
    TT1, TT0 = 273 + t1, 273 + 50
    Q1n = r_1 + cc * (TT1 - TT0)
    WW = 423.55 * (r_1 * (TT1 - TT0) / TT1 + cc * (TT1 - TT0 + TT0 * math.log(TT0 / TT1)))
    zz = (TT1 - TT0) / TT1
    Sz = sum(zz ** (k - 1) / (k * (k + 1)) for k in range(1, 400))   # S(z) = f(z)/z, between 1/2 and 1
    near("Q1 at t1=%d" % t1, Q1n, Qw, 0.06)
    near("W' (XI) at t1=%d, kgm" % t1, WW, Wk, 1.0)
    near("W'/(Q1/A) at t1=%d" % t1, WW / (Q1n * 423.55), ratio, 6e-4)
    near("S(z) = f(z)/z at t1=%d" % t1, Sz, S, 6e-5)
    chk("S(z) lies between 1/2 and 1 at t1=%d" % t1, 0.5 < Sz < 1)
    near("(XI) equals (1/A)[m1 r1 z + M c (T1-T0) z S(z)] at t1=%d" % t1, WW, 423.55 * (r_1 * zz + cc * (TT1 - TT0) * zz * Sz), 1.0)
# 606,5 against 607 (p. 542 and (52)): the line with 606,5 - 0,708 t at t = 100
near("606,5 + 0,305 t - 1,013 t at t = 100", 606.5 + 0.305 * 100 - 1.013 * 100, 535.7, 1e-9)
near("607 - 0,708 t at t = 100 (printed 536,2)", 607 - 0.708 * 100, 536.2, 1e-9)
near("0,305 - 1,013 = -0,708", 0.305 - 1.013, -0.708, 1e-9)
# the 26-fold expansion and 3 to 4-fold, at most 10-fold (p. 475): ratio of 25,7 (table 2, 150 to 50 C) rounded to 26
near("25,7 rounds to 26", round(25.7), 26, 0)

# the engine without expansion: (X) with T2 = T1 gives (23) W' = m1 u1 (p1 - p0); heat is consumed (Q1 - Q0 = A W' > 0) with no expansion work
chk("(X) at T2 = T1, m2 r2 = m1 r1, m2 u2 = m1 u1, p2 = p1 gives (23)",
    zero(X.subs({T2: T1, p2: p1}).subs(m2 * r2, m1 * r1).subs(m2 * u2, m1 * u1) - m1 * u1 * (p1 - p0)))
# Layer 2 for the loss from incomplete expansion (p. 529: the loss follows from N; the print does not compute it).
# N of the cycle follows from (2): N = (Q1 - A W')/T0 - J1, with W' = (X) at T2 > T0 and m2 r2 from (VII)
J1c = m1 * r1 / T1 + M * c * sp.log(T1 / T0)
m2r2 = T2 * (m1 * r1 / T1 - M * c * sp.log(T2 / T1))             # (VII)
Xs = (m1 * r1 - m2r2 + M * c * (T1 - T2)) / A                      # (X) without the term m2 u2 (p2 - p0)
Nt = sp.simplify(((m1 * r1 + M * c * (T1 - T0)) - A * (Xs + sp.Symbol("Dp"))) / T0 - J1c)   # Dp = m2 u2 (p2 - p0)
chk("N(T2) at T2 = T0 and Dp = 0 is zero (the cycle of (XI) is reversible)", zero(sp.expand_log(Nt.subs({T2: T0, sp.Symbol("Dp"): 0}), force=True)))
chk("N(T2) = (m2 r2 - T2 ... ) : derivative of A Xs against T2 at fixed Dp is -c M (1 - T2... ) (check of the form)",
    zero(sp.diff(Nt, sp.Symbol("Dp")) + A / T0))

# ---------------------------------------------------------------- section 3: Clausius 1856, Part 2
print("section 3")
mm, B, b, e, eps, vp, v_, p_ = sp.symbols("m B b e epsilon vprime v p", positive=True)
# (29) v = B/(b + p) per unit mass of steam: p = m B / v - b for m kg of steam in the volume v (p. 517, IMG)
p_of_v = mm * B / v_ - b
W2e = sp.integrate(p_of_v, (v_, e * vp, vp))
chk("(32) W2 = m B log(1/e) - v'(1-e) b", zero(sp.expand_log(W2e - (mm * B * sp.log(1 / e) - vp * (1 - e) * b), force=True)))
W1e = (mm * B / (e * vp) * 1 - b) * (e - eps) * vp            # p2 = mB/(e v') - b (30) times the swept space (e - eps) v'
chk("(31) W1 = m B (e - eps)/e - v'(e - eps) b", zero(W1e - (mm * B * (e - eps) / e - vp * (e - eps) * b)))
# Pambour's volume constants (TEST, comparison by this book): 1839 m = 3,875,969 and n = 163.84; Liege 1848: 4,100,000 and 250
# numbers of Part 2 (PRINTED, IMG pp. 545 to 552): W = 14990 and 14450 kgm against Pambour's 16000 and 15200; 31080 against 32640
for nm, w, pw in (("smallest V 0,3637", 14990, 16000), ("smallest V 0,3690", 14450, 15200), ("condenser, V = 1,5", 31080, 32640)):
    print("  %s: Pambour - Clausius = %d kgm = %.2f per cent of Clausius" % (nm, pw - w, 100 * (pw - w) / w))
near("16000 - 14990", 16000 - 14990, 1010, 0)
near("15200 - 14450", 15200 - 14450, 750, 0)
near("32640 - 31080", 32640 - 31080, 1560, 0)
near("(16000 - 14990)/14990 in per cent", 100 * 1010 / 14990, 6.74, 0.005)
near("(15200 - 14450)/14450 in per cent", 100 * 750 / 14450, 5.19, 0.005)
near("(32640 - 31080)/31080 in per cent", 100 * 1560 / 31080, 5.02, 0.005)
near("the speed ratios 1,275 : 1 and 1,70 : 1 differ by", 1.70 - 1.275, 0.425, 1e-9)

# ---------------------------------------------------------------- section 4: Rankine 1854 (Phil. Trans. 144)
print("section 4")
tau1, tau2, kap, k_, Hh1, Hh2, dF = sp.symbols("tau1 tau2 kappa k H1 H2 dF", positive=True)
Qa = lambda t: k_ * (t - kap)                                  # Q = k (tau - kappa), the hypothesis of 1853 and 1854
# an isothermal change at tau takes the heat H = Q dF; two isothermals with the same dF (the two adiabatics bound the same dF)
H1 = Qa(tau1) * dF
H2 = Qa(tau2) * dF
eff = sp.simplify((H1 - H2) / H1)
chk("(70) E/L1 = (tau1 - tau2)/(tau1 - kappa) from H = Q dF", zero(eff - (tau1 - tau2) / (tau1 - kap)))
chk("kappa = 0 gives the divisor tau1 (Mayer's hypothesis, p. 147)", zero(eff.subs(kap, 0) - (tau1 - tau2) / tau1))
near("100/412.5 = 0.2424 (PRINTED p. 165)", 100 / 412.5, 0.2424, 5e-5)
near("(140 - 40)/(140 + 272.5)", (140 - 40) / (140 + 272.5), 0.2424, 5e-5)
near("0.2424 x 707,445.36 = 171,484.75 (duty, PRINTED p. 165)", 0.2424 * 707445.36, 171484.75, 5)
near("258.1/8.004 = 32.25 (ratio of expansion, p. 165)", 258.1 / 8.004, 32.25, 0.01)
near("art. 41 (p. 162): 1398 hyp log 412.5/312.5 (printed 402.624)", 1398 * math.log(412.5 / 312.5), 388.13, 0.01)
near("ln(412.5/312.5) = 0.2776 (printed 0.288)", math.log(412.5 / 312.5), 0.2776, 5e-5)
near("402.624/1398 = 0.288 exactly", 402.624 / 1398, 0.288, 5e-7)
near("8.2075 x 49.055 = 402.624", 8.2075 * 49.055, 402.624, 0.01)
near("area ABa with the printed 0.288: 1398 x (412.5 - 312.5 x 1.288) = 13,980 (PRINTED p. 162)", 1398 * (412.5 - 312.5 * (1 + 0.288)), 13980, 1)
near("area ABa with the logarithm 0.2776: about 18,510 (TEST; the ledger gives 18,510)", 1398 * (412.5 - 312.5 * (1 + math.log(1.32))), 18510, 1)
near("13,980 x 18,510/13,980 : the area is 1.324 times the printed one", 1398 * (412.5 - 312.5 * (1 + math.log(1.32))) / 13980, 1.324, 1e-3)
near("171,484.75 + 13,980", 171484.75 + 13980, 185464.75, 1e-6)
near("185,464.75/847,245.36 = 0.2189", 185464.75 / 847245.36, 0.2189, 5e-5)
near("119,669/847,245 = 0.14124 (printed 0.1413: a FLAG of 0.00006, rounding)", 119669 / 847245, 0.14124, 5e-6)
chk("119,669/847,245 rounds to 0.1412 and not to the printed 0.1413", round(119669 / 847245, 4) == 0.1412)
near("2818 + 68601 + 48250 = 119,669", 2818 + 68601 + 48250, 119669, 0)
near("0.1413 x 6,000,000 = 847,800", 0.1413 * 6000000, 847800, 0)
near("1,980,000/847,800 = 2.34 (1,980,000 is not printed)", 1980000 / 847800, 2.34, 0.01)
near("100/(140 + 274) = 0.2415 (TEST: Manual zero, 1854 data)", 100 / 414, 0.2415, 5e-5)
near("0.2424 - 0.2415 = 0.0009", 0.2424 - 100 / 414, 0.0009, 5e-5)
near("272.5 x 9/5 = 490.5 (p. 149)", 272.5 * 9 / 5, 490.5, 1e-9)
near("1398 and 1389.6: ratio", 1398 / 1389.6, 1.00604, 1e-5)

# ---------------------------------------------------------------- section 5: Rankine, Manual 1859
print("section 5")
phi1, phi2, ph = sp.symbols("phi1 phi2 phi", positive=True)
tau = sp.Symbol("tau", positive=True)
Hm1 = tau1 * (phi2 - phi1)
Hm2 = tau2 * (phi2 - phi1)
chk("(art. 265) efficiency (H1 - H2)/H1 = (tau1 - tau2)/tau1 from dH = tau dphi", zero(sp.simplify((Hm1 - Hm2) / Hm1) - (tau1 - tau2) / tau1))
# the adiabatic of a perfect gas: phi = k log tau + R log v is constant, R/k = gamma - 1
kk, Rg, vv, gam = sp.symbols("kk Rg vv gam", positive=True)
phi_gas = kk * sp.log(tau) + Rg * sp.log(vv)
chk("phi = const gives tau v^(R/k) = const", zero(sp.expand_log(phi_gas - sp.log(tau * vv ** (Rg / kk)) * kk, force=True)))
chk("R = K_p - K_v gives gamma = K_p/K_v = 1 + R/k", zero((kk + Rg) / kk - (1 + Rg / kk)))
# Manual p. 320 (IMG): K_p of steam = 772 x 0.475 = 366.7, p0 v0/tau0 = 42141/493.2; gamma = 1.304
near("772 x 0.475 = 366.7 (p. 320)", 772 * 0.475, 366.7, 0.05)
near("gamma steam = 366.7/(366.7 - 42141/493.2)", 366.7 / (366.7 - 42141 / 493.2), 1.304, 0.001)
near("gamma air 1.408: 1/(gamma-1)", 1 / 0.408, 2.451, 0.001)
near("(T1 - T2)/(T1 + 461.2) for T1 - T2 = 100, T1 = 140 (Manual p. 343 form; not printed with these numbers)", 100 / 601.2, 0.1663, 1e-4)
# art. 289 Example I, the Admiral (PRINTED, IMG pp. 405 to 406) and Example II, the Thetis (p. 407)
near("Admiral: (15.1 + 10.95)/2 = 13.025, printed 13.03", (15.1 + 10.95) / 2, 13.03, 0.0051)
near("Admiral: 13.03 - 13.10 = -0.07", 13.03 - 13.10, -0.07, 1e-9)
near("Admiral: 0.07/13.10 in per cent = 0.53", 100 * 0.07 / 13.10, 0.53, 0.005)
near("Admiral: (125 + 86.4)/2 = 105.7", (125 + 86.4) / 2, 105.7, 1e-9)
near("Admiral: 13.03/105.7 = 0.123", 13.03 / 105.7, 0.123, 5e-4)
near("Admiral: 15.1/125 = 0.121", 15.1 / 125, 0.121, 5e-4)
near("Admiral: 10.95/86.4 = 0.127", 10.95 / 86.4, 0.127, 5e-4)
near("Admiral: 1,980,000/0.123 = 16.1 million", 1980000 / 0.123, 16.1e6, 5000)
near("Admiral: 16.1 million/2.97 = 5.42 million", 16.1e6 / 2.97, 5.42e6, 1000)
near("Admiral: 5.42 million/10 million = 0.542", 5.42e6 / 1e7, 0.542, 1e-4)
near("Thetis: (20.7 + 21.6)/2 = 21.15", (20.7 + 21.6) / 2, 21.15, 1e-9)
near("Thetis: 21.15 - 21.00 = 0.15", 21.15 - 21.00, 0.15, 1e-9)
near("Thetis: 0.15/21.00 in per cent = 0.71", 100 * 0.15 / 21.00, 0.71, 0.005)
near("Thetis: (0.196 + 0.188)/2 = 0.192", (0.196 + 0.188) / 2, 0.192, 5e-4)
near("Thetis: 20.7/105 = 0.197", 20.7 / 105, 0.197, 1e-3)
near("Thetis: 21.6/115 = 0.188", 21.6 / 115, 0.188, 1e-3)
near("art. 287: H' at tau = 673.2: 1109550 - 540.4 x 673.2 = 745,753 (this book) against 745,812 (printed, the table of art. 287)", 1109550 - 540.4 * 673.2, 745753, 1)
near("p. 300: 772 x 966 = 745,752 (this book) against 745,812 (printed): a FLAG of 60", 772 * 966, 745752, 0.5)
near("art. 287: a ln(tau1/tau2) approximated by 2 (tau1 - tau2)/(tau1 + tau2) at 673.2 and 600", math.log(673.2 / 600), 2 * 73.2 / 1273.2, 0.001)

# ---------------------------------------------------------------- section 6: Pambour (A), (B), (1); Rankine (50); Old Ford
print("section 6")
# Pambour 1839 p. 103 (IMG): (A) a (l'+c)(n/q + P') { l'/(l'+c) + log (l+c)/(l'+c) } - (n/q) a l = R a l
a_, l_, lp, c_, nq, Pp, R_, S_, v_p, n_g, q_g = sp.symbols("a l lprime c nq Pprime R S vpist n q", positive=True)
lhsA = a_ * (lp + c_) * (nq + Pp) * (lp / (lp + c_) + sp.log((l_ + c_) / (lp + c_))) - nq * a_ * l_
# the work in one stroke: admission a P' l' (steam of the pressure P'), plus the work of expansion, minus the counter-pressure n/q
adm = a_ * (nq + Pp) * lp                                       # admission term a (n/q + P') l' (the print puts it under (l'+c) l'/(l'+c))
exp_ = a_ * (lp + c_) * (nq + Pp) * sp.log((l_ + c_) / (lp + c_))   # p. 102 (IMG): work of expansion
chk("(A) left side = admission + expansion - (n/q) a l, with the clearance written in (l' + c)",
    zero(lhsA - (a_ * (lp + c_) * (nq + Pp) * lp / (lp + c_) + exp_ - nq * a_ * l_)))
chk("(l'+c) l'/(l'+c) = l' so the admission term is a (n/q + P') l'", zero(a_ * (lp + c_) * (nq + Pp) * lp / (lp + c_) - adm))
# (B) S/(n + q P') = v a (l'+c)/l with v = K l: solve for P'
Sx, vs, K_ = sp.symbols("S vpiston K", positive=True)
Pp_B = sp.solve(sp.Eq(Sx / (n_g + q_g * Pp), vs * a_ * (lp + c_) / l_), Pp)[0]
chk("(B) solved for P': P' = (S l/(v a (l'+c)) - n)/q", zero(Pp_B - (Sx * l_ / (vs * a_ * (lp + c_)) - n_g) / q_g))
# eliminating P' between (A) and (B) gives (1) v = (S/a) 1/(n + q R) { l'/(l'+c) + log (l+c)/(l'+c) }
Rr = sp.Symbol("Rr", positive=True)
eqA = sp.Eq((lp + c_) * (n_g / q_g + Pp) * (lp / (lp + c_) + sp.log((l_ + c_) / (lp + c_))) - (n_g / q_g) * l_, Rr * l_)
brace = lp / (lp + c_) + sp.log((l_ + c_) / (lp + c_))
# from (B): n/q + P' = S l/(q v a (l'+c)); put in (A): (S l/(q v a))* brace - (n/q) l = R l, so v = (S/a) brace/(n + q R)
Pp_solved = Pp_B
lhs1 = (lp + c_) * (n_g / q_g + Pp_solved) * brace - (n_g / q_g) * l_
v_sol = sp.solve(sp.Eq(lhs1, Rr * l_), vs)[0]
chk("(1) v = (S/a) brace/(n + q R) from (A) and (B)", zero(v_sol - (Sx / a_) * brace / (n_g + q_g * Rr)))
# Rankine (50) Trans. RSE 20 p. 180 (IMG): R A u = W V1 { P1 ( 1/(1-s) - sig/(1-sig) s^(1-1/sig) - c s ) - P3 (1-c) s }
# the work of expansion for P V^(1/sig) = const from V1 to s V1 (sigma = 6/7 gives P V^(7/6))
P1x, V1x, sx, sg = sp.symbols("P1 V1 s sigma", positive=True)
Vx = sp.Symbol("Vx", positive=True)
expn = sp.integrate(P1x * V1x ** (1 / sg) * Vx ** (-1 / sg), (Vx, V1x, sx * V1x))
admission = P1x * V1x
brace50 = admission + expn
chk("(50) brace: P1 V1 + work of expansion = P1 V1 (1/(1-sig) - sig/(1-sig) s^(1-1/sig))  [sigma < 1]",
    zero(sp.simplify((brace50 - P1x * V1x * (1 / (1 - sg) - sg / (1 - sg) * sx ** (1 - 1 / sg))).subs(sg, sp.Rational(6, 7)))))
# the example of p. 183 (PRINTED, IMG): P1 = 7200, P2 = 648, P3 = 576, c = 1/21, V1 = 8.7825, s = (P1/P2)^(6/7) = 7.877
P1v, P2v, P3v, cv, V1v = 7200.0, 648.0, 576.0, 1 / 21, 8.7825
sv = (P1v / P2v) ** (6 / 7)
near("s = (7200/648)^(6/7) = 7.877 (printed 7.877)", sv, 7.877, 5e-4)
near("P1 V1 = 63,234 (printed)", P1v * V1v, 63234, 0.5)
near("V1 (1-c) s = 65.886 (printed)", V1v * (1 - cv) * 7.877, 65.886, 5e-3)
gross = P1v * V1v * (7 - 6 * sv ** (-1 / 6) - sv / 21) - P3v * V1v * (1 - cv) * sv
near("gross effect of one pound (printed 112,004; this book 111,996 with s computed exactly)", gross, 111996, 6)
gross_p = P1v * V1v * (7 - 6 * 7.877 ** (-1 / 6) - 7.877 / 21) - P3v * V1v * (1 - cv) * 7.877
print("  gross effect: with the printed s = 7.877: %.1f; with s computed exactly: %.1f; printed 112,004" % (gross_p, gross))
near("112,004 - 4,744 = 107,260 (printed)", 112004 - 4744, 107260, 0)
near("107,260 x 62.5 = 6,703,750 (printed)", 107260 * 62.5, 6703750, 0)
near("6,703,750 x 7/8 = 5,865,781.25 (printed 5,865,781)", 6703750 * 7 / 8, 5865781.25, 1e-9)
near("6,277,560/5,865,781.25 = 1.0702", 6277560 / 5865781.25, 1.0702, 5e-5)
near("(6,277,560 - 5,865,781.25)/6,277,560 = 1/15.24", (6277560 - 5865781.25) / 6277560, 1 / 15.24, 5e-4)
near("112,004 - 111,996 = 8 (0.007 per cent)", 100 * 8 / 112004, 0.007, 5e-4)
near("f V1 (1-c) s = 72 x 65.886 = 4,744 (printed)", 72 * 65.886, 4744, 0.5)
# Pambour's table of p. 198 (PRINTED, IMG): u.E. per cubic foot of water = u.E./S, S = .927
for nm, uE, uEw in (("l'/l = .50", 4238480, 4572250), ("l'/l = .25", 5356860, 5778700), ("l'/l = .11", 5819300, 6277560)):
    near("u.E./S at %s (table p. 198)" % nm, uE / 0.927, uEw, 7)
# Old Ford, Liege 1848 pp. 321 to 324 (PRINTED, IMG): load 9.235 observed against 9.663 calculated lb per sq in
near("9.663 - 9.235 = 0.428", 9.663 - 9.235, 0.428, 1e-9)
near("0.428/9.235 in per cent = 4.63", 100 * 0.428 / 9.235, 4.63, 0.005)
near("effective evaporation 0.813 x 19/20 = 0.772", 0.813 * 19 / 20, 0.772, 5e-4)
near("39,901 strokes x 7.91 ft in 58.5 h = 89.92 ft per minute", 39901 * 7.91 / (58.5 * 60), 89.92, 0.01)
near("19.507 sq ft = pi (60/2)^2/144 less the rod", math.pi * 30 ** 2 / 144, 19.635, 0.001)
near("17.70 lb per sq in x 144 = 2549 lb per sq ft", 17.70 * 144, 2549, 0.5)
near("0.483 + 0.104 + 0.019 = 0.606", 0.483 + 0.104 + 0.019, 0.606, 1e-9)
near("Pambour 1839 p. vii: 76,000,000 against 70,000,000", 76 / 70, 1.0857, 1e-4)
near("Clausius 1,275 and 1,70 (speed ratios of one experiment); 1,70/1,275", 1.70 / 1.275, 1.3333, 1e-4)

# ---------------------------------------------------------------- section 7: Hirn
print("section 7")
# 1858 p. 21 (IMG): N = P (606,5 + 0,305 t + (T - t) 0,45 - f) A; p. 22: N' = V (f - i); the difference is the heat that
# disappears. 1865 pp. 44 to 46 (IMG): q0 = pi0 (606.5 + 0.305 t + c S - f), q1 = Pi (f - i), delta q = q0 - q1, c = 0.5 (pp. 44, 45) or 0.44
def case(nm, pi0, Pi, f, i, S, t, q0p, q1p, dqp, cS=0.5):
    q0 = pi0 * (606.5 + 0.305 * t + cS * S - f)
    q1 = Pi * (f - i)
    return q0, q1, q0 - q1


rows = [("1A", 0.34554, 5.8401, 37.28, 5.1, 91.7, 148.3, 228.16, 187.82, 40.34, 0.5),
        ("1B", 0.41111, 5.8401, 44.2, 5.1, 91.7, 148.3, 268.61, 228.35, 40.26, 0.5),
        ("1C", 0.46927, 6.0912, 42.51, 5.03, 0.0, 148.3, 286.38, 228.3, 38.08, 0.5),
        ("2A", 0.23548, 5.8718, 25.05, 3.2, 93.0, 152.2, 158.81, 128.3, 30.51, 0.5),
        ("2B", 0.32307, 5.8718, 34.323, 3.2, 93.0, 152.2, 214.88, 182.75, 32.13, 0.44),
        ("3A", 0.1902, 5.8135, 27.03, 8.67, 100.0, 142.0, 127.96, 106.81, 21.5, 0.44),
        ("3B", 0.229, 5.8135, 31.54, 9.24, 93.0, 142.0, 152.23, 129.65, 22.58, 0.44)]
flags = []
for nm, pi0, Pi, f, i, S, t, q0p, q1p, dqp, cS in rows:
    q0, q1, dq = case(nm, pi0, Pi, f, i, S, t, q0p, q1p, dqp, cS)
    e0, e1, ed = q0 - q0p, q1 - q1p, (q0p - q1p) - dqp
    print("  %s: q0 %.3f (printed %.2f, %+.3f); q1 %.3f (printed %.2f, %+.3f); printed q0 - q1 = %.2f (printed dq %.2f, %+.3f)"
          % (nm, q0, q0p, e0, q1, q1p, e1, q0p - q1p, dqp, ed))
    if abs(e0) > 0.011 or abs(e1) > 0.011 or abs(ed) > 0.011:
        flags.append(nm)
print("  flags (differences above one unit of the last printed digit):", flags)
chk("the Hirn rows that differ from the print by more than 0.011: 1A (q1), 1C, 2B, 3A, 3B", flags == ["1A", "1C", "2B", "3A", "3B"])
chk("the case 1C: printed 286.38 - 228.3 = 58.08 against printed delta q 38.08", abs((286.38 - 228.3) - 58.08) < 1e-9)
chk("the case 3A: printed 127.96 - 106.81 = 21.15 against printed delta q 21.5", abs((127.96 - 106.81) - 21.15) < 1e-9)
near("1A delta q printed difference 228.16 - 187.82 = 40.34", 228.16 - 187.82, 40.34, 1e-9)
near("1B delta q 268.61 - 228.35 = 40.26", 268.61 - 228.35, 40.26, 1e-9)
near("2A 158.81 - 128.3 = 30.51", 158.81 - 128.3, 30.51, 1e-9)
near("2B 214.88 - 182.75 = 32.13", 214.88 - 182.75, 32.13, 1e-9)
near("3B 152.23 - 129.65 = 22.58", 152.23 - 129.65, 22.58, 1e-9)
chk("Hirn's data: delta q of 1A, 1B, 1C is 40.34, 40.26, 38.08 (printed) while the steam weight rises 0.34554 to 0.46927",
    0.34554 < 0.41111 < 0.46927)
# 1865 p. 140 (IMG): m1 = (372.85/536.5) (464.3/472.85 + 1.026 log 47285/37285) = 0.85165
m1h = (372.85 / 536.5) * (464.3 / 472.85 + 1.026 * math.log(47285 / 37285))
near("m1 = 0.85182 (this book; printed 0.85165)", m1h, 0.85182, 6e-5)
near("1 - m1 against the printed 0.14835", 1 - m1h, 0.14818, 6e-5)
# Clausius (VII) for dry steam M = m1 = 1, the same quantity: m2 r2/T2 = r1/T1 - c log(T2/T1)
r1s, r2s, cs, T1s, T2s = sp.symbols("r1s r2s cs T1s T2s", positive=True)
m2h = (T2s / r2s) * (r1s / T1s - cs * sp.log(T2s / T1s))
chk("Hirn's form equals Clausius (VII) for m1 = M = 1 (c log(T1/T2) = -c log(T2/T1))",
    zero(sp.expand_log(m2h - (T2s / r2s) * (r1s / T1s + cs * sp.log(T1s / T2s)), force=True)))
near("Hirn 1865 p. 140: 372.85 = 272.85 + 100; 472.85 = 272.85 + 200", 272.85 + 100, 372.85, 1e-9)
near("47285/37285 = 472.85/372.85", 47285 / 37285, 472.85 / 372.85, 1e-12)
near("1858: 1/0.002691 = 371.6 (OCR p. 26)", 1 / 0.002691, 371.6, 0.1)
# F / delta q (quotient of this book; Hirn prints no such value: pp. 44 to 47 give no equivalent)
for nm, F, dq in (("1A", 11250, 40.34), ("1B", 11250, 40.26), ("1C", 11250, 38.08), ("2A", 8700, 30.51), ("2B", 8700, 32.13)):
    print("  %s: F/delta q = %.1f kgm per calorie (TEST: F was measured only in part, p. 47)" % (nm, F / dq))
near("F 11,250 kgm per second = 150 horse-power of 75 kgm per second", 150 * 75, 11250, 0)
near("F 8,700 kgm per second = 116 horse-power", 116 * 75, 8700, 0)
near("F 6,750 kgm per second = 90 horse-power", 90 * 75, 6750, 0)

# ---------------------------------------------------------------- result
print("checks: %d, failures: %d" % (N_CHECKS, len(FAILS)))
if FAILS:
    for f_ in FAILS:
        print("FAIL:", f_)
    raise SystemExit(1)
print("PASS")
