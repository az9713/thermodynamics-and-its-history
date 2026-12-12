"""Chapter 12, episode 12.4 (Berzelius and Dulong; the water): every number printed in ch12/ep124.md.
Run from ROOT:   python -X utf8 -I code/ch12/ep124_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. The bound of a computed number comes from the half-unit of every printed input
(all corners of the box of the inputs). A range over a premise is a SENSITIVITY, never a bound. No modern value is used.
Sections: A dates, weekdays, ages, intervals; B the three weighings of p. 389; C the printed mean 12.488; D the old value 13.27
and 'presque un douzieme'; E the volume ratio and the densities (pp. 388 and 393); F the atoms of p. 395; G the letter of 1 March 1819
and the Essai; H the count of flags."""
import calendar
import itertools
from datetime import date
from fractions import Fraction as F
import sympy as sp

FAILS = []
N = 0
OUT = []


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def chk(label, got, want, tol=0):
    truth(label, abs(F(got) - F(want)) <= F(tol))


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    nd = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) * F(1, 10 ** nd)


def box(fn, ins):
    """value at the printed inputs, and the minimum and maximum over all corners of the half-unit box.
    ins: printed strings (each has its half-unit) or (value, 0) for a definition."""
    v = [F(x[0]) if isinstance(x, tuple) else D(x) for x in ins]
    h = [F(x[1]) if isinstance(x, tuple) else hw(x) for x in ins]
    c = fn(*v)
    lo = hi = c
    free = [i for i, x in enumerate(h) if x != 0]
    for s in itertools.product([-1, 1], repeat=len(free)):
        w = list(v)
        for i, sg in zip(free, s):
            w[i] = v[i] + sg * h[i]
        r = fn(*w)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def flags(printed, c, lo, hi):
    """H: print inside the half-unit of its last digit of the computed value; U: inside one unit; D: inside the data bound"""
    p, hp, g = D(printed), hw(printed), ""
    d = abs(c - p)
    if d <= hp:
        g += "H"
    elif d <= 2 * hp:
        g += "U"
    if lo <= p <= hi:
        g += "D"
    return g


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    mo = 0
    while add_ym(d1, y, mo + 1) <= d2:
        mo += 1
    return y, mo, (d2 - add_ym(d1, y, mo)).days


def wd(d):
    return d.strftime("%A")




FLAGLOG = {}


def pa(label, printed, fn, ins):
    """a printed-against-computed comparison with the all-inputs bound; the flags are logged"""
    c, lo, hi = box(fn, ins)
    g = flags(printed, c, lo, hi)
    FLAGLOG[label] = g
    say("  %-40s print %-9s computed %.5f  bound %.5f to %.5f  flags %r" % (label, printed, float(c), float(lo), float(hi), g))
    return c, lo, hi


# --------------------------------------------------------------------------------------------------------------------------
# A. dates
# --------------------------------------------------------------------------------------------------------------------------
def secA():
    arr = date(1818, 8, 24)
    born = date(1779, 8, 20)
    tab = date(1819, 1, 15)
    d6f = date(1819, 2, 6)
    let = date(1819, 3, 1)
    back = date(1819, 3, 25)
    mem = date(1819, 4, 12)
    may2 = date(1819, 5, 2)
    jouy1, jouy2 = date(1819, 5, 12), date(1819, 5, 13)
    leave = date(1819, 6, 12)
    cahier = date(1818, 7, 27)
    for d, n in [(arr, "Monday"), (born, "Friday"), (tab, "Friday"), (d6f, "Saturday"), (let, "Monday"), (back, "Thursday"),
                 (mem, "Monday"), (may2, "Sunday"), (jouy1, "Wednesday"), (jouy2, "Thursday"), (leave, "Saturday")]:
        truth("weekday of %s is %s" % (d, n), wd(d) == n)
    truth("Berzelius on 24 Aug 1818: 39 y 0 m 4 d", ymd(born, arr) == (39, 0, 4))
    chk("27 July to 24 August 1818: 28 days", (arr - cahier).days, 28)
    chk("24 Aug 1818 to 15 Jan 1819: 144 days", (tab - arr).days, 144)
    chk("24 Aug 1818 to 1 Mar 1819: 189 days", (let - arr).days, 189)
    chk("24 Aug 1818 to 12 Apr 1819: 231 days", (mem - arr).days, 231)
    chk("15 Jan to 6 Feb 1819: 22 days", (d6f - tab).days, 22)
    chk("15 Jan to 1 Mar 1819: 45 days", (let - tab).days, 45)
    chk("6 Feb to 1 Mar 1819: 23 days", (let - d6f).days, 23)
    chk("1 Mar to 25 Mar 1819: 24 days", (back - let).days, 24)
    chk("1 Mar to 12 Apr 1819: 42 days", (mem - let).days, 42)
    chk("12 Apr to 2 May 1819: 20 days", (may2 - mem).days, 20)
    chk("25 Mar to 13 May 1819: 49 days", (jouy2 - back).days, 49)
    chk("12 Apr to 12 Jun 1819: 61 days", (leave - mem).days, 61)
    chk("24 Aug 1818 to 12 Jun 1819: 292 days", (leave - arr).days, 292)
    chk("25 March 1819 minus 8 days: 17 March", (back - date(1819, 3, 17)).days, 8)
    say("A: Berzelius aged", ymd(born, arr), "on 24 Aug 1818 (Mon); 15 Jan 1819 Fri; 6 Feb Sat; 1 Mar Mon; 25 Mar Thu; 12 Apr Mon; 2 May Sun;"
        " 12-13 May Wed-Thu; 12 Jun Sat; intervals 28, 144, 189, 231, 45, 24, 42, 49, 61, 292 days")


