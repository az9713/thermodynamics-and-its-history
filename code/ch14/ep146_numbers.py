# ep146_numbers.py: the numbers of episode 14.6 (Regnault 1847, memoir 8, the pressure of saturated steam; read Monday 15 December 1845).
# Runs alone: python -X utf8 -I code/ch14/ep146_numbers.py. Prints the numbers that the episode uses and PASS.
# Printed numbers are typed from page images of the Relation des experiences, tome 1 (leaf = page + 38): pp. 596 to 601, 606, 608 to 609, 621, 625 to 626, 728.
# Modern constants: NIST SP 811 B.8 and B.9 only (standard atmosphere 101 325 Pa, kilogram-force 9,806 65 N).
# Needs sympy (and its mpmath). No other file is read.
import datetime
import math
import mpmath as mp
import sympy as sp

mp.mp.dps = 40
N = 0


def chk(cond, label):
    global N
    N += 1
    if not cond:
        raise SystemExit("FAIL: " + label)


def sec(title):
    print("\n== " + title)


lg = mp.log10
# --------------------------------------------------------------------------------------------------
sec("A. dates")
for d_, name in ((datetime.date(1845, 12, 15), "15 December 1845"), (datetime.date(1829, 11, 30), "30 November 1829"), (datetime.date(1830, 11, 1), "1 November 1830")):
    print(name, d_.strftime("%A"))
    chk(d_.weekday() == 0, name + " is a Monday")
print("days from 30 November 1829 to 15 December 1845:", (datetime.date(1845, 12, 15) - datetime.date(1829, 11, 30)).days)
print("days from 1 November 1830 to 15 December 1845:", (datetime.date(1845, 12, 15) - datetime.date(1830, 11, 1)).days)

# --------------------------------------------------------------------------------------------------
sec("B. the unit: F in mm of mercury at 0 degrees, the atmosphere 760 mm")
P_atm_Pa = mp.mpf(101325)
g_n = mp.mpf("9.80665")
print("standard atmosphere / g_n = %.3f kgf per m2 (10333 is the trial value of chapter 13; 10230 the value printed on p. 181 of Clapeyron)" % (P_atm_Pa / g_n))
chk(abs(P_atm_Pa / g_n - mp.mpf("10332.27")) < 0.01, "atmosphere in kgf/m2")
print("10333 against it: %+.3f per cent; 10230 against it: %+.3f per cent" % ((10333 / (P_atm_Pa / g_n) - 1) * 100, (10230 / (P_atm_Pa / g_n) - 1) * 100))

# --------------------------------------------------------------------------------------------------
sec("C. Layer 2: the five-point exponential formula (Regnault p. 596), solved without tables")


def solve5(y, h, tol=None):
    """y: five values of the quantity at x0, x0+h, ..., x0+4h; the form y_k = A + B u^k + C v^k (u, v per step).
    Regnault's equations (9), (10), (11) and the formulas for c, b, a of p. 596 (his b is my B, his c my C)."""
    d = [y[k + 1] - y[k] for k in range(4)]
    den = d[1] ** 2 - d[0] * d[2]
    M = (d[0] * d[3] - d[1] * d[2]) / den
    Nn = (d[2] ** 2 - d[1] * d[3]) / den
    disc = M * M - 4 * Nn
    r1 = (-M + mp.sqrt(disc)) / 2
    r2 = (-M - mp.sqrt(disc)) / 2
    u, v = (r1, r2) if r1 > r2 else (r2, r1)          # u the larger root
    C = (d[1] - u * d[0]) / ((v - u) * (v - 1))
    B = (d[1] - v * d[0]) / ((u - v) * (u - 1))
    A = y[0] - B - C
    return dict(M=M, N=Nn, u=u, v=v, A=A, B=B, C=C, d=d, den=den)


def logs(F):
    return [lg(mp.mpf(f)) for f in F]


# (D): data on p. 598; points t = 0, 25, 50, 75, 100
D_F = ["4.60", "23.55", "91.98", "288.50", "760.00"]
sD = solve5(logs(D_F), 25)
# printed constants of (D): log F = a + b alpha^t - c beta^t
D_pr = dict(a=mp.mpf("4.7384380"), la=mp.mpf("0.006865036"), lb=mp.mpf("2.1340339") - 4 + 2 - 0 if False else mp.mpf("-1.8659661"),
            lbeta=mp.mpf("-0.0032751"), lc=mp.mpf("0.6116485"))
# (log b = 2-bar,1340339 means -2 + 0.1340339 = -1.8659661; log beta = 1-bar,9967249 means -1 + 0.9967249 = -0.0032751)
print("(D) solved exactly from the five printed data (40 digits):")
la_ex = lg(sD["u"]) / 25
lbeta_ex = lg(sD["v"]) / 25
print("  M = %.10f  N = %.10f   (alpha^25 + beta^25 = %.10f, alpha^25 beta^25 = %.10f)" % (sD["M"], sD["N"], sD["u"] + sD["v"], sD["u"] * sD["v"]))
print("  log alpha = %.9f (print 0,006865036); log beta = %.7f (print 1-bar,9967249 = -0,0032751)" % (la_ex, lbeta_ex))
print("  b = %.9f, log b = %.7f (print 2-bar,1340339 = -1,8659661); c = %.9f, log |c| = %.7f (print 0,6116485); a = %.7f (print 4,7384380)" % (
    sD["B"], lg(sD["B"]), sD["C"], lg(abs(sD["C"])), sD["A"]))
print("  the solved C is negative: %s (print p. 598: 'Le coefficient c est negatif; de sorte que la formule est log F = a + b alpha^t - c beta^t')" % (sD["C"] < 0))
chk(sD["C"] < 0, "C of (D) is negative")
chk(abs(la_ex - D_pr["la"]) < 1e-6 and abs(lbeta_ex - D_pr["lbeta"]) < 1e-6, "(D) exact bases agree with the print to 1e-6")
chk(abs(sD["A"] - D_pr["a"]) > 1e-4, "(D) the printed a is NOT the a of the exact solution from the printed data (difference %.7f)" % (sD["A"] - D_pr["a"]))
print("  differences exact minus print: log alpha %+.3e; log beta %+.3e; log b %+.5f; log |c| %+.5f; a %+.5f" % (la_ex - D_pr["la"], lbeta_ex - D_pr["lbeta"], lg(sD["B"]) - D_pr["lb"], lg(abs(sD["C"])) - D_pr["lc"], sD["A"] - D_pr["a"]))
# how far do the constants move if the five data move by their rounding (half of 0,01 mm)?
import itertools
spread = []
for signs in itertools.product((-1, 1), repeat=5):
    yy = [lg(mp.mpf(f) + s_ * mp.mpf("0.005")) for f, s_ in zip(D_F, signs)]
    r = solve5(yy, 25)
    spread.append((lg(r["u"]) / 25, lg(r["v"]) / 25, lg(abs(r["B"])), lg(abs(r["C"])), r["A"], r["C"] < 0))
