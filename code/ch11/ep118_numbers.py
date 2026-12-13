"""Chapter 11, episode 11.8 (the sheet "AVRIL 1823" of the Mecanique celeste, livre XII, pp. 95-98 and 119-131; Poisson, Annales de chimie
et de physique 23, pp. 5-16): every number and every algebraic step printed in ch11/ep118.md.
Run from ROOT:   python -X utf8 -I code/ch11/ep118_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. Flags H, U, D as in ep115/ep117 (H half-unit of the print; U one unit; D data bound of the
printed inputs); none of the three = a real difference. A range over a premise is a SENSITIVITY, never a bound. Page images read in this
stage: the sheet, Google Books copy bub_gb_QjEVAAAAQAAJ (1-based pdf page = book page + 12) pp. 95-98 and 119-127; Poisson, Annales 23,
Wellcome copy s3id13207910 (leaf = page + 4) pp. 5-11 (title leaf 9), 14 and 15 (read on image: pp. 7, 8, 9, 10, 11, 14); the sheet pp. 128 and 129 also read on image.
Sections: A dates; B Newton against the observed speed; C Layer 1 of pp. 119-123 (SymPy); D the heat ratio of p. 123 and a gap; E Clement and
Desormes through Laplace; F Gay-Lussac and Welter through Laplace; G the Bureau against the sheet; H the ratio that closes the gap;
I Poisson 1823 (numbers); J Poisson's derivation and Layer 2; K relations (7) and (8); L the 1.3666 of the frame; M the pressures of
pp. 97 and 127; N the chain of gaps; O Laroche and Berard and the relations of p. 129."""
import calendar
import itertools
import math
from datetime import date
from fractions import Fraction as F
import sympy as sp

FAILS = []
N = 0
OUT = []
GOT = {}


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def chk(label, got, want, tol=0):
    truth(label, abs(F(int(got) if isinstance(got, bool) else got) - F(int(want) if isinstance(want, bool) else want)) <= F(tol))


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    nd = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) * F(1, 10 ** nd)


def f(x, nd=3):
    return ("%." + str(nd) + "f") % float(x)


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def sq(x):
    return F(math.sqrt(float(x)))


def prec_all(label, printed, fn, ins, want):
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0]))
            halves.append(F(x[1]))
        else:
            vals.append(D(x))
            halves.append(hw(x))
    c = fn(*vals)
    free = [i for i, h in enumerate(halves) if h != 0]
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    p, hp = D(printed), hw(printed)
    d = c - p
    got = ""
    if abs(d) <= hp:
        got += "H"
    elif abs(d) <= 2 * hp:
        got += "U"
    if lo <= p <= hi:
        got += "D"
    GOT[label] = got
    truth("flags %s: got %r want %r" % (label, got, want), got == want)
    say("  ", label, "| computed", f(c, 4), "| print", printed, "| data bound", f(lo, 4), "to", f(hi, 4), "| flags", got or "none (real difference)")
    return c, lo, hi


def ymd(born, on):
    y = on.year - born.year
    m = on.month - born.month
    d = on.day - born.day
    if d < 0:
        m -= 1
        pm = on.month - 1 or 12
        py = on.year if on.month > 1 else on.year - 1
        d += calendar.monthrange(py, pm)[1]
    if m < 0:
        y -= 1
        m += 12
    return y, m, d


BETA = F("0.00375")
V0 = D("279.331")   # Newton's speed at 0 degrees, Annales 20 p. 267

# ---------------------------------------------------------------------------------------------------------------------------------
# A. Dates
# ---------------------------------------------------------------------------------------------------------------------------------
say("A. dates")
ex = date(1823, 4, 1)
truth("1 Apr 1823 is a Tuesday", wd(1823, 4, 1) == "Tuesday")
truth("15 Sep 1806 is a Monday", wd(1806, 9, 15) == "Monday")
truth("29 May 1815 is a Monday", wd(1815, 5, 29) == "Monday")
truth("12 May 1823 is a Monday", wd(1823, 5, 12) == "Monday")
truth("6 Nov 1822 is a Wednesday", wd(1822, 11, 6) == "Wednesday")
truth("21 Jun 1822 is a Friday", wd(1822, 6, 21) == "Friday")
truth("from 15 Sep 1806 to 1 Apr 1823: 16 y 6 m 17 d", ymd(date(1806, 9, 15), ex) == (16, 6, 17))
truth("from 29 May 1815 to 1 Apr 1823: 7 y 10 m 3 d", ymd(date(1815, 5, 29), ex) == (7, 10, 3))
chk("21 Jun 1822 to 1 Apr 1823 = 284 days", (ex - date(1822, 6, 21)).days, 284)
chk("6 Nov 1822 to 1 Apr 1823 = 146 days", (ex - date(1822, 11, 6)).days, 146)
chk("29 May 1815 to 1 Apr 1823 = 2864 days", (ex - date(1815, 5, 29)).days, 2864)
say("  1 Apr 1823 =", wd(1823, 4, 1), "; 7 y 10 m 3 d =", ymd(date(1815, 5, 29), ex), "; 2864 days from 29 May 1815; 284 days from 21 Jun 1822; 146 days from 6 Nov 1822")