# --------------------------------------------------------------------------------------------------------------------------
# B. the three weighings (p. 389, IMG)
# --------------------------------------------------------------------------------------------------------------------------
ROWS = [("8.051", "9.052", "12.434", "88.942", "11.058"),
        ("10.832", "12.197", "12.601", "88.809", "11.191"),
        ("8.246", "9.270", "12.418", "88.954", "11.046")]


def secB():
    say("B: the three weighings")
    for i, (o, w, h, po, ph) in enumerate(ROWS, 1):
        pa("exp.%d  xi = 100 (Mw - MO) / MO" % i, h, lambda o_, w_: (w_ - o_) / o_ * 100, [o, w])
        pa("exp.%d  oxygen in 100 water 100 MO/Mw" % i, po, lambda o_, w_: o_ / w_ * 100, [o, w])
        pa("exp.%d  hydrogen in 100 water" % i, ph, lambda o_, w_: (w_ - o_) / w_ * 100, [o, w])
        truth("exp.%d: the printed O and H in 100 water sum to 100" % i, D(po) + D(ph) == 100)
    # the identity 100 MO/Mw = 10000/(100 + xi)
    wv, ov = sp.symbols("w o", positive=True)
    xi = (wv - ov) / ov * 100
    truth("SymPy: 100 o/w = 10000/(100 + xi)", sp.simplify(100 * ov / wv - 10000 / (100 + xi)) == 0)
    truth("SymPy: 100 - 100 o/w = 100 xi/(100 + xi)", sp.simplify(100 - 100 * ov / wv - 100 * xi / (100 + xi)) == 0)
    truth("SymPy: xi = 100 (w/o - 1)", sp.simplify(xi - 100 * (wv / ov - 1)) == 0)
    # the hydrogen per 100 water by the identity, with the printed xi
    for (o, w, h, po, ph) in ROWS:
        chk("10000/(100+xi) with the printed xi gives the printed O share within 0.0005", 10000 / (100 + D(h)), D(po), F("0.0005") + F("0.0005"))
    # the oxygen of the second row: 10.832 read on the image; the OCR 10.892 would give another xi
    pa("exp.2 if oxygen were 10.892 (OCR reading)", "12.601", lambda o_, w_: (w_ - o_) / o_ * 100, ["10.892", "12.197"])
    truth("with 10.892 the second row gives xi = 11.98, far from the print 12.601", abs(float((D("12.197") - D("10.892")) / D("10.892") * 100) - 11.98) < 0.01)


