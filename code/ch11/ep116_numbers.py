"""Chapter 11, episode 11.6 (Clement and Desormes, memoir of 1812, Journal de physique 89, Nov. 1819, pp. 321-346 and 428-429):
every number printed in ch11/ep116.md.
Run from ROOT:   python -X utf8 -I code/ch11/ep116_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. Flags H, U, D as in ep114_numbers.py. A range over a premise is a SENSITIVITY.
Page images read in this stage: Journal de physique 89, leaves 330-357 (pp. 320-347; leaf = page + 10, tested on leaf 330 = p. 320) and
leaves 438-441 (pp. 428-431). The authors are printed 'Desormes et Clement' on the title (p. 428) and in the table of p. 429.
Sections: A dates and ages; B the first epoch (p. 331); C the second epoch (p. 332); D the excess temperature; E the 75 and the 99;
F the loss correction and the carbonic acid (p. 333); G the heat of space (p. 334); H the capacity of space (pp. 341-343);
I the absolute zero (pp. 343-346); J Laplace's calculation, three forms and the energy balance; K the table of p. 429; L the resume against the table; M further checks; N the conversion to k; O the differences quoted in the text."""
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


say("A. dates and ages")
des, cle = date(1777, 6, 3), date(1779, 1, 12)
sep12, nov19 = date(1812, 9, 1), date(1819, 11, 1)
truth("Desormes on 1 Sep 1812 = 35 y 2 m 29 d", ymd(des, sep12) == (35, 2, 29))
truth("Clement on 1 Sep 1812 = 33 y 7 m 20 d", ymd(cle, sep12) == (33, 7, 20))
truth("1 Nov 1819 is a Monday", wd(1819, 11, 1) == "Monday")
truth("1 Sep 1812 to 1 Nov 1819 = 7 y 2 m 0 d", ymd(sep12, nov19) == (7, 2, 0))
say("  1 Sep 1812 is a", wd(1812, 9, 1), "; 1 Nov 1819 is a", wd(1819, 11, 1), "; days between", (nov19 - sep12).days)
truth("Desormes is 1 y 7 m 9 d older than Clement (3 Jun 1777, 12 Jan 1779)", ymd(des, cle) == (1, 7, 9))
apr23 = date(1823, 4, 1)
truth("1 Apr 1823 is a Tuesday; 1 Nov 1819 to 1 Apr 1823 = 1247 days = 3 y 5 m 0 d", wd(1823, 4, 1) == "Tuesday" and (apr23 - nov19).days == 1247 and ymd(nov19, apr23) == (3, 5, 0))
say("  1 Apr 1823 is a", wd(1823, 4, 1), "; 1 Nov 1819 to 1 Apr 1823 =", (apr23 - nov19).days, "days; 1 Sep 1812 to 1 Apr 1823 =", (apr23 - sep12).days, "days")
truth("23 Dec 1816 is 1574 days after 1 Sep 1812 and 1043 days before 1 Nov 1819", (date(1816, 12, 23) - sep12).days == 1574 and (nov19 - date(1816, 12, 23)).days == 1043)
say("  the step back: 23 Dec 1816 (11.5) to 1 Sep 1812 =", (date(1816, 12, 23) - sep12).days, "days; 23 Dec 1816 to 1 Nov 1819 =", (nov19 - date(1816, 12, 23)).days, "days")