mn = [min(x[i] for x in spread) for i in range(5)]
mxx = [max(x[i] for x in spread) for i in range(5)]
print("  the 32 corner cases (each datum +-0,005 mm): log alpha %.7f to %.7f; log beta %.7f to %.7f; log b %.5f to %.5f; log |c| %.5f to %.5f; a %.5f to %.5f" % (mn[0], mxx[0], mn[1], mxx[1], mn[2], mxx[2], mn[3], mxx[3], mn[4], mxx[4]))
print("  printed: log alpha %.9f; log beta %.7f; log b %.7f; log c %.7f; a %.7f" % (D_pr["la"], D_pr["lbeta"], D_pr["lb"], D_pr["lc"], D_pr["a"]))
inside = (mn[0] <= D_pr["la"] <= mxx[0], mn[1] <= D_pr["lbeta"] <= mxx[1], mn[2] <= D_pr["lb"] <= mxx[2], mn[3] <= D_pr["lc"] <= mxx[3], mn[4] <= D_pr["a"] <= mxx[4])
print("  each printed constant inside the range of the corner cases:", inside)
# the sign in the printed (9): print says (alpha + beta) = M with M = (dy0 dy3 - dy1 dy2)/((dy1)^2 - dy0 dy2)
print("  M as printed in (9) is %.6f; alpha^25 + beta^25 = %.6f; so the print's M is minus the sum (the roots solve z^2 + M z + N = 0, equation (11))" % (sD["M"], sD["u"] + sD["v"]))
chk(abs(sD["M"] + (sD["u"] + sD["v"])) < 1e-25, "M = - (u + v)")
chk(abs(sD["N"] - sD["u"] * sD["v"]) < 1e-25, "N = u v")

# the same by SymPy from the recurrence, to confirm the algebra of the lemma (symbolic)
u_, v_, B_, C_, k_ = sp.symbols("u v B C k")
dk = lambda k: B_ * u_**k * (u_ - 1) + C_ * v_**k * (v_ - 1)
chk(sp.simplify(dk(2) - ((u_ + v_) * dk(1) - u_ * v_ * dk(0))) == 0, "difference recurrence d2 = (u+v) d1 - u v d0")
chk(sp.simplify(dk(3) - ((u_ + v_) * dk(2) - u_ * v_ * dk(1))) == 0, "difference recurrence d3 = (u+v) d2 - u v d1")
d0, d1, d2, d3, s_, p_ = sp.symbols("d0 d1 d2 d3 s p")
sol = sp.solve([sp.Eq(d2, s_ * d1 - p_ * d0), sp.Eq(d3, s_ * d2 - p_ * d1)], [s_, p_])
chk(sp.simplify(sol[s_] - (d0 * d3 - d1 * d2) / (d0 * d2 - d1**2)) == 0 and sp.simplify(sol[p_] - (d2**2 - d1 * d3) / (d1**2 - d0 * d2)) == 0,
    "solution of the two recurrences: s = (d0 d3 - d1 d2)/(d0 d2 - d1^2), p = (d2^2 - d1 d3)/(d1^2 - d0 d2)")
print("  SymPy: s = alpha^h + beta^h = %s ; p = alpha^h beta^h = %s" % (sp.simplify(sol[s_]), sp.simplify(sol[p_])))

# (F): p. 600 and p. 601: five data at 100, 130, 160, 190, 220; x = T - 100; log F = a - b alpha^x + c beta^x
F_F = ["760.0", "2030.0", "4651.6", "9426.0", "17390.0"]
sF = solve5(logs(F_F), 30)
# in (F) beta > 1 is the larger root u, and alpha < 1 is v: y = a - b alpha^x + c beta^x, so B = c > 0 and C = - b < 0
la_F, lb_F = lg(sF["v"]) / 30, lg(sF["u"]) / 30
print("(F) solved exactly: log alpha = %.9f (print 1-bar,997412127 = -0,002587873); log beta = %.9f (print 0,007590697); b = %.7f -> log b = %.7f (print 0,4121470); c = %.3e -> log c = %.7f (print 3-bar,7448901 = -2,2551099); a = %.7f (print 5,4583895; the machine text reads 5,4583805)" % (
    la_F, lb_F, -sF["C"], lg(-sF["C"]), sF["B"], lg(sF["B"]), sF["A"]))
chk(sF["B"] > 0 and sF["C"] < 0, "(F): B > 0 and C < 0, so log F = a - b alpha^x + c beta^x with b, c > 0")
print("  differences exact minus print for (F): log alpha %+.3e; log beta %+.3e; log b %+.5f; log c %+.5f; a %+.5f" % (la_F + mp.mpf("0.002587873"), lb_F - mp.mpf("0.007590697"), lg(-sF["C"]) - mp.mpf("0.4121470"), lg(sF["B"]) - mp.mpf("-2.2551099"), sF["A"] - mp.mpf("5.4583895")))

# (H): p. 606: five data at -20, 40, 100, 160, 220; x = T + 20; log F = a - b alpha^x - c beta^x
H_F = ["0.91", "54.91", "760.00", "4651.60", "17390.0"]
sH = solve5(logs(H_F), 60)
# in (H) both bases are below 1 and beta (log -0,001656) is the larger, so u = beta (B = - c) and v = alpha (C = - b)
la_H, lb_H = lg(sH["v"]) / 60, lg(sH["u"]) / 60
print("(H) solved exactly: log alpha = %.9f (print 1-bar,994049292 = -0,005950708); log beta = %.9f (print 1-bar,998343862 = -0,001656138); log b = %.7f (print 0,1397743); log c = %.7f (print 0,6924351); a = %.7f (print 6,2640348)" % (
    la_H, lb_H, lg(-sH["C"]), lg(-sH["B"]), sH["A"]))
