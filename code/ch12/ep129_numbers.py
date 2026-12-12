"""Chapter 12, episode 12.9 (Paris, 1838: Dulong's death, the papers, the scrap in the ashes, the table of the heats of combustion):
every number printed in ch12/ep129.md.
Run from ROOT:   python -X utf8 -I code/ch12/ep129_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. The bound of a computed number comes from the half-unit of every printed input
(all corners of the box of the inputs). A range over a premise is a SENSITIVITY, never a bound. No modern value is used.
Data source of section C: Comptes rendus des seances de l'Academie des sciences, tome 7 (2e semestre 1838), pp. 873 to 877; every digit
below was read on the page image (archive.org item ComptesRendusAcademieDesSciences0007, leaf = printed page - 1, tested on pp. 129,
486, 604, 872, 875, 876, 877 and 965; label IMG). Where the OCR text differs from the image the image is used (6217,2 and 6022,6 of
the hydrogen rows; 9257,2 of the ether; 4118 of the copper; 7378 of the zinc; 6411 of the tin; 6611 of the protoxide of tin).
Sections: A dates, weekdays, intervals, ages; B Hess's two calendars; C the table (hydrogen, marsh gas, carbonic oxide, olefiant gas,
solids); D the test of Hess's second and third statements against the table; E the correction of Rumford (Layer 2, SymPy);
F the votes; G the join to chapter 13 (years)."""
import calendar
import itertools
import math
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
    """value, lower and upper bound of fn over the box of the printed inputs (each at its half-unit)."""
    v = [D(x) for x in ins]
    h = [hw(x) for x in ins]
    c = fn(*v)
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(v)):
        w = [v[i] + s[i] * h[i] for i in range(len(v))]
        r = fn(*w)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def wd(y, m, d):
    return calendar.day_name[date(y, m, d).weekday()]


def days(a, b):
    return (date(*b) - date(*a)).days


def add_ym(d, years, months):
    y = d.year + years
    m = d.month + months
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    dd = min(d.day, calendar.monthrange(y, m)[1])
    return date(y, m, dd)


def ymd(d1, d2):
    """completed years, months, days from d1 to d2 (day clamped to the end of a short month)."""
    y = d2.year - d1.year
    m = d2.month - d1.month
    if d2.day < d1.day:
        m -= 1
    if m < 0:
        y -= 1
        m += 12
    base = add_ym(d1, y, m)
    return y, m, (d2 - base).days


