"""Chapter 11, episode 11.4 (the prize question of 7 Jan. 1811; Gay-Lussac 1812; Delaroche and Berard, Annales de chimie 85, 1813):
every number printed in ch11/ep114.md.
Run from ROOT:   python -X utf8 -I code/ch11/ep114_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. Flags H (inside the half-unit of the print), U (inside one unit), D (inside the data
bound of the printed inputs, every input at its half-unit over all corners); none of the three = a real difference. A range over a
premise is a SENSITIVITY, never a bound. No modern value is used; the metre per toise is not used in this episode.
Table 1 is the fold-out facing p. 114, read on its image in this stage (the rows as printed).
Sections: A dates; B Gay-Lussac 1812 (Annales 81 pp. 102-103; Annales 83 pp. 106-108); C Table 1 and the per-volume table; D Table 2 and
the two procedures; E the pressure experiment; F the three ways to the heat of air against water; G the passage on sound and the zero
point; H the numbers that 11.5 takes."""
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


def ymd(d1, d2):
    def add(d, years, months):
        mm = d.month - 1 + months
        y, m = d.year + years + mm // 12, mm % 12 + 1
        return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add(d1, y, months)).days


def dd(a, b):
    return (b - a).days


# ----------------------------------------------------------------------------------------------------------- A dates
def secA():
    for (y, m, d), w in {(1811, 1, 7): "Monday", (1812, 1, 20): "Monday", (1812, 2, 3): "Monday", (1812, 2, 5): "Wednesday",
                         (1812, 7, 31): "Friday", (1813, 1, 31): "Sunday", (1813, 12, 23): "Thursday"}.items():
        truth("weekday %d-%02d-%02d" % (y, m, d), wd(y, m, d) == w)
        say("A weekday", date(y, m, d).isoformat(), w)
    chk("7 Jan 1811 to 20 Jan 1812: 378 days", dd(date(1811, 1, 7), date(1812, 1, 20)), 378)
    chk("3 Feb 1812 to 31 Jan 1813: 363 days", dd(date(1812, 2, 3), date(1813, 1, 31)), 363)
    chk("7 Jan 1811 to 31 Jan 1813: 755 days", dd(date(1811, 1, 7), date(1813, 1, 31)), 755)
    chk("3 Feb 1812 to 31 July 1812: 179 days", dd(date(1812, 2, 3), date(1812, 7, 31)), 179)
    chk("3 Feb 1812 to 31 July 1812: 5 months 28 days", ymd(date(1812, 2, 3), date(1812, 7, 31)), (0, 5, 28))
    chk("5 Feb 1812 to 31 July 1812: 177 days", dd(date(1812, 2, 5), date(1812, 7, 31)), 177)
    chk("5 Feb 1812 to 31 July 1812: 5 months 26 days", ymd(date(1812, 2, 5), date(1812, 7, 31)), (0, 5, 26))
    chk("20 Jan 1812 to 3 Feb 1812: 14 days", dd(date(1812, 1, 20), date(1812, 2, 3)), 14)
    chk("20 Jan 1812 to 31 July 1812: 193 days", dd(date(1812, 1, 20), date(1812, 7, 31)), 193)
    chk("Berard born 12 Oct 1789: on 31 Jan 1813 he is 23 y 3 m 19 d", ymd(date(1789, 10, 12), date(1813, 1, 31)), (23, 3, 19))
    chk("Delaroche born 9 Dec 1781: on 31 Jan 1813 he is 31 y 1 m 22 d", ymd(date(1781, 12, 9), date(1813, 1, 31)), (31, 1, 22))