# --------------------------------------------------------------------------------------------------------------------------
# C. the printed mean
# --------------------------------------------------------------------------------------------------------------------------
def secC():
    say("C: the printed mean")
    hs = ["12.434", "12.601", "12.418"]
    mean_p = sum(D(x) for x in hs) / 3
    chk("mean of the three printed xi = 12.4843333", mean_p, F("12.4843333"), F("0.0000001"))
    c, lo, hi = pa("printed mean, from the three printed xi", "12.488", lambda *xs: sum(xs) / 3, hs)
    truth("the printed mean 12.488 is outside the data bound 12.4838 to 12.4848 of the three printed values",
          abs(float(lo) - 12.48383) < 1e-4 and abs(float(hi) - 12.48483) < 1e-4 and not (lo <= D("12.488") <= hi))
    chk("12.488 minus the mean of the three: 0.0036667", D("12.488") - mean_p, F("0.0036667"), F("0.0000001"))
    # from the six raw weights
    def mean_raw(o1, w1, o2, w2, o3, w3):
        return sum((w - o) / o * 100 for o, w in [(o1, w1), (o2, w2), (o3, w3)]) / 3
    ins = [x for r in ROWS for x in (r[0], r[1])]
    cr, lor, hir = pa("printed mean, from the six raw weights", "12.488", mean_raw, ins)
    truth("from the raw weights the mean is 12.4843 and the bound 12.4743 to 12.4944 contains 12.488 (flag D)",
          abs(float(cr) - 12.48431) < 1e-4 and lor < D("12.488") < hir and FLAGLOG["printed mean, from the six raw weights"] == "D")
    say("  the bound from the raw weights", float(lor), float(hir))
    # the scatter of the three (a premise: three independent draws of one quantity): sample standard deviation and standard error
    xs = [D(x) for x in hs]
    var = sum((x - mean_p) ** 2 for x in xs) / 2
    sd = float(var) ** 0.5
    se = sd / 3 ** 0.5
    truth("sample standard deviation 0.1014 and standard error 0.0585 of the three printed xi", abs(sd - 0.10136) < 1e-4 and abs(se - 0.05852) < 1e-4)
    truth("the old value 13.27 is 0.782 above the printed mean, 13.4 standard errors (n = 3, a sensitivity and not a bound)", abs(float(D("13.27") - D("12.488")) / se - 13.36) < 0.05)
    truth("the spread 0.183 is 14 times the half-width 0.0131 of the bound of the first row", abs(0.183 / 0.01319 - 13.9) < 0.2)
    say("  sd", sd, "se", se, "13.27 is", float(D("13.27") - D("12.488")) / se, "standard errors above 12.488")
    # the spread of the three
    chk("spread max - min of the three printed xi = 0.183", max(D(x) for x in hs) - min(D(x) for x in hs), F("0.183"))
    chk("mean without the second weighing 12.426", (D("12.434") + D("12.418")) / 2, F("12.426"))
    chk("spread in per cent of the mean: 1.466", F("0.183") / F("12.488") * 100, F("1.4654"), F("0.001"))
    # sensitivity over the rule of the mean (premise: the book does not know the rule)
    O = [D(r[0]) for r in ROWS]
    W = [D(r[1]) for r in ROWS]
    pooled = (sum(W) - sum(O)) / sum(O) * 100
    mshare = sum(D(r[3]) for r in ROWS) / 3
    from_mean_share = 100 * (100 / mshare - 1)
    mh = sum(D(r[4]) for r in ROWS) / 3
    from_mh = mh / (100 - mh) * 100
    vals = {"arithmetic mean of the three xi": mean_p, "pooled: (sum Mw - sum MO)/sum MO": pooled,
            "from the mean O share 88.9017": from_mean_share, "from the mean H share 11.0983": from_mh,
            "median of the three": sorted(D(x) for x in hs)[1]}
    for k, v in vals.items():
        say("  rule of the mean: %-36s %.4f" % (k, float(v)))
    truth("pooled = 12.4959 (rounded)", abs(float(pooled) - 12.4959) < 1e-4)
    truth("from the mean O share 12.4838; from the mean H share 12.4838", abs(float(from_mean_share) - 12.4838) < 1e-4 and abs(float(from_mh) - 12.4838) < 2e-4)
    truth("the print 12.488 equals none of the five rules at the half-unit 0.0005", all(abs(v - D("12.488")) > F("0.0005") for v in vals.values()))
    say("  sensitivity over the rule: ", float(min(vals.values())), "to", float(max(vals.values())), "; print 12.488 is inside this range")
    truth("12.488 lies between the arithmetic mean (12.4843) and the pooled value (12.4959)", mean_p < D("12.488") < pooled)
    truth("mean O share of the printed O shares 88.9017 and H 11.0983", abs(float(mshare) - 88.9017) < 1e-4 and abs(float(mh) - 11.0983) < 1e-4)
    truth("the print 88.9 and 11.1 are the roundings of 88.9017 and 11.0983 (inside the half-unit 0.05)", abs(D("88.9") - mshare) <= F("0.05") and abs(D("11.1") - mh) <= F("0.05"))


