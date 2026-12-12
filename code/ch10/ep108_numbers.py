"""Episode 10.8 (Avogadro's third memoir, Memorie 26, read Wednesday 14 Feb. 1821; the decree of Wednesday 24 July 1822): every number
of ch10/ep108.md. Run from ROOT:
    python -X utf8 -I code/ch10/ep108_numbers.py
Standalone (inline data, Fractions only). Precision rule: a bound comes from the half-unit of EVERY printed input (a printed whole
number has a half-unit box too); a definition or a count has half-width 0. Modern values: IUPAC 2023 table of standard atomic weights
(CIAAW, https://iupac.qmul.ac.uk/AtWt/, read 2026-12-12): H 1.0080(2), O 15.999(1). Flags of a printed number against a computed one:
H = inside the half-unit of the printed digits, U = inside one unit but outside it, D = inside the data bound; none of the three = a
real difference. Last line: PASS."""
import itertools
import calendar
from fractions import Fraction as F
from datetime import date

N = [0]
FAILS = []


def chk(label, got, want, tol=0):
    N[0] += 1
    if isinstance(got, (tuple, list)) or isinstance(want, (tuple, list)):
        try:
            ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        except (TypeError, ValueError):
            ok = list(got) == list(want)
    else:
        ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(label)
        print("FAIL", label, got, want)


def truth(label, cond):
    N[0] += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    return F(1, 2) * F(1, 10 ** (len(s.split(".")[1]) if "." in s else 0))


def bound(fn, ins):
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0])); halves.append(F(x[1]))
        else:
            vals.append(D(x)); halves.append(hw(x))
    free = [i for i, h in enumerate(halves) if h != 0]
    c = fn(*vals)
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def prec_all(label, printed, fn, ins, expect):
    c, lo, hi = bound(fn, ins)
    p, hp = D(printed), hw(printed)
    d = c - p
    got = "H" if abs(d) <= hp else ("U" if abs(d) <= 2 * hp else "")
    if lo <= p <= hi:
        got += "D"
    N[0] += 1
    if got != expect:
        FAILS.append(label)
        print("FAIL prec_all", label, repr(got), repr(expect), float(d), float(lo), float(hi))
    return c, lo, hi


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add_ym(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add_ym(d1, y, months)).days


def days(a, b):
    return (date(*b) - date(*a)).days


# ---- section 0 (§0): dates, weekdays, intervals, ages -------------------------------------------------------------------
for ymd_, w in {(1776, 8, 9): "Friday", (1776, 8, 10): "Saturday", (1816, 10, 26): "Saturday", (1816, 10, 29): "Tuesday",
                (1819, 4, 12): "Monday", (1819, 9, 18): "Saturday", (1819, 11, 21): "Sunday", (1820, 7, 22): "Saturday",
                (1820, 11, 6): "Monday", (1821, 2, 14): "Wednesday", (1821, 3, 8): "Thursday", (1821, 3, 10): "Saturday",
                (1821, 3, 12): "Monday", (1821, 4, 8): "Sunday", (1821, 12, 9): "Sunday", (1822, 7, 23): "Tuesday",
                (1822, 7, 24): "Wednesday", (1822, 7, 31): "Wednesday", (1822, 11, 6): "Wednesday", (1832, 1, 5): "Thursday",
                (1834, 11, 28): "Friday", (1814, 10, 8): "Saturday"}.items():
    chk("weekday %s" % (ymd_,), wd(*ymd_) == w, True)
for a, b, n in [((1819, 4, 12), (1821, 2, 14), 674), ((1819, 9, 18), (1821, 2, 14), 515), ((1820, 11, 6), (1821, 2, 14), 100),
                ((1821, 2, 14), (1821, 3, 8), 22), ((1821, 2, 14), (1822, 7, 24), 525), ((1820, 11, 6), (1822, 7, 24), 625),
                ((1822, 7, 24), (1822, 11, 6), 105), ((1822, 7, 24), (1832, 1, 5), 3452), ((1832, 1, 5), (1834, 11, 28), 1058),
                ((1814, 10, 8), (1821, 2, 14), 2321), ((1822, 7, 24), (1822, 7, 31), 7), ((1821, 2, 14), (1821, 12, 9), 298)]:
    chk("days %s to %s" % (a, b), days(a, b), n)