# -------------------------------------------------------------------------------------------------- B Gay-Lussac 1812
def secB():
    # Annales 81 pp. 102-103 (IMG): equal volumes at equal and opposite temperatures T1, T2 are mixed; Tm the mixture.
    rows = [("air -21 / air +21", -21, 21, "0", 0), ("hydrogen -22 / air +22", -22, 22, "0", 0),
            ("CO2 -24 / air +25.5", -24, F(51, 2), "0.4", 1), ("hydrogen +23 / CO2 -23", 23, -23, "0.2", 0),
            ("air +22 / oxygen -21", 22, -21, "0.8", 1), ("air -21 / nitrogen +21", -21, 21, "0.4", 1)]
    devs = []
    for name, T1, T2, tm, unsigned in rows:
        for sgn in ((1, -1) if unsigned else (1,)):
            Tm = D(tm) * sgn
            r = (Tm - F(T2)) / (F(T1) - Tm)
            devs.append(abs(r - 1))
            say("B", name, "Tm", Tm, "c1/c2 =", f(r, 4), "departure from 1:", f(abs(r - 1) * 100, 3), "per cent")
    chk("largest departure 11.4 per cent", max(devs) * 100, F(114, 10), F(1, 20))
    chk("smallest non-zero departure 1.754 per cent", min(d for d in devs if d != 0) * 100, F(1754, 1000), F(1, 1000))
    chk("two rows give exactly 0", sum(1 for d in devs if d == 0), 2)
    truth("three of the six printed Tm carry no sign", sum(1 for r in rows if r[4]) == 3)
    chk("the author's half-degree: a mixture at 0.5 degree in the +22/-22 pair gives c1/c2 = 1.0465", (D("0.5") + 22) / (22 - D("0.5")), D("1.0465"), F(1, 10000))
    c1, c2, T1, T2, Tm = sp.symbols("c1 c2 T1 T2 Tm")
    sol = sp.solve(sp.Eq(c1 * (T1 - Tm), c2 * (Tm - T2)), c1)[0]
    truth("equal volumes of two gases mixed: c1/c2 = (Tm - T2)/(T1 - Tm)", sp.simplify(sol / c2 - (Tm - T2) / (T1 - Tm)) == 0)
    # Annales 83 (31 July 1812), pp. 106-108 (IMG): the note on the capacity of elastic fluids for heat
    chk("hydrogen: 0.752 x 1.206 = 0.907 (the print 0,907)", D("0.752") * D("1.206"), D("0.907"), F(1, 1000))
    chk("carbonic acid: 1.119 x 1.206 = 1.350, not the print 1.518", D("1.119") * D("1.206"), D("1.350"), F(1, 1000))
    chk("carbonic acid: 1.518 / 1.350 = 1.125", D("1.518") / (D("1.119") * D("1.206")), D("1.125"), F(1, 1000))
    chk("Delaroche and Berard first procedure hydrogen 0.9033 against 0.907: -0.4 per cent", D("0.9033") / D("0.907") - 1, D("-0.0041"), F(1, 1000))
    truth("carbonic acid 1.2583 lies between Gay-Lussac's 1.119 and 1.518", D("1.119") < D("1.2583") < D("1.518"))
    chk("carbonic acid: Gay-Lussac's mean 1.3185 against 1.2583: +4.8 per cent", D("1.3185") / D("1.2583") - 1, D("0.0478"), F(1, 500))
    chk("hydrogen: 0.907 / 0.752 = 1.206, the number that air has by itself (1 to 1.206)", D("0.907") / D("0.752"), D("1.206"), F(1, 500))
    chk("carbonic acid: 1.518 / 1.119 = 1.3566", D("1.518") / D("1.119"), D("1.3566"), F(1, 10000))
    truth("the first-procedure numbers lie between Gay-Lussac's two: 0.752 < 0.9033 < 0.907 and 1.119 < 1.2583 < 1.518", D("0.752") < D("0.9033") < D("0.907") and D("1.119") < D("1.2583") < D("1.518"))
    chk("mean of Gay-Lussac's two numbers for hydrogen 0.8295, carbonic acid 1.3185", ((D("0.907") + D("0.752")) / 2, (D("1.518") + D("1.119")) / 2), (D("0.8295"), D("1.3185")))