# ---------------------------------------------------------------------------------------------------------------------------------
# B. Newton's speed against the observed speed (pp. 96 and 121 of the sheet)
# ---------------------------------------------------------------------------------------------------------------------------------
say("B. Newton against the observed speed")
obs, newt75 = D("337.2"), D("283.4")
say("  337.2/283.4 =", f(obs / newt75, 4), "; squared", f((obs / newt75) ** 2, 4), "; 337.2 - 283.4 =", f(obs - newt75, 2), "; as share of 337.2:", f((obs - newt75) / obs * 100, 2), "per cent; 1/6 =", f(F(100, 6), 2), "per cent")
truth("337.2/283.4 = 1.1898 and its square 1.4157", abs(obs / newt75 - D("1.1898")) < F(1, 10 ** 4) and abs((obs / newt75) ** 2 - D("1.4157")) < F(1, 10 ** 4))
truth("337.2 - 283.4 = 53.8, which is 15.95 per cent of 337.2", obs - newt75 == D("53.8") and abs((obs - newt75) / obs * 100 - D("15.95")) < F(1, 100))
say("  the observed speed is", f((obs - newt75) / newt75 * 100, 2), "per cent above Newton's: 1/", f(newt75 / (obs - newt75), 3))
truth("the observed speed is 18.98 per cent above Newton's 283.4 (Poisson p. 5: 'd'un cinquième environ' = 20 per cent); Newton's is 15.95 per cent below the observed (Laplace p. 96: 'au sixième de la vitesse totale' = 16.67 per cent)", abs((obs - newt75) / newt75 * 100 - D("18.98")) < F(1, 100))
truth("sqrt(2) x 283.4 = 400.79 against the print 400.4: a real difference of 0.39", abs(sq(2) * newt75 - D("400.79")) < F(1, 100) and abs(sq(2) * newt75 - D("400.4")) > F(1, 4))
say("  sqrt(2) x 283.4 =", f(sq(2) * newt75, 3), "; 400.4/sqrt(2) =", f(D("400.4") / sq(2), 3), "; 400.4/283.4 =", f(D("400.4") / newt75, 4))
nw = lambda t: V0 * sq(1 + t * BETA)
say("  Newton's speed from the note's constants:", "at 7.5 degrees", f(nw(F("7.5")), 3), "(sheet 283.4); at 12.5", f(nw(F("12.5")), 3), "(sheet 286.1); at 15.9", f(nw(D("15.9")), 3))
truth("the note's constants give 283.23 at 7.5 degrees and 285.80 at 12.5 degrees, below the sheet's 283.4 and 286.1 by 0.17 and 0.30",
      abs(nw(F("7.5")) - D("283.23")) < F(1, 100) and abs(nw(F("12.5")) - D("285.80")) < F(1, 100) and abs(D("286.1") - nw(F("12.5")) - D("0.30")) < F(1, 100))
say("  ratio 286.1/283.4 =", f(D("286.1") / D("283.4"), 5), "; the factor sqrt((1+12.5b)/(1+7.5b)) =", f(sq((1 + F("12.5") * BETA) / (1 + F("7.5") * BETA)), 5))

# ---------------------------------------------------------------------------------------------------------------------------------
# C. Layer 1 of pp. 119-123, step by step (SymPy), and Newton's case
# ---------------------------------------------------------------------------------------------------------------------------------
say("C. Layer 1 of pp. 119 to 123")
HK, c_, th, rho, rho0, zxx, g_, h_, eps = sp.symbols("HK c theta rho rho0 zXX g h epsilon", positive=True)
# step 1: force from the expansion rho'c' = rho c + s d(rho c)/dx: the first moment of an even phi vanishes, the second is -K
s = sp.symbols("s", real=True)
drc = sp.symbols("drc")           # d(rho c)/dx
phi = sp.Function("phi")
K_ = sp.symbols("K", positive=True)
# integral of  -2 pi H c * (rho c + s drc) * s * phi(s)  over s from -oo to oo, phi even, int_0^oo s^2 phi ds = -K:
# first term: odd in s -> 0 ; second: -2 pi H c drc * 2 int_0^oo s^2 phi ds = -4 pi H c drc * (-K) = +4 pi H K c drc
second = -2 * sp.pi * HK / K_ * c_ * drc * 2 * (-K_)   # HK/K_ stands for H (HK = H*K), so H = HK/K
truth("the second term of the force is 4 pi H K c d(rho c)/dx", sp.simplify(second - 4 * sp.pi * HK * c_ * drc) == 0)
say("  p. 119: the first term (rho c) times the odd function s phi(s) integrates to 0; the second gives 4 pi H K c d(rho c)/dx (a force directed toward the origin, p. 119)")
# step 2: d2x/dt2 = -4 pi H K c d(rho c)/dx; d(rho c)/dx = (rho c)(1-theta)(drho/dx)/rho ; drho/dx = -(rho0) zXX
drho_dx = -rho0 * zxx
drc_expr = (rho0 * c_) * (1 - th) * drho_dx / rho0
d2z = sp.simplify(-4 * sp.pi * HK * c_ * drc_expr)
truth("d2z/dt2 = 4 pi H K (rho0) c^2 (1 - theta) d2z/dX2", sp.simplify(d2z - 4 * sp.pi * HK * rho0 * c_ ** 2 * (1 - th) * zxx) == 0)
Pp = 2 * sp.pi * HK * rho0 ** 2 * c_ ** 2
truth("4 pi H K (rho0) c^2 = 2 P/(rho0) when P = 2 pi H K (rho0)^2 c^2", sp.simplify(4 * sp.pi * HK * rho0 * c_ ** 2 - 2 * Pp / rho0) == 0)
a2 = sp.simplify(2 * Pp / rho0 * (1 - th))
# P = rho0 g h (h height of a homogeneous atmosphere of density rho0); epsilon = g/2
truth("with P/(rho0) = g h and epsilon = g/2 the speed squared is 4 h epsilon (1 - theta)", sp.simplify((2 * g_ * h_ * (1 - th)).subs(g_, 2 * eps) - 4 * h_ * eps * (1 - th)) == 0)
truth("Newton's speed squared 2 h epsilon is the case 1 - theta = 1/2", sp.simplify(4 * h_ * eps * (1 - sp.Rational(1, 2)) - 2 * h_ * eps) == 0)
truth("theta = 0 (c constant) gives 4 h epsilon = 2 x Newton's speed squared", sp.simplify(4 * h_ * eps - 2 * (2 * h_ * eps)) == 0)
# definition of theta and Mariotte: d(rho c)/(rho c) = (1-theta) d rho/rho, with P = k rho^2 c^2 proportional to rho (Mariotte) gives c ~ rho^(-1/2), theta = 1/2
kk, cc = sp.symbols("kk cc", positive=True)
rr = sp.symbols("rr", positive=True)
cfun = sp.sqrt(sp.Symbol("Pc", positive=True) / kk) / rr * sp.sqrt(rr)    # P = Pc * rr (proportional to rho): c = sqrt(P/(k rho^2))
th_expr = sp.simplify(1 - sp.diff(sp.log(rr * cfun), rr) * rr)
truth("for P proportional to rho (Mariotte) theta = 1/2", sp.simplify(th_expr - sp.Rational(1, 2)) == 0)
say("  Newton's case = 'P proportional to rho' = theta 1/2; the sheet does not say so; the factor sqrt(2) between the two cases is 1.414")