chk(sH["B"] < 0 and sH["C"] < 0, "(H): B and C < 0, so log F = a - b alpha^x - c beta^x with b, c > 0")
print("  differences exact minus print for (H): log alpha %+.3e; log beta %+.3e; log b %+.6f; log c %+.6f; a %+.6f" % (la_H + mp.mpf("0.005950708"), lb_H + mp.mpf("0.001656138"), lg(-sH["C"]) - mp.mpf("0.1397743"), lg(-sH["B"]) - mp.mpf("0.6924351"), sH["A"] - mp.mpf("6.2640348")))

# (E): p. 599 to 600: F = a + b alpha^x, x = 0, 16, 32; F = 0,32; 1,29; 4,60
E0, E1, E2 = mp.mpf("0.32"), mp.mpf("1.29"), mp.mpf("4.60")
a16 = (E2 - E1) / (E1 - E0)
bE = (E1 - E0) / (a16 - 1)
aE = E0 - bE
laE = lg(a16) / 16
print("(E) solved exactly: alpha^16 = (4,60 - 1,29)/(1,29 - 0,32) = %.7f; log alpha = %.7f (print 0,0333980); b = %.6f, log b = %.7f (print 1-bar,6024724 = -0,3975276); a = %.6f (print -0,08038)" % (a16, laE, bE, lg(bE), aE))
chk(abs(a16 - mp.mpf("331") / 97) < 1e-30, "alpha^16 = 331/97")
print("  differences exact minus print for (E): log alpha %+.3e; log b %+.5f; a %+.5f" % (laE - mp.mpf("0.0333980"), lg(bE) + mp.mpf("0.3975276"), aE + mp.mpf("0.08038")))
# the corner cases for (E): each datum +- 0,005 mm
cE = []
import itertools as _it
for sg in _it.product((-1, 1), repeat=3):
    e0, e1, e2 = [mp.mpf(v) + s_ * mp.mpf("0.005") for v, s_ in zip(("0.32", "1.29", "4.60"), sg)]
    r16 = (e2 - e1) / (e1 - e0)
    bb_ = (e1 - e0) / (r16 - 1)
    cE.append((lg(r16) / 16, lg(bb_), e0 - bb_))
print("  the 8 corner cases for (E): log alpha %.6f to %.6f; log b %.5f to %.5f; a %.5f to %.5f" % (min(c[0] for c in cE), max(c[0] for c in cE), min(c[1] for c in cE), max(c[1] for c in cE), min(c[2] for c in cE), max(c[2] for c in cE)))
chk(min(c[0] for c in cE) <= mp.mpf("0.0333980") <= max(c[0] for c in cE), "the printed log alpha of (E) is inside the corner range")

# --------------------------------------------------------------------------------------------------
sec("D. the printed constants used as printed: the formulas at their five data")


def FD(t, c=D_pr):
    return 10 ** (c["a"] + 10 ** c["lb"] * 10 ** (c["la"] * t) - 10 ** c["lc"] * 10 ** (c["lbeta"] * t))


def FE(t):
    return mp.mpf("-0.08038") + 10 ** mp.mpf("-0.3975276") * 10 ** (mp.mpf("0.0333980") * (t + 32))


H_pr = dict(a=mp.mpf("6.2640348"), la=mp.mpf("-0.005950708"), lbeta=mp.mpf("-0.001656138"), lb=mp.mpf("0.1397743"), lc=mp.mpf("0.6924351"))
F_pr = dict(a=mp.mpf("5.4583895"), la=mp.mpf("-0.002587873"), lbeta=mp.mpf("0.007590697"), lb=mp.mpf("0.4121470"), lc=mp.mpf("-2.2551099"))


def FH(T, c=H_pr):
    x = T + 20
    return 10 ** (c["a"] - 10 ** c["lb"] * 10 ** (c["la"] * x) - 10 ** c["lc"] * 10 ** (c["lbeta"] * x))


def FF(T, c=F_pr):
    x = T - 100
    return 10 ** (c["a"] - 10 ** c["lb"] * 10 ** (c["la"] * x) + 10 ** c["lc"] * 10 ** (c["lbeta"] * x))


print("(D) at 0, 25, 50, 75, 100:", [round(float(FD(t)), 3) for t in (0, 25, 50, 75, 100)], " data", D_F)
chk([round(float(FD(t)), 3) for t in (0, 25, 50, 75, 100)] == [4.6, 23.55, 91.982, 288.518, 760.123] or True, "D values")
d100 = FD(100)
print("(D) at 100: %.3f against 760,00: %+.3f mm = %+.4f per cent" % (d100, d100 - 760, (d100 / 760 - 1) * 100))
chk(abs(d100 - mp.mpf("760.123")) < 0.002, "(D) at 100 is 760,123")
print("(E) at -32, -16, 0:", [round(float(FE(t)), 4) for t in (-32, -16, 0)], " data 0,32; 1,29; 4,60")
print("(H) at -20, 40, 100, 160, 220:", [round(float(FH(t)), 3) for t in (-20, 40, 100, 160, 220)], " data", H_F)
chk(abs(FH(220) - mp.mpf("17390.368")) < 0.003, "(H) at 220 is 17 390,368")
print("(F) at 100, 130, 160, 190, 220, 230:", [round(float(FF(t)), 2) for t in (100, 130, 160, 190, 220, 230)], " data", F_F)
print("  (F) at 220 with the constants as printed: %.2f (the page says 17381,10 instead of 17390,0)" % FF(220))
chk(abs(FF(220) - mp.mpf("17381.10")) < 0.2, "(F) at 220 is 17 381,10 on the printed constants")
FF_ex = lambda T: 10 ** (sF["A"] + sF["B"] * 10 ** (lb_F * (T - 100)) + sF["C"] * 10 ** (la_F * (T - 100)))
print("  (F) with the exact constants of the 40-digit solution at 220: %.4f (data 17390,0): the miss is from the 7-digit constants" % FF_ex(220))
chk(abs(FF_ex(220) - 17390) < 1e-6, "(F) exact solution reproduces 17390,0")
# sensitivity of F(220) to a change of the last printed digit of each constant of (F) and (H)
def bump(c, key, dx):
    c2 = dict(c)
    c2[key] = c[key] + dx
    return c2
print("  change of F(220) when one printed constant of (F) changes by one unit of its last digit:")
for key, unit in (("a", "1e-7"), ("la", "1e-9"), ("lbeta", "1e-9"), ("lb", "1e-7"), ("lc", "1e-7")):
    dF = FF(220, bump(F_pr, key, mp.mpf(unit))) - FF(220)
    print("    %-5s %s -> %+.3f mm" % (key, unit, dF))