# ---------------------------------------------------------------------------------------------------------------------------
# A. dates, weekdays, intervals, ages
# ---------------------------------------------------------------------------------------------------------------------------
def secA():
    WD = {(1822, 12, 2): "Monday", (1822, 12, 23): "Monday", (1823, 1, 27): "Monday", (1828, 5, 18): "Sunday",
          (1838, 7, 20): "Friday", (1838, 7, 23): "Monday", (1838, 7, 30): "Monday", (1838, 8, 20): "Monday",
          (1838, 8, 27): "Monday", (1838, 9, 17): "Monday", (1838, 10, 22): "Monday", (1838, 11, 19): "Monday",
          (1838, 12, 3): "Monday", (1838, 12, 5): "Wednesday", (1838, 10, 12): "Friday", (1838, 10, 24): "Wednesday",
          (1838, 9, 13): "Thursday", (1838, 9, 25): "Tuesday", (1801, 12, 24): "Thursday", (1838, 7, 18): "Wednesday"}
    for (y, m, d), w in WD.items():
        truth("weekday %04d-%02d-%02d" % (y, m, d), wd(y, m, d) == w)
    IV = [((1838, 7, 20), (1838, 7, 23), 3), ((1838, 7, 20), (1838, 8, 27), 38), ((1838, 7, 20), (1838, 9, 17), 59),
          ((1838, 9, 17), (1838, 11, 19), 63), ((1838, 11, 19), (1838, 12, 3), 14), ((1838, 7, 20), (1838, 11, 19), 122),
          ((1838, 7, 20), (1838, 12, 3), 136), ((1838, 7, 20), (1838, 10, 22), 94), ((1838, 10, 22), (1838, 11, 19), 28),
          ((1838, 9, 17), (1838, 10, 12), 25), ((1838, 9, 17), (1838, 10, 24), 37),
          ((1822, 12, 2), (1822, 12, 23), 21), ((1822, 12, 2), (1823, 1, 27), 56), ((1822, 12, 23), (1823, 1, 27), 35),
          ((1822, 12, 2), (1838, 9, 17), 5768), ((1828, 5, 18), (1838, 7, 20), 3715), ((1838, 7, 23), (1838, 8, 27), 35),
          ((1820, 6, 21), (1838, 7, 20), 6603), ((1838, 12, 3), (1839, 6, 3), 182), ((1838, 7, 20), (1838, 7, 30), 10), ((1838, 7, 20), (1838, 8, 20), 31),
          ((1838, 8, 20), (1838, 8, 27), 7), ((1838, 7, 30), (1838, 8, 20), 21), ((1838, 10, 22), (1838, 12, 3), 42)]
    for a, b, n in IV:
        chk("days %s to %s" % (a, b), days(a, b), n)
    # the funeral and the first sitting after it
    say("A  funeral Fri 20 Jul 1838; sittings Mon 23 Jul (3 d), Mon 27 Aug (38 d), Mon 17 Sep (59 d), Mon 22 Oct (94 d), Mon 19 Nov (122 d), Mon 3 Dec (136 d)")
    say("A  17 Sep 1838 to 19 Nov 1838: 63 d; 19 Nov to 3 Dec: 14 d; 27 Aug to 17 Sep: 21 d (%d)" % days((1838, 8, 27), (1838, 9, 17)))
    chk("27 Aug to 17 Sep", days((1838, 8, 27), (1838, 9, 17)), 21)
    # Dulong's ages at the funeral: the day of birth is not a document of the time (12 or 13 Feb. 1785, a later source)
    a12 = ymd(date(1785, 2, 12), date(1838, 7, 20))
    a13 = ymd(date(1785, 2, 13), date(1838, 7, 20))
    chk("age 12 Feb", a12[0] * 10000 + a12[1] * 100 + a12[2], 53 * 10000 + 5 * 100 + 8)
    chk("age 13 Feb", a13[0] * 10000 + a13[1] * 100 + a13[2], 53 * 10000 + 5 * 100 + 7)
    say("A  Dulong at the funeral: %s (12 Feb 1785) or %s (13 Feb 1785); the speech has only 'au commencement de 1785'" % (a12, a13))
    # the span of the whole chapter's laboratory work: the memoir of 12 Apr 1819 to the funeral
    s = ymd(date(1819, 4, 12), date(1838, 7, 20))
    chk("12 Apr 1819 to the funeral", s[0] * 10000 + s[1] * 100 + s[2], 19 * 10000 + 3 * 100 + 8)
    p = ymd(date(1820, 6, 21), date(1838, 7, 20))
    say("A  Petit's death (Wed 21 Jun 1820) to Dulong's funeral: 6603 d = %s" % (p,))
    # the animal heat memoir: presented 56 days before Dulong's election
    say("A  animal heat memoir: presented Mon 2 Dec 1822, report Mon 23 Dec 1822 (21 d), election Mon 27 Jan 1823 (56 d after the presentation), "
        "Arago's communication Mon 17 Sep 1838 (5768 d after the presentation = %s)" % (ymd(date(1822, 12, 2), date(1838, 9, 17)),))
    chk("5768 d in years", ymd(date(1822, 12, 2), date(1838, 9, 17))[0], 15)
    say("A  adjournment of 3 Dec 1838 for six months: to %s" % add_ym(date(1838, 12, 3), 0, 6))