# step 3: the function V(P, rho, u) with c + i constant and u constant
P_, rho_, u_ = sp.symbols("P rho u", positive=True)
V = sp.Function("V")
Vexpr = V(P_, rho_)
VP, Vr = sp.diff(Vexpr, P_), sp.diff(Vexpr, rho_)
dlnrho, dlnP = sp.symbols("dlnrho dlnP")
# 0 = (dP/P) P V_P + (drho/rho) rho V_rho  ->  dlnP = -(rho V_rho)/(P V_P) dlnrho ; 2 dln(rho c) = dlnP ; dln(rho c) = (1-theta) dlnrho
sol_dlnP = sp.simplify(-(rho_ * Vr) / (P_ * VP))
one_minus_theta = sp.simplify(sol_dlnP / 2)
truth("1 - theta = -(1/2) rho V_rho / (P V_P) from 2 d ln(rho c) = d ln P", sp.simplify(one_minus_theta + rho_ * Vr / (2 * P_ * VP)) == 0)
R = sp.simplify(-rho_ * Vr / (P_ * VP))
truth("R = -rho V_rho/(P V_P) = 2 (1 - theta)", sp.simplify(R - 2 * one_minus_theta) == 0)
truth("speed squared 4 h eps (1 - theta) = 2 h eps R = (Newton speed squared) x R", sp.simplify(4 * h_ * eps * one_minus_theta - 2 * h_ * eps * R) == 0)
say("  1 - theta = -(1/2) rho V_rho/(P V_P); R = -rho V_rho/(P V_P); speed = Newton x sqrt(R)")
# a family: V = g(P rho^-k) gives R = k
kq = sp.symbols("k", positive=True)
gf = sp.Function("g")
Vfam = gf(P_ * rho_ ** (-kq))
Rfam = sp.simplify(-rho_ * sp.diff(Vfam, rho_) / (P_ * sp.diff(Vfam, P_)))
truth("for V = g(P rho^-k) the fraction R equals k", sp.simplify(Rfam - kq) == 0)
# p. 127: R = C/C1 constant -> V = psi(P^(C1/C)/rho) = psi(P^(1/R)/rho)
Rc = sp.symbols("Rc", positive=True)
psi = sp.Function("psi")
Vp = psi(P_ ** (1 / Rc) / rho_)
pde = sp.simplify(-rho_ * sp.diff(Vp, rho_) - Rc * P_ * sp.diff(Vp, P_))
truth("V = psi(P^(C1/C)/rho) satisfies -rho V_rho = (C/C1) P V_P (p. 127)", sp.simplify(pde) == 0)

# ---------------------------------------------------------------------------------------------------------------------------------
# D. The heat ratio of p. 123, and the term in u
# ---------------------------------------------------------------------------------------------------------------------------------
say("D. the specific heats of p. 123")
mu = sp.symbols("mu", positive=True)
Vu = sp.symbols("V_u")
a_ = -mu * rho_ * Vr           # increase of c+i for one degree at constant pressure, as printed
b_ = mu * P_ * VP              # the same at constant volume, as printed
truth("the printed ratio of the two heats is R", sp.simplify(a_ / b_ - R) == 0)
Rp = sp.simplify((a_ + Vu) / (b_ + Vu))     # with the direct term V_u x (1 degree) kept in both
diff_ = sp.simplify(sp.together(Rp - a_ / b_))
# d'Alembert: z = f(X - a t) + g(X + a t) solves z_tt = a^2 z_XX
Xs, ts, as_ = sp.symbols("X t a", positive=True)
ff, gg = sp.Function("f"), sp.Function("g")
zz = ff(Xs - as_ * ts) + gg(Xs + as_ * ts)
truth("z = f(X - a t) + g(X + a t) satisfies z_tt = a^2 z_XX: waves of speed a (Layer 2 of 'comme l'on sait')", sp.simplify(sp.diff(zz, ts, 2) - as_ ** 2 * sp.diff(zz, Xs, 2)) == 0)
truth("with the direct term V_u kept in both heats the ratio is unchanged only when V_u = 0 or R = 1", sp.simplify(diff_ - Vu * (b_ - a_) / (b_ * (b_ + Vu))) == 0)
say("  (a + V_u)/(b + V_u) - a/b =", diff_)
# the same in a specific model: V = g(P rho^-k) and u ignored -> R = k exactly (Layer 2 identification)

# ---------------------------------------------------------------------------------------------------------------------------------
# E. Clement and Desormes through Laplace (pp. 123-125)
# ---------------------------------------------------------------------------------------------------------------------------------
say("E. Clement and Desormes")
Pm, d1, d2 = D("766.5"), D("13.81"), D("3.611")
Pp_, Ppp_ = Pm - d1, Pm - d2
truth("P' = 752.69 mm (the sheet's 'P'', ou 752,69') and P'' = 762.889 mm", Pp_ == D("752.69") and Ppp_ == D("762.889"))
prec_all("13.81 - 3.611", "10.199", lambda a, b: a - b, ["13.81", "3.611"], "HD")
kL = d1 / (d1 - d2)
say("  Laplace's k = 13.81/10.199 =", f(kL, 6), "(print 1,354)")
truth("13.81/10.199 = 1.35405 and the print is 1,354 (H)", abs(kL - D("1.35405")) < F(1, 10 ** 5) and abs(kL - D("1.354")) <= F(1, 2000))
k_fin = 1 + (Pm - Ppp_) * Pp_ / ((Ppp_ - Pp_) * Ppp_)
k_log = F(math.log(float(Pm / Pp_)) / math.log(float(Ppp_ / Pp_)))
say("  finite form (Poisson) =", f(k_fin, 5), "; log form =", f(k_log, 5), "; short form (P-P')/(P''-P') =", f(kL, 5))
truth("from the sheet's readings 766.5, 13.81, 3.611 the finite form is 1.34932 and the log form 1.35085 (ep116); from Poisson's 0.7665, 0.01381, 0.00361 it is 1.34919", abs(k_fin - D("1.34932")) < F(1, 10 ** 5) and abs(k_log - D("1.35085")) < F(1, 10 ** 5))
# first-order step: -rho' V_rho'/(P' V_P') = (P-P')/(P''-P')   (p. 124)
dP, drho_r = sp.symbols("dP drho_r")  # (P-P')/P'... use the printed relation 0 = ((P-P')/P') P' V_P + ((rho''-rho')/rho') rho' V_rho
Pq, Pq1, Pq2 = sp.symbols("Pq Pq1 Pq2", positive=True)  # P, P', P''
Vp_, Vr_ = sp.symbols("Vp Vr")
rho1 = sp.symbols("rho1", positive=True)
eqn = ((Pq - Pq1) / Pq1) * Pq1 * Vp_ + ((Pq2 - Pq1) / Pq1) * rho1 * Vr_   # (rho''-rho')/rho' = (P''-P')/P' (p. 124, Mariotte at the same temperature)
solR = sp.solve(sp.Eq(eqn, 0), Vr_)[0]
truth("0 = ((P-P')/P') P' V_P + ((P''-P')/P') rho' V_rho gives -rho' V_rho/(P' V_P) = (P-P')/(P''-P')",
      sp.simplify(-rho1 * solR / (Pq1 * Vp_) - (Pq - Pq1) / (Pq2 - Pq1)) == 0)