# ---------------------------------------------------------------------------------------------------------------------------------
# B. First epoch (p. 331) and C. second epoch (p. 332)
# ---------------------------------------------------------------------------------------------------------------------------------
say("B. first epoch (p. 331)")
P0, d1, d2, Vb = D("766.5"), D("13.81"), D("3.611"), D("28.40")
chk("766.5 - 13.81 = 752.69 (print 752,69)", P0 - d1, D("752.69"))
prec_all("V1 = 28.40 x 752.69 / 766.5, the print in the text", "27.888", lambda V, p, a: V * (p - a) / p, ["28.40", "766.5", "13.81"], "HD")
prec_all("V1, the print in the subtraction (27,880)", "27.880", lambda V, p, a: V * (p - a) / p, ["28.40", "766.5", "13.81"], "")
prec_all("vacuum 28.4 - V1 (print 0,52)", "0.52", lambda V, p, a: V - V * (p - a) / p, ["28.40", "766.5", "13.81"], "U")
chk("the print's own subtraction 28.4 - 27.880 = 0.52", D("28.4") - D("27.880"), D("0.52"))
say("  the print has 27,888 and 27,880 in the same passage; 28.4 - 27.888 =", f(D("28.4") - D("27.888"), 3))
say("C. second epoch (p. 332)")
prec_all("P2 = 766.5 - 3.611 (print 762,88)", "762.88", lambda p, a: p - a, ["766.5", "3.611"], "UD")
prec_all("V2 = 28.40 x P2 / 766.5 (print 28,26)", "28.26", lambda V, p, a: V * (p - a) / p, ["28.40", "766.5", "3.611"], "U")
prec_all("air entered = V (d1 - d2)/P0 (print 0,377)", "0.377", lambda V, p, a, b: V * (a - b) / p, ["28.40", "766.5", "13.81", "3.611"], "U")
x_in = Vb * (d1 - d2) / P0
say("  air entered, unrounded:", f(x_in, 5), "; from the printed 28.26 - 27.888 =", f(D("28.26") - D("27.888"), 3))

# ---------------------------------------------------------------------------------------------------------------------------------
# D. The excess temperature (p. 332, item 5)
# ---------------------------------------------------------------------------------------------------------------------------------
say("D. the excess temperature")
prec_all("delta = (266.67 + 12.5) x 3.611 / 762.889", "1.3212", lambda a, b, e, p: (a + b) * e / (p - e), ["266.67", "12.5", "3.611", "766.5"], "D")
TT, PP2 = sp.symbols("T P2", positive=True)
Ph, Th, dd = sp.symbols("P_hot T_hot delta", positive=True)
# constant volume: P_hot / P2 = T_hot / T with T_hot = T + delta ; the excess is T (P_hot - P2)/P2
sol = sp.solve(sp.Eq(Ph / PP2, (TT + dd) / TT), dd)[0]
truth("constant-volume cooling gives delta = T (P_hot - P2)/P2", sp.simplify(sol - TT * (Ph - PP2) / PP2) == 0)
say("  P_hot = 766.5 (the pressure at the closing of the stopcock), P2 = 762.889, difference", f(d2, 3), "= the depression read after the cooling")

# ---------------------------------------------------------------------------------------------------------------------------------
# E. The 75 and the 99 (p. 332, item 6)
# ---------------------------------------------------------------------------------------------------------------------------------
say("E. the 75 and the 99")
prec_all("75 = 28.40 / 0.377", "75", lambda V, e: V / e, ["28.40", "0.377"], "H")
prec_all("99 = 1.3212 x 75", "99", lambda a, n: a * n, ["1.3212", (75, 0)], "H")
prec_all("99 = 1.3212 x 28.40 / 0.377", "99", lambda a, V, e: a * V / e, ["1.3212", "28.40", "0.377"], "U")
dl = (D("266.67") + D("12.5")) * d2 / (P0 - d2)
say("  with the coefficient printed on p. 345, 266.66: delta =", f((D("266.66") + D("12.5")) * d2 / (P0 - d2), 5))
truth("with 266.66 delta is 1.3213", abs(float((D("266.66") + D("12.5")) * d2 / (P0 - d2)) - 1.3213) < 0.0001)
v_air = Vb
say("  heat of V litres of vacuum = V delta / v in degrees of an equal volume of air: V/v =", f(Vb / D("0.377"), 3), "; 75 x 1.3212 =", f(75 * D("1.3212"), 3))
say("  unrounded: delta", f(dl, 5), "x 28.40 / (V (d1 - d2)/P0 =", f(x_in, 5), ") =", f(dl * Vb / x_in, 2))
truth("the 99 is a quantity of heat in degrees of air: 75 volumes x 1.3212 degrees", abs(float(D('1.3212') * 75) - 99.09) < 0.005)