# --------------------------------------------------------------------------------------------- C Delaroche, Table 1
T1 = [  # gas, litres, T, baro, L0 (print), T in, T stat, T air, fall (print), effect (print), scaled (print), at 0.76 (print)
    ("air 1", "36.91", "6.8", "0.7405", "35.99", "97.6", "25.185", "7.262", "72.415", "15.423", "15.423", "15.644"),
    ("air 2", "30.55", "11.2", "0.7548", "29.30", "97.3", "25.067", "9.776", "72.233", "12.791", "15.753", "15.824"),
    ("hydrogen 1", "37.84", "8.9", "0.7494", "36.62", "95.8", "24.765", "8.040", "71.035", "14.225", "14.254", "14.388"),
    ("hydrogen 2", "31.50", "12.1", "0.7545", "30.14", "95.7", "25.807", "12.017", "69.893", "11.290", "13.972", "14.040"),
    ("carbonic acid 1", "36.11", "7.2", "0.7582", "35.16", "96.8", "27.548", "6.552", "69.278", "18.496", "19.791", "19.798"),
    ("carbonic acid 2", "30.95", "12.2", "0.7520", "29.60", "97.15", "29.598", "12.016", "67.552", "15.082", "19.662", "19.801"),
    ("oxygen 1", "37.42", "9", "0.7484", "36.20", "97.71", "25.769", "8.158", "71.941", "15.111", "15.124", "15.281"),
    ("oxygen 2", "31.30", "12.6", "0.7503", "29.89", "96.30", "27.764", "13.205", "68.536", "12.059", "15.344", "15.449"),
    ("nitrous oxide", "30.31", "9", "0.7582", "29.32", "97.00", "27.924", "8.923", "69.076", "16.501", "21.235", "21.246"),
    ("olefiant gas", "30.85", "10", "0.7500", "29.74", "97.35", "30.288", "9.258", "67.062", "18.530", "24.220", "24.435"),
    ("carbonic oxide", "30.85", "9", "0.7555", "29.84", "97.55", "24.505", "8.475", "73.045", "13.530", "16.177", "16.270"),
]