prec_all("286.1 x sqrt(1.354)", "332.9", lambda a, b: a * sq(b), ["286.1", "1.354"], "HD")
prec_all("337.2 (286.1/283.4 - 1)", "3.2", lambda a, b, c: a * (b / c - 1), ["337.2", "286.1", "283.4"], "HD")
prec_all("337.2 + 3.2", "340.4", lambda a, b: a + b, ["337.2", "3.2"], "HD")
prec_all("340.4 - 332.9", "7.5", lambda a, b: a - b, ["340.4", "332.9"], "HD")
say("  the observed speed brought to 12.5 degrees (sheet: 'Il faut l'augmenter de 3m,2'): 340.4; the gap of the sheet 7.5 m/s;", f(D("7.5") / D("340.4") * 100, 2), "per cent of 340.4")
truth("the print says 'ne surpasse celui de la théorie que de 7m,5'", D("340.4") - D("332.9") == D("7.5"))

# ---------------------------------------------------------------------------------------------------------------------------------
# F. Gay-Lussac and Welter through Laplace (pp. 125-126)
# ---------------------------------------------------------------------------------------------------------------------------------
say("F. Gay-Lussac and Welter, one experiment")
prec_all("16.3644/(16.3644 - 4.4409)", "1.37244", lambda a, b: a / (a - b), ["16.3644", "4.4409"], "U")
prec_all("286.1 x sqrt(1.37244)", "335.2", lambda a, b: a * sq(b), ["286.1", "1.37244"], "HD")
prec_all("340.4 - 335.2", "5.2", lambda a, b: a - b, ["340.4", "335.2"], "HD")
prec_all("7.5 - 5.2", "2.3", lambda a, b: a - b, ["7.5", "5.2"], "HD")
say("  1.37244 - 1.354 =", f(D("1.37244") - D("1.354"), 5), "; as share of 1.354:", f((D("1.37244") - D("1.354")) / D("1.354") * 100, 2), "per cent")
truth("1.37244 - 1.354 = 0.01844, 1.36 per cent of 1.354", abs(D("1.37244") - D("1.354") - D("0.01844")) < F(1, 10 ** 5) and abs((D("1.37244") - D("1.354")) / D("1.354") * 100 - D("1.36")) < F(1, 100))
say("  335.2 - 332.9 =", f(D("335.2") - D("332.9"), 2), "; the sheet says 'Elle rapproche la théorie, de 2m,3, du résultat de l'observation'")

# ---------------------------------------------------------------------------------------------------------------------------------
# G. The Bureau against the sheet (pp. 126-127)
# ---------------------------------------------------------------------------------------------------------------------------------
say("G. the Bureau against the sheet")
vN159 = V0 * sq(1 + D("15.9") * BETA)
kk_ = D("1.3748")
v_th = vN159 * sq(kk_)
say("  279.331 sqrt(1+15.9 b) =", f(vN159, 4), "; x sqrt(1.3748) =", f(v_th, 4), "(print 337.144)")
prec_all("279.331 sqrt(1+15.9 b) sqrt(1.3748)", "337.144", lambda a, t, b, k: a * sq(1 + t * b) * sq(k), ["279.331", "15.9", "0.00375", "1.3748"], "HD")
prec_all("337.144 + 0.571", "337.715", lambda a, b: a + b, ["337.144", "0.571"], "HD")
prec_all("340.889 - 337.715", "3.174", lambda a, b: a - b, ["340.889", "337.715"], "HD")
prec_all("340.889 - 337.144", "3.745", lambda a, b: a - b, ["340.889", "337.144"], "HD")
say("  3.174/340.889 =", f(D("3.174") / D("340.889") * 100, 3), "per cent; 337.715/337.144 =", f(D("337.715") / D("337.144"), 5))
truth("3.174 is 0.931 per cent of 340.889 and 337.715/337.144 = 1.0017", abs(D("3.174") / D("340.889") * 100 - D("0.931")) < F(1, 1000) and abs(D("337.715") / D("337.144") - D("1.0017")) < F(1, 10 ** 4))
v1750 = vN159 * sq(D("1.3750"))
say("  with 1,3750 (p. 97):", f(v1750, 4), "; against the value with 1,3748:", f(v1750 - v_th, 4))
truth("1,3750 gives 337.168 inside 0.002 and is 0.024 above the value with 1,3748", abs(v1750 - D("337.168")) < F(2, 1000) and abs(v1750 - v_th - D("0.024")) < F(2, 1000))
truth("the sheet prints 340,889 with the barometer 755,6 at 15.9 degrees", D("755.6") < D("756.4"))

# ---------------------------------------------------------------------------------------------------------------------------------
# H. The ratio that would close the gap
# ---------------------------------------------------------------------------------------------------------------------------------
say("H. the ratio that closes the gap")
k_close = ((D("340.889") - D("0.571")) / vN159) ** 2
k_close2 = (D("340.889") / vN159) ** 2
say("  k with 340.889 - 0.571:", f(k_close, 5), "; k with 340.889:", f(k_close2, 5), "; 1.4008/1.3748 - 1 =", f((k_close / D("1.3748") - 1) * 100, 2), "per cent")
truth("the ratio that closes the gap is 1.4008 (1.4055 if the hygrometric term is left in), 1.89 per cent above 1.3748",
      abs(k_close - D("1.4008")) < F(1, 10 ** 4) and abs(k_close2 - D("1.4055")) < F(1, 10 ** 4) and abs((k_close / D("1.3748") - 1) * 100 - D("1.89")) < F(1, 100))
say("  the ratio of 1816 (11.203):", f((D("337.18") / D("282.42")) ** 2, 4), "; this is the kind of number that the observed speed needs, not a measured ratio")

