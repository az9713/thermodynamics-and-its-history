"""Chapter 11, episode 11.7 (the Bureau des longitudes, 21 and 22 June 1822; Arago, Annales de chimie et de physique 20, pp. 210-223;
Laplace's note, ibid. pp. 266-268): every number printed in ch11/ep117.md.
Run from ROOT:   python -X utf8 -I code/ch11/ep117_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. Flags H (inside the half-unit of the print), U (inside one unit), D (inside the data
bound of the printed inputs, every input at its half-unit over all corners); none of the three = a real difference. A range over a
premise is a SENSITIVITY, never a bound. The toise = 1.949036 m is an [assumption] (the record's factor of (11.52)); it is checked only
against the printed pair 173.01 toises = 337.2 m (Arago p. 221). Page images read in this stage: Annales 20 (Wellcome copy s3id13207880;
leaf = page + 4 for pp. 209-214, fold-out leaves 219 and 220, leaf = page + 2 for pp. 219-222 and 266-268).
Row values of the two fold-out tables were read from the images by the writer (see ep117.md item (11.320)).
Sections: A dates and ages; B the measurement; C the rows of the tables; D Arago's error terms; E the reduction to +10 degrees and 1738;
F 22 June and the fraction 1/99; G the reciprocal shots (Layer 1 gap and Layer 2); H Laplace's note: Newton, the factor, the ratio, the gap;
I the ratios of the spread; J the hygrometric term; K Layer 2 of the temperature factor; L handed on."""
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
    """ins: printed input strings (half-unit from their digits) or (value, half-width) tuples. Returns (computed, lo, hi);
    asserts the flags H, U, D against `want`."""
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


TOISE = F("1.949036")   # [assumption] metres per toise, the factor of (11.52)
BETA = F("0.00375")     # Laplace's coefficient, pp. 267 and 123 of the sheet

# ---------------------------------------------------------------------------------------------------------------------------------
# A. Dates and ages
# ---------------------------------------------------------------------------------------------------------------------------------
say("A. dates and ages")
d_mem, d_s1, d_s2, d_inst, d_pres = date(1821, 9, 10), date(1822, 6, 21), date(1822, 6, 22), date(1822, 4, 29), date(1819, 1, 5)
truth("10 Sep 1821 is a Monday", wd(1821, 9, 10) == "Monday")
truth("21 Jun 1822 is a Friday", wd(1822, 6, 21) == "Friday")
truth("22 Jun 1822 is a Saturday", wd(1822, 6, 22) == "Saturday")
truth("29 Apr 1822 is a Monday", wd(1822, 4, 29) == "Monday")
truth("5 Jan 1819 is a Tuesday", wd(1819, 1, 5) == "Tuesday")
chk("10 Sep 1821 to 21 Jun 1822 = 284 days", (d_s1 - d_mem).days, 284)
chk("29 Apr 1822 to 21 Jun 1822 = 53 days", (d_s1 - d_inst).days, 53)
chk("5 Jan 1819 to 21 Jun 1822 = 1263 days", (d_s1 - d_pres).days, 1263)
chk("21 to 22 Jun 1822 = 1 day", (d_s2 - d_s1).days, 1)
truth("Gay-Lussac (6 Sep 1778) on 21 Jun 1822 = 43 y 9 m 15 d", ymd(date(1778, 9, 6), d_s1) == (43, 9, 15))
truth("Welter (3 May 1763) on 22 Jun 1822 = 59 y 1 m 19 d", ymd(date(1763, 5, 3), d_s2) == (59, 1, 19))
say("  days of week:", wd(1821, 9, 10), wd(1822, 4, 29), wd(1822, 6, 21), wd(1822, 6, 22), wd(1819, 1, 5), "; 284, 53, 1263 days")

