"""ep197_hirn_report.py: checks for episode 19.7 (the report of Clausius on Hirn's memoir, 22 March 1857, and Hirn 1865 p. 140).
Run from ROOT: python -X utf8 code/ch19/ep197_hirn_report.py   (needs sympy). Prints PASS on the last line.
Values marked READ were read on the page images of Hirn 1858 (archive item recherchessurlq00hirngoog, page + 11 = leaf for
the Arabic pages) and Hirn 1865 p. 140 (item bub_gb_JY1EKAwlbToC, page + 22 = leaf). Values marked COMPUTED are computed here.
The table of p. 134 is on a low-resolution scan (992 x 1535). Two entries of it are overprinted; see section 2.
Section numbers are the code anchors of the text: <!-- code: code/ch19/ep197_hirn_report.py §n -->."""
import datetime as dt
import math
import sympy as sp

FAILS = []
N = 0


def chk(name, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(name)
        print("FAIL", name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(got - want) <= tol)


# ---------------------------------------------------------------- 1. the days
d = dt.date
DAYS = {"29 Aug 1855": (d(1855, 8, 29), 2), "25 Apr 1855": (d(1855, 4, 25), 2), "22 Mar 1857": (d(1857, 3, 22), 6),
        "10 Jul 1857": (d(1857, 7, 10), 4), "13 Jul 1857": (d(1857, 7, 13), 0), "28 Oct 1857": (d(1857, 10, 28), 2),
        "20 Mar 1856": (d(1856, 3, 20), 3)}
for k, (day, wd) in DAYS.items():
    chk("%s weekday" % k, day.weekday() == wd)
g = {k: v[0] for k, v in DAYS.items()}
near("29 Aug 1855 to 22 Mar 1857", (g["22 Mar 1857"] - g["29 Aug 1855"]).days, 571, 0)
near("25 Apr 1855 to 22 Mar 1857", (g["22 Mar 1857"] - g["25 Apr 1855"]).days, 697, 0)
near("22 Mar to 10 Jul 1857", (g["10 Jul 1857"] - g["22 Mar 1857"]).days, 110, 0)
near("25 Apr 1855 to 10 Jul 1857", (g["10 Jul 1857"] - g["25 Apr 1855"]).days, 807, 0)
near("10 Jul to 13 Jul 1857", (g["13 Jul 1857"] - g["10 Jul 1857"]).days, 3, 0)
near("20 Mar 1856 to 22 Mar 1857", (g["22 Mar 1857"] - g["20 Mar 1856"]).days, 367, 0)
near("10 Jul to 28 Oct 1857 (hand-forward)", (g["28 Oct 1857"] - g["10 Jul 1857"]).days, 110, 0)
print("1. days: 571, 697, 110, 807, 3; 367 and 110 for the joins")

# ---------------------------------------------------------------- 2. the table of p. 134
# READ on the enlarged scan. AUTH = column "d'après l'auteur"; P70 and P75 = columns "70 p. %" and "75 p. %".
AUTH = [151, 126, 177, 159, 204, 173, 275, 120, 185]            # rows 8 and 9 overprinted: read as 120 and 185
P70 = [333, 380, 439, 394, 486, 427, 651, 321, 415]             # row 3 read "439" or "459" (overprint); 439 gives the printed mean
P75 = [311, 355, 410, 368, 454, 398, 608, 300, 388]             # row 1 read "340" or "311" (overprint); 311 gives the printed mean
PRINTED_MEAN_70, PRINTED_MEAN_75, PRINTED_COMMON = 427, 399, 413   # the means of the two columns and "moyenne commune"
JOULE = 423.55                                                    # p. 130, printed "423 k.m.,55"
m70 = sum(P70) / 9
m75 = sum(P75) / 9
near("mean of the 70 per cent column", m70, PRINTED_MEAN_70, 0.5)
near("mean of the 75 per cent column", m75, PRINTED_MEAN_75, 0.5)
near("common mean = mean of the two means", (PRINTED_MEAN_70 + PRINTED_MEAN_75) / 2, PRINTED_COMMON, 0.0)
# the other readings of the two overprinted entries fail the printed means
alt70 = (sum(P70) - 439 + 459) / 9
alt75 = (sum(P75) - 311 + 340) / 9
chk("459 in row 3 does not give the printed mean 427", abs(alt70 - PRINTED_MEAN_70) > 0.5)
chk("340 in row 1 does not give the printed mean 399", abs(alt75 - PRINTED_MEAN_75) > 0.5)
ratio = [a / b for a, b in zip(P70, P75)]
for i, r in enumerate(ratio):
    near("row %d: 70 per cent entry over 75 per cent entry against 0.75/0.70" % (i + 1), r / (0.75 / 0.70), 1.0, 0.004)
chk("459 and 340 break the row ratio", 459 / 410 > 1.08 and 333 / 340 < 1.0)
chk("the 70 per cent column is the larger in every row, as a division by the coefficient gives",
    all(a > b for a, b in zip(P70, P75)))
print("2. means: 70 per cent %.2f, 75 per cent %.2f, common %.1f; alt. readings give %.2f and %.2f; row ratios %.4f to %.4f"
      % (m70, m75, PRINTED_COMMON, alt70, alt75, min(ratio), max(ratio)))
near("413 against Joule 423.55 (per cent)", 100 * (PRINTED_COMMON - JOULE) / JOULE, -2.49, 0.01)
near("427 against Joule (per cent)", 100 * (PRINTED_MEAN_70 - JOULE) / JOULE, 0.81, 0.01)
near("399 against Joule (per cent)", 100 * (PRINTED_MEAN_75 - JOULE) / JOULE, -5.80, 0.01)
print("   413 against 423.55: %.2f per cent; 427: %+.2f; 399: %+.2f" % (100 * (413 - JOULE) / JOULE,
      100 * (427 - JOULE) / JOULE, 100 * (399 - JOULE) / JOULE))
mA = sum(AUTH) / 9
print("   column of the author, as read: mean %.1f; 413 over it %.2f" % (mA, PRINTED_COMMON / mA))
near("mean of the author column as read", mA, 174.4, 0.05)
share = [a / b for a, b in zip(AUTH, P70)]
print("   J_H / J_C (70 per cent), the share of the expansion in the whole work by (19.374): min %.3f max %.3f" % (min(share), max(share)))
near("smallest share", min(share), 0.332, 0.001)
near("largest share", max(share), 0.453, 0.001)
chk("share varies by more than 0.1", max(share) - min(share) > 0.1)
chk("nine rows", len(AUTH) == len(P70) == len(P75) == 9)

# ---------------------------------------------------------------- 3. the correction in symbols (premise: Q = A W for a cycle)
W, We, A, Wb, eta, Q = sp.symbols("W We A Wb eta Q", positive=True)
Qd = A * W                                  # premise (I), Clausius 1856, chapter 18: heat that disappears = A times the whole work
JH = We / Qd                                # the way of Hirn as stated on p. 132
JC = W / Qd                                 # the way of Clausius
chk("J_C = 1/A", sp.simplify(JC - 1 / A) == 0)
chk("J_H / J_C = We / W", sp.simplify(JH / JC - We / W) == 0)
Wavail = Wb / eta                           # brake work = eta times the available work (p. 133)
chk("available work from brake work", sp.simplify(Wavail * eta - Wb) == 0)
J = lambda e: (Wb / e) / Q
chk("J(0.70) / J(0.75) = 0.75 / 0.70", sp.simplify(J(sp.Rational(7, 10)) / J(sp.Rational(3, 4)) - sp.Rational(3, 4) / sp.Rational(7, 10)) == 0)
print("3. symbols: J_C = 1/A; J_H/J_C = We/W; J(0.70)/J(0.75) = 0.75/0.70 = %.4f" % (0.75 / 0.70))

# ---------------------------------------------------------------- 4. Hirn 1865 p. 140: m1 and the equation of Clausius
T0, T1, r0, r1, c1 = 272.85 + 200, 272.85 + 100, 464.3, 536.5, 1.026   # printed on p. 140 (IMG): T0 start, T1 end
chk("47285/37285 is T0/T1", abs(47285 / 37285 - T0 / T1) < 1e-9)
m1_ln = (T1 / r1) * (r0 / T0 + c1 * math.log(T0 / T1))
m1_log10 = (T1 / r1) * (r0 / T0 + c1 * math.log10(T0 / T1))
print("4. m1 with the natural logarithm %.5f (printed 0.85165); 1 - m1 = %.5f (printed 0.14835); with log10 %.5f"
      % (m1_ln, 1 - m1_ln, m1_log10))
near("m1 = 0.85182", m1_ln, 0.85182, 6e-6)
near("m1 less the printed 0.85165", m1_ln - 0.85165, 0.00017, 6e-6)
near("1 - m1 = 0.14818", 1 - m1_ln, 0.14818, 6e-6)
near("1 - 0.85165 = 0.14835 (printed)", 1 - 0.85165, 0.14835, 1e-9)
chk("the decimal logarithm does not give the printed number", abs(m1_log10 - 0.85165) > 0.05)
# the printed expression is the solution of  m2 r2 / T2 = r1 / T1 - c ln(T2 / T1)  (start 1, end 2), written with Hirn's indices reversed
m2, rr1, rr2, TT1, TT2, cc = sp.symbols("m2 rr1 rr2 TT1 TT2 cc", positive=True)
sol = sp.solve(sp.Eq(m2 * rr2 / TT2, rr1 / TT1 - cc * sp.log(TT2 / TT1)), m2)[0]
hirn = (TT2 / rr2) * (rr1 / TT1 + cc * sp.log(TT1 / TT2))
chk("Hirn's expression solves the relation", sp.simplify(sp.expand_log(sol - hirn, force=True)) == 0)
val = float(sol.subs({rr1: r0, TT1: T0, rr2: r1, TT2: T1, cc: c1}))
near("the relation gives the same m", val, m1_ln, 1e-9)
print("   relation m2 r2/T2 = r1/T1 - c ln(T2/T1) gives %.5f" % val)

# ---------------------------------------------------------------- 5. the prize and the letter
chk("10 Jul 1857 is a Friday (the letter says 'vendredi, le 10 juillet')", g["10 Jul 1857"].weekday() == 4)
near("250 thalers over 50 Friedrichs d'or = 5 thalers each", 250 / 50, 5.0, 0)
print("5. 250 thalers = 50 Friedrichs d'or is the print's own ratio, 5 thalers for one")

if FAILS:
    print("FAILED:", len(FAILS), "of", N)
    raise SystemExit(1)
print("%d checks" % N)
print("PASS")