def secC():
    r_p = (D("1.2396") - 1) / (D("1.3583") - 1)       # the authors' proportion of p. 138
    say("C ratio of the proportion (1.2396 - 1)/(1.3583 - 1) =", f(r_p, 5))
    off = []
    for g, L, T, b, L0, Tin, Ts, Ta, fall, eff, sc, at in T1:
        fallc = D(Tin) - D(Ts)
        effc = D(Ts) - D(Ta) - D("2.5")
        scc = effc * D("35.99") / D(L0) * D("72.415") / D(fall)
        atc = D(sc) * (1 + (D("0.76") / D(b) - 1) * r_p)
        say("C %-16s fall %s (%s) | effect %s (%s) | scaled %s (%s) | at 0.76 m %s (%s)" % (g, f(fallc, 3), fall, f(effc, 3), eff, f(scc, 3), sc, f(atc, 3), at))
        if abs(atc - D(at)) > D("0.005"):
            off.append((g, f(atc, 3), at))
    say("C rows where the proportion applied to the printed scaled value differs from the print by more than 0.005:", off)
    # the effects: T stat - T air - 2.5 reproduces the printed column for all rows (to 0.001)
    truth("C every printed effect = T stat - T air - 2.5 (to 0.001)", all(abs(D(r[6]) - D(r[7]) - D("2.5") - D(r[9])) <= D("0.001") for r in T1))
    truth("C fall = T in - T stat reproduces the print to 0.001 in 10 of 11 rows", sum(1 for r in T1 if abs(D(r[5]) - D(r[6]) - D(r[8])) <= D("0.001")) == 10)
    chk("C carbonic acid 1: the print 69.278 is 0.026 above 96.8 - 27.548", D(T1[4][8]) - (D(T1[4][5]) - D(T1[4][6])), D("0.026"))
    truth("C the scaled column reproduces to 0.006 in all 11 rows (effect x 35.99/L0 x 72.415/fall)", all(abs(D(r[9]) * D("35.99") / D(r[4]) * D("72.415") / D(r[8]) - D(r[10])) <= D("0.006") for r in T1))
    chk("C a shift of 0.75 degree of the entry temperature is 1.04 per cent of the fall 72.415 of air 1", D("0.75") / D("72.415"), D("0.01036"), F(1, 10000))
    chk("C a fall wrong by 1 degree is 1.38 per cent of 72.415", D("1") / D("72.415"), D("0.01381"), F(1, 10000))
    a1 = T1[0]
    c1 = D(a1[10]) * (1 + (D("0.76") / D("0.7405") - 1) * r_p)
    chk("air 1: computed at 0.76 m = 15.695", c1, D("15.695"), F(1, 1000))
    chk("air 1: the print 15.644 is 0.051 below (0.33 per cent)", (c1 - D("15.644"), (c1 - D("15.644")) / c1), (D("0.051"), D("0.0033")), (F(1, 1000), F(1, 1000)))
    r_alt = (D("1.1954") - 1) / (D("1.3583") - 1)
    chk("air 1 with 1.1954 in the proportion: 15.6445", D(a1[10]) * (1 + (D("0.76") / D("0.7405") - 1) * r_alt), D("15.6445"), F(1, 1000))
    a2 = T1[1]
    chk("air 2 with 1.1954 in the proportion: 15.812, not the print 15.824", D(a2[10]) * (1 + (D("0.76") / D("0.7548") - 1) * r_alt), D("15.812"), F(1, 1000))
    chk("air 2 with 1.2396: 15.825 (the print 15.824)", D(a2[10]) * (1 + (D("0.76") / D("0.7548") - 1) * r_p), D("15.825"), F(1, 1000))
    chk("mean of the print 15.644 and 15.824 = 15.734", (D("15.644") + D("15.824")) / 2, D("15.734"))
    chk("mean of the computed 15.695 and 15.825 = 15.760; 0.17 per cent above 15.734", ((c1 + D("15.825")) / 2, (c1 + D("15.825")) / 2 / D("15.734") - 1), (D("15.760"), D("0.0017")), (F(1, 500), F(1, 1000)))
    for g, (a, b, m) in {"hydrogen": ("14.388", "14.040", "14.214"), "carbonic acid": ("19.798", "19.801", "19.800"), "oxygen": ("15.281", "15.449", "15.365")}.items():
        chk("mean " + g, (D(a) + D(b)) / 2, D(m), F(1, 1000))
    # per equal volume, air = 1; the flags come out of the first run and are recorded in the episode
    pv = [("hydrogen", "14.214", "0.9033"), ("carbonic acid", "19.800", "1.2583"), ("oxygen", "15.365", "0.9765"),
          ("nitrous oxide", "21.246", "1.3503"), ("olefiant gas", "24.435", "1.5530"), ("carbonic oxide", "16.270", "1.0340")]
    for g, num, pr in pv:
        prec_all("per volume " + g, pr, lambda a, b: a / b, [num, "15.734"], WANT_PV[g])
    # per equal weight (p. 157): per volume divided by the density against air
    pw = [("hydrogen", "0.9033", "0.0732", "12.3401"), ("carbonic acid", "1.2583", "1.5196", "0.8280"), ("oxygen", "0.9765", "1.1036", "0.8848"),
          ("nitrogen", "1.0000", "0.9691", "1.0318"), ("nitrous oxide", "1.3503", "1.5209", "0.8878"), ("olefiant gas", "1.5530", "0.9885", "1.5763"),
          ("carbonic oxide", "1.0340", "0.9569", "1.0805")]
    for g, v, d_, pr in pw:
        c = D(v) / D(d_)
        say("C per weight", g, f(c, 4), "print", pr, "match" if abs(c - D(pr)) <= 2 * hw(pr) + D("0.0001") else "DIFFERENT")
    chk("olefiant gas per weight: 1.5530 / 0.9885 = 1.5711, not the print 1.5763", D("1.5530") / D("0.9885"), D("1.5711"), F(1, 10000))
    # against water: per weight x 0.2669
    for g, pr, w in (("hydrogen", "12.3401", "3.2936"), ("carbonic acid", "0.8280", "0.2210"), ("oxygen", "0.8848", "0.2361"),
                     ("nitrogen", "1.0318", "0.2754"), ("nitrous oxide", "0.8878", "0.2369"), ("olefiant gas", "1.5763", "0.4207"), ("carbonic oxide", "1.0805", "0.2884")):
        chk("against water " + g, D(pr) * D("0.2669"), D(w), F(1, 2000))
    # the heat of the tube: 2.5 against 3.1 x 72/80
    chk("tube: 3.1 degrees at 80; proportional to 72: 2.79", D("3.1") * 72 / 80, D("2.79"))
    chk("with 2.79 every effect falls by 0.29; air 1: 15.133, 1.9 per cent", (D("2.79") - D("2.5"), D("15.423") - D("0.29"), D("0.29") / D("15.423")), (D("0.29"), D("15.133"), D("0.0188")), (0, 0, F(1, 1000)))
    ok0 = [g for g, L, T, b, L0, *rest in T1 if abs(D(L) / (1 + D("0.00375") * D(T)) - D(L0)) <= D("0.011")]
    say("C rows where the litres at 0 degrees reproduce with 0.00375 per degree to 0.011:", len(ok0), "of 11; others:", [g for g, *r in T1 if g not in ok0])
    truth("C the litres at 0 degrees reproduce with 0.00375 per degree (an assumption of this book) to 0.011 in 10 of 11 rows; air 2 gives 29.318 for the print 29.30", len(ok0) == 10 and abs(D("30.55") / (1 + D("0.00375") * D("11.2")) - D("29.318")) <= D("0.001"))
    ks = []
    for g, L, T, b, L0, Tin, Ts, Ta, fall, eff, sc, at in T1:
        k = (D(at) / D(sc) - 1) / (D("0.76") / D(b) - 1)
        ks.append((g, f(k, 3)))
    say("C implied coefficient k = (at 0.76 / scaled - 1) / (0.76 / b - 1) per row:", ks, "; the proportion of p. 138 gives", f(r_p, 3))
    # sensitivity: the tube correction 2.5 against 2.79 (p. 109 and note 1, p. 178), every row, the proportion of p. 138 for the pressure
    def means(tube):
        acc = {}
        for g, L, T, b, L0, Tin, Ts, Ta, fall, eff, sc, at in T1:
            s_ = (D(Ts) - D(Ta) - D(tube)) * D("35.99") / D(L0) * D("72.415") / D(fall)
            acc.setdefault(g.split(" ")[0] if g[-1].isdigit() else g, []).append(s_ * (1 + (D("0.76") / D(b) - 1) * r_p))
        return {k: sum(v) / len(v) for k, v in acc.items()}
    m25, m279 = means("2.5"), means("2.79")
    pv_ = {"hydrogen": "0.9033", "carbonic": "1.2583", "oxygen": "0.9765", "nitrous": "1.3503", "olefiant": "1.5530", "carbonic oxide": "1.0340"}
    dev = {}
    for k, pr in pv_.items():
        kk = {"nitrous": "nitrous oxide", "olefiant": "olefiant gas"}.get(k, k)
        dev[k] = (m25[kk] / m25["air"] - D(pr), m279[kk] / m279["air"] - m25[kk] / m25["air"])
    say("C sensitivity tube 2.79: mean of air", f(m25["air"], 3), "->", f(m279["air"], 3), "; per volume change", {k: f(v[1], 4) for k, v in dev.items()}, "; recomputed against print at 2.5", {k: f(v[0], 4) for k, v in dev.items()})
    chk("tube 2.79 instead of 2.5: the mean air effect 15.759 -> 15.432, 2.1 per cent lower", (m25["air"], m279["air"], 1 - m279["air"] / m25["air"]), (D("15.759"), D("15.432"), D("0.0207")), (F(1, 1000), F(1, 1000), F(1, 1000)))
    truth("tube 2.79: no per-volume number changes by more than 0.0081 (olefiant gas +0.0081 is the largest)", max(abs(v[1]) for v in dev.values()) <= D("0.0082"))
    truth("this recomputation with 2.5 reproduces the six printed per-volume numbers to 0.0034", max(abs(v[0]) for v in dev.values()) <= D("0.0034"))
    # the entry temperature of the gas: footnote of p. 102, the reading of the entry thermometer was between 95.6 and 92.6
    for g, L, T, b, L0, Tin, *rest in T1:
        say("C", g, "mean-of-reading-and-100 'T in'", Tin, "-> reading if the mean is with 100:", f(2 * D(Tin) - 100, 2))
    inside = [g for g, L, T, b, L0, Tin, *rest in T1 if D("92.6") <= 2 * D(Tin) - 100 <= D("95.6")]
    say("C rows whose implied reading lies inside 92.6 to 95.6:", inside)