# ---------------------------------------------------------------------------------------------------------------------------------
# B. The measurement of 21 June (Arago p. 219): 9549.6 toises, 54.6 s
# ---------------------------------------------------------------------------------------------------------------------------------
say("B. the measurement (Arago p. 219)")
dist, tmean = D("9549.6"), D("54.6")
v21, _, _ = prec_all("9549.6 / 54.6 toises per second", "174.90", lambda a, b: a / b, ["9549.6", "54.6"], "HD")
say("  v21 =", f(v21, 4), "toise/s;", f(v21 * TOISE, 3), "m/s with the assumed toise (print 340,889 in the sheet and 340,9 in the note)")
prec_all("174.901 toises in metres (assumption)", "340.889", lambda a: a * TOISE, [(D("174.901"), 0)], "U")
say("  note: 340.889 / 174.901 =", f(D("340.889") / D("174.901"), 6), "m per toise; assumed", f(TOISE, 6))
truth("the toise 1.949036 m reproduces 173.01 toises = 337.2 m (Arago p. 221) inside the half-unit",
      abs(D("173.01") * TOISE - D("337.2")) <= F(1, 20))
say("  173.01 toises =", f(D("173.01") * TOISE, 4), "m (print 337.2)")
truth("174.901 toises is 340.8883 m with the assumed toise; the sheet prints 340.889 (inside one unit, 0.0007 m s-1)",
      abs(D("174.901") * TOISE - D("340.889")) < F(1, 1000))
say("  174.901 x toise =", f(D("174.901") * TOISE, 4), "against 340.889: difference", f(D("174.901") * TOISE - D("340.889"), 4))

# ---------------------------------------------------------------------------------------------------------------------------------
# C. Rows of the two fold-out tables (read from images by the writer)
# ---------------------------------------------------------------------------------------------------------------------------------
say("C. rows of the tables (values read from the fold-out images)")
mont = [D(x) for x in "54.5 54.9 53.9 54.6 54.3 54.5 54.3".split()]
vj = [D(x) for x in "54.8 55.0 54.8 54.7 54.9 54.8 54.8".split()]
pair = [D(x) for x in "54.7 55.0 54.4 54.7 54.6 54.6 54.6".split()]
mm, mv, mp = sum(mont) / 7, sum(vj) / 7, sum(pair) / 7
say("  Montlhery row means (7):", f(mm, 4), "(print 54,43); Ville-Juif (7):", f(mv, 4), "(print 54,81); the seven pair means:", f(mp, 4), "(print 54,6)")
truth("the Montlhery mean of the 7 rows is 54.43 (H)", abs(mm - D("54.43")) <= F(1, 200))
truth("the Ville-Juif mean of the 7 rows is 54.829 and the print 54.81 differs by 0.019 (a real difference, more than 0.005)",
      abs(mv - D("54.829")) < F(1, 1000) and abs(mv - D("54.81")) > F(1, 200))
truth("the mean of the 7 pair values is 54.657, which is 0.057 from the print 54,6 (outside the half-unit 0.05, inside one unit)",
      abs(mp - D("54.657")) < F(1, 1000) and F(1, 20) < abs(mp - D("54.6")) <= F(1, 10))
truth("the mean of the two station means (54.43 + 54.81) / 2 = 54.62 (print 54.6, H)", abs((D("54.43") + D("54.81")) / 2 - D("54.62")) < F(1, 10000)
      and abs(D("54.62") - D("54.6")) <= F(1, 20))
mid = (mm + mv) / 2
say("  (mean of Montlhery rows + mean of Ville-Juif rows) / 2 from the rows read:", f(mid, 4))
w2 = [D(x) for x in "53.7 53.9 53.7 53.6 53.7 53.7".split()]
w3 = [D(x) for x in "53.9 53.8 53.8 53.6 53.8".split()]
m2, m3 = sum(w2) / 6, sum(w3) / 5
truth("22 June 2-livre mean of the 6 rows 53.72 (H)", abs(m2 - D("53.72")) <= F(1, 200))
truth("22 June 3-livre mean of the 5 rows 53.78 (H)", abs(m3 - D("53.78")) <= F(1, 200))
rel = (m3 - m2) / m2 * 100
rel_pr = (D("53.78") - D("53.72")) / D("53.72") * 100
truth("the two charges differ by 0.11 per cent on the printed means and 0.12 on the rows", abs(rel_pr - D("0.11")) <= F(1, 200) and abs(rel - D("0.12")) <= F(1, 200))
say("  22 June: 2 livres", f(m2, 4), "; 3 livres", f(m3, 4), "; difference", f(rel, 4), "per cent; mean of 11 rows", f((sum(w2) + sum(w3)) / 11, 4))