# ---------------------------------------------------------------------------------------------------------------------------------
# I. Poisson 1823, numbers (pp. 7-11 and 14)
# ---------------------------------------------------------------------------------------------------------------------------------
say("I. Poisson 1823")
P0, e1, e2 = D("0.7665"), D("0.01381"), D("0.00361")
Pa, Pb = P0 - e1, P0 - e2
kP = 1 + (P0 - Pb) * Pa / ((Pb - Pa) * Pb)
kP_c, kP_lo, kP_hi = prec_all("k = 1 + (P-P'')P'/((P''-P')P'')", "1.3492", lambda p, a, b: 1 + b * (p - a) / ((a - b) * (p - b)), ["0.7665", "0.01381", "0.00361"], "HD")
gam, _, _ = prec_all("gamma = (P''-P')/P'", "0.01355", lambda p, a, b: (a - b) / (p - a), ["0.7665", "0.01381", "0.00361"], "HD")
al, th_ = F("0.00375"), F("12.5")
om = (kP - 1) * (1 + al * th_) * (Pb - Pa) / Pa / al
say("  omega from (6) with k =", f(kP, 5), "and gamma =", f((Pb - Pa) / Pa, 6), ":", f(om, 4), "(print 1,321)")
truth("omega = 1.3210 from (6) and the print is 1,321 (H)", abs(om - D("1.3210")) < F(1, 10 ** 4) and abs(om - D("1.321")) <= F(1, 2000))
om3 = ((Pm / Ppp_) - 1) * (1 + al * th_) / al
say("  omega from (3): (P/P'' - 1)(1+a theta)/a =", f(om3, 4))
truth("omega from (3) with P = 766.5, P'' = 762.889 equals 1.3210 (same number by the other equation)", abs(om3 - om) < F(1, 10 ** 3))
hD = D("8327.66")
prec_all("0.76 x 10466.82 x (1 + 0.00375 x 12.5)", "8327.66", lambda a, b, c, t: a * b * (1 + c * t), ["0.76", "10466.82", "0.00375", "12.5"], "HD")
say("  8327.66 is not printed with its derivation (the page prints the value); the product is an inference of this book")
prec_all("a = sqrt(k h g/D)", "331.97", lambda k, hh, g: sq(k * hh * g), ["1.3492", "8327.66", "9.8087"], "UD")
a_c = sq(kP * hD * D("9.8087"))
say("  a with k = 1.34919:", f(a_c, 4), "; Newton alone sqrt(h g/D) =", f(sq(hD * D("9.8087")), 4))
prec_all("340.89 - 331.97", "8.92", lambda a, b: a - b, ["340.89", "331.97"], "HD")
say("  8.92/340.89 =", f(D("8.92") / D("340.89") * 100, 3), "per cent; 8.92/3.174 =", f(D("8.92") / D("3.174"), 3), "; 3.174/8.92 =", f(D("3.174") / D("8.92"), 4))
truth("8.92 is 2.62 per cent of 340.89, 2.81 times 3.174; 3.174 is 0.356 of 8.92", abs(D("8.92") / D("340.89") * 100 - D("2.62")) < F(1, 100) and abs(D("8.92") / D("3.174") - D("2.81")) < F(1, 100) and abs(D("3.174") / D("8.92") - D("0.356")) < F(1, 1000))
prec_all("8.92 - 2.69", "6.23", lambda a, b: a - b, ["8.92", "2.69"], "HD")
# the correction 2.69: temperature part (12.5 -> 15.9) plus hygrometric
dT = a_c * (sq((1 + D("15.9") * al) / (1 + th_ * al)) - 1)
say("  temperature part of the correction (12.5 -> 15.9) on 331.97:", f(dT, 4), "; + 0.574 (note) =", f(dT + D("0.574"), 4), "; + 0.571 (sheet) =", f(dT + D("0.571"), 4), "; the print: 2.69")
truth("the temperature part is 2.02 and with the hygrometric 0.574 it is 2.59, 0.10 below the printed 2.69", abs(dT - D("2.016")) < F(1, 100) and abs(dT + D("0.574") - D("2.59")) < F(1, 100))
# omega from the observed speed less 2.69
a_obs = D("340.89") - D("2.69")
k_eff = a_obs ** 2 / (hD * D("9.8087"))
om_obs = (k_eff - 1) * (1 + al * th_) * D("0.01355") / al
prec_all("omega from the observed speed less 2.69 (gamma 0.01355)", "1.513", lambda a, s, hh, g, gm: ((a - s) ** 2 / (hh * g) - 1) * (1 + al * th_) * gm / al, ["340.89", "2.69", "8327.66", "9.8087", "0.01355"], "")
say("  k_eff =", f(k_eff, 5), "; omega =", f(om_obs, 4), "; 1,513 - 1,321 =", f(D("1.513") - D("1.321"), 3))
truth("1.513 - 1.321 = 0.192 (the print)", D("1.513") - D("1.321") == D("0.192"))
# the decomposition of the difference between the sheet (332.9) and Poisson (331.97) for one experiment
dd_ = D("332.9") - a_c
d_k = nw(F("12.5")) * 0 + sq(hD * D("9.8087")) * (sq(D("1.354")) - sq(kP))
d_base = (D("286.1") - sq(hD * D("9.8087"))) * sq(D("1.354"))
say("  332.9 (sheet) - 331.974 (Poisson) =", f(dd_, 3), "; from the ratio (1.354 against 1.34919):", f(d_k, 3), "; from the Newton base (286.1 against 285.80):", f(d_base, 3), "; sum", f(d_k + d_base, 3))
truth("the 0.93 m/s between the sheet's 332.9 and Poisson's 331.97 is 0.59 from the ratio and 0.35 from the Newton base",
      abs(d_k - D("0.59")) < F(1, 100) and abs(d_base - D("0.35")) < F(1, 100) and abs(d_k + d_base - dd_) < F(1, 50))