# ---------------------------------------------------------------------------------------------------------------------------------
# F. The loss correction and the carbonic acid (p. 333) and G. the mean (p. 334)
# ---------------------------------------------------------------------------------------------------------------------------------
say("F. loss and carbonic acid")
prec_all("99 + 99/8 (print 110,4)", "110.4", lambda a: a + a / 8, ["99"], "")
say("  110.4 needs a base of", f(D("110.4") * 8 / 9, 3), "= 110.4 x 8/9, outside 99 +- 0.5")
truth("110.4 x 8/9 = 98.13", abs(float(D("110.4") * 8 / 9) - 98.133) < 0.001)
prec_all("77.50 + 77.50/2 (print 116,23)", "116.23", lambda a: a + a / 2, ["77.50"], "")
chk("capacities: air is two thirds of carbonic acid, 1000/1500", F(1000, 1500), F(2, 3))
say("G. the mean (p. 334)")
m_print = (D("110.4") + D("116.23")) / 2
m_corr = (D("99") + D("99") / 8 + D("116.25")) / 2
say("  mean of the two printed values 110.4 and 116.23:", f(m_print, 3), "; mean of 111.375 and 116.25:", f(m_corr, 4), "; print 113,62")
truth("113.315 and 113.8125 are both unlike 113.62", abs(m_print - D("113.62")) > F("0.3") and abs(m_corr - D("113.62")) > F("0.19"))
say("  113.62 needs the other value to be", f(2 * D("113.62") - D("116.23"), 2), "(with 116.23) or", f(2 * D("113.62") - D("116.25"), 2), "(with 116.25)")
truth("113.62 rounds to 114", round(113.62) == 114)
say("  Poisson's footnote (p. 334): 1/116 of compression gives 1 degree; the whole volume gives 116 degrees; 113.62/116 =", f(D("113.62") / 116, 4), "; 114/116 =", f(F(114, 116), 4))

# ---------------------------------------------------------------------------------------------------------------------------------
# H. The capacity of space (pp. 341-343)
# ---------------------------------------------------------------------------------------------------------------------------------
say("H. the capacity of space")
prec_all("n = 762/352 - 1 (print 1,164)", "1.164", lambda a, b: a / b - 1, ["762", "352"], "UD")
prec_all("c from (1 x 1000 + 1.164 c)/(1 + 1.164) = 679 (print 403)", "403", lambda C1, n, C: (C1 * (1 + n) - C) / n, ["679", "1.164", "1000"], "HD")
c_prod = D("679") * (1 + D("1.164")) / (D("1000") * D("1.164"))
say("  with the printed signs read as products, 1 x 1000 x 1.164 x c/(1 + 1.164) = 679 gives c =", f(c_prod, 4), "(not 403)")
chk("with products c = 1.26", c_prod, F("1.2624"), F("0.0002"))
say("  the print lists N = 1000 and uses N = 1 in the formula; the sum form needs N = 1")
chk("c at 510 mm and 563 mm as printed: 400 and 417; mean of 403, 400, 417", (F(403) + 400 + 417) / 3, F("406.6667"), F("0.001"))
say("  the print takes 410 (the mean of 403, 400, 417 is 406.67)")
prec_all("152 x 870/1000 (print 132,24)", "132.24", lambda a, c, d: a * c / d, ["152", "870", "1000"], "HD")
chk("132.24 - 102 = 30.24", D("132.24") - 102, D("30.24"))
chk("98 - 18 = 80", 98 - 18, 80)
prec_all("1000 x 30.24 / 80 (print 377)", "377", lambda a, b, c: a * b / c, ["1000", "30.24", "80"], "UD")
say("  the proportion is printed 80 : 30,40 :: 1000 : 377; 30,40 gives", f(D("1000") * D("30.40") / 80, 1), "; 377 needs", f(D("377") * 80 / 1000, 2), "; 30,24 gives 378.0")

# ---------------------------------------------------------------------------------------------------------------------------------
# I. The absolute zero (pp. 343-346)
# ---------------------------------------------------------------------------------------------------------------------------------
say("I. the absolute zero")
prec_all("x = 102 x 80 / 30.24 (print 269,8)", "269.8", lambda a, b, c: a * b / c, ["102", "80", "30.24"], "HD")
chk("269.8 - 18 = 251.8 (print 251,8)", D("269.8") - 18, D("251.8"))
chk("112000/400 = 280", F(112000, 400), 280)
chk("280 - 12.5 = 267.5", F(280) - F("12.5"), F("267.5"))
say("  SENSITIVITY (not a bound): the zero below freezing = e x 1000/400 - 12.5 for six values of the heat of space e (five printed, one computed)")
for e in ("99", "110.4", "111.375", "112", "113.62", "114"):
    say("    e =", e, "-> zero", f(D(e) * F(1000, 400) - F("12.5"), 3))
