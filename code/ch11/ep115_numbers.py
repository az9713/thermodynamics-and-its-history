"""Chapter 11, episode 11.5 (Laplace, 25 Nov. and 23 Dec. 1816, Annales de chimie et de physique 3, pp. 162-166 and 238-241):
every number printed in ch11/ep115.md.
Run from ROOT:   python -X utf8 -I code/ch11/ep115_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. Flags H (inside the half-unit of the print), U (inside one unit), D (inside the data
bound of the printed inputs, every input at its half-unit over all corners); none of the three = a real difference. A range over a
premise is a SENSITIVITY, never a bound. Page images read in this stage: Annales 3 leaves 166-170 (pp. 162-166) and 242-245 (pp. 238-241) of
the Wellcome copy s3id13207680 (title leaf: imprint 1830, a later issue of tome 3); Journal de physique 89 p. 429 (leaf = page + 10).
Sections: A dates; B the numbers of p. 240; C the data of La Roche et Berard; D 1.4254; E percent; F one third; G water and brass;
H Layer 2 (11.208) and the reconstruction of statement 2; I handed on."""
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
    if isinstance(got, (tuple, list)):
        tols = tol if isinstance(tol, (tuple, list)) else [tol] * len(want)
        truth(label, len(got) == len(want) and all(abs(F(a) - F(b)) <= F(t) for a, b, t in zip(got, want, tols)))
    else:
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
    """printed: the print (string). ins: printed input strings (half-unit from their digits) or (value, half-width) tuples (a definition or
    a printed fraction, half-width given). Returns (computed, lo, hi); asserts the flags H, U, D against `want`."""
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


# ---------------------------------------------------------------------------------------------------------------------------------
# A. Dates and ages
# ---------------------------------------------------------------------------------------------------------------------------------
def ymd(born, on):
    """completed years, months, days from `born` to `on` (day-of-month rule, as in units.py)."""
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


say("A. dates")
d_note, d_read, d_plana = date(1816, 11, 25), date(1816, 12, 23), date(1816, 10, 29)
truth("25 Nov 1816 is a Monday", wd(1816, 11, 25) == "Monday")
truth("23 Dec 1816 is a Monday", wd(1816, 12, 23) == "Monday")
truth("29 Oct 1816 is a Tuesday", wd(1816, 10, 29) == "Tuesday")
chk("29 Oct to 25 Nov 1816 = 27 days", (d_note - d_plana).days, 27)
chk("25 Nov to 23 Dec 1816 = 28 days", (d_read - d_note).days, 28)
chk("31 Jan 1813 to 25 Nov 1816 = 1394 days", (d_note - date(1813, 1, 31)).days, 1394)
lap = date(1749, 3, 23)
truth("Laplace on 23 Dec 1816 = 67 y 9 m 0 d", ymd(lap, d_read) == (67, 9, 0))
truth("Laplace on 25 Nov 1816 = 67 y 8 m 2 d", ymd(lap, d_note) == (67, 8, 2))
# Laplace's offices (paragraph "Laplace's offices in these years"; days from a web page and from dictionary extracts, type H)
d_int1, d_int2 = date(1799, 11, 12), date(1799, 12, 25)
truth("12 Nov 1799 is a Tuesday", wd(1799, 11, 12) == "Tuesday")
truth("25 Dec 1799 is a Wednesday", wd(1799, 12, 25) == "Wednesday")
chk("12 Nov to 25 Dec 1799 = 43 days", (d_int2 - d_int1).days, 43)
truth("4 June 1814 is a Saturday", wd(1814, 6, 4) == "Saturday")
truth("21 Mar 1816 is a Thursday", wd(1816, 3, 21) == "Thursday")
truth("11 Apr 1816 is a Thursday", wd(1816, 4, 11) == "Thursday")
truth("12 Nov 1799 to 11 Apr 1816 = 16 y 4 m 30 d", ymd(d_int1, date(1816, 4, 11)) == (16, 4, 30))
say("  Laplace (born 23 Mar 1749, later source) on 25 Nov 1816:", ymd(lap, d_note), "; on 23 Dec 1816:", ymd(lap, d_read))
say("  25 Nov 1816 =", wd(1816, 11, 25), "; 23 Dec 1816 =", wd(1816, 12, 23), "; days between", (d_read - d_note).days)