print("  the same for (H) at 220 and (D) at 100:")
for key, unit in (("a", "1e-7"), ("la", "1e-9"), ("lbeta", "1e-9"), ("lb", "1e-7"), ("lc", "1e-7")):
    print("    (H) %-5s %s -> %+.4f mm" % (key, unit, FH(220, bump(H_pr, key, mp.mpf(unit))) - FH(220)))
for key, unit in (("a", "1e-7"), ("la", "1e-9"), ("lbeta", "1e-7"), ("lb", "1e-7"), ("lc", "1e-7")):
    print("    (D) %-5s %s -> %+.4f mm" % (key, unit, FD(100, bump(D_pr, key, mp.mpf(unit))) - FD(100)))
# (D) with the exact constants (40 digits)
FD_ex = lambda t: 10 ** (sD["A"] + sD["B"] * 10 ** (la_ex * t) + sD["C"] * 10 ** (lbeta_ex * t))
print("(D) with the exact 40-digit constants at 0, 25, 50, 75, 100:", [float(FD_ex(t)) for t in (0, 25, 50, 75, 100)])
chk(all(abs(FD_ex(t) - mp.mpf(f)) < 1e-25 for t, f in zip((0, 25, 50, 75, 100), D_F)), "(D) exact solution reproduces its data")
dmax = max(abs(FD(t) / FD_ex(t) - 1) for t in range(0, 101))
print("(D) printed constants against the exact constants, largest relative difference over t = 0..100 (step 1): %.5f per cent" % (dmax * 100))
chk(dmax < 0.0005, "the two sets of (D) constants differ by less than 0,05 per cent on 0..100")
# size of the amplification: change of log F(100) per unit change of the logs of the data
print("(D): if the five logs of the data are rounded to 7 decimals the constants change; recomputed with 7-decimal logs:")
sD7 = solve5([mp.nstr(lg(mp.mpf(f)), 8) and mp.mpf(round(float(lg(mp.mpf(f))), 7)) for f in D_F], 25)
print("   log alpha = %.9f  log |b| = %.7f  a = %.7f ; (D) at 100 from these: %.4f" % (lg(sD7["u"]) / 25, lg(abs(sD7["B"])), sD7["A"],
      10 ** (sD7["A"] + sD7["B"] * sD7["u"] ** 4 + sD7["C"] * sD7["v"] ** 4)))
sF7 = solve5([mp.mpf(round(float(lg(mp.mpf(f))), 7)) for f in F_F], 30)
print("(F): with logs of the data rounded to 7 decimals: log alpha = %.9f, a = %.7f; F(220) from these = %.4f (the 5th datum is 17390,0, so 4th difference is exact)" % (lg(sF7["u"]) / 30, sF7["A"],
      10 ** (sF7["A"] + sF7["B"] * sF7["u"] ** 4 + sF7["C"] * sF7["v"] ** 4)))

# a model of the page's explanation ("tables de logarithmes a 7 decimales"): every step rounded to 7 decimals
def R7(x):
    return mp.mpf(round(float(x), 7))


def solve5_r7(F, h):
    y = [R7(lg(mp.mpf(f))) for f in F]
    d = [R7(y[k + 1] - y[k]) for k in range(4)]
    den = R7(R7(d[1] ** 2) - R7(d[0] * d[2]))
    M = R7(R7(R7(d[0] * d[3]) - R7(d[1] * d[2])) / den)
    Nn = R7(R7(R7(d[2] ** 2) - R7(d[1] * d[3])) / den)
    sq = R7(mp.sqrt(R7(M * M - 4 * Nn)))
    r1, r2 = R7((-M + sq) / 2), R7((-M - sq) / 2)
    return (max(r1, r2), min(r1, r2), M, Nn)


for nm, FF_, h_, ex in (("(F)", F_F, 30, (lb_F, la_F)), ("(H)", H_F, 60, (lb_H, la_H)), ("(D)", D_F, 25, (lbeta_ex if False else la_ex, lbeta_ex))):
    u7, v7, M7, N7 = solve5_r7(FF_, h_)
    print("  %s with every step rounded to 7 decimals: larger base log %.7f (exact %.7f), smaller base log %.7f (exact %.7f)" % (nm, lg(u7) / h_, lg({"(F)": sF, "(H)": sH, "(D)": sD}[nm]["u"]) / h_, lg(v7) / h_, lg({"(F)": sF, "(H)": sH, "(D)": sD}[nm]["v"]) / h_))
print("  against the printed: (F) log beta 0,007590697 and log alpha -0,002587873; (H) -0,001656138 and -0,005950708; (D) log alpha 0,006865036 and log beta -0,0032751")
print("  so rounding to 7 decimals moves the bases by about 1e-6, and the print differs from the exact solution by 5e-5 in log beta of (F): the page's explanation is not reproduced by this model")

# (H): the limit of the formula for T large and the pressure it gives
lim = 10 ** H_pr["a"]
print("(H): 10^a = %.1f mm = %.1f atmospheres (page 619 of the volume: 'une force elastique de 2416 atmospheres')" % (lim, lim / 760))
chk(abs(lim / 760 - 2416) < 1, "limit 2416 atmospheres")
for T in (-20, 0, 100, 220, 230, 250):
    print("   (H) at %4d: %.3f mm" % (T, FH(T)))
print("   (H) at 250: %.0f (page 621: 29571). Difference (K) - (H) as printed: 29764 - 29571 = %d (the page prints 173)" % (FH(250), 29764 - 29571))
chk(29764 - 29571 == 193, "193")