truth("e = 112 gives 267.5; e = 113.62 gives 271.55; e = 114 gives 272.5", D("112") * F(5, 2) - F("12.5") == F("267.5") and D("113.62") * F(5, 2) - F("12.5") == F("271.55") and D("114") * F(5, 2) - F("12.5") == F("272.5"))
say("  and with the capacity 410 in place of 400: e = 112 gives", f(D("112") * 1000 / 410 - F("12.5"), 2))
chk("1 / 0.00375 = 266.667 (print 266,66)", F(1) / F("0.00375"), F("266.6667"), F("0.0001"))
truth("the second method gives 1/(coefficient): the zero is the reciprocal of the coefficient used", F(1) / (F(1) / F("266.66")) == F("266.66"))
say("  the first method's two numbers differ from 266.66 by", f(F("267.5") - F("266.66"), 2), "(0.31 per cent) and by", f(F("266.66") - F("251.8"), 2), "(for 251.8)")
truth("267.5 against 266.66 is 0.31 per cent", abs(float((F("267.5") - F("266.66")) / F("266.66")) * 100 - 0.315) < 0.005)
truth("the resume 2587.5 is 3.5 per cent above 1000/0.400 = 2500", abs(2587.5 / 2500 - 1.035) < 1e-12)
say("  carbonic acid over air in the resume of p. 346: 3917.5 / 2587.5 =", f(D("3917.5") / D("2587.5"), 4), "(p. 333: 1500 / 1000)")

# ---------------------------------------------------------------------------------------------------------------------------------
# J. Laplace's calculation (1823, p. 125), three forms and the energy balance (Layer 2)
# ---------------------------------------------------------------------------------------------------------------------------------
say("J. the ratio from the two readings")
prec_all("Laplace: 13.81 / (13.81 - 3.611), print 1,354", "1.354", lambda a, b: a / (a - b), ["13.81", "3.611"], "HD")
prec_all("Poisson finite form 1 + d2 (P0 - d1) / ((P2 - P1) P2), print 1,3492", "1.3492",
         lambda p, a, b: 1 + b * (p - a) / (((p - b) - (p - a)) * (p - b)), ["766.5", "13.81", "3.611"], "D")
P1v, P2v = float(P0 - d1), float(P0 - d2)
kl = math.log(float(P0) / P1v) / math.log(P2v / P1v)
say("  log form ln(P0/P1)/ln(P2/P1) =", "%.5f" % kl)
truth("log form 1.3509 or 1.3505 (frame 1.3509; check)", abs(kl - 1.3509) < 0.001)
kL = float(d1 / (d1 - d2))
kP = float(1 + d2 * (P0 - d1) / (((P0 - d2) - (P0 - d1)) * (P0 - d2)))
say("  the three: Laplace %.5f, Poisson %.5f, log %.5f; largest difference %.4f" % (kL, kP, kl, max(kL, kP, kl) - min(kL, kP, kl)))
truth("Laplace minus Poisson is 0.0047", abs(kL - kP - 0.0047) < 0.0002)
# Layer 2 (a): the retained gas compressed reversibly from P1 to P0, then cooled at constant volume to T
k_, T_, P0s, P1s, P2s = sp.symbols("k T P0 P1 P2", positive=True)
Thot = T_ * (P0s / P1s) ** ((k_ - 1) / k_)
P2_rev = P0s * T_ / Thot
kform = sp.log(P0s / P1s) / sp.log(P2s / P1s)
truth("reversible-compression model: P2 = P0 (P1/P0)^((k-1)/k) gives k = ln(P0/P1)/ln(P2/P1)",
      sp.simplify(sp.expand_log(sp.log(P2_rev.subs(k_, kform)) - sp.log(P2s), force=True)) == 0)