# ---------------------------------------------------------------------------------------------------------------------------------
# B. The numbers of p. 240 (Annales 3, leaf 244 of the Wellcome copy): 282.42, 3/2, 345.35, 337.18
# ---------------------------------------------------------------------------------------------------------------------------------
say("B. the numbers of p. 240")
r15 = math.sqrt(1.5)
say("  sqrt(3/2) =", f(r15, 6))
c345, lo, hi = prec_all("282.42 x sqrt(3/2)", "345.35", lambda a, b: a * b, ["282.42", (F(r15), 0)], "")
say("  computed - print =", f(c345 - D("345.35"), 4), "(a real difference: outside the data bound", f(lo, 3), "to", f(hi, 3), ")")
truth("difference computed - print is 0.542 to 0.543", F("0.5420") < c345 - D("345.35") < F("0.5430"))
say("  the ratio the print implies: 345.35 / 282.42 =", f(D("345.35") / D("282.42"), 5), "; its square =", f((D("345.35") / D("282.42")) ** 2, 4), "(not 1.5)")
truth("print implies a square 1.4953", abs((D("345.35") / D("282.42")) ** 2 - F("1.4953")) < F("0.0001"))
g_print = D("345.35") - D("337.18")
g_comp = c345 - D("337.18")
chk("gap on the print 8.17", g_print, F("8.17"))
chk("gap on the computed value 8.7125 (frame: 8.7124)", g_comp, F("8.7125"), F("0.0002"))
say("  gap on the print", f(g_print, 2), "=", f(g_print / D("337.18") * 100, 3), "per cent of 337.18;",
    "gap on the computed value", f(g_comp, 4), "=", f(g_comp / D("337.18") * 100, 3), "per cent")
truth("sqrt(36/24) = sqrt(3/2)", F(36, 24) == F(3, 2))
# the factor behind the printed 345.35 (comparison by this book)
lo_q = ((D("345.35") - F(1, 200)) / (D("282.42") + F(1, 200))) ** 2
hi_q = ((D("345.35") + F(1, 200)) / (D("282.42") - F(1, 200))) ** 2
sec_pair = (F("1.0058") / F("0.7405") - 1) / (D("1.2396") - 1)
say("  (345.35/282.42)^2 at the half-units of the two printed numbers:", f(lo_q, 5), "to", f(hi_q, 5), "; secant of the ep114 pair", f(sec_pair, 5), "; with the rounded 1.3583:", f((D("1.3583") - 1) / (D("1.2396") - 1), 5))
truth("the secant of the ep114 pair (1.0058/0.7405, 1.2396) lies inside the bound of the square of 345.35/282.42 (D)", lo_q <= sec_pair <= hi_q)
truth("the rounded pair 1.3583, 1.2396 lies outside that bound", not (lo_q <= (D("1.3583") - 1) / (D("1.2396") - 1) <= hi_q))
say("  width of that bound", f(hi_q - lo_q, 5), "against the distance of 1.5 from the secant", f(F(3, 2) - sec_pair, 5), "; ratio", f((hi_q - lo_q) / (F(3, 2) - sec_pair), 3))
truth("sqrt(1.49529) x 282.42 = 345.35 (H)", abs(F(math.sqrt(float(sec_pair))) * D("282.42") - D("345.35")) <= F(1, 200))