# ---------------------------------------------------------------------------------------------------------------------------
# B. Hess's date: two calendars
# ---------------------------------------------------------------------------------------------------------------------------
def secB():
    j = date(1838, 10, 12)
    ns = date.fromordinal(j.toordinal() + 12)
    truth("12 Oct (Julian) + 12 d = 24 Oct", (ns.month, ns.day) == (10, 24))
    chk("offset of the calendars in 1838 is 12 days (Julian date plus 12 = New Style, 1800 to 1900)", (ns - j).days, 12)
    h13 = date(1838, 9, 13)
    h13n = date.fromordinal(h13.toordinal() + 12)
    truth("13 Sep 1838 is a Thursday, not a Monday", h13.weekday() == 3)
    truth("13 Sep (Julian) = 25 Sep NS, a Tuesday", (h13n.month, h13n.day, h13n.weekday()) == (9, 25, 1))
    say("B  Hess: letter 'Petersbourg, le 12 octobre 1838' (= Wed 24 Oct 1838 if the date is Julian); 'Compte rendu du 13 septembre' "
        "(a Thursday as it stands; Tue 25 Sep if Julian); the sitting printed is Mon 17 Sep 1838; the letter's day 12 Oct is a Friday as it stands")
    truth("neither reading of 13 September is a Monday", h13.weekday() != 0 and h13n.weekday() != 0)
    # the interval from the sitting to the letter, in both readings
    chk("17 Sep to 12 Oct as written", (j - date(1838, 9, 17)).days, 25)
    chk("17 Sep to 24 Oct", (ns - date(1838, 9, 17)).days, 37)
    chk("12 Oct as written to the note of 19 Nov", (date(1838, 11, 19) - j).days, 38)
    chk("24 Oct to the note of 19 Nov", (date(1838, 11, 19) - ns).days, 26)
    say("B  the note of 19 Nov 1838 is 38 d after '12 Oct' as written and 26 d after 24 Oct; the sitting of 17 Sep to '12 Oct': 25 d, to 24 Oct: 37 d")


# ---------------------------------------------------------------------------------------------------------------------------
# C. the table of pp. 874 to 877 (image digits)
# ---------------------------------------------------------------------------------------------------------------------------
H2 = [("3120", "6240"), ("3118", "6236"), ("3108,6", "6217,2"), ("3111,3", "6022,6"), ("3075,3", "6150,6")]
CH4 = [("9481,5", "4740,7"), ("9604,2", "4802,1"), ("9317", "4658,5"), ("9948", "4974")]
CO = ["3069", "3120", "3202"]
OLEF = ["15264", "15298", "15576", "15051", "15501"]
# per litre of oxygen combined (the solids), as printed on pp. 876 and 877
SOLIDS = {"fer": ["6152", "6281"], "etain": ["6411", "6790", "6325"], "protoxide d'etain": ["6343", "6611", "6262,9"],
          "cuivre (par les poids)": ["3503", "3742", "3549"], "cuivre (par les volumes)": ["4118", "3702", "3719"],
          "protoxide de cuivre": ["3130"],
          "antimoine (par les poids)": ["5383,6", "5348"], "antimoine (par les volumes)": ["5259,8", "5373"],
          "antimoine (sans indication)": ["5707", "5875", "5444,6"], "zinc": ["7599", "7378", "7753"], "cobalt": ["5721"], "nickel": ["5333"]}


def mean(xs):
    xs = [D(x) for x in xs]
    return sum(xs) / len(xs)