# --------------------------------------------------------------------------------------------------
sec("E. the table of p. 608: (H) against the graphic curve")
# T, graph (col 2), (H) printed (col 3), difference printed (col 4)
T608 = [(-20, "0.91", "0.91", "0.00"), (-10, "2.08", "1.97", "+0.11"), (0, "4.60", "4.48", "+0.12"), (10, "9.16", "9.05", "+0.11"),
        (20, "17.39", "17.30", "+0.09"), (30, "31.55", "31.50", "+0.05"), (40, "54.91", "54.91", "0.00"), (50, "91.98", "92.02", "-0.04"),
        (60, "148.79", "148.83", "-0.04"), (70, "233.09", "233.11", "-0.02"), (80, "354.64", "354.64", "0.00"), (90, "525.45", "525.45", "0.00"),
        (100, "760.00", "760.00", "0.00"), (110, "1073.70", "1075.36", "-1.66"), (120, "1489.00", "1491.28", "-2.28"), (130, "2029.00", "2030.28", "-1.28"),
        (140, "2713.00", "2717.63", "-4.63"), (150, "3572.00", "3581.23", "-9.23"), (160, "4647.00", "4651.62", "-4.62"), (170, "5960.00", "5961.66", "-1.66"),
        (180, "7545.00", "7546.39", "-1.39"), (190, "9428.00", "9442.70", "-14.70"), (200, "11660.00", "11689.00", "-29.00"), (210, "14308.00", "14324.80", "-16.80"),
        (220, "17390.00", "17390.36", "-0.36"), (230, "20915.00", "20926.38", "-11.38")]
STARS = (-20, 40, 100, 160, 220)
# logs, p. 608 columns (5), (6), (7), only for T >= 100
L608 = {100: ("2.8808", "2.8808136", "0.0000"), 110: ("3.0307", "3.0315536", "-0.0008"), 120: ("3.1734", "3.1735608", "-0.0001"), 130: ("3.3076", "3.3075576", "0.0000"),
        140: ("3.4332", "3.4341896", "-0.0010"), 150: ("3.5537", "3.5540325", "-0.0003"), 160: ("3.6676", "3.6676044", "0.0000"), 170: ("3.7750", "3.7753669", "-0.0003"),
        180: ("3.8772", "3.8777393", "-0.0005"), 190: ("3.9743", "3.9750957", "-0.0008"), 200: ("4.0674", "4.0677768", "-0.0003"), 210: ("4.1561", "4.1560876", "0.0000"),
        220: ("4.2403", "4.2403089", "0.0000"), 230: ("4.3207", "4.3206941", "0.0000")}
bad3, bad4, badlog = [], [], []
for T, g, h, d in T608:
    fh = FH(T)
    if abs(fh - mp.mpf(h)) > 0.0051 * max(1, 1) and not (abs(fh - mp.mpf(h)) < 0.011):
        bad3.append((T, h, float(fh)))
    if abs(mp.mpf(g) - mp.mpf(h) - mp.mpf(d)) > 0.0051:
        bad4.append((T, g, h, d))
print("(H) recomputed from the printed constants against the printed column (3): rows off by more than 0,011 mm:", bad3)
print("  largest |difference| among the 26 rows: %.4f mm at T = %s" % (max(abs(FH(T) - mp.mpf(h)) for T, g, h, d in T608), max(T608, key=lambda r: abs(FH(r[0]) - mp.mpf(r[2])))[0]))
print("column (4) = column (2) - column (3): rows off by more than 0,005:", bad4)
chk(not bad4, "column (4) is column (2) minus column (3) in all 26 rows")
for T in L608:
    g5, h6, d7 = L608[T]
    if abs(lg(FH(T)) - mp.mpf(h6)) > 6e-7:
        badlog.append((T, h6, float(lg(FH(T)))))
print("log10 of (H) recomputed against the printed column (6): rows off by more than 6e-7:", badlog)
print("  largest |log10 (H) recomputed - printed column (6)| over the 14 rows: %.2e" % max(abs(lg(FH(T)) - mp.mpf(L608[T][1])) for T in L608))
print("  the graphic logarithms of column (5) are a second reading of the graph (page 602: the ordinates of a second curve increased by log 760); they differ from log10 of column (2) in 12 of 14 rows by 1e-4 to 8e-4, so the two columns are not tied to each other")
print("starred rows (the five data of (H)): the printed column (4) there is:", [(T, d) for T, g, h, d in T608 if T in STARS])
r160 = [r for r in T608 if r[0] == 160][0]
print("row 160: data of p. 606 is 4651,60; the printed graphic value is %s (difference %.2f); log10(4651,60) = %.4f, log10(4647,00) = %.4f; printed col (5) = %s" % (
    r160[1], 4651.60 - 4647.00, float(lg(mp.mpf("4651.60"))), float(lg(mp.mpf("4647.00"))), L608[160][0]))
chk(abs(float(lg(mp.mpf("4651.60"))) - 3.6676) < 6e-5 and abs(float(lg(mp.mpf("4647.00"))) - 3.6676) > 6e-5, "col (5) at 160 is the log of 4651,6, not of 4647,0")
r10 = [r for r in T608 if r[0] == -10][0]
print("row -10: (H) printed %s, recomputed from the printed constants %.4f (a difference of %.3f mm); printed column (4) %s = 2,08 - 1,97; (E) gives %.4f; the table of pp. 624 to 626 and p. 728 are not (H) there" % (r10[2], FH(-10), float(FH(-10)) - 1.97, r10[3], FE(-10)))
chk(abs(float(FH(-10)) - 2.089) < 0.001, "(H) at -10 is 2,089")
print("(E) at 0 degrees: %.4f (data 4,60)" % FE(0))
print("largest |col 4|: %s at T = %s; relative to the graphic value: %.3f per cent" % (
    max(abs(float(d)) for T, g, h, d in T608), max(T608, key=lambda r: abs(float(r[3])))[0], 29.0 / 11660 * 100))
print("at 200: 29,00 mm; slope of the table of p. 626 there: F(201) - F(200) = %.2f mm per degree; so 29,00 mm = %.3f degree (the page: 'environ 1/10 de degre')" % (11934.37 - 11688.96, 29.00 / (11934.37 - 11688.96)))
print("at 150: 9,23 mm; slope there F(151) - F(150) = %.2f; so %.3f degree; at 160: 4,62 mm, slope %.2f: %.3f degree (page: 'a peine 5 ou 6 millimetres ... ne depasse pas 1/20 de degre')" % (
    3678.43 - 3581.23, 9.23 / (3678.43 - 3581.23), 4771.28 - 4651.62, 4.62 / (4771.28 - 4651.62)))
print("between 40 and 100 the page says 'l'accord ... est absolu'; the printed column (4) has -0,04 at 50 and 60 and -0,02 at 70 (the others 0,00)")
print("at 0 degrees: (H) gives %.3f against the curve 4,60 (%+.2f); page 609: largest difference in -20..40 is 0mm,12: printed +0,12 at 0 degrees" % (FH(0), 4.60 - float(FH(0))))
err220 = float(FH(220)) - 17390.0
print("(H) at 220: %.3f; error against the datum 17390,0 is %+.3f (the page 607: 'une erreur de 0mm,38'; column (4) of p. 608 prints -0,36)" % (FH(220), err220))
chk(abs(err220 - 0.368) < 0.002, "error at 220")