# ---------------------------------------------------------------------------------------------------------------------------------
# C. The data of "La Roche et Berard" (p. 240) and the secant
# ---------------------------------------------------------------------------------------------------------------------------------
say("C. the data of La Roche et Berard")
sec = (D("1.36") - 1) / (D("1.24") - 1)
chk("(1.36 - 1)/(1.24 - 1) = 3/2", sec, F(3, 2))
lo_s = (D("1.36") - 1 - F(1, 200)) / (D("1.24") - 1 + F(1, 200))
hi_s = (D("1.36") - 1 + F(1, 200)) / (D("1.24") - 1 - F(1, 200))
say("  secant ratio with 1.36 and 1.24 at their half-units:", f(lo_s, 4), "to", f(hi_s, 4))
truth("bound 1.449 to 1.553", abs(lo_s - F("1.449")) < F("0.0005") and abs(hi_s - F("1.553")) < F("0.0005"))
truth("3/2 inside the bound (D)", lo_s <= F(3, 2) <= hi_s)
truth("1.4254 is OUTSIDE the secant bound of the printed pair (1.449 to 1.553)", not (lo_s <= F("1.4254") <= hi_s))
rp, qh = F("1.0058") / F("0.7405"), F("1.2396")
say("  the pair of ep114: pressure ratio", f(rp, 6), "heat ratio", f(qh, 4), "secant", f((rp - 1) / (qh - 1), 4))
truth("pair secant 1.4953 (+-0.0002)", abs((rp - 1) / (qh - 1) - F("1.4953")) < F("0.0002"))
say("  the 36 hundredths: 0.3583 rounds to 0.36 (D)")
truth("0.3583 rounds to 0.36 and 0.2396 to 0.24", round(0.3583, 2) == 0.36 and round(0.2396, 2) == 0.24)
truth("the data of p. 240: fall about 80 degrees, heat 1.24, so 24 hundredths", D("1.24") - 1 == F(24, 100))

# ---------------------------------------------------------------------------------------------------------------------------------
# D. The ratio that the observed speed needs (p. 241)
# ---------------------------------------------------------------------------------------------------------------------------------
say("D. 1.4254")
prec_all("(337.18/282.42)^2", "1.4254", lambda a, b: (a / b) ** 2, ["337.18", "282.42"], "HD")
prec_all("282.42 x sqrt(1.4254)", "337.18", lambda a, k: F(math.sqrt(float(k))) * a, ["282.42", "1.4254"], "HD")

# ---------------------------------------------------------------------------------------------------------------------------------
# E. Percent corrections and "un sixieme"
# ---------------------------------------------------------------------------------------------------------------------------------
say("E. percent")
for lab, k, want in [("3/2", F(3, 2), "22.47"), ("1.4254", D("1.4254"), "19.39"), ("1.354", D("1.354"), "16.36"),
                     ("1.37244", D("1.37244"), "17.15"), ("1.3748", D("1.3748"), "17.25")]:
    pc = (math.sqrt(float(k)) - 1) * 100
    say("  sqrt(%s) - 1 = %.2f per cent" % (lab, pc))
    truth("percent " + lab, abs(pc - float(want)) < 0.006)
a = (D("337.18") - D("282.42")) / D("337.18")
b = D("337.18") / D("282.42") - 1
say("  'plus petite d'environ un sixieme' (p. 238): Newton is", f(a * 100, 2), "per cent below the observed value; the observed value is", f(b * 100, 2), "per cent above Newton")
truth("a sixth is 16.67; 16.24 and 19.39 are the two readings", abs(float(a) * 100 - 16.24) < 0.01 and abs(float(b) * 100 - 19.39) < 0.01)
say("  a sixth = 16.67 per cent; distance of 16.24:", "%.2f" % (100 / 6 - float(a) * 100), "; distance of 19.39:", "%.2f" % (float(b) * 100 - 100 / 6))
truth("distances 0.43 and 2.72 points", abs(100 / 6 - float(a) * 100 - 0.43) < 0.005 and abs(float(b) * 100 - 100 / 6 - 2.72) < 0.005)
gap_nv = D("337.18") - D("282.42")
say("  Newton to observed", f(gap_nv, 2), "; over 8.17:", f(gap_nv / D("8.17"), 3), "; over 8.7124:", f(gap_nv / F("8.7124"), 3))
truth("54.76 is 6.70 times 8.17 and 6.29 times 8.7124", gap_nv == D("54.76") and abs(float(gap_nv / D("8.17")) - 6.70) < 0.005 and abs(float(gap_nv / F("8.7124")) - 6.29) < 0.005)
marg = (D("1.3583") - 1) / (D("1.2396") - 1) - hi_q
say("  the secant of the rounded pair minus the upper end of the range:", f(marg, 6))
truth("rounded-pair secant is 0.00001 above the range (0.000005 to 0.000015)", F("0.000005") < marg < F("0.000015"))
truth("2673.7 / 2642.8 = 1.2 per cent higher", abs((2673.7 / 2642.8 - 1) * 100 - 1.17) < 0.01)
truth("42.5/3 - 14.5 = -0.33", abs(float(D("42.5") / 3 - D("14.5")) + 0.3333) < 0.0001)