# ------------------------------------------------------------------------------------------------ D Table 2, procedures
def secD():
    air = D("83.20")
    second = {"hydrogen": ("93.12", "0.893"), "carbonic acid": ("63.42", "1.311"), "oxygen": ("85.35", "0.974"),
              "nitrous oxide": ("63.24", "1.315"), "olefiant gas": ("49.52", "1.680"), "carbonic oxide": ("84.62", "0.983")}
    first = {"hydrogen": "0.9033", "carbonic acid": "1.2583", "oxygen": "0.9765", "nitrous oxide": "1.3503", "olefiant gas": "1.5530", "carbonic oxide": "1.0340"}
    diffs = {}
    for g, (m, pr) in second.items():
        c = air / D(m)
        chk("second procedure %s: 83.20/%s = %s within one unit of the print %s" % (g, m, f(c, 4), pr), c, D(pr), D("0.0011"))
        diffs[g] = (D(pr) - D(first[g])) / D(first[g]) * 100
        say("D", g, "second", pr, "first", first[g], "(second - first)/first =", f(diffs[g], 2), "per cent")
    chk("olefiant gas: +8.2 per cent", diffs["olefiant gas"], D("8.2"), F(1, 20))
    chk("carbonic oxide: -4.9 per cent", diffs["carbonic oxide"], D("-4.9"), F(1, 20))
    chk("the largest absolute difference of the six is 8.2 per cent", max(abs(v) for v in diffs.values()), D("8.2"), F(1, 20))