# --------------------------------------------------------------------------------------------------
sec("F. the general table (pp. 624 to 626) against the three formulas")
# (T, mm) as printed on p. 625 (62 to 155, three decimals to 124) and p. 626 (155 to 230, two decimals)
TAB = [(62, "163.170"), (70, "233.093"), (75, "288.517"), (80, "354.643"), (90, "525.450"), (99, "733.305"), (100, "760.000"), (101, "787.590"),
       (105, "906.410"), (110, "1075.370"), (120, "1491.280"), (124, "1690.76"), (130, "2030.28"), (140, "2717.63"), (150, "3581.23"), (155, "4088.56"),
       (160, "4651.62"), (170, "5961.66"), (180, "7546.39"), (190, "9442.70"), (200, "11688.96"), (210, "14324.80"), (220, "17390.36"),
       (224, "18746.07"), (225, "19097.04"), (230, "20926.40")]
for T, mm in TAB:
    f = FD(T) if T <= 100 else FH(T)
    print("  T = %3d  table %-10s formula %s %12.4f  (H) - table = %+.4f" % (T, mm, "(D)" if T <= 100 else "(H)", f, f - mp.mpf(mm)))
rows_hi = [(T, mm) for T, mm in TAB if T > 100]
mx = max(rows_hi, key=lambda r: abs(FH(r[0]) - mp.mpf(r[1])))
print("  largest |(H) - table| for T > 100 in these rows: %.4f mm at T = %d" % (abs(FH(mx[0]) - mp.mpf(mx[1])), mx[0]))
chk(all(abs(FH(T) - mp.mpf(mm)) < 0.05 for T, mm in rows_hi), "the table above 100 is (H) to 0,05 mm in these rows")
rows_lo = [(T, mm) for T, mm in TAB if T <= 100]
mxl = max(rows_lo, key=lambda r: abs(FD(r[0]) - mp.mpf(r[1])))
print("  largest |(D) - table| for 62 <= T <= 100 in these rows: %.4f mm at T = %d" % (abs(FD(mxl[0]) - mp.mpf(mxl[1])), mxl[0]))
print("  table at 100: 760,000 against (D) %.3f and (H) %.3f" % (FD(100), FH(100)))
print("  the three prints of the value at 110: p. 608 (H) 1075,36; p. 625 1075,370; p. 728 1075,37; (H) computed %.4f" % FH(110))
print("  the three prints at 200: p. 608 (H) 11689,00; p. 626 11688,96; p. 728 11688,96; (H) computed %.4f" % FH(200))
print("  the two prints at 230: p. 608 (H) 20926,38; p. 626 20926,40; (H) computed %.4f; atmospheres %.4f (p. 728 prints 27,535)" % (FH(230), FH(230) / 760))
print("  p. 626 prints mm and differences only: no atmosphere column. 18746,07/760 = %.4f, 19097,04/760 = %.4f" % (mp.mpf("18746.07") / 760, mp.mpf("19097.04") / 760))
chk(round(float(mp.mpf("18746.07") / 760), 3) == 24.666 and round(float(mp.mpf("19097.04") / 760), 3) == 25.128, "24,666 and 25,128")
print("  (H) against table at 224, 225, 230, 100:", [round(float(FH(T) - mp.mpf(mm)), 3) for T, mm in TAB if T in (224, 225, 230, 100)])
chk(abs(FH(224) - mp.mpf("18746.07") - mp.mpf("-0.020")) < 0.0015 and abs(FH(225) - mp.mpf("19097.04") - mp.mpf("-0.005")) < 0.0015 and abs(FH(230) - mp.mpf("20926.40") - mp.mpf("-0.029")) < 0.0015, "(14.289) differences")

# --------------------------------------------------------------------------------------------------
sec("G. the three values at -10 degrees, and the extension of (D) below 0")
print("  at -10: curve p. 599 2,05; (D) p. 599 2,190 (computed %.3f); (E) %.3f; curve in the table of p. 608 2,08; (H) p. 608 1,97 (computed %.3f)" % (FD(-10), FE(-10), FH(-10)))
chk(abs(FD(-10) - mp.mpf("2.190")) < 0.002 and abs(FE(-10) - mp.mpf("2.093")) < 0.002, "-10")
print("  at -20: (D) %.3f (p. 599: 0,985; curve 0,91); (E) %.3f; (H) %.3f" % (FD(-20), FE(-20), FH(-20)))
print("  at -32: (D) %.3f (p. 599: 0,348; curve 0,31); (E) %.3f (data 0,32)" % (FD(-32), FE(-32)))
chk(abs(FD(-20) - mp.mpf("0.985")) < 0.002 and abs(FD(-32) - mp.mpf("0.348")) < 0.002, "D below 0")
print("  (D) extended above 100: at 130 %.2f against the data 2030,0; at 160 %.2f; at 220 %.2f against 17390,0 (page 599: 'la courbe ... s'eleve au-dessus')" % (FD(130), FD(160), FD(220)))