# ---------------------------------------------------------------------------------------------------------------------------------
# F. One third (p. 241) and Layer 1 of the heat
# ---------------------------------------------------------------------------------------------------------------------------------
say("F. one third")
cp, cv = sp.symbols("c_p c_V", positive=True)
dT = sp.symbols("DeltaT", positive=True)
heat_in = cp * dT                  # heat taken at constant pressure for a rise DeltaT
used_for_T = cv * dT               # the part that raises the temperature (heat at constant volume)
latent = sp.simplify(heat_in - used_for_T)
frac = sp.simplify(latent / heat_in)
truth("latent fraction = 1 - c_V/c_p", sp.simplify(frac - (1 - cv / cp)) == 0)
k = sp.symbols("k", positive=True)
truth("with c_p/c_V = k the fraction is (k - 1)/k", sp.simplify(frac.subs(cp, k * cv) - (k - 1) / k) == 0)
chk("k = 3/2 gives 1/3", (F(3, 2) - 1) / F(3, 2), F(1, 3))
say("  k = 1.4254 would give", f((D("1.4254") - 1) / D("1.4254"), 4), "(sensitivity)")

# ---------------------------------------------------------------------------------------------------------------------------------
# G. Water (pp. 165-166 and p. 241) and brass (p. 165)
# ---------------------------------------------------------------------------------------------------------------------------------
say("G. water and brass")
g = D("9.8088")
chk("42.5 / 3 = 14.1667 (print 14.5: real difference)", D("42.5") / 3, F("14.1667"), F("0.0001"))
truth("14.5 is not 42.5/3 within a half-unit", abs(D("42.5") / 3 - D("14.5")) > hw("14.5"))
truth("43.5 / 3 = 14.5 (this book's observation only)", D("43.5") / 3 == D("14.5"))
prec_all("14.5 / 10.325 (millionths)", "1.4044", lambda a, b: a / b, ["14.5", "10.325"], "HD")
sh = F(14500, 10325 * 10 ** 6)          # shortening per metre, from the printed 14.5 millionths
v_w = math.sqrt(float(g / sh))
say("  speed in rain water from 14.5:", f(v_w, 2), "(print 2642.8);  from 42.5/3 =", f(math.sqrt(float(g / (D('42.5') / 3 / D('10.325') / 10 ** 6))), 1), "(sensitivity)")
truth("rain water 2642.8", abs(v_w - 2642.8) < 0.05)
truth("rain water with 42.5/3 is 2673.7", abs(math.sqrt(float(g / (D("42.5") / 3 / D("10.325") / 10 ** 6))) - 2673.7) < 0.1)
truth("print 0.0000014044 gives 2642.8 as well", abs(math.sqrt(float(g / D("0.0000014044"))) - 2642.8) < 0.05)
truth("rain water / sqrt(3) = 1525.8", abs(v_w / math.sqrt(3) - 1525.8) < 0.05)
truth("1525.8 / 337.18 = 4.525", abs(1525.8 / 337.18 - 4.525) < 0.001)
truth("2642.8 / 337.18 = 7.84 ('a peu pres huit fois')", abs(2642.8 / 337.18 - 7.838) < 0.005)
sea_col = D("10.325") / D("1.028")
sea_sh = D("37.5") / 3 / 10 ** 6 / sea_col
v_s = math.sqrt(float(g / sea_sh))
truth("sea water 2807.4", abs(v_s - 2807.4) < 0.05)
truth("sea water: the print divides the rounded 2807.4: 2807.4/sqrt(3) = 1620.9", abs(2807.4 / math.sqrt(3) - 1620.9) < 0.05)
say("  sea water", f(v_s, 2), "and", f(v_s / math.sqrt(3), 2))
# brass: p. 165
v_b = math.sqrt(float(g / D("0.00000077379")))
say("  brass from 0.00000077379:", f(v_b, 2), "(print 3560.4); Chladni 3596.58 / 3560.4 =", f(D("3596.58") / D("3560.4"), 5))
truth("brass 3560.4", abs(v_b - 3560.4) < 0.05)
truth("Chladni / Laplace = 1.0102 ('environ un centieme')", abs(float(D("3596.58") / D("3560.4")) - 1.01016) < 0.00002)