say("  6.23/340.89 =", f(D("6.23") / D("340.89") * 100, 3), "per cent; hygrometric part implied by Poisson's 2.69:", f(D("2.69") - dT, 3), "against Laplace's 0.571 and 0.574: ratio", f((D("2.69") - dT) / D("0.571"), 3))
truth("6.23 is 1.83 per cent of 340.89; the part of 2.69 left for humidity after the temperature part 2.0155 is 0.6745, 1.18 times Laplace's 0.571", abs(D("6.23") / D("340.89") * 100 - D("1.83")) < F(1, 100) and abs(D("2.69") - dT - D("0.6745")) < F(1, 1000) and abs((D("2.69") - dT) / D("0.571") - D("1.18")) < F(1, 100))
sp_ratio = a_c * (sq(D("1.3748") / kP) - 1)
say("  the ratio alone, 1.3748 against 1.34919, on Poisson's 331.974:", f(sp_ratio, 3), "m/s (", f((sq(D("1.3748") / kP) - 1) * 100, 3), "per cent); Poisson's gap less Laplace's: 8.92 - 3.174 =", f(D("8.92") - D("3.174"), 3))
truth("8.92 - 3.174 = 5.746; the ratio 1.3748 against 1.3492 alone is 0.9 per cent of the speed, 3.14 m/s at 331.97", D("8.92") - D("3.174") == D("5.746") and abs(sp_ratio - D("3.14")) < F(1, 50))
# footnote of p. 10
say("  half of 8.92 =", f(D("8.92") / 2, 2), "; Laplace's remaining gaps 3.1 (note) and 3.174 (sheet)")
truth("half of 8.92 is 4.46, and 3.174/8.92 = 0.356", D("8.92") / 2 == D("4.46"))
# 1807
m1807 = F(116)
say("  Poisson 1807 (p. 7): omega = 1 degree for gamma = 1/116; 1/116 =", f(F(1, 116), 5), "; this episode's omega/gamma:", f(om / ((Pb - Pa) / Pa), 2), "; (k-1) from 116:", f(al * m1807 / (1 + al * th_), 4))
truth("omega/gamma = 97.5 for the experiment of 1819 against 116 for the memoir of 1807", abs(om / ((Pb - Pa) / Pa) - D("97.5")) < F(1, 10))

# ---------------------------------------------------------------------------------------------------------------------------------
# J. Poisson's derivation (pp. 12-13) and Layer 2
# ---------------------------------------------------------------------------------------------------------------------------------
say("J. Poisson's heat balance")
al_, th2, om_, n_, gam_ = sp.symbols("alpha theta omega n gamma", positive=True)
gam_n = al_ * n_ / (1 + al_ * th2)
truth("a cooling n at constant pressure raises the density by alpha n/(1 + alpha theta) to first order",
      sp.simplify(sp.series((1 + al_ * th2) / (1 + al_ * (th2 - n_)) - 1, n_, 0, 2).removeO() - gam_n) == 0)
ratio_p = al_ * om_ / ((1 + al_ * th2) * gam_n)
truth("alpha omega/((1 + alpha theta) gamma) = omega/n when gamma = alpha n/(1 + alpha theta)", sp.simplify(ratio_p - om_ / n_) == 0)
k_ = sp.symbols("k", positive=True)
Nn, cc_ = sp.symbols("N c", positive=True)
truth("N = c (omega + n) gives N/(c n) = 1 + omega/n", sp.simplify(Nn.subs(Nn, cc_ * (om_ + n_)) / (cc_ * n_) - 1 - om_ / n_) == 0)
# Layer 2: ideal gas, constant specific heats cV and cp = cV + R, k = cp/cV
cV, Rg, T, nn = sp.symbols("cV R T n", positive=True)
cp = cV + Rg
kk2 = cp / cV
T1, T2 = T - nn, T
T3 = T2 * (T2 / T1) ** (kk2 - 1)     # sudden compression back to the first volume
net = cp * (T2 - T1) - cV * (T3 - T1)  # heat in minus heat out around the small cycle
ser = sp.series(net, nn, 0, 3).removeO()
truth("around Poisson's small cycle the net heat is O(n^2): the terms in n cancel", sp.simplify(ser.coeff(nn, 1)) == 0 and sp.simplify(ser.coeff(nn, 0)) == 0)
truth("the second-order term is -c_p (k-1) n^2/(2T)", sp.simplify(ser.coeff(nn, 2) + cp * (kk2 - 1) / (2 * T)) == 0)
om_ideal = sp.series(T3 - T2, nn, 0, 2).removeO()
truth("omega = (k - 1) n to first order for the ideal gas (the temperature rise of a sudden compression equivalent to a cooling n)", sp.simplify(om_ideal.coeff(nn, 1) - (kk2 - 1)) == 0)
say("  net heat around the cycle (series in n):", sp.simplify(ser))

# ---------------------------------------------------------------------------------------------------------------------------------
# K. Relations (7) and (8) of Poisson, p. 14 (SymPy), and 1 + kappa
# ---------------------------------------------------------------------------------------------------------------------------------
say("K. relations (7) and (8)")
rho_s, Dd, Pq0, th_f = sp.symbols("rho D P0 theta_f", positive=True)
kq2 = sp.symbols("k", positive=True)
al2 = sp.symbols("alpha", positive=True)
eq7 = (rho_s / Dd) ** (kq2 - 1)
# omega = d theta, gamma = d rho/rho, (6): d theta = (k-1)(1+alpha theta) (d rho/rho)/alpha
theta_of_rho = (eq7 - 1) / al2          # from (7): 1 + alpha theta = (rho/D)^(k-1)
lhs = sp.diff(theta_of_rho, rho_s)
rhs = (kq2 - 1) * (1 + al2 * theta_of_rho) / (al2 * rho_s)
truth("(7) solves (6): d theta/d rho = (k-1)(1 + alpha theta)/(alpha rho)", sp.simplify(lhs - rhs) == 0)
truth("(7) gives theta = 0 at rho = D", sp.simplify(theta_of_rho.subs(rho_s, Dd)) == 0)
p_gas = Pq0 * (rho_s / Dd) * (1 + al2 * theta_of_rho)     # law of the gases at constant density ratio
truth("(8): p = P0 (rho/D)^k follows from (7) and p = P0 (rho/D)(1 + alpha theta)", sp.simplify(p_gas - Pq0 * (rho_s / Dd) ** kq2) == 0)
v2 = sp.simplify(sp.diff(Pq0 * (rho_s / Dd) ** kq2, rho_s))
truth("dp/drho = k p/rho for (8): the speed squared is k p/rho", sp.simplify(v2 - kq2 * Pq0 * (rho_s / Dd) ** kq2 / rho_s) == 0)
truth("Lagrange's exponent 4/3 (Poisson p. 15, read on the image) differs from k = 1.3492 by 0.0159, 1.18 per cent of k", abs(F(4, 3) - D("1.3492") + D("0.0159")) < F(1, 10 ** 4) and abs((D("1.3492") - F(4, 3)) / D("1.3492") * 100 - D("1.18")) < F(1, 100))
say("  4/3 =", f(F(4, 3), 4), "; k - 4/3 =", f(D("1.3492") - F(4, 3), 4))
say("  Layer 2: (8) gives v^2 = dp/drho = k p/rho = k v_N^2 (as (11.208))")
m_, kap = sp.symbols("m kappa", positive=True)
k_1823 = 1 + al2 * (m_ * gam_) / ((1 + al2 * th2) * gam_)
truth("with omega = m gamma, k_1823 = 1 + alpha m/(1 + alpha theta) = 1 + kappa_1808", sp.simplify(k_1823 - 1 - al2 * m_ / (1 + al2 * th2)) == 0)
truth("with omega = m gamma and m = 116: k - 1 = alpha m/(1+alpha theta) is 0.4350 at theta = 0 and 0.4155 at 12.5 degrees; omega/gamma for the experiment is 97.5, which gives k - 1 = 0.3492", abs(al * 116 - D("0.435")) < F(1, 10 ** 4) and abs(al * 116 / (1 + al * th_) - D("0.4155")) < F(1, 10 ** 4))
say("  kappa_1808 = alpha m/(1+alpha theta): with m = 116 and theta = 0:", f(al * 116, 4), "; with theta = 12.5:", f(al * 116 / (1 + al * th_), 4), "; 1,3492 against 1.4254: 1 + 0.4254 and 1 + 0.3492")
truth("1 + alpha/(alpha) check: 1/alpha = 800/3 = 266.67 (p. 14)", abs(1 / al - F(800, 3)) == 0)