def secC():
    # hydrogen: oxygen = twice the gas (the registers' own ratio: 2 volumes of hydrogen per volume of oxygen)
    diffs = []
    for g, o in H2:
        c, lo, hi = box(lambda x: 2 * x, [g])
        diffs.append(D(o) - c)
        within = lo - hw(o) <= D(o) <= hi + hw(o)
        say("C  H2 row: gas %s, 2 x gas %s, oxygen printed %s, difference %s, inside the data bound: %s" % (g, float(c), o, float(D(o) - c), within))
    chk("hydrogen rows 1, 2, 3, 5 have oxygen = 2 x gas exactly", sum(1 for d in (diffs[0], diffs[1], diffs[2], diffs[4]) if d == 0), 4)
    chk("hydrogen row 4: oxygen printed minus 2 x gas = -200", diffs[3], -200)
    truth("row 4 is outside the data bound of its inputs", abs(diffs[3]) > hw("6022,6") + 2 * hw("3111,3"))
    # the same rows read on the OCR text of the volume give 621?,2 and 6022,6: the flag of row 4 is in the print, not in the OCR
    # marsh gas: oxygen = half the gas
    for g, o in CH4:
        c, lo, hi = box(lambda x: x / 2, [g])
        d = D(o) - c
        say("C  CH4 row: gas %s, gas/2 %s, oxygen printed %s, difference %s" % (g, float(c), o, float(d)))
        truth("marsh gas row %s inside the data bound" % g, lo - hw(o) <= D(o) <= hi + hw(o))
        truth("marsh gas row %s: difference at most 0.05 (H or exact)" % g, abs(d) <= F(5, 100))
    # the means
    mg = mean([g for g, o in H2])
    chk("mean of the 5 hydrogen numbers per litre of gas = 3106.64", mg, F("3106.64"))
    mo5 = mean([o for g, o in H2])
    chk("mean of the 5 oxygen numbers (hydrogen) = 6173.28", mo5, F("6173.28"))
    mo4 = mean([H2[i][1] for i in (0, 1, 2, 4)])
    chk("mean of the 4 other oxygen numbers (hydrogen, row 4 left out) = 6210.95", mo4, F("6210.95"))
    chk("with row 4 at 2 x gas (6222.6) the mean is 2 x 3106.64", mean(["6240", "6236", "6217,2", "6222,6", "6150,6"]), 2 * mg)
    mco = mean(CO)
    chk("mean of the 3 carbonic oxide numbers = 3130.33 (to 2 decimals)", round(mco, 2), F("3130.33"))
    r, lo, hi = box(lambda a, b, c, d1, e1, f1, g1, h1: ((a + b + c) / 3) / ((d1 + e1 + f1 + g1 + h1) / 5),
                    CO + [g for g, o in H2])
    say("C  carbonic oxide / hydrogen per litre of gas: %.6f, data bound %.6f to %.6f" % (float(r), float(lo), float(hi)))
    truth("ratio 1.0076 (to 4 decimals)", round(r, 4) == F("1.0076"))
    truth("the ratio's data bound lies between 1.005 and 1.011", F("1.005") < lo and hi < F("1.011"))
    mm = mean([g for g, o in CH4])
    mmo = mean([o for g, o in CH4])
    chk("mean of the 4 marsh gas numbers per litre of gas = 9587.675", mm, F("9587.675"))
    chk("mean of the 4 marsh gas numbers per litre of oxygen = 4793.825", mmo, F("4793.825"))
    mol = mean(OLEF)
    chk("mean of the 5 olefiant gas numbers = 15338", mol, 15338)
    say("C  per litre of gas: hydrogen %.2f, carbonic oxide %.2f, marsh gas %.3f, olefiant gas %.0f" % (float(mg), float(mco), float(mm), float(mol)))
    say("C  per litre of oxygen: hydrogen %.2f (5 rows) or %.2f (4 rows), marsh gas %.4f" % (float(mo5), float(mo4), float(mmo)))
    return dict(mg=mg, mco=mco, mm=mm, mol=mol, mo5=mo5, mo4=mo4, mmo=mmo)