# --------------------------------------------------------------------------------------------------------------------------
# D. the old value and 'presque un douzieme'
# --------------------------------------------------------------------------------------------------------------------------
def secD():
    say("D: 13.27 against 12.488")
    old, new = D("13.27"), D("12.488")
    d = old - new
    chk("13.27 - 12.488 = 0.782", d, F("0.782"))
    r1 = d / new
    r2 = d / old
    truth("0.782/12.488 = 6.2620 per cent = 1/15.97", abs(float(r1 * 100) - 6.262) < 1e-3 and abs(1 / float(r1) - 15.970) < 1e-3)
    truth("0.782/13.27 = 5.893 per cent = 1/16.97", abs(float(r2 * 100) - 5.893) < 1e-3 and abs(1 / float(r2) - 16.97) < 1e-2)
    truth("1/12 = 8.333 per cent; the difference that gives 1/12 of 12.488 would be 1.0407", abs(100 / 12 - 8.3333) < 1e-3 and abs(float(new / 12) - 1.0407) < 1e-4)
    truth("no base tested gives 1/12: the ratios 1/15.97 and 1/16.97 are 24.8 and 29.3 per cent below 1/12",
          abs(abs(float(r1) - 1 / 12) / (1 / 12) * 100 - 24.86) < 0.05 and abs(abs(float(r2) - 1 / 12) / (1 / 12) * 100 - 29.27) < 0.05)
    say("  the same difference in the oxygen share of 100 water")
    o_old = 10000 / (100 + old)
    o_new = 10000 / (100 + new)
    say("   O in 100 water: old", float(o_old), "new (13.27 -> 12.488)", float(o_new), "difference", float(o_new - o_old), "points")
    truth("old O share 88.2846 and new 88.8984, a rise of 0.6137 points", abs(float(o_old) - 88.2846) < 1e-4 and abs(float(o_new) - 88.8984) < 1e-4 and abs(float(o_new - o_old) - 0.6137) < 1e-4)
    # the letter of 1 March 1819: 'mer an 1/2 procent' from the former figures
    chk("letter: 88.94 - 88.2846 = 0.6554 points (more than 1/2)", D("88.94") - o_old, F("0.6554"), F("0.0001"))