# --------------------------------------------------------------------------------------------- E the pressure experiment
def secE():
    chk("pressure ratio 1.0058 / 0.7405 = 1.3583", D("1.0058") / D("0.7405"), D("1.3583"), F(1, 10000))
    chk("3.44 m of water over 13.6 gives 0.2529 m of mercury (the print 0.2531)", D("3.44") / D("13.6"), D("0.2529"), F(1, 10000))
    chk("0.7527 + 0.2531 = 1.0058", D("0.7527") + D("0.2531"), D("1.0058"))
    chk("3.44 m of water answers 0.2531 m of mercury at the ratio 13.591 (the print gives no ratio)", D("3.44") / D("0.2531"), D("13.591"), F(1, 1000))
    chk("per volume, six numbers to six digits: 0.903394, 1.258421, 0.976548, 1.350324, 1.553006, 1.034066", tuple(D(n) / D("15.734") for n in ("14.214", "19.800", "15.365", "21.246", "24.435", "16.270")),
        (D("0.903394"), D("1.258421"), D("0.976548"), D("1.350324"), D("1.553006"), D("1.034066")), F(1, 2000000))
    chk("(1.2127 + 1.2665) / 2 = 1.2396", (D("1.2127") + D("1.2665")) / 2, D("1.2396"))
    chk("the two determinations differ by 4.3 per cent of the mean", (D("1.2665") - D("1.2127")) / D("1.2396"), D("0.0434"), F(1, 1000))
    chk("1.2396 / 1.3583 = 0.9126 (per equal mass)", D("1.2396") / D("1.3583"), D("0.9126"), F(1, 10000))
    L0 = D("31.10") / (1 + D("0.00375") * 5)
    say("E litres at 0 degrees = 31.10 / (1 + 5 x 0.00375) =", f(L0, 4))
    chk("fall 96.90 - 22.832 = 74.068, not the print 74.63", D("96.90") - D("22.832"), D("74.068"))
    sc1 = D("16.117") * D("35.99") / L0 * D("72.415") / D("74.63")
    sc2 = D("16.117") * D("35.99") / L0 * D("72.415") / D("74.068")
    chk("ratio with the print's fall 74.63: 1.1954", sc1 / D("15.423"), D("1.1954"), F(1, 1000))
    chk("ratio with the computed fall 74.068: 1.2045", sc2 / D("15.423"), D("1.2045"), F(1, 1000))
    chk("the print: 18.703 / 15.423 = 1.2127", D("18.703") / D("15.423"), D("1.2127"), F(1, 10000))
    truth("1.2396 < 1.3583: the heat of equal volumes grows less than the pressure", D("1.2396") < D("1.3583"))