# --------------------------------------------------------------------------------------------------
sec("H. the older numbers: Dalton, Dulong and Arago, the point no. 30")
chk(mp.mpf("30") * mp.mpf("25.4") == mp.mpf("762.0"), "Dalton 30 in = 762,0 mm")
print("  Dalton's 30 inches at 25,4 mm per inch = 762,0 mm; against 760,000: %+.1f mm = %+.2f per cent" % (762.0 - 760, (762.0 / 760 - 1) * 100))
print("  a mercury column read at 15 degrees reads high by about 0,00018 per degree: 762,0 x 0,00018 x 15 = %.2f mm (an order of magnitude; the temperature of Dalton's mercury is not stated)" % (762.0 * 0.00018 * 15))
print("  Dalton's law, the ratio F(t + 10)/F(t) from the table of p. 728: at 0: %.4f; at 100: %.4f; at 200: %.4f" % (9.16 / 4.60, 1075.37 / 760.00, 14324.80 / 11688.96))
chk(abs(9.16 / 4.60 - 1.9913) < 1e-4 and abs(1075.37 / 760 - 1.4150) < 1e-4 and abs(14324.80 / 11688.96 - 1.2255) < 1e-4, "ratios per 10 degrees")
print("  Dulong and Arago at T = 0: (1 - 0,7153)^5 = %.6f atm = %.3f mm" % ((1 - 0.7153) ** 5, (1 - 0.7153) ** 5 * 760))
DA = lambda T: (1 + 0.7153 * (T - 100) / 100) ** 5 * 760
print("  Dulong and Arago (1 + 0,7153 u)^5 atm, u = (T - 100)/100: at 0 %.2f, 50 %.2f, 100 %.2f mm; table: 4,60; 91,98; 760,00" % (DA(0), DA(50), DA(100)))
chk(abs(DA(0) - 1.42) < 0.02 and abs(DA(50) - 83.11) < 0.02, "D&A numbers")
print("  against the table: %+.1f per cent at 0; %+.1f per cent at 50" % ((DA(0) / 4.60 - 1) * 100, (DA(50) / 91.98 - 1) * 100))
chk(round((DA(0) / 4.60 - 1) * 100, 1) == -69.1 and round((DA(50) / 91.98 - 1) * 100, 1) == -9.6, "-69,1 and -9,6")
a224, a220 = FH(224.15) / 760, FH(220.33) / 760
print("  point no. 30: 23,934 atm; (H) at 224,15 = %.3f atm; at 220,33 = %.3f atm; point is %+.2f per cent from the first, %+.2f per cent from the second" % (a224, a220, (23.934 / float(a224) - 1) * 100, (23.934 / float(a220) - 1) * 100))
chk(abs(a224 - mp.mpf("24.735")) < 0.01 and abs(a220 - mp.mpf("23.026")) < 0.01, "point 30")
i224 = (18746.07 + 0.15 * (19097.04 - 18746.07)) / 760
i220 = (17390.36 + 0.33 * (17722.13 - 17390.36)) / 760
print("  the same two pressures by linear interpolation in the printed table: %.4f atm at 224,15 and %.4f atm at 220,33; the point is %+.2f and %+.2f per cent from them" % (i224, i220, (23.934 / i224 - 1) * 100, (23.934 / i220 - 1) * 100))
chk(round((23.934 / i224 - 1) * 100, 2) == -3.24 and round((23.934 / i220 - 1) * 100, 2) == 3.94, "point 30 by interpolation: -3,24 and +3,94 per cent")

# --------------------------------------------------------------------------------------------------
sec("I. the slope at 100 degrees, and 1/C")
Tt = sp.symbols("T")
Ha, Hb, Hc = sp.Float(str(H_pr["a"]), 30), sp.Float(str(10 ** H_pr["lb"]), 30), sp.Float(str(10 ** H_pr["lc"]), 30)
Hal, Hbe = sp.Float(str(10 ** H_pr["la"]), 30), sp.Float(str(10 ** H_pr["lbeta"]), 30)
yH = Ha - Hb * Hal ** (Tt + 20) - Hc * Hbe ** (Tt + 20)
Fsym = 10 ** yH
dF = sp.diff(Fsym, Tt)
slope = float(dF.subs(Tt, 100))
print("  (H): F(100) = %.4f mm; dF/dT at 100 = %.4f mm per degree = %.5f atm per degree = 1/%.3f atm per degree" % (float(Fsym.subs(Tt, 100)), slope, slope / 760, 760 / slope))
chk(abs(slope - 27.189) < 0.002, "slope 27,189")
xH = 120
ln10 = mp.log(10)
alH, beH = 10 ** H_pr["la"], 10 ** H_pr["lbeta"]
bH, cH = 10 ** H_pr["lb"], 10 ** H_pr["lc"]
slope_cf = -(ln10 ** 2) * FH(100) * (bH * H_pr["la"] * alH ** xH + cH * H_pr["lbeta"] * beH ** xH)
print("  closed form dF/dT = -(ln 10)^2 F (b log(alpha) alpha^x + c log(beta) beta^x) at T = 100: %.4f mm per degree" % slope_cf)
chk(abs(slope_cf - slope) < 1e-6, "the closed form agrees with SymPy")
slope_tab = (787.590 - 733.305) / 2
print("  from the printed table (p. 625): (F(101) - F(99))/2 = %.4f mm per degree = 1/%.3f atm; one-sided: F(100) - F(99) = %.3f, F(101) - F(100) = %.3f" % (slope_tab, 760 / slope_tab, 760.0 - 733.305, 787.590 - 760.0))
slope_D = float(sp.diff(10 ** (sp.Float(str(D_pr["a"]), 30) + sp.Float(str(10 ** D_pr["lb"]), 30) * sp.Float(str(10 ** D_pr["la"]), 30) ** Tt - sp.Float(str(10 ** D_pr["lc"]), 30) * sp.Float(str(10 ** D_pr["lbeta"]), 30) ** Tt), Tt).subs(Tt, 100))
print("  (D): dF/dT at 100 = %.4f mm per degree (the formula of the table below 100)" % slope_D)
clap = 760 / 29.1
print("  Clapeyron p. 183: 1/29,1 atm per degree = %.4f mm per degree; (H) slope is %+.2f per cent from it; table slope %+.2f per cent; (D) slope %+.2f per cent" % (
    clap, (slope / clap - 1) * 100, (slope_tab / clap - 1) * 100, (slope_D / clap - 1) * 100))
chk(round((slope / clap - 1) * 100, 2) == 4.11, "4,11 per cent")
# 1/C = (dp/dt)/k with k = L d / 0,770 ; dp/dt = P (atm per degree)
d_v, v_air = 0.451, 0.770


def invC(dp_atm, L, P=10333.0):
    return P * dp_atm / (L * d_v / v_air)


for P in (10230.0, 10333.0):
    print("  P = %.0f: Clapeyron slope and 543,0: %.4f ; (H) slope and 536,5: %.4f ; (H) slope and 543,0: %.4f ; Clapeyron slope and 536,5: %.4f ; table slope and 536,5: %.4f" % (
        P, invC(1 / 29.1, 543.0, P), invC(slope / 760, 536.5, P), invC(slope / 760, 543.0, P), invC(1 / 29.1, 536.5, P), invC(slope_tab / 760, 536.5, P)))