# ---------------------------------------------------------------------------------------------------------------------------------
# D. Arago's error terms (pp. 219-221)
# ---------------------------------------------------------------------------------------------------------------------------------
say("D. Arago's error terms")
e_geo = F(2) / D("54.6")
truth("2 toises / 54.6 = 0.0366, below the printed 4/100", e_geo < F(4, 100) and abs(float(e_geo) - 0.0366) < 5e-5)
e_t_lin = v21 * D("0.2") / D("54.6")
e_t_exact = dist / D("54.4") - dist / D("54.6")
truth("0.2 s on the divisor 54.6 changes the speed by 0.64 toise (print 64/100)", abs(e_t_lin - D("0.64")) <= F(1, 200) and abs(e_t_exact - D("0.64")) <= F(1, 200))
say("  2/54.6 =", f(e_geo, 4), "toise (print: less than 4/100); 174.901 x 0.2/54.6 =", f(e_t_lin, 4), "; 9549.6/54.4 - 9549.6/54.6 =", f(e_t_exact, 4), "(print 64/100)")
truth("one half toise is 0.975 m with the assumed toise, the print says '1 mètre'", abs(F(1, 2) * TOISE - D("0.974518")) < F(1, 10 ** 5))
say("  1/2 toise =", f(F(1, 2) * TOISE, 4), "m; 0.5/174.9 =", f(F(1, 2) / D("174.9") * 100, 3), "per cent")
say("  the sum 0.0366 + 0.64 = ", f(e_geo + e_t_lin, 3), "toise (the print does not add them; 1/2 toise is Arago's bound)")
truth("the two terms added are 0.68 toise, above the 1/2 toise of the print", e_geo + e_t_lin > F(1, 2))
e_t_01 = v21 * D("0.1") / D("54.6")
say("  with a variation of 0.1 s in place of 0.2 s: time term", f(e_t_01, 4), "; both terms", f(e_geo + e_t_01, 4), "toise")
truth("with 0.1 s the two terms add to 0.36 toise, below 1/2 toise; with 0.2 s they add to 0.68, above it",
      abs(e_geo + e_t_01 - D("0.357")) < F(1, 1000) and e_geo + e_t_01 < F(1, 2) < e_geo + e_t_lin)
truth("the time term alone with 0.2 s (0.64 toise) is above 1/2 toise", e_t_lin > F(1, 2))
truth("added in quadrature they are 0.64 toise, above the 1/2 toise of the print", sq(e_geo ** 2 + e_t_lin ** 2) > F(1, 2))
say("  in quadrature:", f(sq(e_geo ** 2 + e_t_lin ** 2), 4), "toise")

# ---------------------------------------------------------------------------------------------------------------------------------
# E. The reduction to +10 degrees, and 1738
# ---------------------------------------------------------------------------------------------------------------------------------
say("E. the reduction to +10 degrees, and 1738")
truth("unrounded substitution in (11.311)", D("174.901") - D("0.321") * D("5.9") == D("173.0071"))
prec_all("174.90 - 0.321 (15.9 - 10)", "173.01", lambda a, b, t: a - b * (t - 10), ["174.90", "0.321", "15.9"], "HD")
prec_all("173.01 toises in metres", "337.2", lambda a: a * TOISE, ["173.01"], "HD")
n38a = F(11756) / 68
n38b = F(11756) / (68 + F(1, 4))
mean38 = (D("172.88") + D("172.25")) / 2
prec_all("(172.88 + 172.25) / 2 (1738)", "172.56", lambda a, b: (a + b) / 2, ["172.88", "172.25"], "HD")
say("  11756/68 =", f(n38a, 4), "; 11756/68.25 =", f(n38b, 4), "(ep112); their mean", f((n38a + n38b) / 2, 4), "; with 172.249:", f((D("172.88") + D("172.249")) / 2, 4))
prec_all("172.56 + 4 x 0.321 (+6 to +10 degrees)", "173.84", lambda a, b: a + 4 * b, ["172.56", "0.321"], "HD")
prec_all("173.84 - 173.01", "0.83", lambda a, b: a - b, ["173.84", "173.01"], "HD")
truth("one degree is 0.321 toise, 0.19 per cent of 172.56", abs(D("0.321") / D("172.56") * 100 - D("0.186")) < F(1, 1000))
say("  0.83 toise =", f(D("0.83") * TOISE, 4), "m s-1 (assumed toise); as a share of 173.01:", f(D("0.83") / D("173.01") * 100, 3), "per cent")
say("  temperature coefficient: 0.321 / 173.01 per degree =", f(D("0.321") / D("173.01"), 6), "; 0.321 / 174.90 =", f(D("0.321") / D("174.90"), 6),
    "; half of beta 0.00375 = ", f(BETA / 2, 6))