# ---------------------------------------------------------------------------------------------------------------------------
# C2. the calorimeter of Cabart's description (p. 872 to 873, image): sizes in centimetres, the water box of 11 litres
# ---------------------------------------------------------------------------------------------------------------------------
def secC2(v):
    cav = F(25) * F("7.5") * F(10)
    chk("the combustion chamber 25 x 7.5 x 10 cm = 1875 cm3", cav, 1875)
    say("C2 chamber 25 x 7.5 x 10 cm = %s cm3 = %.3f litre; water box 11 litres (p. 873)" % (cav, float(cav / 1000)))
    # [assumption] the unit of the table is the heat for 1 g of water by 1 degree; 1 litre of water = 1000 g; the copper is left out
    water = F(11000)
    for dl in (2, 3, 5):
        rise = 2 * dl
        need_units = water * rise
        litres_h2 = need_units / v["mg"]
        say("C2 for a rise of %d degrees (the sensitivity delta = %d) of 11 litres of water: %d units = %.2f litres of hydrogen (3106.64 per litre), copper and thermometers left out" % (rise, dl, need_units, float(litres_h2)))
    chk("a rise of 6 degrees of 11000 g = 66000 units", water * 6, 66000)
    truth("66000 / 3106.64 = 21.24 litres of hydrogen (2 decimals)", round(F(66000) / v["mg"], 2) == F("21.24"))
    # one litre of hydrogen alone warms 11000 g by
    chk("one litre of hydrogen (3106.64) warms 11000 g of water by 0.28 degree (2 decimals)", round(v["mg"] / water, 2), F("0.28"))