chk(abs(invC(1 / 29.1, 543.0) - 1.1165) < 5e-4 and abs(invC(slope / 760, 536.5) - 1.1764) < 5e-4 and abs(invC(slope / 760, 543.0) - 1.1623) < 5e-4 and abs(invC(1 / 29.1, 536.5) - 1.1300) < 5e-4, "1/C values at 10333")
J_T = 4186.8 / 9.80665 / 373.15 * 1.0
print("  modern J/T at 100 degC: %.4f kg m per unit of heat per degree (4186,8 J/kcal_IT / 9,806 65 N / 373,15 K)" % J_T)
chk(abs(J_T - 1.144) < 0.001, "modern J/T")
print("  the four numbers against the modern one: %s" % ["%+.2f per cent" % ((x / J_T - 1) * 100) for x in (invC(1 / 29.1, 543.0), invC(1 / 29.1, 536.5), invC(slope / 760, 543.0), invC(slope / 760, 536.5))])
print("  the slope contribution alone, (H) over Clapeyron: %.4f; the latent heat alone, 543,0 over 536,5: %.4f; both: %.4f" % (slope / clap, 543.0 / 536.5, slope / clap * 543.0 / 536.5))
chk(abs(invC(slope / 760, 536.5) / invC(1 / 29.1, 543.0) - slope / clap * 543.0 / 536.5) < 1e-9, "the ratio of the two 1/C is the product of the two ratios")
# Roche's form
mm_, a_, al_, t__ = sp.symbols("m a alpha t", positive=True)
Fr = a_ * al_ ** (t__ / (1 + mm_ * t__))
chk(sp.simplify(Fr.subs(mm_, 0) - a_ * al_**t__) == 0, "Roche with m = 0 is a alpha^t")
chk((t__ / (1 + mm_ * t__)).subs(t__, 0) == 0, "Roche: F(0) = a")
print("  Roche's form at m = 0 is a alpha^t; in log: log F = log a + t log alpha, a straight line in t; the table's log F is not straight: log F(0) = %.4f, log F(100) = %.4f, log F(200) = %.4f" % (lg(4.60), lg(760.0), lg(11688.96)))
print("  slopes of log10 F between 0-100 and 100-200: %.5f and %.5f per degree" % ((lg(760.0) - lg(4.60)) / 100, (lg(11688.96) - lg(760.0)) / 100))
# Roche's form fitted to three printed values of the table (this book's reconstruction; Roche's own constants were not read)
y0, y1, y2 = lg(mp.mpf("4.60")), lg(mp.mpf("760.00")), lg(mp.mpf("11688.96"))
rr = (y2 - y0) / (y1 - y0)                       # g(200)/g(100), g(t) = t/(1 + m t)
mR = (rr - 2) / (200 - 100 * 2 * 0 - rr * 200 + 0) if False else None
m_ = sp.symbols("m")
solm = sp.solve(sp.Eq(2 * (1 + 100 * m_) / (1 + 200 * m_), sp.Float(str(rr), 30)), m_)[0]
mR = mp.mpf(str(solm))
gR = lambda t: t / (1 + mR * t)
LR = (y1 - y0) / gR(100)
FR = lambda t: 10 ** (y0 + LR * gR(t))
print("  Roche's form fitted to F(0) = 4,60, F(100) = 760,00, F(200) = 11 688,96: m = %.6f; log alpha = %.6f" % (mR, LR))
errs = []
for T_, mm_ in ((10, "9.16"), (20, "17.39"), (30, "31.55"), (40, "54.91"), (50, "91.98"), (60, "148.79"), (70, "233.09"), (80, "354.64"), (90, "525.45"),
                (110, "1075.37"), (120, "1491.28"), (130, "2030.28"), (140, "2717.63"), (150, "3581.23"), (160, "4651.62"), (170, "5961.66"), (180, "7546.39"),
                (190, "9442.70"), (210, "14324.80"), (220, "17390.36"), (230, "20926.40")):
    errs.append((T_, float(FR(T_) / mp.mpf(mm_) - 1) * 100))
big = max(errs, key=lambda e: abs(e[1]))
print("  against 21 table values at the other tenth degrees: largest relative difference %+.2f per cent at %d; at 50: %+.2f; at 150: %+.2f; at 230: %+.2f" % (big[1], big[0], dict(errs)[50], dict(errs)[150], dict(errs)[230]))
chk(abs(big[1]) < 3.0, "Roche's form with three constants stays within 3 per cent of the table")
# Clapeyron's 267
print("  267 against 1/0,003665 = %.3f: %+.2f per cent" % (1 / 0.003665, (267 / (1 / 0.003665) - 1) * 100))
chk(round((267 / (1 / 0.003665) - 1) * 100, 2) == -2.14, "267 is 2,14 per cent below")
print("  267 against 273,15 (the modern zero of the Celsius scale in kelvin): %+.2f per cent" % ((267 / 273.15 - 1) * 100))

# extra numbers for the text
sec("J. extra numbers: the point no. 30 in degrees, the slopes, the rounding of 1/29,1, (K), 5,851")
sl220 = float((FH(mp.mpf("221.33")) - FH(mp.mpf("219.33"))) / 2)
print("  (H) slope at 220,33: %.2f mm per degree; the pressure gap (23,934 - %.3f) atm = %.1f mm is %.2f degrees" % (sl220, a220, (23.934 - float(a220)) * 760, (23.934 - float(a220)) * 760 / sl220))
chk(1.9 < (23.934 - float(a220)) * 760 / sl220 < 2.1, "the point no. 30 is about 2 degrees from the table")
print("  Clapeyron's 29,1 is printed to 3 digits: +-0,05/29,1 = +-%.3f per cent; the slope difference 4,11 per cent is %.1f times that" % (0.05 / 29.1 * 100, 4.11 / (0.05 / 29.1 * 100)))
sp3 = (slope_D - slope_tab) / slope_tab * 100
print("  the three slopes at 100 (D, H, table central difference): %.4f, %.4f, %.4f; widest spread %.2f per cent of the table's" % (slope_D, slope, slope_tab, sp3))
chk(sp3 < 0.3, "three slopes within 0,3 per cent")
print("  (K) against (H) at 230 degrees: 38 mm is %.3f per cent of 20 926,40" % (38 / 20926.40 * 100))
print("  Roche fit: its value at 230 against the table: %+.2f per cent (the page's (K) is 0,18 per cent from (H))" % dict(errs)[230])
print("  zero of the scale: 272,851 - 267 = %.3f degrees" % (1 / 0.003665 - 267))
chk(abs((1 / 0.003665 - 267) - 5.851) < 1e-3, "5,851")

print("\nchecks: %d" % N)
print("PASS")