dv_dt10 = D("173.01") * BETA / (2 * (1 + BETA * 10))
dv_dt159 = D("174.901") * BETA / (2 * (1 + BETA * D("15.9")))
say("  d v_N/dt of Layer 2 (v beta/(2 (1 + beta t))): at +10 degrees with 173.01:", f(dv_dt10, 4), "toise per degree; at 15.9 with 174.901:", f(dv_dt159, 4),
    "; the print 0.321 is", f((D("0.321") / dv_dt10 - 1) * 100, 2), "per cent above the first")
truth("the print's 0.321 is 2.7 per cent above the Layer 2 slope at +10 degrees (0.3126) and 3.7 per cent above it at 15.9 (0.3095)",
      abs(dv_dt10 - D("0.3126")) < F(1, 10 ** 4) and abs(dv_dt159 - D("0.3095")) < F(1, 10 ** 4))
say("  SENSITIVITY: 174.901 - slope at 10 x 5.9 =", f(D("174.901") - dv_dt10 * D("5.9"), 4), "against 173.0071 with 0.321: difference", f(D("174.901") - dv_dt10 * D("5.9") - (D("174.901") - D("0.321") * D("5.9")), 4), "toise")
say("  0.321 toise per degree = ", f(D("0.321") * TOISE, 4), "m s-1 per degree")
truth("the coefficient 0.321 / 173.01 = 0.001855 is half of 0.00375 within 1.5 per cent (1.1 per cent below; v_N proportional to sqrt(1+beta t): d ln v/dt = beta/2)",
      abs(D("0.321") / D("173.01") - BETA / 2) / (BETA / 2) < F(15, 1000))
say("  the coefficient 0.321 is, with the first-order law v = v0 (1 + beta t / 2) at 10 degrees, v0 = 173.01/(1+0.01875) =", f(D("173.01") / (1 + BETA * 10 / 2), 3),
    "; Arago prints no speed at 0 degrees (not used)")

# ---------------------------------------------------------------------------------------------------------------------------------
# F. 22 June and the fraction 1/99
# ---------------------------------------------------------------------------------------------------------------------------------
say("F. 22 June and the fraction 1/99")
t21 = D("54.62")
t22_a = (D("54.3") + m3) / 2          # one VJ-to-Montlhery time 54.3 and the 3-livre mean of the rows read
t22_b = (D("54.3") + (sum(w2) + sum(w3)) / 11) / 2
t22_c = (D("54.3") + D("53.8")) / 2
for lab, t in [("54.3 with 3-livre mean 53.78", t22_a), ("54.3 with the mean of the 11 rows", t22_b), ("54.3 with 53.8", t22_c)]:
    r = t21 / t - 1
    say("  ", lab, ": two-way time", f(t, 4), "; 54.62/t - 1 =", f(r, 5), "= 1/" + f(1 / r, 1))