# ---------------------------------------------------------------------------------------------------------------------------
# D. Hess's statements 2, 3 and 4 against the table (comparison by this book)
# ---------------------------------------------------------------------------------------------------------------------------
def secD(v):
    mg_ = v["mg"]
    # statement 2: equal volumes of the gases, combining with oxygen, give the same heat
    say("D  statement 2, per litre of gas: marsh gas / hydrogen = %.4f, olefiant gas / hydrogen = %.4f, carbonic oxide / hydrogen = %.4f"
        % (float(v["mm"] / v["mg"]), float(v["mol"] / v["mg"]), float(v["mco"] / v["mg"])))
    truth("marsh gas / hydrogen = 3.086 (3 decimals)", round(v["mm"] / v["mg"], 3) == F("3.086"))
    truth("olefiant gas / hydrogen = 4.937 (3 decimals)", round(v["mol"] / v["mg"], 3) == F("4.937"))
    truth("carbonic oxide / hydrogen = 1.008 (3 decimals)", round(v["mco"] / v["mg"], 3) == F("1.008"))
    # per litre of oxygen: hydrogen against marsh gas
    r5 = v["mo5"] / v["mmo"]
    r4 = v["mo4"] / v["mmo"]
    say("D  per litre of oxygen: hydrogen / marsh gas = %.4f (5 rows) or %.4f (4 rows)" % (float(r5), float(r4)))
    truth("hydrogen / marsh gas per litre of oxygen = 1.288 (5 rows)", round(r5, 3) == F("1.288"))
    truth("hydrogen / marsh gas per litre of oxygen = 1.296 (4 rows)", round(r4, 3) == F("1.296"))
    # statement 3: the same heat for the same quantity of oxygen, R + O or R + 2O: tin and its protoxide, both per litre of oxygen
    mt = mean(SOLIDS["etain"])
    mp = mean(SOLIDS["protoxide d'etain"])
    ratio, lo, hi = box(lambda a, b, c, d, e, f: ((a + b + c) / 3) / ((d + e + f) / 3), SOLIDS["etain"] + SOLIDS["protoxide d'etain"])
    chk("mean of tin = 6508.67 (2 decimals)", round(mt, 2), F("6508.67"))
    chk("mean of the protoxide of tin = 6405.63 (2 decimals)", round(mp, 2), F("6405.63"))
    say("D  statement 3, tin %.2f and its protoxide %.2f per litre of oxygen; ratio %.5f, data bound %.5f to %.5f; the ratios of the single numbers span %.4f to %.4f"
        % (float(mt), float(mp), float(ratio), float(lo), float(hi),
           float(min(D(a) / D(b) for a in SOLIDS["etain"] for b in SOLIDS["protoxide d'etain"])),
           float(max(D(a) / D(b) for a in SOLIDS["etain"] for b in SOLIDS["protoxide d'etain"]))))
    truth("tin / protoxide of tin = 1.0161 (4 decimals)", round(ratio, 4) == F("1.0161"))
    truth("the data bound excludes equality (ratio 1) of the two means", lo > 1)
    # the copper pair: copper (by weights and by volumes) against the protoxide of copper
    cw = mean(SOLIDS["cuivre (par les poids)"])
    cv = mean(SOLIDS["cuivre (par les volumes)"])
    pc = D("3130")
    say("D  copper per litre of oxygen: by weights %.2f, by volumes %.2f; protoxide of copper (one experiment) %s; ratios %.4f and %.4f"
        % (float(cw), float(cv), pc, float(cw / pc), float(cv / pc)))
    truth("copper by weights 3598", cw == 3598)
    truth("copper by volumes 3846.33 (2 decimals)", round(cv, 2) == F("3846.33"))
    truth("copper / protoxide of copper by weights 1.1495 (4 decimals)", round(cw / pc, 4) == F("1.1495"))
    # spreads
    hs = (D("3120") - D("3075,3")) / mg_
    chk("hydrogen spread 44.7 units", D("3120") - D("3075,3"), F("44.7"))
    truth("hydrogen spread is 1.44 per cent of its mean", round(100 * hs, 2) == F("1.44"))
    cs = (D("3202") - D("3069")) / v["mco"]
    truth("carbonic oxide range 133 is 4.25 per cent of its mean", round(100 * cs, 2) == F("4.25"))
    ts = (D("6790") - D("6325")) / mt
    truth("tin range 465 is 7.14 per cent of its mean", round(100 * ts, 2) == F("7.14"))
    allv0 = [D(x) for k, xs in SOLIDS.items() for x in xs]
    rng = (max(allv0) - min(allv0)) / min(allv0)
    truth("range of the solids is 147.7 per cent of the smallest", round(100 * rng, 1) == F("147.7"))
    truth("that range is 20.7 times the tin range", round(rng / ts, 1) == F("20.7"))
    say("D  spreads: hydrogen %.2f %%, carbonic oxide %.2f %%, tin %.2f %%; solids range %.1f %% of the smallest, %.1f times the tin range" % (100 * float(hs), 100 * float(cs), 100 * float(ts), 100 * float(rng), float(rng / ts)))
    # the table has 22 headed groups
    chk("22 headed groups in the table", len(["H2", "CH4", "CO", "C2H4", "alcool", "charbon", "essence", "huile", "ether", "cyanogene", "H2+N2O", "CO+N2O", "soufre", "fer", "etain", "protoxide etain", "cuivre", "protoxide cuivre", "antimoine", "zinc", "cobalt", "nickel"]), 22)
    # statement 4: the solids differ a good deal
    allv = [D(x) for k, xs in SOLIDS.items() for x in xs]
    n_rows = len({k.split(" (")[0] for k in SOLIDS})
    chk("27 numbers per litre of oxygen for the solids", len(allv), 27)
    chk("9 bodies or oxides", n_rows, 9)
    chk("smallest is 3130", min(allv), 3130)
    chk("largest is 7753", max(allv), 7753)
    say("D  statement 4, the solids: %d numbers of %d bodies or oxides, from %s to %s, ratio %.4f" % (len(allv), n_rows, min(allv), max(allv), float(max(allv) / min(allv))))
    truth("ratio of the extremes 2.477 (3 decimals)", round(max(allv) / min(allv), 3) == F("2.477"))
    # means of the rows as printed (iron, zinc, cobalt, nickel)
    chk("iron mean 6216.5", mean(SOLIDS["fer"]), F("6216.5"))
    chk("zinc mean 7576.67 (2 decimals)", round(mean(SOLIDS["zinc"]), 2), F("7576.67"))
    # the units of one table: the gram of ether, the litre of vapour
    say("D  ether: 9257,2 and 9604,8 per gram (the OCR text has 9267,2); 32738 and 33968 per litre of vapour")