# --------------------------------------------------------------------------------------------------------------------------
# E. the volume ratio and the densities
# --------------------------------------------------------------------------------------------------------------------------
def secE():
    say("E: xi = 200 rho_H / rho_O")
    # SymPy: weights of H and O in water when the volume ratio is 2 : 1: M_H = 2 V rho_H, M_O = V rho_O
    V, rh, ro = sp.symbols("V rho_H rho_O", positive=True)
    xi = 100 * (2 * V * rh) / (V * ro)
    truth("SymPy: xi = 100 M_H/M_O = 200 rho_H/rho_O", sp.simplify(xi - 200 * rh / ro) == 0)
    # old: Biot and Arago (p. 393, IMG): oxygen 1.10359, hydrogen 0.07321 or 0.07521 (the digit is a 3 or a 5 on the scan)
    pa("old xi from 1.10359 and 0.07321", "13.27", lambda a, b: 200 * a / b, ["0.07321", "1.10359"])
    pa("old xi from 1.10359 and 0.07521", "13.27", lambda a, b: 200 * a / b, ["0.07521", "1.10359"])
    truth("0.07321 gives 13.2676 (print 13.27: flag H); 0.07521 gives 13.6301 (no flag: a real difference of 0.36)",
          FLAGLOG["old xi from 1.10359 and 0.07321"] == "H" and FLAGLOG["old xi from 1.10359 and 0.07521"] == "")
    chk("200 x 0.07321 / 1.10359 = 13.2676", F(200) * D("0.07321") / D("1.10359"), F("13.2676"), F("0.0001"))
    chk("200 x 0.07521 / 1.10359 = 13.6301", F(200) * D("0.07521") / D("1.10359"), F("13.6301"), F("0.0001"))
    # new densities: 1.1026 and 0.0687 (measured) or 0.0688 (computed, note (a))
    c1 = pa("new xi from 1.1026 and 0.0687", "12.488", lambda a, b: 200 * a / b, ["0.0687", "1.1026"])
    c2 = pa("new xi from 1.1026 and 0.0688", "12.488", lambda a, b: 200 * a / b, ["0.0688", "1.1026"])
    truth("0.0687 gives 12.4615 (no flag: 0.0265 below the print); 0.0688 gives 12.4796 (flag D: 12.488 is inside its data bound 12.4700 to 12.4892)",
          abs(float(c1[0]) - 12.4615) < 1e-4 and abs(float(c2[0]) - 12.4796) < 1e-4 and FLAGLOG["new xi from 1.1026 and 0.0687"] == "" and FLAGLOG["new xi from 1.1026 and 0.0688"] == "D")
    # the density that 12.488 implies: rho_H = 12.488/200 x 1.1026
    c, lo, hi = pa("rho_H from 12.488 and 1.1026 (print 0.0688)", "0.0688", lambda x_, o_: x_ / 200 * o_, ["12.488", "1.1026"])
    truth("computed 0.068846, bound 0.068840 to 0.068852, print 0.0688 (flag H: inside the half-unit 0.00005 of its last digit)", abs(float(c) - 0.068846) < 1e-6 and abs(float(lo) - 0.068840) < 1e-6 and abs(float(hi) - 0.068852) < 1e-6 and FLAGLOG["rho_H from 12.488 and 1.1026 (print 0.0688)"] == "H")
    # the decomposition of the change from 13.268 to 12.488
    xo = F(200) * D("0.07321") / D("1.10359")
    only_o = F(200) * D("0.07321") / D("1.1026")
    only_h = F(200) * D("0.0687") / D("1.10359")
    both = F(200) * D("0.0687") / D("1.1026")
    say("  from 0.07321/1.10359:", float(xo), "; new oxygen density only", float(only_o), "; new hydrogen density only", float(only_h), "; both", float(both))
    truth("a change of the oxygen density alone moves xi by +0.0119; of the hydrogen density alone by -0.8173; both together by -0.8061",
          abs(float(only_o - xo) - 0.0119) < 1e-4 and abs(float(only_h - xo) + 0.8173) < 1e-4 and abs(float(both - xo) + 0.8061) < 1e-4)
    truth("hydrogen density: 0.0687 against 0.07321 is 6.16 per cent lower; oxygen 1.1026 against 1.10359 is 0.09 per cent lower",
          abs(float((D("0.07321") - D("0.0687")) / D("0.07321") * 100) - 6.16) < 0.01 and abs(float((D("1.10359") - D("1.1026")) / D("1.10359") * 100) - 0.0897) < 0.001)
    # the paper's own check: oxygen 1.1026 saturated 1.1027
    say("  the paper's other numbers: dry oxygen 1.1026, saturated 1.1027; hydrogen 0.6276 g in the third table")
    # note (a): the proportions by weight and 1.1026 give 0.0688
    # density of nitrogen from the nitrate of lead (note 1, p. 394): 0.977 (print) against 0.976
    # nitrogen: lead oxide 7.171 oxygen in 100; nitrate 67.31 oxide, 32.69 acid (Berzelius); 'on trouve 0,977'. Not recomputed: the
    # composition of the acid needs the atom of nitrogen; the book prints the 0.977 as printed.