r_lo = D("54.55") / D("54.10") - 1
r_hi = D("54.65") / D("54.00") - 1
say("  data bound of the one-decimal inputs: 54.6 +- 0.05 and (54.3 +- 0.05 + 53.8 +- 0.05)/2:", f(r_lo, 5), "to", f(r_hi, 5), "= 1/" + f(1 / r_hi, 1), "to 1/" + f(1 / r_lo, 1))
truth("1/99 lies inside the data bound of the one-decimal inputs", r_lo <= F(1, 99) <= r_hi)
truth("from the unrounded row means the fraction is 1/91 to 1/94, so 1/99 is not reproduced by that reading",
      F(1, 95) < t21 / t22_a - 1 and t21 / t22_a - 1 < F(1, 90) and F(1, 95) < t21 / t22_b - 1 < F(1, 90))
truth("2 degrees of temperature rise raise the speed by 0.321 x 2 / 173.01 = 0.371 per cent, 1/270",
      abs(float(2 * D("0.321") / D("173.01")) - 0.003711) < 5e-6 and 269 < float(D("173.01") / (2 * D("0.321"))) < 270)
say("  temperature part of the 22 June gain: 2 x 0.321 / 173.01 =", f(2 * D("0.321") / D("173.01") * 100, 4), "per cent = 1/" + f(D("173.01") / (2 * D("0.321")), 1),
    "; the print: the two causes (hygrometer, temperature) 'n'expliquent qu'une partie'")

# ---------------------------------------------------------------------------------------------------------------------------------
# G. The reciprocal shots: Layer 1 gap and Layer 2 (a wind w along the line, sound speed c in still air)
# ---------------------------------------------------------------------------------------------------------------------------------
say("G. reciprocal shots, Layer 2")
dd, c, w = sp.symbols("d c w", positive=True)
t1 = dd / (c + w)
t2 = dd / (c - w)
tm = sp.simplify((t1 + t2) / 2)
truth("mean of the two times = d c / (c^2 - w^2)", sp.simplify(tm - dd * c / (c ** 2 - w ** 2)) == 0)
ser = sp.series(tm, w, 0, 3).removeO()
truth("mean of the two times = d/c (1 + w^2/c^2) to order w^2 (no term in w)", sp.simplify(ser - dd / c * (1 + w ** 2 / c ** 2)) == 0)
vm = sp.simplify(dd / tm)
truth("speed from the mean time = (c^2 - w^2)/c = c (1 - w^2/c^2)", sp.simplify(vm - (c ** 2 - w ** 2) / c) == 0)
say("  mean of d/(c+w) and d/(c-w) =", tm, "; series", ser, "; d/mean =", vm)
# size: a wind of 5 m/s on c = 340.9 m/s
wv = F(5)
say("  size of the second-order term for w = 5 m/s (a sensitivity, not an Arago number): (w/c)^2 =", f((wv / D("340.9")) ** 2, 6), "of the speed, i.e.",
    f(D("340.9") * (wv / D("340.9")) ** 2, 4), "m/s")
vmean = sp.simplify((dd / t1 + dd / t2) / 2)
truth("the mean of the two SPEEDS d/t1 and d/t2 is exactly c (a constant wind w drops out at every order)", sp.simplify(vmean - c) == 0)
# gust: wind w on one path only (Arago's argument pp. 220-221)
t_a = dd / c
t_b = dd / (c - w)
mean_gust = (t_a + t_b) / 2
v_err = sp.simplify(dd / mean_gust - c)
ser2 = sp.series(v_err, w, 0, 2).removeO()
say("  gust on one path only: d/mean - c =", sp.simplify(v_err), "; first order in w:", ser2, "(sign: low, w/2)")
truth("with a gust on one path the first-order error is -w/2", sp.simplify(ser2 + w / 2) == 0)