# ---------------------------------------------------------------------------------------------------------------------------------
# H. Layer 2: (11.208) and the reconstruction of statement 2 (this book)
# ---------------------------------------------------------------------------------------------------------------------------------
say("H. Layer 2")
p_, rho, K, kk, m_ = sp.symbols("p rho K k m", positive=True)
pp = K * rho ** kk
dp = sp.diff(pp, rho)
truth("(11.208) dp/drho = k p/rho", sp.simplify(dp - kk * pp / rho) == 0)
truth("(11.208) v^2 = k v_N^2 with v_N^2 = p/rho", sp.simplify(dp / (pp / rho) - kk) == 0)

# reconstruction: heat content U = f(p) V, constant in a vibration; rho = m / V
fp = sp.Function("f")
U = sp.symbols("U", positive=True)
V = U / fp(p_)                                  # volume along U = f(p) V = const
rho_p = m_ / V
dpdrho = 1 / sp.diff(rho_p, p_)
v2 = sp.simplify(dpdrho)
vN2 = p_ / rho_p
kf = sp.simplify(v2 / vN2)
truth("k = f / (p f') in the model U = f(p) V", sp.simplify(kf - fp(p_) / (p_ * sp.diff(fp(p_), p_))) == 0)
a_ = sp.symbols("a", positive=True)
kpow = sp.simplify(kf.subs(fp(p_), p_ ** a_).doit())
truth("power law f = p^a gives k = 1/a", sp.simplify(kpow - 1 / a_) == 0)
kid = sp.simplify(kf.subs(fp(p_), p_).doit())
truth("f proportional to p (U a function of T alone for an ideal gas) gives k = 1", kid == 1)
# the two heats of the model: c_p = dU/dT at constant p, c_V = dU/dT at constant V (ideal gas: V = m R T / p)
R_, T_ = sp.symbols("R T", positive=True)
Vc = sp.symbols("V_c", positive=True)
cp_gen = sp.diff(fp(p_) * (m_ * R_ * T_ / p_), T_)
cV_gen = sp.diff(fp(m_ * R_ * T_ / Vc) * Vc, T_).subs(Vc, m_ * R_ * T_ / p_).doit()
truth("generic f: c_p / c_V = f/(p f')", sp.simplify((cp_gen / cV_gen) - fp(p_) / (p_ * sp.diff(fp(p_), p_))) == 0)
for lab, ff in [("p**a", p_ ** a_), ("exp(a p)", sp.exp(a_ * p_))]:
    cpx = sp.diff(ff * (m_ * R_ * T_ / p_), T_)
    cVx = sp.diff(ff.subs(p_, m_ * R_ * T_ / Vc) * Vc, T_).subs(Vc, m_ * R_ * T_ / p_)
    kx = sp.simplify(ff / (p_ * sp.diff(ff, p_)))
    truth("f = %s: c_p/c_V equals k = f/(p f')" % lab, sp.simplify(cpx / cVx - kx) == 0)
    say("  f =", lab, ": k =", kx)
# statement 2: equal volumes V0 at pressures p1, p2 cooled to the same lower temperature at constant pressure:
# Q(p) = f(p) (V0 - V0 t) with t = T_low / T, the same factor for both; Q2/Q1 = f(p2)/f(p1)
p1, p2, f1, f2 = sp.symbols("p1 p2 f1 f2", positive=True)
sec_ratio = sp.simplify(((p2 - p1) / p1) / ((f2 - f1) / f1))
say("  statement 2 in symbols: (Dp/p1)/(Df/f1) =", sec_ratio)
# power law, the pair (1.36, 1.24) and the pair (1.3583, 1.2396)
for lab, r_, q_ in [("1.36, 1.24", D("1.36"), D("1.24")), ("1.3583, 1.2396", D("1.3583"), D("1.2396")),
                    ("1.358271 (1.0058/0.7405), 1.2396", F("1.0058") / F("0.7405"), D("1.2396"))]:
    secv = (float(r_) - 1) / (float(q_) - 1)
    logv = math.log(float(r_)) / math.log(float(q_))
    say("  pair", lab, ": secant", "%.4f" % secv, "; log form (power-law f)", "%.4f" % logv)