# ---------------------------------------------------------------------------------------------------- F the three ways
def secF():
    # Layer 2 (item 11.153): the stationary balance of the calorimeter. m c F = h E (heat given up by the gas = heat lost to the air).
    m, c, Fa, h, E, W, dT, ma, mw, Faa, Fw, Ea, Ew, ca, cw = sp.symbols("m c F h E W dT m_a m_w F_a F_w E_a E_w c_a c_w", positive=True)
    Esol = sp.solve(sp.Eq(m * c * Fa, h * E), E)[0]
    truth("stationary balance: E = m c F / h", sp.simplify(Esol - m * c * Fa / h) == 0)
    # way 1: air and water in the same calorimeter; the water excess is brought to the mass and the fall of the air experiment
    Ew_scaled = Ew * ma / mw * Faa / Fw
    ratio = sp.solve(sp.Eq(Ea / Ew_scaled, ca / cw), ca)[0] / cw
    truth("way 1: c_a / c_w = E_a / E_w(scaled) with E_w(scaled) = E_w (m_a/m_w)(F_a/F_w)",
          sp.simplify(ratio - Ea / Ew_scaled) == 0 and sp.simplify((Ea / Ew_scaled) - (Ea * mw * Fw) / (Ew * ma * Faa)) == 0)
    # ways 2 and 3: m c F = W dT (the heat of the current equals W times the change of temperature of the calorimeter in the same time)
    csol = sp.solve(sp.Eq(m * c * Fa, W * dT), c)[0]
    truth("ways 2 and 3: c = W dT / (m F)", sp.simplify(csol - W * dT / (m * Fa)) == 0)
    chk("way 2: W dT / (m F) with 596.8, 1.5996, 46.860, 72.415 = 0.28133", D("596.8") * D("1.5996") / (D("46.860") * D("72.415")), D("0.28133"), F(1, 100000))
    chk("way 3: W dT / (m F) with 620.8, 4, 108.320, 85 = 0.26970", D("620.8") * 4 / (D("108.320") * 85), D("0.26970"), F(1, 100000))
    chk("water equivalent: 556 + 328 x 0.112 + 107 x 0.038 = 596.8", D("556") + D("328") * D("0.112") + D("107") * D("0.038"), D("596.8"), F(1, 20))
    chk("328 x 0.112 = 36.7 and 107 x 0.038 = 4.07 (print 4g.06)", (D("328") * D("0.112"), D("107") * D("0.038")), (D("36.7"), D("4.07")), (F(1, 20), F(1, 100)))
    chk("46.860 g for 35.99 l is 1.3020 g per litre; 108.320 g for 83.20 l is 1.30192", (D("46.860") / D("35.99"), D("108.320") / D("83.20")), (D("1.3020"), D("1.30192")), (F(1, 10000), F(1, 100000)))
    # first way (the current of water), p. 152 to 153 (text layer; the digits 72.415 of the OCR line are read from Table 1)
    sc = D("20.713") * D("46.860") / D("37.750") * D("72.415") / D("29.072")
    chk("first way: 20.713 x 46.860/37.750 x 72.415/29.072 = 64.05 (the print 64.045)", sc, D("64.045"), D("0.01"))
    chk("first way: 15.734 / 64.045 = 0.24567; the print 0.2460 is 0.00033 above", (D("15.734") / D("64.045"), D("0.2460") - D("15.734") / D("64.045")), (D("0.24567"), D("0.00033")), (F(1, 100000), F(1, 100000)))
    chk("first way: the mean of the printed 0.2460 and 0.2536 is 0.2498", (D("0.2460") + D("0.2536")) / 2, D("0.2498"))
    # second way (cooling), p. 154 (IMG for the water equivalent)
    chk("second way: 596.8 x 1.5996 / 72.415 = 13.183", D("596.8") * D("1.5996") / D("72.415"), D("13.183"), F(1, 1000))
    chk("second way: 13.183 / 46.860 = 0.2813", D("13.183") / D("46.860"), D("0.2813"), F(1, 10000))
    # third way, pp. 153 to 154 (IMG)
    chk("third way: 580 + 40.7 = 620.7; the print says 620.8", D("580") + D("40.7"), D("620.7"))
    chk("third way: 580 + 36.736 + 4.066 = 620.80", D("580") + D("328") * D("0.112") + D("107") * D("0.038"), D("620.80"), F(1, 100))
    chk("620.8 x 4 / 85 = 29.214", D("620.8") * 4 / 85, D("29.214"), F(1, 1000))
    chk("29.214 / 108.320 = 0.2697", D("29.214") / D("108.320"), D("0.2697"), F(1, 10000))
    chk("with 620.7: 0.2696 (one unit of the last digit)", D("620.7") * 4 / 85 / D("108.320"), D("0.2696"), F(1, 10000))
    prec_all("mean of 0.2498, 0.2813, 0.2697 = 0.2669", "0.2669", lambda a, b, c: (a + b + c) / 3, ["0.2498", "0.2813", "0.2697"], WANT_MEAN)
    chk("the three span 12.6 per cent of the smallest", (D("0.2813") - D("0.2498")) / D("0.2498") * 100, D("12.6"), F(1, 20))
    chk("the three span 11.8 per cent of the mean", (D("0.2813") - D("0.2498")) / D("0.2669") * 100, D("11.8"), F(1, 20))