# ---------------------------------------------------------------------------------------------------------------------------------
# H. Laplace's note of 1822 (Annales 20, pp. 266-268)
# ---------------------------------------------------------------------------------------------------------------------------------
say("H. Laplace's note")
prec_all("sqrt(9.80875 x 0.76 x 10466.82)", "279.331", lambda g, h, r: sq(g * h * r), ["9.80875", "0.76", "10466.82"], "D")
v0 = D("279.331")
vN16 = v0 * sq(1 + 16 * BETA)
prec_all("279.331 x sqrt(1 + 16 x 0.00375)", "287.59", lambda a, b: a * sq(1 + 16 * b), ["279.331", "0.00375"], "HD")
prec_all("340.9 - 287.59", "53.3", lambda a, b: a - b, ["340.9", "287.59"], "HD")
prec_all("287.59 x sqrt(1.3748)", "337.202", lambda a, b: a * sq(b), ["287.59", "1.3748"], "D")
prec_all("337.202 + 0.574", "337.776", lambda a, b: a + b, ["337.202", "0.574"], "HD")
prec_all("340.9 - 337.776", "3.1", lambda a, b: a - b, ["340.9", "337.776"], "HD")
say("  340.889 - 337.776 =", f(D("340.889") - D("337.776"), 3), "; 340.9 - 337.776 =", f(D("340.9") - D("337.776"), 3), "(the note prints 340.9, the sheet 340.889)")
v15 = v0 * sq(1 + D("15.9") * BETA)
say("  SENSITIVITY: the factor at 15.9 degrees in place of 16 gives 279.331 x 1.029381 =", f(v15, 4), "(287.59 with 16); difference", f(v0 * sq(1 + 16 * BETA) - v15, 4), "m s-1")
truth("287.538 with 15.9 degrees against 287.589 with 16 degrees: 0.051 m s-1", abs(v15 - D("287.538")) < F(1, 1000) and abs(v0 * sq(1 + 16 * BETA) - v15 - D("0.051")) < F(1, 1000))
truth("the computed product 279.332 minus the print 279.331 is 0.0012 (flag D, a real difference in the last digit)", abs(sq(D("9.80875") * D("0.76") * D("10466.82")) - D("279.332")) < F(1, 1000))
say("  the note's 337.202 is", f(D("337.202") - D("287.59") * sq(D("1.3748")), 5), "from 287.59 x sqrt(1.3748);", f(D("287.59") * sq(D("1.3748")), 5), "computed")

# ---------------------------------------------------------------------------------------------------------------------------------
# I. The spread, the ranges
# ---------------------------------------------------------------------------------------------------------------------------------
say("I. the spread and the ranges")
r_k = D("1.3748")
s136 = r_k / 136
say("  1.3748 / 136 =", f(s136, 5), "; extremes", f(r_k - s136, 4), "to", f(r_k + s136, 4), "; as a share of 1.3748:", f(F(1, 136) * 100, 3), "per cent")
for kk in (r_k - s136, r_k, r_k + s136):
    say("   k =", f(kk, 4), "-> 287.59 sqrt(k) =", f(D("287.59") * sq(kk), 4))
eff = (D("287.59") * (sq(r_k + s136) - sq(r_k - s136))) / 2
say("  half-spread of the speed from the extremes:", f(eff, 4), "m s-1 (sensitivity)")
truth("the half-spread of the extremes moves the speed by 1.24 m s-1 (a sensitivity, not the gap)", abs(eff - D("1.24")) <= F(1, 100))
truth("the gap 3.124 is 0.92 per cent of 340.9; 340.9 / 136 = 2.51 m s-1 (so 1/136 is not the gap)",
      abs((D("340.9") - D("337.776")) / D("340.9") * 100 - D("0.916")) < F(1, 1000) and abs(D("340.9") / 136 - D("2.507")) < F(1, 1000))
s16 = r_k / 16
say("  1.3748 / 16 =", f(s16, 4), "; range", f(r_k - s16, 4), "to", f(r_k + s16, 4), "; 142/760 =", f(F(142, 760), 4), "atm; 2300/760 =", f(F(2300, 760), 4), "atm; -20 to 40 degrees: span 60 degrees")
truth("142 mm is 0.187 atm and 2300 mm is 3.026 atm", abs(F(142, 760) - D("0.1868")) < F(1, 10 ** 4) and abs(F(2300, 760) - D("3.0263")) < F(1, 10 ** 4))
truth("1/16 of 1.3748 is 0.0859 and 1/136 of it is 0.0101", abs(s16 - D("0.0859")) < F(1, 10 ** 4) and abs(s136 - D("0.0101")) < F(1, 10 ** 4))
truth("the ratio of the two spreads is 136/16 = 8.5", F(136, 16) == D("8.5"))