# ---------------------------------------------------------------------------------------------------------------------------
# E. the correction of Rumford (Layer 2): net exchange with the surroundings over the whole experiment
# ---------------------------------------------------------------------------------------------------------------------------
def secE():
    t, tau, s, x, d, k, c, h = sp.symbols("t tau s x delta k c h", positive=True)
    # (E1) Newton: loss rate proportional to the excess; the excess rises linearly from -delta to +delta in the time tau
    xt = -d + 2 * d * t / tau
    net_lin = sp.integrate(h * xt, (t, 0, tau))
    truth("E1: net exchange 0 for a linear excess (Newton)", sp.simplify(net_lin) == 0)
    # (E2) any odd f and any excess antisymmetric about the mid-time: the net exchange is 0 (symbolic check of the substitution)
    f = sp.Function("f")
    X = sp.Function("X")
    # antisymmetry: X(tau/2 + s) = -X(tau/2 - s); I = integral_{-tau/2}^{tau/2} f(X(tau/2 + s)) ds
    # with the oddness f(-y) = -f(y): the integrand is odd in s, so I = 0 (checked on three odd functions and an antisymmetric excess)
    for name, fo in (("x", lambda y: y), ("x**3", lambda y: y ** 3), ("sinh(2x)", lambda y: sp.sinh(2 * y))):
        for xs in (s, s + s ** 3, sp.sin(s)):
            g = fo(xs)
            truth("E2: odd f = %s, antisymmetric excess %s: the integrand is odd in s (g(s) + g(-s) = 0)" % (name, xs),
                  sp.simplify((g + g.subs(s, -s)).rewrite(sp.exp)) == 0)
            val = sp.N(sp.Integral(g, (s, -sp.Rational(1, 2), sp.Rational(1, 2))), 30)
            truth("E2: its integral over the symmetric interval is 0 (numerical check, 30 digits)", abs(val) < sp.Float("1e-25"))
    # (E3) the law of vacuum, v = c (exp(k x) - 1), with a linear excess: net exchange = c (tau/(2 delta)) (2 sinh(k delta)/k - 2 delta)
    fe = c * (sp.exp(k * x) - 1)
    net_exp = sp.integrate(fe.subs(x, xt), (t, 0, tau))
    closed = c * tau / (2 * d) * (2 * sp.sinh(k * d) / k - 2 * d)
    truth("E3: closed form of the net exchange for the exponential law", sp.simplify((net_exp - closed).rewrite(sp.exp)) == 0)
    ser = sp.series(2 * sp.sinh(k * d) / k - 2 * d, d, 0, 6).removeO()
    truth("E3: series k^2 delta^3 / 3 + k^4 delta^5 / 60", sp.simplify(ser - (k ** 2 * d ** 3 / 3 + k ** 4 * d ** 5 / 60)) == 0)
    # the even part of c (exp(k x) - 1) is c (cosh(k x) - 1) >= 0: it never cancels
    even = sp.simplify((fe + fe.subs(x, -x)) / 2 - c * (sp.cosh(k * x) - 1))
    truth("E3: even part is c (cosh kx - 1)", sp.simplify(even.rewrite(sp.exp)) == 0)
    # numbers: k = ln(1.165)/20 per degree (12.44); the residue relative to the loss of the second half, for delta = 2, 3, 5 (a sensitivity)
    kk = math.log(1.165) / 20
    say("E  k = ln(1.165)/20 = %.6f per degree (a = exp(k) = %.6f)" % (kk, math.exp(kk)))
    truth("a = exp(k) = 1.007665 (6 decimals)", round(math.exp(kk), 6) == 1.007665)
    for dd in (2, 3, 5):
        net = 2 * math.sinh(kk * dd) / kk - 2 * dd
        second = (math.exp(kk * dd) - 1) / kk - dd
        say("E  delta = %d degrees: net / (loss of the second half) = %.5f; first order 2 k delta / 3 = %.5f" % (dd, net / second, 2 * kk * dd / 3))
        truth("E4: residue ratio close to 2 k delta / 3 for delta = %d (within 5 per cent of itself)" % dd, abs(net / second - 2 * kk * dd / 3) < 0.05 * (2 * kk * dd / 3))
    # sensitivity: the printed base a = 1.0077 instead of the computed 1.007665
    k2 = math.log(1.0077)
    r2 = (2 * math.sinh(k2 * 3) / k2 - 6) / ((math.exp(k2 * 3) - 1) / k2 - 3)
    say("E  with the printed a = 1.0077 (k = %.6f) the ratio at delta = 3 is %.5f" % (k2, r2))
    truth("E: with a = 1.0077 the ratio at delta = 3 is 1.5 per cent (1 decimal)", round(100 * r2, 1) == 1.5)
    # ratios at delta = 3: 1.5 per cent
    net3 = 2 * math.sinh(kk * 3) / kk - 6
    sec3 = (math.exp(kk * 3) - 1) / kk - 3
    truth("E5: at delta = 3 the ratio is 1.5 per cent (1 decimal of a percent)", round(100 * net3 / sec3, 1) == 1.5)
    truth("E5: at delta = 2 it is 1.0 per cent and at delta = 5 it is 2.5 per cent",
          round(100 * (2 * math.sinh(kk * 2) / kk - 4) / ((math.exp(kk * 2) - 1) / kk - 2), 1) == 1.0 and
          round(100 * (2 * math.sinh(kk * 5) / kk - 10) / ((math.exp(kk * 5) - 1) / kk - 5), 1) == 2.5)