def secE2():
    say("E2: the densities of p. 392 and p. 393 from the weights of gas (IMG)")
    # dry gases (p. 392): air 10.995 and 10.993 (mean 10.994), oxygen 12.122: the weights of gas at 0 and 0m,76 in grams
    c, lo, hi = pa("mean weight of air, dry (10.995, 10.993)", "10.994", lambda x, y: (x + y) / 2, ["10.995", "10.993"])
    c, lo, hi = pa("density of oxygen, dry 12.122 / 10.994", "1.1026", lambda o, a: o / a, ["12.122", "10.994"])
    # saturated gases (p. 393): air 9.1358, oxygen 10.0743, hydrogen 0.6276
    c, lo, hi = pa("density of oxygen, saturated 10.0743 / 9.1358", "1.1027", lambda o, a: o / a, ["10.0743", "9.1358"])
    ch, lh, hh = pa("density of hydrogen 0.6276 / 9.1358", "0.0687", lambda h, a: h / a, ["0.6276", "9.1358"])
    truth("0.6276/9.1358 = 0.068697 with bound 0.068691 to 0.068703; print 0.0687 (flags H and D)",
          abs(float(ch) - 0.068697) < 1e-6 and abs(float(lh) - 0.068691) < 1e-6 and abs(float(hh) - 0.068703) < 1e-6 and FLAGLOG["density of hydrogen 0.6276 / 9.1358"] == "HD")
    # the density route against the weighing route
    pa("hydrogen density from the weighings 12.488/200 x 1.1026", "0.0687", lambda x_, o_: x_ / 200 * o_, ["12.488", "1.1026"])
    truth("the weighing route 0.068846 lies outside the data bound 0.068691 to 0.068703 of the direct density: a real difference of 0.00015, 0.218 per cent",
          not (lh <= F(12488, 1000) / 200 * D("1.1026") <= hh) and abs(float((F(12488, 1000) / 200 * D("1.1026") - ch) / ch * 100) - 0.2177) < 1e-3)
    # xi from the direct densities
    x_dir, lx, hx = pa("xi from the direct densities 200 x 0.6276/9.1358 / 1.1026", "12.488", lambda h, a: 200 * h / a / D("1.1026"), ["0.6276", "9.1358"])
    truth("xi from the direct densities is 12.4609, 0.0271 below the print 12.488", abs(float(x_dir) - 12.4609) < 1e-4 and abs(float(D("12.488") - x_dir) - 0.0271) < 1e-4)
    truth("the paper's note (a): 0.0688 against 0.0687 differ by 0.0001, which is 0.146 per cent of 0.0687", abs(float((D("0.0688") - D("0.0687")) / D("0.0687") * 100) - 0.1456) < 1e-3)
    # p. 390: the cause the paper names, air left in the hydrogen. Premises: ideal mixture by volume, density of air 1 (air = 1 scale), hydrogen 0.0687
    f = (D("0.07321") - D("0.0687")) / (1 - D("0.0687"))
    truth("air by volume that lifts 0.0687 to the old 0.07321: 0.4843 per cent; one per cent of air would give 0.0780",
          abs(float(f) * 100 - 0.4843) < 1e-3 and abs(float(D("0.0687") + D("0.01") * (1 - D("0.0687"))) - 0.0780) < 1e-4)
    # the letter against the identity with the paper's oxygen density
    xl = 200 * D("0.0695") / D("1.1026")
    rho_l = F(1243535, 100000) * D("1.1026") / 200
    truth("letter: xi 12.43535 and the oxygen density 1.1026 imply hydrogen 0.06856; the letter's 0.0695 is 1.38 per cent above it",
          abs(float(rho_l) - 0.06856) < 1e-5 and abs(float(D("0.0695") / rho_l - 1) * 100 - 1.38) < 0.01)
    truth("letter: 0.0695 and xi 12.43535 imply an oxygen density of 1.1178 (1.38 per cent above 1.1026)",
          abs(float(200 * D("0.0695") / F(1243535, 100000)) - 1.1178) < 1e-4 and abs(float((200 * D("0.0695") / F(1243535, 100000)) / D("1.1026") - 1) * 100 - 1.38) < 0.02)
    # which row of the paper has the letter's two-decimal shares 88.94 : 11.06
    def sh(mo, mw):
        o = 100 * D(mo) / D(mw)
        return round(float(o), 2), round(float(100 - o), 2)
    rows = {"exp.1": sh("8.051", "9.052"), "exp.2": sh("10.832", "12.197"), "exp.3": sh("8.246", "9.270"), "mean of the three shares": (round(88.90167, 2), round(11.09833, 2))}
    truth("at two decimals only exp.1 gives 88.94 : 11.06 (exp.2 88.81 : 11.19, exp.3 88.95 : 11.05, mean 88.90 : 11.10)",
          rows["exp.1"] == (88.94, 11.06) and rows["exp.2"] == (88.81, 11.19) and rows["exp.3"] == (88.95, 11.05) and rows["mean of the three shares"] == (88.90, 11.10))
    # Avogadro 1821 (Memorie vol. 26): hydrogen 0.0624 with oxygen = 1; oxygen 16.026 with hydrogen = 1
    cv, lv, hv = pa("Avogadro: 1 / 0.0624", "16.026", lambda h: 1 / h, ["0.0624"])
    truth("1/0.0624 = 16.0256, the print 16.026 is inside the half-unit (flag H)", abs(float(cv) - 16.0256) < 1e-4 and abs(float(cv) - 16.026) <= 0.0005)
    truth("0.0624 is the paper's 6.244/100 = 0.06244 rounded to four decimals (inside the half-unit 0.00005)", abs(float(D("6.244") / 100) - 0.0624) <= 0.00005)
    # the letter's 'more than 1/2 per cent'
    chk("letter: 0.6554 points is 0.742 per cent of the old oxygen share 88.2846", (D("88.94") - 10000 / (100 + D("13.27"))) / (10000 / (100 + D("13.27"))) * 100, F("0.7424"), F("0.0002"))