# ------------------------------------------------------------------------------------------------------- G sound passage
def secG():
    c = D("116") * (1 - D("74.05") / D("100.58"))
    say("G 116 x (1 - 74.05/100.58) =", f(c, 3), "; the print 30.5")
    prec_all("heat of the sudden compression, 116 x (1 - 74.05/100.58) = 30.5", "30.5", lambda n, a, b: n * (1 - a / b), [(116, 0), "74.05", "100.58"], WANT_30)
    prec_all("x = 30.5 b / (a - b) = 318.4 with a = 1.000, b = 0.9126", "318.4", lambda b, a, n: n * b / (a - b), ["0.9126", "1.000", "30.5"], WANT_X)
    chk("318.4 - 12 = 306.4", D("318.4") - 12, D("306.4"))
    chk("x = 30.5 b/(1 - b): dx/db = 30.5/(1 - b)^2 = 3992 per unit of b, 39.9 for 0.01 of b", (D("30.5") / (1 - D("0.9126")) ** 2, D("30.5") / (1 - D("0.9126")) ** 2 / 100), (D("3992"), D("39.92")), (F(1), F(1, 10)))
    chk("1 - 74.05/100.58 = 0.2638 of the volume; the 1/116 rule: 30.60 degrees", (1 - D("74.05") / D("100.58"), 116 * (1 - D("74.05") / D("100.58"))), (D("0.2638"), D("30.60")), (F(1, 10000), F(1, 100)))
    for lab, ratio in (("1.2127", D("1.2127")), ("1.2665", D("1.2665"))):
        b = ratio / D("1.3583")
        x = D("30.5") * b / (1 - b)
        say("G sensitivity: with", lab, "b =", f(b, 4), "x =", f(x, 1), "zero point", f(x - 12, 1), "below ice")
    lo = D("30.5") * (D("1.2127") / D("1.3583")) / (1 - D("1.2127") / D("1.3583")) - 12
    hi = D("30.5") * (D("1.2665") / D("1.3583")) / (1 - D("1.2665") / D("1.3583")) - 12
    chk("sensitivity: the zero point with 1.2127 and with 1.2665 is 242 and 409 degrees below ice", (lo, hi), (D("242"), D("409")), (F(1, 2), F(1, 2)))
    chk("Irvine: 75 / (1 - 0.9) = 750 and 75 / (1 - 0.8) = 375", (D("75") / (1 - D("0.9")), D("75") / (1 - D("0.8"))), (750, 375))
    chk("the zero of Irvine, 750 degrees below ice, against 306.4: 2.45 times", D("750") / D("306.4"), D("2.448"), F(1, 100))
    chk("1 - 0.9126 = 0.0874, the small number in the denominator", 1 - D("0.9126"), D("0.0874"), F(1, 100000))
    chk("tube 2.79: the largest per-volume change 0.0081 is 0.52 per cent of olefiant gas 1.5530", D("0.0081") / D("1.5530") * 100, D("0.52"), F(1, 100))


# -------------------------------------------------------------------------------------------- H the numbers 11.5 takes
def secH():
    prec_all("(1.3583 - 1)/(1.2396 - 1) = 1.4954", "1.4954", lambda a, b: (a - 1) / (b - 1), ["1.3583", "1.2396"], WANT_H)
    chk("1.4954 against 3/2: 0.3 per cent below", D("1.4954") / F(3, 2) - 1, D("-0.0031"), F(1, 1000))
    prec_all("0.7405 m is 0.974 of the normal 0.76 m", "0.974", lambda a, b: a / b, ["0.7405", "0.76"], WANT_L)


# Expected flags, recorded after the first run. Differences from the frame (CH11-FRAME.md, (11.146)): carbonic acid shows no flag (the
# frame says D; the data bound is 1.25832 to 1.25852 and the print 1.2583 lies 0.00002 below it); carbonic oxide shows U (the frame says HD;
# 16.270 / 15.734 = 1.03407 against the print 1.0340, 0.00007 away, more than the half-unit 0.00005).
WANT_PV = {"hydrogen": "U", "carbonic acid": "", "oxygen": "HD", "nitrous oxide": "HD", "olefiant gas": "HD", "carbonic oxide": "U"}
WANT_MEAN = "HD"
WANT_X = "UD"
WANT_H = "HD"
WANT_L = "HD"
WANT_30 = "U"

for s_ in (secA, secB, secC, secD, secE, secF, secG, secH):
    s_()
print("\n".join(OUT))
print("checks:", N)
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