truth("log form of 1.36, 1.24 is 1.4294", abs(math.log(1.36) / math.log(1.24) - 1.4294) < 0.0001)
logpair = math.log(float(F("1.0058") / F("0.7405"))) / math.log(1.2396)
truth("log form of the ep114 pair is within 0.002 of 1.4254", abs(logpair - 1.4254) < 0.002)
say("  log form of the ep114 pair", "%.4f" % logpair, "against 1.4254 from the speeds: difference", "%.4f" % (logpair - 1.4254))
hi_l = math.log(1.3583 + 0.00005) / math.log(1.2396 - 0.00005)
lo_l = math.log(1.3583 - 0.00005) / math.log(1.2396 + 0.00005)
say("  that log form at the half-unit of its two inputs:", "%.4f" % lo_l, "to", "%.4f" % hi_l)
truth("1.4254 lies inside that log-form bound (1.4253 to 1.4262)", lo_l <= 1.4254 <= hi_l)
truth("the data of 1.2396 are a mean of 1.2127 and 1.2665 (ep114): spread +-0.0269, a premise range", abs((1.2127 + 1.2665) / 2 - 1.2396) < 5e-5)
sens = [math.log(float(F("1.0058") / F("0.7405"))) / math.log(q) for q in (1.2127, 1.2396, 1.2665)]
say("  SENSITIVITY (not a bound): the log form with the heat ratio 1.2127, 1.2396, 1.2665:", ["%.3f" % s for s in sens])

# the table of p. 429 of the Journal de physique 89 (read in 11.6): C&D's own column
cd = (F("1.0058") / F("0.7580") - 1) / (D("1.2150") - 1)
say("  p. 429 baseline 0.7580 m: 1.0058/0.7580 =", f(F("1.0058") / F("0.7580"), 4), "; secant with the C&D value 1.2150:", f(cd, 3), "(this book; ep116)")

# ---------------------------------------------------------------------------------------------------------------------------------
# I. Numbers 11.6 takes
# ---------------------------------------------------------------------------------------------------------------------------------
say("I. handed on: 3/2 and 1.4254 (11.5); the request of p. 241 is for a direct experiment")
truth("1.4254 and 1.5 differ by 0.0746", abs(F(3, 2) - D("1.4254") - F("0.0746")) == 0)
truth("sensitivity span 1.588 - 1.296 = 0.292", abs(sens[0] - sens[2] - 0.292) < 0.001)
truth("secant 1.4953 is 4.9 per cent above the log form 1.4256", abs((float((rp - 1) / (qh - 1)) / logpair - 1) * 100 - 4.9) < 0.05)
truth("log form of (1.36, 1.24): secant 1.5000 and log 1.4294", abs((1.36 - 1) / (1.24 - 1) - 1.5) < 1e-12 and abs(math.log(1.36) / math.log(1.24) - 1.4294) < 0.0001)

kobs = (D("337.18") / D("282.42")) ** 2
say("  k_obs = (337.18/282.42)^2 =", f(kobs, 6), "; 42.5/3 =", f(D("42.5") / 3, 4), "; 14.5 - 42.5/3 =", f(D("14.5") - D("42.5") / 3, 4))
truth("k_obs = 1.425387 (item (11.203))", abs(float(kobs) - 1.425387) < 5e-7)
truth("42.5/3 = 14.17 and the gap to the printed 14.5 is 0.33 (item (11.207))", abs(float(D("42.5") / 3) - 14.17) < 0.005 and abs(float(D("14.5") - D("42.5") / 3) - 0.33) < 0.005)
say("  numbers quoted from the prints without a calculation: 0.65 and 0.53 (Lavoisier and Laplace, as Laplace uses them), 0.76 m (Canton, p. 165)")
print("\n".join(OUT))
print(N, "checks")
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