# --------------------------------------------------------------------------------------------------------------------------
# F. the atoms of p. 395
# --------------------------------------------------------------------------------------------------------------------------
def secF():
    say("F: the table of p. 395 (oxygen = 100)")
    pa("hydrogen atom 12.488/2", "6.244", lambda h: h / 2, ["12.488"])
    truth("hydrogen atom flags H and D, bound 6.24375 to 6.24425", FLAGLOG["hydrogen atom 12.488/2"] == "HD")
    pa("nitrogen atom 0.976/1.1026 x 100", "88.518", lambda a, b: a / b * 100, ["0.976", "1.1026"])
    chk("nitrogen: 0.976/1.1026 x 100 = 88.5181", F("0.976") / F("1.1026") * 100, F("88.5181"), F("0.0001"))
    pa("water vapour 50 + 6.244", "56.244", lambda h: 50 + h, ["6.244"])
    pa("water vapour (100 + 12.488)/2", "56.244", lambda h: (100 + h) / 2, ["12.488"])
    pa("O per 100 water from atoms 100/112.488", "88.9", lambda h: 100 / (100 + h) * 100, ["12.488"])
    pa("H per 100 water from atoms", "11.1", lambda h: h / (100 + h) * 100, ["12.488"])
    pa("density of water vapour (1.1026 + 2 x 0.0688)/2", "0.620", lambda o, h: (o + 2 * h) / 2, ["1.1026", "0.0688"])
    truth("the printed vapour density 0.620 is the mean of one volume of oxygen and two of hydrogen, halved: 0.6201",
          abs(float((D("1.1026") + 2 * D("0.0688")) / 2) - 0.6201) < 1e-4)
    # the volume rule behind the atom: water = 1 volume O + 2 volumes H; atom of H = xi/2
    h = sp.symbols("h", positive=True)
    pa("atom of hydrogen from the density 100 x 0.0688 / 1.1026", "6.244", lambda h, o: 100 * h / o, ["0.0688", "1.1026"])
    pa("atom of hydrogen from the direct density 100 x 0.0687 / 1.1026", "6.244", lambda h, o: 100 * h / o, ["0.0687", "1.1026"])
    pa("vapour atom from the density 100 x 0.620 / 1.1026", "56.244", lambda v, o: 100 * v / o, ["0.620", "1.1026"])
    truth("SymPy: (100 + h)/2 = 50 + h/2 (atom of the vapour of water from the atom of hydrogen)", sp.simplify((100 + 2 * h) / 2 - (50 + h)) == 0)