# ---------------------------------------------------------------------------------------------------------------------------
# F. the votes
# ---------------------------------------------------------------------------------------------------------------------------
def secF():
    chk("Coriolis 42 of 43: 42/43 = 0.9767 (4 decimals)", round(F(42, 43), 4), F("0.9767"))
    chk("absolute majority of 43 voters is 22", 43 // 2 + 1, 22)
    chk("29 + 18 = 47 votes", 29 + 18, 47)
    chk("29/47 = 0.6170 (4 decimals)", round(F(29, 47), 4), F("0.6170"))
    chk("absolute majority of 47 voters is 24; 29 exceeds it", 47 // 2 + 1, 24)
    truth("29 exceeds 24", 29 > 24)
    say("F  Coriolis 42 of 43 (97.67 per cent); adjournment 29 of 47 (61.70 per cent) against 18 (38.30 per cent)")


# ---------------------------------------------------------------------------------------------------------------------------
# G. the years of the join to chapter 13
# ---------------------------------------------------------------------------------------------------------------------------
def secG():
    chk("1838 - 1801 = 37 years", 1838 - 1801, 37)
    chk("1838 - 1829 = 9 and 1838 - 1830 = 8 years", (1838 - 1829) * 100 + (1838 - 1830), 908)
    chk("Clapeyron 1834 - Dulong 1829 = 5 years; 1834 - 1830 = 4", (1834 - 1829) * 10 + (1834 - 1830), 54)
    chk("1838 - 1834 = 4", 1838 - 1834, 4)
    say("G  1801 to 1838: 37 years; 1829 and 1830 to 1838: 9 and 8 years; 1834 (Clapeyron) is 5 and 4 years after them and 4 before 1838")


def main():
    secA()
    secB()
    v = secC()
    secC2(v)
    secD(v)
    secE()
    secF()
    secG()
    for line in OUT:
        print(line)
    print("checks:", N)
    if FAILS:
        print("FAILS:", FAILS)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