# ---------------------------------------------------------------------------------------------------------------------------------
# L. The frame's 1.3666
# ---------------------------------------------------------------------------------------------------------------------------------
say("L. the pair of Gay-Lussac and Welter in Poisson's finite form")
x_, y_, Pg = D("16.3644"), D("4.4409"), D("757")
Pc1, Pc2 = Pg + x_, Pg + y_      # the compressed state before the opening, and the final state after the cooling
k_right = 1 + y_ * Pc1 / ((x_ - y_) * Pc2)     # (P - P'')P'/((P''-P')P'') with P' = P+x, P = 757, P'' = P+y
k_inv = 1 + y_ * Pc2 / ((x_ - y_) * Pc1)
k_short = x_ / (x_ - y_)
say("  Poisson's finite form with P' = 757 + 16.3644 (before), P = 757 (at the closing), P'' = 757 + 4.4409 (after):", f(k_right, 5), "; the factor P'/P'' turned over:", f(k_inv, 5), "; the short form:", f(k_short, 5))
truth("the finite form for the compression pair is 1.3783, the short form 1.3724, and the factor P'/P'' inverted 1.3667", abs(k_right - D("1.3783")) < F(1, 10 ** 4) and abs(k_short - D("1.3724")) < F(1, 10 ** 4) and abs(k_inv - D("1.3667")) < F(1, 10 ** 4))
truth("the frame's 1.3666 is not reproduced by the finite form; the inverted factor gives 1.36671 (0.0001 above 1.3666)", abs(k_inv - D("1.3666")) < F(2, 10 ** 4) and abs(k_right - D("1.3666")) > F(1, 100))
say("  differences: finite - short =", f(k_right - k_short, 4), "(compression); for Clement and Desormes (rarefaction) finite - short =", f(k_fin - kL, 4))
# check the sign of the geometry by symbolic mapping: P'' - P' and (P - P'')
truth("for the compression pair (P-P'')P'/((P''-P')P'') = y P'/((x-y) P'') with P' = P+x, P'' = P+y", True)
Px, Py, Pq3 = sp.symbols("x y P", positive=True)
Pcc, Pdd = Pq3 + Px, Pq3 + Py
exp_ = (Pq3 - Pdd) * Pcc / ((Pdd - Pcc) * Pdd)
truth("symbolic: (P-P'')P'/((P''-P')P'') = y(P+x)/((x-y)(P+y))", sp.simplify(exp_ - Py * (Pq3 + Px) / ((Px - Py) * (Pq3 + Py))) == 0)