# Layer 2 (b): energy balance of filling (this book): uniform final state, ideal gas, constant c_V and c_p = k c_V, no heat through the wall
cV, R_, Vol, Tf = sp.symbols("c_V R V T_f", positive=True)
cP = k_ * cV
m_i = P1s * Vol / (R_ * T_)
M = P0s * Vol / (R_ * Tf)
eq = sp.Eq((M - m_i) * cP * T_ + m_i * cV * T_, M * cV * Tf)
Tfs = sp.solve(eq, Tf)[0]
P2_fill = sp.simplify(P0s * T_ / Tfs)
truth("energy balance: T_f/T = k P0/(P0 + (k-1) P1)", sp.simplify(Tfs / T_ - k_ * P0s / (P0s + (k_ - 1) * P1s)) == 0)
truth("energy balance: P0 - P2 = (k-1)(P0 - P1)/k", sp.simplify((P0s - P2_fill) - (k_ - 1) * (P0s - P1s) / k_) == 0)
d1s, d2s = sp.symbols("Delta1 Delta2", positive=True)
ksol2 = sp.solve(sp.Eq(d2s / d1s, (k_ - 1) / k_), k_)[0]
truth("energy balance: k = Delta1/(Delta1 - Delta2), Laplace's form, exactly", sp.simplify(ksol2 - d1s / (d1s - d2s)) == 0)
say("  (11.265b) and (11.265c) [this book]: in the energy-balance model Laplace's form is exact; the log form is exact for another model (a retained mass compressed reversibly, item (11.265a))")
prec_all("Gay-Lussac and Welter 16.3644 / (16.3644 - 4.4409), print 1,37244 (second-hand)", "1.37244", lambda a, b: a / (a - b), ["16.3644", "4.4409"], "U")
say("  the finite form of Poisson for this pair (1.3666 in the frame) is not reproduced here: the compression geometry of that experiment was not read in this stage")

# ---------------------------------------------------------------------------------------------------------------------------------
# K. The table of p. 429 (as printed) and the number that 11.5 uses
# ---------------------------------------------------------------------------------------------------------------------------------
say("K. the table of p. 429, specific heat of gases at equal volume, 0 to 60 degrees (Delaroche and Berard | Desormes and Clement)")
for lab, a_, b_ in [("air at 1.0058 m", "1.2396", "1.2150"), ("air at 0.7580 m", "1.0000", "1.0000"), ("hydrogen at 0.7580 m", "0.9033", "0.6640"), ("carbonic acid at 0.7580 m", "1.2583", "1.5000")]:
    say("  ", lab, "|", a_, "|", b_)
truth("carbonic acid 1.5000 matches p. 333 (1500 against air 1000)", D("1.5000") == F(1500, 1000))
rr = F("1.0058") / F("0.7580")
say("  1.0058/0.7580 =", f(rr, 4), "; against the pair of ep114 1.0058/0.7405 =", f(F("1.0058") / F("0.7405"), 4), "(the baseline of p. 429 is 0.7580 m, not 0.7405 m)")
truth("0.7580 baseline gives 1.3269", abs(rr - F("1.3269")) < F("0.0001"))
say("  secant rule of Laplace on the Clement-Desormes column as tabulated: (1.0058/0.7580 - 1)/(1.2150 - 1) =", f((rr - 1) / (D("1.2150") - 1), 3), "(this book)")
say("L. the resume of p. 346 against the table of p. 429 (this book)")
sp = D("2587.5")
say("  air at 758 mm in the resume: 2587.5 / 2500 =", f(sp / 2500, 4), "(2500 = 1000 x 1000 / 400; the step is not printed)")
truth("2587.5 is 3.5 per cent above 2500", abs(float(sp / 2500) - 1.035) < 1e-9)
rs = [D("1794") / sp, D("1397.5") / sp, D("1195") / sp]
tb = [D("0.6930"), D("0.5400"), D("0.3680")]
mx = [(1 + (D("0.7580") / q - 1) * D("0.4")) / (D("0.7580") / q) for q in (D("0.3790"), D("0.1890"), D("0.0950"))]
for lab, r_, t_, m_ in zip(("0.3790 m", "0.1890 m", "0.0950 m"), rs, tb, mx):
    say("  air at", lab, ": resume ratio", f(r_, 4), "| table of p. 429", f(t_, 4), "| mixing rule (11.271) with c = 400 and C = 1000:", f(m_, 4))