# --------------------------------------------------------------------------------------------------------------------------
# G. the letter and the Essai
# --------------------------------------------------------------------------------------------------------------------------
def secG():
    say("G: the letter of 1 March 1819 and the Essai")
    c, lo, hi = pa("letter: xi from 88,94 : 11,06", "12.435", lambda h, o: h / o * 100, ["11.06", "88.94"])
    truth("xi from the letter is 12.4354 with bound 12.4290 to 12.4417 and the Essai print 12.435 (H and D)",
          abs(float(c) - 12.4354) < 1e-4 and abs(float(lo) - 12.4290) < 1e-4 and abs(float(hi) - 12.4417) < 1e-4 and FLAGLOG["letter: xi from 88,94 : 11,06"] == "HD")
    exp1 = D("8.051")
    c1, l1, h1 = box(lambda o, w: (w - o) / o * 100, ["8.051", "9.052"])
    truth("the first weighing xi = 12.4332 lies inside the bound of the letter and the mean 12.488 outside",
          lo <= c1 <= hi and not (lo <= D("12.488") <= hi))
    truth("letter: O share 88.94 equals the first weighing 88.942 within 0.0025 (the half-units 0.005 and 0.0005)", abs(D("88.94") - D("88.942")) <= F("0.0025"))
    truth("letter: H share 11.06 and the first weighing 11.058: difference 0.002", abs(D("11.06") - D("11.058")) == F("0.002"))
    pa("letter: xi/2 against 6.25 'eller nagot ringare'", "6.25", lambda h: h / 2, ["12.4354"])
    truth("the half of 12.4354 is 6.2177, below 6.25: 'nagot ringare' holds", D("12.4354") / 2 < D("6.25"))
    truth("letter density 0.0695 against paper 0.0688: 1.0174 per cent above; against 0.0687: 1.1645 per cent",
          abs(float((D("0.0695") - D("0.0688")) / D("0.0688") * 100) - 1.0174) < 1e-3 and abs(float((D("0.0695") - D("0.0687")) / D("0.0687") * 100) - 1.1645) < 1e-3)
    truth("letter: 0.0695 x 100/0.0688... the density implied by 12.4354: 12.4354/200 x 1.1026 = 0.06856", abs(float(D("12.4354") / 200 * D("1.1026")) - 0.068552) < 1e-5)
    # the density 0.0695 and the oxygen density: with the xi of the letter the oxygen density would be 200 x 0.0695 / 12.4354
    truth("with xi = 12.4354 and hydrogen 0.0695 the oxygen density would be 1.1178 (the letter prints no oxygen density)",
          abs(float(200 * D("0.0695") / D("12.4354")) - 1.1178) < 1e-4)
    # the Essai (pp. 128 to 129, OCR): 112.435; atom 6.2175; 'eller nagot ringare'
    chk("Essai: (112.435 - 100)/2 = 6.2175", (D("112.435") - 100) / 2, D("6.2175"))
    chk("Essai 12.435 against paper 12.488: 0.053", D("12.488") - D("12.435"), F("0.053"))
    truth("0.053 is 0.424 per cent of 12.488", abs(float(F("0.053") / F("12.488") * 100) - 0.4244) < 1e-3)
    chk("atom 6.2175 against 6.244: 0.0265, 0.4244 per cent", D("6.244") - D("6.2175"), F("0.0265"))
    # the notice in the Annals of Philosophy XIII (April 1819): "very nearly 0.069": 0.069 against 0.0695 and 0.0688
    truth("0.069 lies between 0.0688 and 0.0695 and is 0.29 per cent above 0.0688", abs(float((D("0.069") - D("0.0688")) / D("0.0688") * 100) - 0.2907) < 1e-3)


# --------------------------------------------------------------------------------------------------------------------------
# H. the count of flags
# --------------------------------------------------------------------------------------------------------------------------
def secH():
    rows = {k: v for k, v in FLAGLOG.items() if k.startswith("exp.")}
    real = [k for k, v in FLAGLOG.items() if v == ""]
    rows3 = {k: v for k, v in rows.items() if "OCR" not in k}
    say("H: the nine entries of the three weighings and their flags:", {k[:30]: v for k, v in rows3.items()})
    truth("nine entries of the three weighings", len(rows3) == 9)
    # fixed tolerance 0.002 of the earlier check: rows beyond it
    nold = sum(1 for (o, w, h, po, ph) in ROWS if abs(D(h) - (D(w) - D(o)) / D(o) * 100) > F("0.002"))
    truth("fixed tolerance 0.002: 0 rows", nold == 0)
    mean_row = FLAGLOG["printed mean, from the three printed xi"]
    truth("the printed mean is the only entry of the table of weighings with no flag (a real difference)",
          mean_row == "" and all(v != "" for v in rows3.values()))
    say("H: entries with no flag:", real)


def main():
    secA()
    secB()
    secC()
    secD()
    secE()
    secE2()
    secF()
    secG()
    secH()
    print("\n".join(OUT))
    print("checks:", N)
    if FAILS:
        print("FAILED:", FAILS)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