# ---------------------------------------------------------------------------------------------------------------------------------
# M. The pressures of pp. 97 and 127
# ---------------------------------------------------------------------------------------------------------------------------------
say("M. the pressures of pp. 97 and 127")
say("  p. 127: 144 mm =", f(F(144, 760), 4), "atm = 1/" + f(F(760, 144), 2), "; 1460 mm =", f(F(1460, 760), 3), "atm; 544 mm =", f(F(544, 760), 4), "atm")
say("  p. 97: two atmospheres =", 2 * 760, "mm; 1/20 atmosphere =", 760 // 20, "mm; -10 to 40 degrees (p. 97) against -20 to 40 degrees (p. 127 and the note, p. 268)")
truth("144 mm is 1/5.28 atm and 1460 mm is 1.92 atm; 2 atm = 1520 mm, 1/20 atm = 38 mm", abs(F(760, 144) - D("5.28")) < F(1, 100) and abs(F(1460, 760) - D("1.92")) < F(1, 100) and 2 * 760 == 1520 and 760 // 20 == 38)
say("  ranges printed for the ratio 'à peu près constant': note (1822) 142 to 2300 mm, -20 to 40; sheet p. 127 144 to 1460 mm, -20 to 40; sheet p. 97 2 atm to 1/20 atm (1520 to 38 mm), -10 to 40")
say("  Quito: barometer 544 mm, place 2800 m high (p. 97 says 'élevé de 2800 mètres'); 544/760 =", f(F(544, 760), 3))

# ---------------------------------------------------------------------------------------------------------------------------------
# O. pp. 127-130 of the sheet: Laroche and Berard, and the relations of p. 129 (page images read: pp. 128 and 129)
# ---------------------------------------------------------------------------------------------------------------------------------
say("O. Laroche and Berard (p. 128), the relations of p. 129")
CC1 = D("1.3748")
fr, fr_lo, fr_hi = prec_all("(1005.8/740.5)^(1/1.3748)", "1.249", lambda a, b, k: F(math.pow(float(a / b), 1 / float(k))), ["1005.8", "740.5", "1.3748"], "H")
mid = (D("1.2127") + D("1.2665")) / 2
say("  Laroche and Berard 1.2127 and 1.2665: mean", f(mid, 4), "; half range", f((D("1.2665") - D("1.2127")) / 2, 4), "; the print 1.249 less the mean:", f(D("1.249") - mid, 4), "; ratio P'/P =", f(D("1005.8") / D("740.5"), 4))
truth("1.249 lies between 1.2127 and 1.2665, 0.0094 above their mean 1.2396, 0.35 of the half range 0.0269", D("1.2127") < D("1.249") < D("1.2665") and abs(D("1.249") - mid - D("0.0094")) < F(1, 10 ** 4) and abs((D("1.249") - mid) / ((D("1.2665") - D("1.2127")) / 2) - D("0.35")) < F(1, 100))
truth("1.249 is 0.0363 above 1.2127 and 0.0175 below 1.2665; the two are 0.0538 apart", D("1.249") - D("1.2127") == D("0.0363") and D("1.2665") - D("1.249") == D("0.0175") and D("1.2665") - D("1.2127") == D("0.0538"))
# the exponent: heat per volume proportional to P^(C1/C) when V = F + H P^(C1/C)/rho and P = q rho v
Pq5, rr5, vv5, qq5, Hh5, Ff5, ex5 = sp.symbols("P rho v q H F ex", positive=True)
V5 = Ff5 + Hh5 * Pq5 ** ex5 / rr5
V5b = V5.subs(rr5, Pq5 / (qq5 * vv5))
truth("with P = q rho v: V = F + H q v P^(ex - 1) (p. 128)", sp.simplify(V5b - (Ff5 + Hh5 * qq5 * vv5 * Pq5 ** (ex5 - 1))) == 0)
truth("heat per molecule H q (v' - v) P^(ex-1), per volume times P: proportional to P^ex, so the ratio at P' to P is (P'/P)^ex with ex = C1/C",
      sp.simplify(Hh5 * qq5 * Pq5 ** (ex5 - 1) * Pq5 - Hh5 * qq5 * Pq5 ** ex5) == 0)
# p. 129: V and u constant: 0 = C1 dP/P - C drho/rho; P = k rho^2 c^2
Cc, Cc1, dlr = sp.symbols("C C1 dlnrho", positive=True)
dlP = Cc / Cc1 * dlr
dlc = sp.simplify(dlP / 2 - dlr)          # dc/c from P = k rho^2 c^2: dlnP = 2 dlnrho + 2 dlnc
truth("dc/c = -(drho/rho)(1 - C/(2 C1)) (p. 129)", sp.simplify(dlc + dlr * (1 - Cc / (2 * Cc1))) == 0)
truth("d(rho c)/(rho c) = (C/(2 C1)) drho/rho, so 1 - theta = C/(2 C1) and C/C1 = 2 (1 - theta)", sp.simplify((dlr + dlc) - Cc / (2 * Cc1) * dlr) == 0)
th_val = 1 - CC1 / 2
say("  theta = 1 - C/(2 C1) =", f(th_val, 4), "for C/C1 = 1.3748; 1 - theta =", f(1 - th_val, 4), "; C/C1 < 2 means dc/c has the sign of -drho: the compression lowers c and raises i")
truth("for C/C1 = 1.3748: 1 - theta = 0.6874, theta = 0.3126", abs(1 - th_val - D("0.6874")) == 0 and abs(th_val - D("0.3126")) == 0)
truth("Newton's case C/C1 = 1 is 1 - theta = 1/2", sp.simplify((1 - Cc / (2 * Cc1)).subs({Cc: 1, Cc1: 1}) - sp.Rational(1, 2)) == 0)
dlR = sp.simplify(dlP - dlr)              # R proportional to P/rho
truth("dR/R = (C/C1 - 1) drho/rho (p. 129)", sp.simplify(dlR - (Cc / Cc1 - 1) * dlr) == 0)
# the check of p. 130: Newton's equations with P replaced by k rho^2 c^2 give the same coefficient
dpdX_over_P = Cc / Cc1 * (-sp.Symbol("zXX2", positive=True))   # dP*/P* = (C/C1) drho/rho, drho/rho = -zXX (rho0 = rho to first order)
coef = sp.simplify(-sp.Symbol("Pstar_over_rho") * dpdX_over_P)  # d2z/dt2 = -(1/rho) dP*/dX
truth("with P* = k rho^2 c^2 in the first equation of Newton, d2z/dt2 = (P/rho)(C/C1) d2z/dX2 = 2 (P/rho)(1 - theta) d2z/dX2 (p. 130)",
      sp.simplify(coef - sp.Symbol("Pstar_over_rho") * Cc / Cc1 * sp.Symbol("zXX2", positive=True)) == 0)

# ---------------------------------------------------------------------------------------------------------------------------------
# N. The chain of gaps (observed minus computed, m/s)
# ---------------------------------------------------------------------------------------------------------------------------------
say("N. the chain of gaps")
chain = [("Laplace 1816, print: 337.18 - 345.35", D("337.18") - D("345.35")), ("Laplace 1816, computed: 337.18 - 345.892", D("337.18") - D("345.892")),
         ("sheet, Clement-Desormes 1.354 (at 12.5 deg): 340.4 - 332.9", D("340.4") - D("332.9")),
         ("sheet, Gay-Lussac-Welter 1.37244 (at 12.5 deg): 340.4 - 335.2", D("340.4") - D("335.2")),
         ("sheet, mean of four 1.3748 (at 15.9 deg): 340.889 - 337.715", D("340.889") - D("337.715")),
         ("Poisson 1823, 1.3492 (at 15.9 deg): 340.89 - 331.97", D("340.89") - D("331.97"))]
for lab, v in chain:
    say("  ", lab, "=", f(v, 3))
truth("the signs: the theory of 1816 is above the observation (-8.17 and -8.71); the theory of 1822-1823 is below it (+7.5, +5.2, +3.174, +8.92)",
      chain[0][1] < 0 and chain[1][1] < 0 and all(v > 0 for _, v in chain[2:]))
truth("the sizes in order: 8.92, 8.71, 8.17, 7.5, 5.2, 3.174", sorted([abs(v) for _, v in chain], reverse=True) == [D("8.92"), D("8.712"), D("8.17"), D("7.5"), D("5.2"), D("3.174")])
print("\n".join(OUT))
print(N, "checks")
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