# ---------------------------------------------------------------------------------------------------------------------------------
# J. The hygrometric term 0.574 (a model of this book, no modern value)
# ---------------------------------------------------------------------------------------------------------------------------------
say("J. the hygrometric term")
x = sp.symbols("x", positive=True)  # x = e/p
rho_ratio = 1 - sp.Rational(6, 16) * x   # density of moist air / density of dry air at the same p and T, vapour density 10/16 of air
v_ratio = 1 / sp.sqrt(rho_ratio)
truth("moist-air density (vapour at 10/16 of air) = 1 - (6/16) e/p of the dry density", sp.simplify(rho_ratio - (1 - x) - sp.Rational(10, 16) * x) == 0)
x574 = sp.nsolve(v_ratio - 1 - sp.Float("0.574") / sp.Float("337.202"), x, 0.01)
x571 = sp.nsolve(v_ratio - 1 - sp.Float("0.571") / sp.Float("337.144"), x, 0.01)
say("  e/p that gives +0.574 on 337.202:", sp.N(x574, 5), "; that gives +0.571 on 337.144 (sheet):", sp.N(x571, 5), "; e at 757 mm:", sp.N(x574 * 757, 4), "mm of mercury")
truth("the implied e/p is about 0.0091 and e about 6.9 mm at 757 mm (a consequence of the model; no saturation table is used)",
      abs(float(x574) - 0.00909) < 1e-4 and abs(float(x574) * 757 - 6.88) < 0.05)
truth("0.574 / 337.202 = 0.00170 and 0.571 / 337.144 = 0.00169", abs(0.574 / 337.202 - 0.001702) < 1e-6 and abs(0.571 / 337.144 - 0.001694) < 1e-6)

# ---------------------------------------------------------------------------------------------------------------------------------
# K. Layer 2 of the temperature factor (11.317)
# ---------------------------------------------------------------------------------------------------------------------------------
say("K. Layer 2: temperature factor")
p_, rho0, b_, t_ = sp.symbols("p rho0 beta t", positive=True)
rho_t = rho0 / (1 + b_ * t_)
vN = sp.sqrt(p_ / rho_t)
truth("v_N(t) = v_N(0) sqrt(1 + beta t) for rho(t) = rho0/(1 + beta t) at fixed p", sp.simplify(vN - sp.sqrt(p_ / rho0) * sp.sqrt(1 + b_ * t_)) == 0)
dvN = sp.simplify(sp.diff(vN, t_).subs(t_, 0) / vN.subs(t_, 0))
truth("d ln v_N/dt at 0 = beta/2", sp.simplify(dvN - b_ / 2) == 0)
say("  sqrt(1 + 16 x 0.00375) =", f(sq(1 + 16 * BETA), 6), "; sqrt(1 + 15.9 x 0.00375) =", f(sq(1 + D("15.9") * BETA), 6), "; first order 1 + 8 beta =", f(1 + 8 * BETA, 6))
truth("the factor for 16 degrees is 1.029563", abs(sq(1 + 16 * BETA) - D("1.029563")) < F(1, 10 ** 6))
truth("279.331 x 1.029563 = 287.589 (print 287,59, H)", abs(v0 * sq(1 + 16 * BETA) - D("287.589")) < F(1, 1000))

# ---------------------------------------------------------------------------------------------------------------------------------
# L. Numbers handed on to 11.8
# ---------------------------------------------------------------------------------------------------------------------------------
say("L. handed on")
prec_all("pair of Gay-Lussac and Welter: 16.3644 / (16.3644 - 4.4409)", "1.37244", lambda a, b: a / (a - b), ["16.3644", "4.4409"], "U")
say("  1.37244 - 1.354 =", f(D("1.37244") - D("1.354"), 5), "; the note's 1.3748 - 1.37244 =", f(D("1.3748") - D("1.37244"), 5))
say("  the sheet p. 126 prints 340,889 at 15.9 degrees with the barometer 755,6; Arago's mean barometer for 21 June was read as 756,4 on the table: difference", f(D("756.4") - D("755.6"), 2), "mm")
print("\n".join(OUT))
print(N, "checks")
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