B = date(1776, 8, 9)
chk("Avogadro on 18 Sept. 1819", ymd(B, date(1819, 9, 18)), (43, 1, 9))
chk("Avogadro on 14 Feb. 1821", ymd(B, date(1821, 2, 14)), (44, 6, 5))
chk("Avogadro on 24 July 1822", ymd(B, date(1822, 7, 24)), (45, 11, 15))
chk("Avogadro on 28 Nov. 1834", ymd(B, date(1834, 11, 28)), (58, 3, 19))
chk("Avogadro on 6 Nov. 1820", ymd(B, date(1820, 11, 6)), (44, 2, 28))
chk("Avogadro's age on 29 Oct. 1816 (years)", ymd(B, date(1816, 10, 29))[0], 40)
chk("1796 minus birth year, the doctorate: 19 or 20 years old", (1796 - 1776 - 1, 1796 - 1776), (19, 20))
chk("1789 minus birth year: 12 or 13 years old", (1789 - 1776 - 1, 1789 - 1776), (12, 13))
chk("the pension of 1822 is twice that of 1819 (lire)", F(600) / F(300), 2)
truth("the memoir was read before the rising of 1821 (8 or 10 March)", date(1821, 2, 14) < date(1821, 3, 8) < date(1821, 3, 10))
truth("the decree of 24 July 1822 comes after the rising and the defeat at Novara (8 Apr. 1821)", date(1821, 4, 8) < date(1822, 7, 24))
chk("the audience 'ieri' of the decree of 24 July 1822 is 23 July", (date(1822, 7, 24) - date(1822, 7, 23)).days, 1)
truth("the body of the discourse of 1911 (31 July 1822) is a Wednesday as well", wd(1822, 7, 31) == "Wednesday")
chk("four chairs in the part of the decree seen", len(["paleografia", "archeologia", "fisica sublime", "pubblica economia"]), 4)
chk("the rising of 8 Mar. 1821 to the decree: years, months, days", ymd(date(1821, 3, 8), date(1822, 7, 24)), (1, 4, 16))
chk("the chair of Sublime Physics lasted from 6 Nov. 1820 to 24 July 1822 (days)", days((1820, 11, 6), (1822, 7, 24)), 625)

# ---- section 1 (§1): the numbers of 1821 ----------------------------------------------------------------------------------------
prec_all("oxygen 1 / 0,0624 (printed 16,026)", "16.026", lambda h: 1 / h, ["0.0624"], "HD")
prec_all("1 / 16,026 (printed 0,0624)", "0.0624", lambda o: 1 / o, ["16.026"], "HD")
prec_all("carbon 12,0823 / 16,026 (printed 0,75392)", "0.75392", lambda c_, o: c_ / o, ["12.0823", "16.026"], "HD")
prec_all("sulphur 2,2447 / 0,06885 (printed 32,603)", "32.603", lambda s_, h: s_ / h, ["2.2447", "0.06885"], "HD")
c, lo, hi = prec_all("azote 0,878161 x 16,026 (printed 13,9733)", "13.9733", lambda a, o: a * o, ["0.878161", "16.026"], "")
chk("azote computed from 0,878161 x 16,026", float(c), 14.0734, 0.0001)
chk("azote bound (lower, upper)", (float(lo), float(hi)), (14.07296, 14.07386), 0.00002)
chk("azote difference from the print", float(c - D("13.9733")), 0.1001, 0.0001)
c, lo, hi = prec_all("azote 0,96913 / 0,06885 (printed 13,9733)", "13.9733", lambda a, h: a / h, ["0.96913", "0.06885"], "")
chk("azote from the density ratio", float(c), 14.0760, 0.0001)
c, lo, hi = prec_all("sulphur 32,603 / 16,026 (printed 2,0144)", "2.0144", lambda s_, o: s_ / o, ["32.603", "16.026"], "")
chk("sulphur on oxygen = 1 computed", float(c), 2.0344, 0.0001)
chk("sulphur difference from the print", float(c - D("2.0144")), 0.0200, 0.0001)
chk("sulphur bound (lower, upper)", (float(lo), float(hi)), (2.034287, 2.034476), 0.000002)
c, lo, hi = prec_all("chlorine 36,12 / 16,026 (printed 2,2535; the last digit of 36,12x is cut on the crop)", "2.2535", lambda c_, o: c_ / o, ["36.12", "16.026"], "D")
chk("chlorine bound with 36,12 (lower, upper)", (float(lo), float(hi)), (2.25346, 2.25422), 0.00001)
chk("chlorine with 36,124 (the text layer)", float(D("36.124") / D("16.026")), 2.25409, 0.00001)
truth("with 36,124 and a half-unit of 0,0005 the print 2,2535 is outside the bound", not (lambda b: b[1] <= D("2.2535") <= b[2])(bound(lambda c_, o: c_ / o, ["36.124", "16.026"])))