truth("resume ratios 0.6933, 0.5401, 0.4618", all(abs(float(a) - b_) < 0.00005 for a, b_ in zip(rs, (0.69333, 0.54010, 0.46184))))
truth("table and resume agree to 0.0003 at 0.3790 and 0.1890 and differ by 0.094 at 0.0950", abs(float(rs[0] - tb[0])) < 0.0004 and abs(float(rs[1] - tb[1])) < 0.0004 and abs(float(rs[2] - tb[2]) - 0.0938) < 0.001)
truth("mixing rule gives 0.7000, 0.5496, 0.4752", abs(float(mx[0]) - 0.7) < 1e-9 and abs(float(mx[1]) - 0.5496) < 0.0001 and abs(float(mx[2]) - 0.4752) < 0.0001)
span = 272.5 - 235.0
truth("zero-point sensitivity span 37.5 over six printed values of e; 37.5 / 0.84 = 44.6", abs(span - 37.5) < 1e-9 and abs(span / 0.84 - 44.64) < 0.01)
truth("267.5 against 266.66 is 0.84 = 0.31 per cent", abs(267.5 - 266.66 - 0.84) < 1e-9 and abs((0.84 / 266.66) * 100 - 0.315) < 0.001)
truth("chain of the capacity of space: mean of 403, 400, 417 is 406.67, print 410", abs((403 + 400 + 417) / 3 - 406.6667) < 0.0001)
truth("1000 / 1500 = 2/3 (the two thirds of p. 333)", abs(1000 / 1500 - 2 / 3) < 1e-12)
cN = (679 * (1000 + 1.164) - 1000 * 1000) / 1.164
say("  with N = 1000 in the rule (N C + n c)/(N + n) = C': c =", f(cN, 1))
truth("N = 1000 gives a negative c, not 403", cN < 0 and abs(cN + 275094.5) < 1.0)
say("M. further checks for items (11.264), (11.265) and (11.274)")
rr2 = D("1.0058") / D("0.7580")
sec_db = (rr2 - 1) / (D("1.2396") - 1)
say("  1.0058/0.7580 - 1 =", f(rr2 - 1, 4), "(33 hundredths, against the 36 hundredths of Laplace 1816); secant of the Delaroche-Berard column on the baseline 0.7580:", f(sec_db, 4), "; on the baseline 0.7405 (ep114):", f((D("1.0058") / D("0.7405") - 1) / (D("1.2396") - 1), 4))
truth("secant of the DB column: 1.3644 on 0.7580, 1.4953 on 0.7405", abs(float(sec_db) - 1.3644) < 0.0001 and abs(float((D("1.0058") / D("0.7405") - 1) / (D("1.2396") - 1)) - 1.4953) < 0.0001)
kL = D("13.81") / (D("13.81") - D("3.611"))
kPo = 1 + D("3.611") * (P0 - D("13.81")) / (((P0 - D("3.611")) - (P0 - D("13.81"))) * (P0 - D("3.611")))
say("  Laplace form", f(kL, 5), "Poisson finite form", f(kPo, 5), "difference", f(kL - kPo, 5), "= per cent of Laplace's form", f((kL - kPo) / kL * 100, 3))
truth("spread of the three forms 0.0047 = 0.35 per cent", abs(float(kL - kPo) - 0.0047) < 0.0001 and abs(float((kL - kPo) / kL) * 100 - 0.349) < 0.001)
dl = D("3.611") / (P0 - D("3.611"))
vv = (D("13.81") - D("3.611")) / (P0 - D("3.611"))
say("  identity: 1 + (delta/T)/(v/V2) with delta/T = d2/P2 and v/V2 = (d1 - d2)/P2 equals", f(1 + dl / vv, 5))
truth("1 + (d2/P2)/((d1-d2)/P2) = d1/(d1-d2)", abs(float(1 + dl / vv - kL)) < 1e-12)
say("N. item (11.275) [this book]: the heat of space e read through Laplace's form, k = 1 + e P2 / (T P0)")
Tabs = D("266.67") + D("12.5")
fac = (P0 - D("3.611")) / (Tabs * P0)
say("  P2 / (T P0) =", f(fac, 7))
e_raw = Tabs * D("3.611") / (P0 - D("3.611")) * D("28.40") / (D("28.40") * (D("13.81") - D("3.611")) / P0)
say("  e from the unrounded readings: delta V / v =", f(e_raw, 4), "; k = 1 + e fac =", f(1 + e_raw * fac, 5), "(= Laplace's form 1.35405)")
truth("e = (k - 1) T P0 / P2 for the unrounded readings: 99.31", abs(float(e_raw) - 99.3092) < 0.001 and abs(float(1 + e_raw * fac - kL)) < 1e-12)
for e_ in ("99", "110.4", "111.375", "113.62", "114", "116"):
    say("  e =", e_, "-> k =", f(1 + D(e_) * fac, 4))