# fixed-tolerance script of the evidence: 8 comparisons, relative tolerance 2e-4, 5 flagged
cmp_b = [("oxygen 1/0.0624", 16.026, 1 / D("0.0624")), ("carbon 12.0823/16.026", 0.75392, D("12.0823") / D("16.026")),
         ("sulphur 2.2447/0.06885", 32.603, D("2.2447") / D("0.06885")), ("azote 0.878161 x 16.026", 13.9733, D("0.878161") * D("16.026")),
         ("azote 13.238 x 0.07321/0.06885", 13.9733, D("13.238") * D("0.07321") / D("0.06885")),
         ("azote 0.96913/0.06885", 13.9733, D("0.96913") / D("0.06885")), ("chlorine 36.124/16.026", 2.2535, D("36.124") / D("16.026")),
         ("sulphur 32.603/16.026", 2.0144, D("32.603") / D("16.026"))]
flag_b = [n for n, pr, v in cmp_b if abs(float(v) - pr) / pr > 2e-4]
chk("fixed-tolerance comparisons", len(cmp_b), 8)
chk("fixed-tolerance flags (5)", flag_b, ["azote 0.878161 x 16.026", "azote 13.238 x 0.07321/0.06885", "azote 0.96913/0.06885", "chlorine 36.124/16.026", "sulphur 32.603/16.026"])

# the new numbers against those of 1814 (per cent), each with the bound of its two printed numbers
for name, new, old, want in (("oxygen", "16.026", "15.074", 6.32), ("azote", "13.9733", "13.238", 5.55), ("carbon", "12.0823", "11.364", 6.32),
                              ("sulphur", "32.603", "30.542", 6.75)):
    c, lo, hi = bound(lambda n_, o_: (n_ / o_ - 1) * 100, [new, old])
    chk("1821 over 1814, %s (per cent)" % name, float(c), want, 0.006)
    truth("zero is outside the bound for %s" % name, not (lo <= 0 <= hi))
chk("the 1821 oxygen over the 1814 oxygen, bound", tuple(round(float(x), 3) for x in bound(lambda n_, o_: (n_ / o_ - 1) * 100, ["16.026", "15.074"])[1:]), (6.309, 6.322), 0.0006)
chk("oxygen 7 1/2 or 8 against 15 or 16 (p. 6): the ratio is 2 in both", (F(15) / F(15, 2), F(16) / F(8)), (2, 2))

# ---- section 2 (§2): the modern comparison (IUPAC 2023) ------------------------------------------------------------------------
AWH = (F("1.0080"), F("0.0002"))
AWO = (F("15.999"), F("0.001"))
R, Rlo, Rhi = bound(lambda h, o: o / h, [AWH, AWO])
chk("IUPAC oxygen over hydrogen", float(R), 15.872, 0.0005)
chk("its bound (lower, upper)", (float(Rlo), float(Rhi)), (15.8679, 15.8762), 0.0001)
c, lo, hi = bound(lambda p, h, o: (p / (o / h) - 1) * 100, [("16.026", hw("16.026")), AWH, AWO])
chk("Avogadro 1821 oxygen over the IUPAC ratio (per cent)", float(c), 0.97, 0.005)
chk("its bound (lower, upper)", (float(lo), float(hi)), (0.941, 1.000), 0.001)
truth("zero lies outside that bound", not (lo <= 0 <= hi))
c, lo, hi = bound(lambda p, h, o: (p / (o / h) - 1) * 100, [("15.074", hw("15.074")), AWH, AWO])
chk("Avogadro 1814 oxygen over the IUPAC ratio (per cent)", float(c), -5.03, 0.005)
truth("the 1821 number is closer to the modern ratio than the 1814 number", abs(0.97) < abs(-5.03))

if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("ep108: %d checks" % N[0])
print("PASS")