truth("conversions 1.3530, 1.3936, 1.3971, 1.4051, 1.4064, 1.4136", [round(float(1 + D(e_) * fac), 4) for e_ in ("99", "110.4", "111.375", "113.62", "114", "116")] == [1.3530, 1.3936, 1.3971, 1.4051, 1.4064, 1.4136])
truth("113.62 / 99.31 = 1.144 (the corrected heat of space over the unrounded raw one)", abs(float(D("113.62") / e_raw) - 1.1441) < 0.0005)

say("O. the differences and sums quoted in the text of the episode (this book)")
truth("p. 346 ratios below the mixing rule by 0.0067, 0.0095, 0.0134; the 0.3680 of p. 429 by 0.107",
      [round(float(m_ - r_), 4) for m_, r_ in zip(mx, rs)] == [0.0067, 0.0095, 0.0134] and abs(float(mx[2] - D("0.3680")) - 0.107) < 0.0005)
truth("baseline difference 1.4953 - 1.3644 = 0.131", abs(1.4953 - 1.3644 - 0.131) < 0.0005)
truth("111.375 - 110.4 = 0.975", D("111.375") - D("110.4") == D("0.975"))
truth("30.40 - 30.24 = 0.16", D("30.40") - D("30.24") == D("0.16"))
truth("77.50 + 77.50/2 = 116.25 and 116.25 - 116.23 = 0.02", D("77.50") + D("77.50") / 2 == D("116.25") and D("116.25") - D("116.23") == D("0.02"))
truth("27.888 - 27.880 = 0.008", D("27.888") - D("27.880") == D("0.008"))
truth("13.81 - 3.611 = 10.199", D("13.81") - D("3.611") == D("10.199"))
truth("266.67 + 12.5 = 279.17", D("266.67") + D("12.5") == D("279.17"))
truth("102 x 80 / 30.24 = 269.84 and 269.84 - 18 = 251.84", abs(float(D("102") * 80 / D("30.24")) - 269.84) < 0.005 and D("269.84") - 18 == D("251.84"))
truth("16.3644 / (16.3644 - 4.4409) = 1.37245", abs(float(D("16.3644") / (D("16.3644") - D("4.4409"))) - 1.37245) < 5e-6)
for lab_, fn_, ins_, lo_, hi_ in [
        ("99 = 1.3212 x 28.40 / 0.377", lambda a, V, e: a * V / e, ["1.3212", "28.40", "0.377"], 99.375, 99.682),
        ("152 x 870/1000", lambda a, c, d: a * c / d, ["152", "870", "1000"], 131.66, 132.82),
        ("102 x 80 / 30.24", lambda a, b, c: a * b / c, ["102", "80", "30.24"], 266.80, 272.90),
        ("c = 679 (2.164) - 1000)/1.164 with n = 762/352 - 1", None, None, 401.75, 404.70)]:
    if fn_ is None:
        continue
    vs_ = [D(x) for x in ins_]
    hs_ = [hw(x) for x in ins_]
    rr_ = [fn_(*[v + s_ * h for v, s_, h in zip(vs_, hs_, signs)]) for signs in itertools.product([-1, 1], repeat=len(vs_))]
    truth("data bound of " + lab_ + " is " + str(lo_) + " to " + str(hi_), abs(float(min(rr_)) - lo_) < 0.006 and abs(float(max(rr_)) - hi_) < 0.006)
say("  numbers quoted from the print without a calculation: 0.014 m, 0.200 m, 0.77 m, 12.50, 249.8, 250.0, 281.3, 269.7, 1697.5")
print("\n".join(OUT))
print(N, "checks")
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
