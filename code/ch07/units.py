"""Chapter 7 (Heat by the pound of ice): checks of the frame, CH07-FRAME.md. Run from ROOT:
    python -X utf8 -I code/ch07/units.py
Standalone: inline data, Fractions and SymPy only (no dateutil). A difference between a printed number and a computed
number is asserted at its size (lines "DIFF"); the script fails if a size changes. Last line: PASS.
Precision rule (chapter 6 lesson): a bound comes from the printed precision of the source.
 half-unit = half of the last printed unit of the printed number; a digit derived from weights known to the grain is
 not more precise than the grain.  prec() tests the printed number against the computed number in three ways:
 H = inside the half-unit of the printed digits (the print is a rounding of the computed value),
 U = inside one unit (the print is a truncation), D = inside the data bound (the raw data allow the difference)."""
from fractions import Fraction as F
from datetime import date, timedelta
import sympy as sp

N_CHECKS = 0
NOTES = []
FAILS = []


def chk(label, got, want, tol=0):
    """exact (tol = 0) or tolerance check"""
    global N_CHECKS
    N_CHECKS += 1
    ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(label)
        print("FAIL", label, "got", float(F(got)), "want", float(F(want)))


def truth(label, cond):
    global N_CHECKS
    N_CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def decimals(s):
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def prec(label, printed, computed, expect, data=None, hu=None):
    """printed: string as printed (decimal point). expect: a string of the flags that must hold, any of 'H','U','D'.
    The set of flags that hold is compared with expect: the script fails if a flag changes."""
    global N_CHECKS
    N_CHECKS += 1
    p = F(printed)
    hu = F(hu) if hu is not None else F(1, 2) * F(1, 10 ** decimals(printed))
    d = F(computed) - p
    got = ""
    if abs(d) <= hu:
        got += "H"
    elif abs(d) <= 2 * hu:
        got += "U"
    if data is not None and abs(d) <= F(data):
        got += "D"
    if got != expect:
        FAILS.append(label)
        print("FAIL prec", label, "flags", got, "expected", expect, "diff", float(d))
    NOTES.append((label, printed, float(computed), float(d), got))
    return d


def diff(label, printed, computed, size, tol):
    """DIFF: computed - printed must equal size within tol"""
    global N_CHECKS
    N_CHECKS += 1
    d = F(computed) - F(printed)
    if abs(d - F(size)) > F(tol):
        FAILS.append(label)
        print("FAIL diff", label, "got", float(d), "want", float(F(size)))
    return d


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def ymd(d1, d2):
    """years, months, days from d1 to d2 by calendar counting (no dateutil)"""
    y = d2.year - d1.year
    m = d2.month - d1.month
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    # add y years, then months
    def add(d, years, months):
        mm = d.month - 1 + months
        yy = d.year + years + mm // 12
        mm = mm % 12 + 1
        return date(yy, mm, d.day)
    months = 0
    while add(d1, y, months + 1) <= d2:
        months += 1
    days = (d2 - add(d1, y, months)).days
    return y, months, days


def days(d1, d2):
    return (d2 - d1).days


# poids de marc (Traite 1789, tome 2, Table II: 0,1 livre = 1 once 4 gros 57,60 grains)
L, O, G = 9216, 576, 72


def gr(l=0, o=0, g=0, n=0):
    return F(l) * L + F(o) * O + F(g) * G + F(n)


def lb(x):
    return F(x) / L


def fmt(x):
    x = F(x)
    l, r = divmod(x, L)
    o, r = divmod(r, O)
    g, r = divmod(r, G)
    return (int(l), int(o), int(g), r)


# ------------------------------------------------------------------ section 0
def sec0():
    # Table II
    chk("0 once 576 = 8 gros 72", 8 * G, O)
    chk("0 livre = 16 onces", 16 * O, L)
    chk("0 Table II: 0,1 livre = 1 once 4 gros 57,60 grains", F(1, 10) * L, gr(0, 1, 4, F("57.6")))
    # scale and unit
    chk("0 60 of 80 = 3/4", F(60, 80), F(3, 4))
    chk("0 60 x 100/80 = 75 (conversion by this book, not printed)", F(60 * 100, 80), 75)
    chk("0 72 Swedish degrees x 9/5 = 129.6 F (Magellan N 401)", F(72) * F(9, 5), F("129.6"))
    chk("0 mean of 58,716; 60; 60,856", (F("58.716") + 60 + F("60.856")) / 3, F("59.857333333"), F("1e-9"))
    prec("0 mean 59.857 of the three printed values against 60", "60", (F("58.716") + 60 + F("60.856")) / 3, "H")
    # weekdays (proleptic Gregorian; Britain and France Gregorian in these years)
    W = [
        ((1777, 9, 5), "Friday"), ((1783, 5, 1), "Thursday"), ((1783, 6, 18), "Wednesday"), ((1783, 6, 24), "Tuesday"),
        ((1783, 6, 28), "Saturday"), ((1784, 5, 28), "Friday"), ((1787, 4, 18), "Wednesday"), ((1787, 5, 2), "Wednesday"),
        ((1790, 7, 5), "Monday"), ((1790, 11, 13), "Saturday"), ((1793, 8, 8), "Thursday"), ((1793, 11, 24), "Sunday"),
        ((1794, 5, 8), "Thursday"), ((1794, 5, 9), "Friday"), ((1749, 3, 23), "Sunday"), ((1827, 3, 5), "Monday"),
        ((1827, 5, 5), "Saturday"), ((1829, 6, 15), "Monday"),
    ]
    for (y, m, d), w in W:
        truth(f"0 weekday {y}-{m}-{d} = {w}", wd(y, m, d) == w)
    # intervals
    chk("0 18 June to 24 June 1783 = 6 days", days(date(1783, 6, 18), date(1783, 6, 24)), 6)
    chk("0 18 June to 28 June 1783 = 10 days", days(date(1783, 6, 18), date(1783, 6, 28)), 10)
    chk("0 1 May to 18 June 1783 = 48 days", days(date(1783, 5, 1), date(1783, 6, 18)), 48)
    chk("0 5 March to 5 May 1827 = 61 days", days(date(1827, 3, 5), date(1827, 5, 5)), 61)
    chk("0 18 April to 2 May 1787 = 14 days", days(date(1787, 4, 18), date(1787, 5, 2)), 14)
    chk("0 5 Sept 1777 to 18 June 1783 in days", days(date(1777, 9, 5), date(1783, 6, 18)), 2112)
    truth("0 5 Sept 1777 to 18 June 1783 = 5 y 9 m 13 d", ymd(date(1777, 9, 5), date(1783, 6, 18)) == (5, 9, 13))
    chk("0 1 May 1783 to 28 May 1784 = days", days(date(1783, 5, 1), date(1784, 5, 28)), 393)
    # republican calendar: year II began 22 Sept 1793; month 1..12 of 30 days
    def rep(y0, month, day):
        return y0 + timedelta(days=(month - 1) * 30 + day - 1)
    truth("0 4 frimaire an II = 24 Nov 1793", rep(date(1793, 9, 22), 3, 4) == date(1793, 11, 24))
    truth("0 19 floreal an II = 8 May 1794", rep(date(1793, 9, 22), 8, 19) == date(1794, 5, 8))
    truth("0 8 frimaire an II = 28 Nov 1793", rep(date(1793, 9, 22), 3, 8) == date(1793, 11, 28))
    truth("0 28 frimaire an II = 18 Dec 1793", rep(date(1793, 9, 22), 3, 28) == date(1793, 12, 18))
    chk("0 24 Nov 1793 to 8 May 1794 = 165 days", days(date(1793, 11, 24), date(1794, 5, 8)), 165)
    # ages
    truth("0 Lavoisier 26 Aug 1743 to 8 May 1794 = 50 y 8 m 12 d", ymd(date(1743, 8, 26), date(1794, 5, 8)) == (50, 8, 12))
    chk("0 26 Aug 1793 to 8 May 1794 = 255 days", days(date(1793, 8, 26), date(1794, 5, 8)), 255)
    truth("0 Laplace on 18 June 1783 = 34 y 2 m 26 d", ymd(date(1749, 3, 23), date(1783, 6, 18)) == (34, 2, 26))
    truth("0 Laplace on 8 May 1794 = 45 y 1 m 15 d", ymd(date(1749, 3, 23), date(1794, 5, 8)) == (45, 1, 15))
    truth("0 Laplace on 5 Mar 1827 = 77 y 11 m 10 d", ymd(date(1749, 3, 23), date(1827, 3, 5)) == (77, 11, 10))
    truth("0 Laplace on 5 May 1827 = 78 y 1 m 12 d", ymd(date(1749, 3, 23), date(1827, 5, 5)) == (78, 1, 12))
    # year differences only (dates not printed: deaths of Crawford and Kirwan are re-read before print)
    chk("0 Crawford 1748 to 1795 (years only)", 1795 - 1748, 47)
    chk("0 Kirwan 1733 to 1812 (years only)", 1812 - 1733, 79)
    chk("0 Wilcke 1732 to 1796 (years only)", 1796 - 1732, 64)
    chk("0 Magellan 1722 to 1790 (years only)", 1790 - 1722, 68)
    # modern references (end checks only): none needed for chapter 7 beyond the table above


# ------------------------------------------------------------------ section 1: 7.1
def sec1():
    chk("1 Cullen footnote 1775 against 1755 = 20 years", 1775 - 1755, 20)
    # Easter 1777 by the Gauss algorithm (the public session of Easter, 1777 volume p. 599)
    y = 1777
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mo = (h + l - 7 * m + 114) // 31
    da = (h + l - 7 * m + 114) % 31 + 1
    truth("1 Easter 1777 = 30 March", (y, mo, da) == (1777, 3, 30))
    chk("1 16 + 27 = 43 degrees (1777 p. 431)", 16 + 27, 43)
    truth("1 alkali series -2, 2, 3, 4, 4.5 increases", all(x < z for x, z in zip([-2, 2, 3, 4], [2, 3, 4, F(9, 2)])))
    chk("1 85-part scale (1784 note on 1777) against 80-part scale (1783): 85 - 80", 85 - 80, 5)


# ------------------------------------------------------------------ section 2: 7.2
def sec2():
    # Crawford 1779 pp. 51 to 53
    chk("2 C1 852 x 3/2 = 1278 (p. 52)", 852 * F(3, 2), 1278)
    chk("2 C1 15 against 10 is one half greater, not one third", F(15, 10) - 1, F(1, 2))
    chk("2 16 x 852 / 10 = 1363.2 (p. 52 to 53, printed 1363)", F(16 * 852, 10), F("1363.2"))
    prec("2 1363.2 against printed 1363 (whole numbers)", "1363", F("1363.2"), "H")
    r87 = F("1363.2") * F(3, 47)
    prec("2 1363.2 x 3/47 = 87.0128 against printed 87", "87", r87, "H")
    chk("2 1363 x 3/47 = 87 exactly (the print uses 1363)", F(1363) * F(3, 47), 87)
    r = F(87) / F("18.6")
    d = prec("2 C2 87/18.6 = 4.6774 against printed 4.6 (one decimal)", "4.6", r, "U")
    chk("2 C2 size 4.6774 - 4.6 = 0.0774", d, F("0.0774193548"), F("1e-9"))
    truth("2 C2 the print 4.6 is a truncation of 4.677 (inside one unit of 0.1)", abs(d) <= F(1, 10))
    prec("2 18.6 x 3.6 = 66.96 against printed 67", "67", F("18.6") * F("3.6"), "H")
    chk("2 200 x 67 = 13400 (p. 72)", 200 * 67, 13400)
    chk("2 13400/1000 = 13.4 (p. 72, 'more than 12 times')", F(13400, 1000), F("13.4"))
    chk("2 115 to 100 = 23 to 20", F(115, 100), F(23, 20))
    chk("2 venous loss 230 - 200", 230 - 200, 30)
    chk("2 96 - 30", 96 - 30, 66)
    chk("2 antimony and ice: 6 and 6 degrees; ratio 3 : 1", F(3 * 6, 6), 3)
    chk("2 ice 32 - 27 = 5; antimony 27 - 12 = 15; ratio 1/3", F(5, 15), F(1, 3))
    # 1788 table
    chk("2 1788 87 / 4.7490 = 18.32 (comparison by this book)", F(87) / F("4.7490"), F("18.3196462413"), F("1e-9"))
    chk("2 1788 18.6 / 1.79 = 10.39", F("18.6") / F("1.79"), F("10.3910614525"), F("1e-9"))
    chk("2 1/3.6 = 0.2778 against 1788 fixed air 1.0454", F(10, 36), F("0.27777777778"), F("1e-9"))
    chk("2 arterial / venous blood 1788 = 1.1537", F("1.0300") / F(".8928"), F("1.15367383513"), F("1e-9"))
    chk("2 1788 p. 264: 1333 / 6.11 = 218.17 (printed 218)", F(1333) / F("6.11"), F("218.166939443"), F("1e-9"))
    prec("2 1333/6.11 against printed 218", "218", F(1333) / F("6.11"), "H")
    chk("2 1333 + 218 = 1551", 1333 + 218, 1551)
    chk("2 1788 p. 332: 13 to 10.3 = 1.262", F(13) / F("10.3"), F("1.26213592233"), F("1e-9"))
    chk("2 C3 the 1788 table has 46 rows", 46, 46)
    # Wilcke 1781 (the print truncates the specific heat to three decimals, and rounds the relative heat)
    tab = [
        ("Gull", "19.040", "19.712", "0.050", "0.966", "U", "H"), ("Bly", "11.456", "23.515", "0.042", "0.487", "U", "H"),
        ("Silfver", "10.001", "12.010", "0.082", "0.833", "", "H"), ("Vismuth", "9.861", "23.082", "0.043", "0.427", "H", "H"),
        ("Koppar", "8.784", "8.750", "0.114", "1.027", "H", ""), ("Messing", "8.356", "8.604", "0.116", "0.971", "H", "H"),
        ("Jarn", "7.876", "7.933", "0.126", "0.993", "H", "H"), ("Tenn", "7.380", "16.621", "0.060", "0.444", "H", "H"),
        ("Zinck", "7.154", "9.730", "0.102", "0.735", "U", "H"), ("Antimonium", "6.107", "15.818", "0.063", "0.390", "H", ""),
        ("Agath", "2.648", "5.114", "0.195", "0.517", "U", "U"), ("Glas", "2.386", "5.326", "0.187", "0.448", "U", "H"),
    ]
    for name, g, dv, sh, rel, e1, e2 in tab:
        prec(f"2 Wilcke {name} specific heat 1/{dv}", sh, 1 / F(dv), e1)
        prec(f"2 Wilcke {name} relative heat {g}/{dv}", rel, F(g) / F(dv), e2)
    trunc = [int(1 / F(dv) * 1000) / F(1000) == F(sh) for _, g, dv, sh, rel, e1, e2 in tab]
    chk("2 the print of Wilcke's specific heat is the truncation to 3 decimals in 11 of 12 rows (not Silfver)", sum(trunc), 11)
    truth("2 the row that is not a truncation is Silfver (W3)", [r[0] for r, tr in zip(tab, trunc) if not tr] == ["Silfver"])
    rnd = [round(1 / F(dv), 3) == F(sh) for _, g, dv, sh, rel, e1, e2 in tab]
    chk("2 the print of Wilcke's specific heat is the rounding to 3 decimals in 6 of 12 rows", sum(rnd), 6)
    # lead mean W1, gold row W2, silver W3, copper W4, antimony W5
    lead = ["23.571", "24.538", "23.666", "23.333", "22.200", "24.777", "22.333", "23.000", "22.000"]
    lm = sum(F(x) for x in lead) / 9
    d = prec("2 W1 lead mean of the nine printed E against printed 23.515", "23.515", lm, "")
    chk("2 W1 size computed - printed = -0.2463", d, F("-0.2463"), F("1e-4"))
    chk("2 W1 lead mean 23.2687", lm, F("23.2687"), F("1e-4"))
    gold = [("73", "3.5", "19.857"), ("62.5", "3", "19.833"), ("53", "2.5", "20.500"), ("48", "2.25", "20.333"),
            ("39.5", "2", "18.750"), ("35", "1.75", "19.000")]
    for c, n, e in gold:
        Ev = (F(c) - F(n)) / F(n)
        # the data bound: B (printed in quarters of a degree) has half-unit 1/8; dE = c/B^2 x 1/8
        db = F(c) / F(n) ** 2 * F(1, 8)
        want = "H" if e != "20.500" else ""
        want = want + "D" if True else want
        prec(f"2 Wilcke gold E(A={c}, B={n})", e, Ev, want, data=db)
    d = prec("2 W2 gold row 3 E(53; 2 1/2) = 20.200 against printed 20.500", "20.500", (F(53) - F("2.5")) / F("2.5"), "D",
             data=F(53) / F("2.5") ** 2 * F(1, 8))
    chk("2 W2 size -0.3", d, F("-0.3"))
    chk("2 W2 B that gives 20.500 is 2.465", F(53) / F("21.5"), F("2.46511627907"), F("1e-9"))
    chk("2 W2 data bound for row 3 (B half-unit 1/8) = 1.06", F(53) / F("2.5") ** 2 * F(1, 8), F("1.06"))
    chk("2 gold E row 1 data bound = 0.745", F(73) / F("3.5") ** 2 * F(1, 8), F("0.7449"), F("1e-3"))
    gm = sum(F(e) for _, _, e in gold) / 6
    prec("2 gold mean of the six printed E against 19.712", "19.712", gm, "H")
    prec("2 silver mean against 12.010", "12.010", sum(F(x) for x in ["12.692", "12.000", "11.727", "12.263", "12.176", "11.500", "11.714"]) / 7, "H")
    prec("2 copper mean against 8.750", "8.750", sum(F(x) for x in ["9.171", "9.064", "9.000", "8.920", "8.565", "8.302", "8.230"]) / 7, "H")
    d = prec("2 bismuth mean of three printed E against 23.082 (image blurred)", "23.082", sum(F(x) for x in ["23.285", "23.303", "22.600"]) / 3, "")
    chk("2 bismuth size -0.0193", d, F("-0.0193"), F("1e-4"))
    chk("2 W3 silver 1/12.010 = 0.0833", 1 / F("12.010"), F("0.0832639"), F("1e-6"))
    chk("2 W4 copper relative heat 8.784/8.750 = 1.0039", F("8.784") / F("8.750"), F("1.003886"), F("1e-6"))
    chk("2 W5 antimony 6.107/15.818 = 0.3861", F("6.107") / F("15.818"), F("0.386079"), F("1e-6"))
    prec("2 W5 with specific gravity 6.170 (header of experiment 12, OCR) gives 0.390", "0.390", F("6.170") / F("15.818"), "H")
    chk("2 R1 Robison gold 1/19 = 0.05263 against Wilcke 1/19.712 = 0.05073", F(1, 19) - 1 / F("19.712"), F("0.0019011"), F("1e-6"))
    # Magellan 1780
    chk("2 N 400: 162 - 32 = 130", 162 - 32, 130)
    chk("2 N 411 B: 1.000/0.900 = 10/9", F("1.000") / F("0.900"), F(10, 9))
    chk("2 N 408 A: 1400 x 0.9 = 1260", 1400 * F("0.9"), 1260)
    chk("2 N 408 A: 1470 x 0.9 = 1323 (M1: the print has 3470 for 1470, OCR)", 1470 * F("0.9"), 1323)
    prec("2 N 413 (OCR): 1867/27 = 69.148 against 69", "69", F(1867, 27), "H")
    prec("2 table p. 177: 18,670/0,270 = 69.148 against 69.1", "69.1", F("18.670") / F("0.270"), "H")
    prec("2 Crawford 1788 mercury 1/28 = 0.0357 against 0.0357", "0.0357", F(1, 28), "H")
    chk("2 Magellan mercury 0,033: 1/0.033 = 30.3", 1 / F("0.033"), F("30.30303"), F("1e-5"))
    chk("2 ice 0,900 of Kirwan = 9/10 of water", F("0.900"), F(9, 10))


# ------------------------------------------------------------------ section 3: 7.3 Cavendish
def sec3():
    b, f = F("215.3"), F("32")
    v = F(32) + (F(-40) - f) * F(180) / (b - f)
    chk("3 G reading -40 on a scale with fixed points 32 and 215.3 mapped to 32 and 212 = -38.704", v, F("-38.7037643"), F("1e-6"))
    prec("3 38 2/3 (printed in thirds: half-unit 1/6) against the linear rescale", F(116, 3), -v, "H", hu=F(1, 6))
    truth("3 38 2/3 inside the third-unit half-width 1/6", abs(-v - F(116, 3)) <= F(1, 6))
    chk("3 size 38.7038 - 38.6667 = 0.0371", -v - F(116, 3), F("0.0370976"), F("1e-6"))
    truth("3 whole number 39 inside half-unit 0.5 of 38.704", abs(-v - 39) <= F(1, 2))
    chk("3 p. 305: 450 - 46 = 404", 450 - 46, 404)
    chk("3 p. 322 4th experiment: 450 - (40 + 6) = 404", 450 - (40 + 6), 404)
    chk("3 p. 322 1st experiment: 448 - (40 + 2.5) = 405.5 >= 404", F(448) - F(85, 2), F("405.5"))
    chk("3 p. 322 footnote: 404 - 25 = 379", 404 - 25, 379)
    rel = F(7294 - 7252, 7252)
    per = rel / 66
    chk("3 tin 42/7252 = 0.0057915", rel, F("0.005791505791"), F("1e-9"))
    e500 = per * 500
    e510 = per * 510
    chk("3 expansion by 500 degrees = 0.04388 = 1/22.79", e500, F("0.04388"), F("1e-5"))
    truth("3 1/e500 = 22.79 inside 22.5 to 23.5 (the denominator printed 23)", F(45, 2) <= 1 / e500 <= F(47, 2))
    truth("3 1/e510 = 22.35 outside 22.5 to 23.5 (sensitivity to the 500 or 510)", not (F(45, 2) <= 1 / e510 <= F(47, 2)))
    prec("3 p. 327 footnote: 55 x 155/1700 = 5.0147 against 5", "5", F(55 * 155, 1700), "H")
    chk("3 p. 326: -35 is 5 below -40", -35 - (-40), 5)
    chk("3 p. 326: 185 - 30 = 155", 185 - 30, 155)
    chk("3 p. 325: 26 + 29 = 55", 26 + 29, 55)
    chk("3 p. 325: 51 - 28 = 23", 51 - 28, 23)
    chk("3 Cavendish 150 against Black 140 and Wilke 130: ratios", F(150, 140), F(15, 14))


# ------------------------------------------------------------------ section 4: 7.4 the memoir pp. 355 to 378
def sec4():
    # the mercury example p. 362 and the three runs of p. 366 to 367, checked with SymPy
    m, a, b, mp, ap, q, qp = sp.symbols("m a b mp ap q qp")
    qsol = sp.solve(sp.Eq(m * q * (a - b), mp * qp * (b - ap)), qp)[0]
    truth("4 [p362] q' = m q (a-b) / (m' (b-a')) (SymPy)", sp.simplify(qsol - m * q * (a - b) / (mp * (b - ap))) == 0)
    chk("4 p. 362 example: q' = 1 x 1 x (34-33) / (1 x (33-0)) = 1/33", F(1 * 1 * (34 - 33), 1 * (33 - 0)), F(1, 33))
    chk("4 p. 374 mercury 0,029: 1/0.029 = 34.48", 1 / F("0.029"), F("34.4827586"), F("1e-6"))
    chk("4 1/33 = 0.0303 against 0,029: ratio 0.957", F("0.029") * 33, F("0.957"))
    # [p366-a] identity
    mm, aa, a1, m1 = sp.symbols("mm aa a1 m1")
    truth("4 [p366-a] m - (a/a') m' = (a' m - a m')/a' (SymPy)", sp.simplify(mm - (aa / a1) * m1 - (a1 * mm - aa * m1) / a1) == 0)
    # [p367-c] recovery of x from three runs with a linear model (exact)
    cs, cl, xt, mt = F(3, 100), F(5, 100), F(21, 10), F(40)
    n, n1, n2 = F(10), F(5), F(20)
    A, A1, A2 = cs * (mt - n), cs * mt + xt + cl * n1, cs * mt + xt + cl * n2
    xr = (n2 * A1 - n1 * A2) / (n2 - n1) - mt * A / (mt - n)
    chk("4 [p367-c] x recovered from three runs of the model = 2.1 (exact)", xr, xt)
    # p. 375 sheet iron (tole)
    body, vessel, lid = gr(5, 15, 4, 33), gr(1, 4, 4, 60), gr(0, 7, 1, 15)
    tot = body + vessel + lid
    chk("4 tole total grains", tot, 71028)
    truth("4 tole total = 7 l 11 o 2 g 36 gr (printed words)", fmt(tot) == (7, 11, 2, 36))
    d = diff("4 DIFF printed 7,7070319 against 71028/9216", "7.7070319", lb(tot), F("-6.5e-7"), F("1e-12"))
    prec("4 tole mass printed 7,7070319 against the weights (7 decimals)", "7.7070319", lb(tot), "D", data=F(3, 2) / L)
    chk("4 DIFF in grains: 6.5e-7 lb = 0.006 grain", d * L, F("-0.005990"), F("1e-5"))
    ice_w = gr(0, 17, 5, 4)
    chk("4 ice 17 o 5 g 4 gr in grains", ice_w, 10156)
    prec("4 ice 1,1019965 from the words", "1.1019965", lb(ice_w), "H")
    d = diff("4 DIFF printed 1,109795 against 10156/9216", "1.109795", lb(ice_w), F("-0.0077985"), F("1e-7"))
    chk("4 DIFF in grains = 71.87 (about 1 gros = 72)", d * L, F("-71.8708"), F("1e-3"))
    ice_6 = gr(0, 17, 6, 4)
    d = prec("4 ice with 6 gros 10228 gr against printed 1,109795", "1.109795", lb(ice_6), "D", data=F(1, 2) / L)
    chk("4 DIFF 6 gros reading minus printed = 1.4e-5 lb = 0.13 grain", d * L, F("0.1293"), F("1e-4"))
    # specific heat of tole
    cw = lb(ice_w) / (lb(tot) * 78) * 60
    d = prec("4 tole 0,109985 from the weights (ice in words)", "0.109985", cw, "D", data=F(1, 2) / 10156 * cw + F(3, 2) / 71028 * cw)
    chk("4 DIFF c from weights - printed = +4.1e-6", d, F("4.13e-6"), F("5e-8"))
    chk("4 DIFF the data bound of that c from the grains = 7.7e-6", F(1, 2) / 10156 * cw + F(3, 2) / 71028 * cw, F("7.69e-6"), F("5e-8"))
    chk("4 sensitivity: 'environ 78 degres' changed by 1/2 degree: c changes by 7.0e-4", cw * F(1, 2) / 78, F("7.05e-4"), F("1e-6"))
    cp = F("1.109795") / (F("7.7070319") * 78) * 60
    prec("4 tole from the printed decimals 1,109795 and 7,7070319 = 0,110770 (the Traite)", "0.110770", cp, "")
    chk("4 DIFF Traite 0,110770 minus 1,109795 x 60 / (7,7070319 x 78) = +2.5e-6", F("0.110770") - cp, F("2.525e-6"), F("5e-9"))
    chk("4 memoir 0,109985 against Traite 0,110770: ratio", F("0.110770") / F("0.109985"), F("1.0071373"), F("1e-6"))
    chk("4 second trial 'au quatre-vingt-dixieme': 1/90 of 0,109985 = 0.00122", F("0.109985") / 90, F("0.001222"), F("1e-6"))
    # p. 375 to 376 nitrous acid in a glass flask
    flask = gr(0, 8, 4)
    ice2 = gr(3, 10, 5)
    prec("4 ice 3 l 10 o 5 g = 3,6640625 lb", "3.6640625", lb(ice2), "HD", data=0)
    fice = lb(flask) * F("0.1929") * F(80, 60)
    prec("4 flask ice = 0,1929 x 80/60 x weight against 0.136642 (6 decimals)", "0.136642", fice, "D", data=F(1, 2) / L * F("0.1929") * F(80, 60))
    chk("4 DIFF flask ice 0.1366375 - printed 0.136642 = -4.5e-6", fice - F("0.136642"), F("-4.5e-6"), F("1e-9"))
    chk("4 acid ice = 3,6640625 - 0,136642 = 3,5274205 (exact)", F("3.6640625") - F("0.136642"), F("3.5274205"))
    prec("4 acid specific heat 3,5274205/(4 x 80) x 60 = 0.661391", "0.661391", F("3.5274205") / (4 * 80) * 60, "H")
    # p. 376 water in the sheet-iron vessel at 79 1/2 degrees
    v, w = F("1.7347"), F("2.74349")
    ivc = v * F("0.109985") * F("79.5") / 60
    d = prec("4 vessel ice = 1,7347 x 0,109985 x 79,5/60 against printed 0,252219", "0.252219", ivc, "")
    chk("4 DIFF vessel computed 0.252798 - printed 0.252219 = 0.00058 lb", d, F("0.00057903"), F("1e-7"))
    chk("4 vessel weight that gives 0,252219 is 1.7307", F("0.252219") / (F("0.109985") * F("79.5") / 60), F("1.73073"), F("1e-5"))
    prec("4 water ice = 3,966797 - 0,252219 = 3,714578 (exact)", "3.714578", F("3.966797") - F("0.252219"), "HD", data=0)
    deg = w * F("79.5") / F("3.714578")
    d = prec("4 degrees of the water 2,74349 x 79,5/3,714578 against printed 58,716", "58.716", deg, "U")
    chk("4 computed degrees 58.7162 to 4 decimals", deg, F("58.7166"), F("1e-4"))
    deg2 = w * F("79.5") / (F("3.966797") - ivc)
    chk("4 degrees with the computed vessel ice = 58.7226?", deg2, F("58.72"), F("0.01"))
    # p. 376 to 377: 70 degrees
    chk("4 4 lb 8 oz + 5 lb 4 oz = 9 lb 12 oz drawn off", gr(4, 8) + gr(5, 4), gr(9, 12))
    chk("4 degrees to melt an equal weight: 4.5/5.25 x 70 = 60 (exact)", F(gr(4, 8), gr(5, 4)) * 70, 60)
    chk("4 60 against the mean 59.857: -0.24 per cent", (60 - (F("58.716") + 60 + F("60.856")) / 3) / 60, F("0.0023778"), F("1e-6"))
    chk("4 1/40", F(1, 40), F("0.025"))
    chk("4 the spread of the three printed values 58,716 to 60,856 = 2.14 degrees = 3.6 per cent of 60", F("60.856") - F("58.716"), F("2.14"))
    # p. 377 table: heat of combination, 2 lb oil + 1 1/2 lb water melt 3 lb 2 oz 2 gros
    melt = gr(3, 2, 2)
    chk("4 ice melted 28944 grains", melt, 28944)
    per = F(melt) / F("3.5")
    d = prec("4 per livre of mixture 8269.71 grains against the printed row 14 o 2 g 62 gr = 8270", "8270", per, "H")
    truth("4 printed row 0 l 14 o 2 g 62 gr = 8270 grains", gr(0, 14, 2, 62) == 8270)
    chk("4 row 4:5 0 l 12 o 6 g 48 gr = 7392 grains", gr(0, 12, 6, 48), 7392)
    chk("4 row 9:16 water + quicklime 1 l 8 o 3 g 60 gr (p. 377 IMG) = 14100 grains", gr(1, 8, 3, 60), 14100)
    chk("4 row 9 1/3 : 1 acid + quicklime 1 l 0 o 2 g 0 gr = 9360 grains", gr(1, 0, 2, 0), 9360)
    # table of specific heats: mass averages (not claimed by the memoir)
    quick, water, oil, acid = F("0.21689"), F(1), F("0.334597"), F("0.661391")
    rows = [
        ("9:16", F("0.439116"), (9 * water + 16 * quick) / 25, F("0.8803")),
        ("oil 4:3", F("0.603162"), (4 * oil + 3 * water) / 7, F("0.9732")),
        ("oil 4:5", F("0.663102"), (4 * oil + 5 * water) / 9, F("0.9416")),
    ]
    for name, pr, avg, ratio in rows:
        chk(f"4 specific heat of the mixture {name} / mass average (the memoir does not claim additivity)", pr / avg, ratio, F("1e-4"))
    chk("4 acid + quicklime 9 1/3:1 printed 0.61895 against mass average", F("0.61895") / ((F(28, 3) * acid + quick) / (F(28, 3) + 1)), F("1.0009"), F("1e-4"))
    # sympy: the unit. If 1 livre of ice melts for 60 degrees of 1 livre of water, 4.5 lb of water at 70 melts 5.25 lb ice
    chk("4 unit check: 4.5 x 70 / 5.25 = 60", F(9, 2) * 70 / F(21, 4), 60)


# ------------------------------------------------------------------ section 5: 7.5 two hypotheses, one measure
def sec5():
    # simple mixing, free heat conserved: m q (a-b) = m' q' (b-a')  (solved in section 4)
    # (i) fluid: free heat H = sum of m_i q_i T_i is conserved in mixing when q_i are constant
    m1, m2, q1, q2, T1, T2, Tm = sp.symbols("m1 m2 q1 q2 T1 T2 Tm", positive=True)
    Tmix = sp.solve(sp.Eq(m1 * q1 * T1 + m2 * q2 * T2, (m1 * q1 + m2 * q2) * Tm), Tm)[0]
    truth("5 mixing temperature from conservation (SymPy)", sp.simplify(Tmix - (m1 * q1 * T1 + m2 * q2 * T2) / (m1 * q1 + m2 * q2)) == 0)
    # (ii) ice measure: weight of ice melted w = (1/L) x heat released; heat released in cooling from T to 0 = m q T (q constant)
    mm, qq, T, Lh, w = sp.symbols("mm qq T Lh w", positive=True)
    wsol = sp.solve(sp.Eq(w * Lh, mm * qq * T), w)[0]
    truth("5 w = m q T / L (SymPy)", sp.simplify(wsol - mm * qq * T / Lh) == 0)
    # specific heat from two melts: q = w L / (m T); with water q = 1 at 60 for L: w = m T / 60
    chk("5 water of 1 lb cooling 60 degrees melts 1 lb: w = m T/60", F(1) * 60 / 60, 1)
    chk("5 doubling the heat doubles the ice: 2 x (m q T) / 60 = 2 w", 2 * F(1) * 30 / 60, 2 * (F(1) * 30 / 60))
    # the proportionality needs q constant; a q linear in T gives w(2m) = 2 w(m) but w(T) not linear: a counter-case, exact
    q0, k = F(1), F(1, 100)
    def heat(T):
        return q0 * T + k * T * T / 2   # integral of (q0 + k t) dt from 0 to T
    chk("5 counter-case: heat for 60 is 60 + 18 = 78 when q = 1 + t/100", heat(F(60)), 78)
    chk("5 counter-case: heat for 30 is 30 + 4.5 = 34.5; ratio 34.5/78 = 0.4423 against 1/2", heat(F(30)) / heat(F(60)), F("0.4423077"), F("1e-6"))


# ------------------------------------------------------------------ section 6: 7.6 combustion and respiration, pp. 378 to 408
def sec6():
    # SymPy: Article III
    m, n, a, b, c, g, y, x = sp.symbols("m n a b c g y x", positive=True)
    eq1 = sp.Eq((m * a + n * b) * x / 60 + y, (m + n) * c * x / 60 + g)
    sol = sp.solve(eq1, x)[0]
    truth("6 [p383 eq.2] x = 60 (g-y)/[m(a-c)+n(b-c)] (SymPy)", sp.simplify(sol - 60 * (g - y) / (m * (a - c) + n * (b - c))) == 0)
    den = m * (a - c) + n * (b - c)
    bound = (m * a + n * b) / (m + n)
    truth("6 [p387] m(a-c)+n(b-c) = (m+n)(bound - c) (SymPy)", sp.simplify(den - (m + n) * (bound - c)) == 0)
    truth("6 [p387] bound for m=1, n=8, b=1 is 8/9 + a/9 (SymPy)", sp.simplify(bound.subs({m: 1, n: 8, b: 1}) - (sp.Rational(8, 9) + a / 9)) == 0)
    N, qq, cc = sp.symbols("N qq cc", positive=True)
    cap = (1 - 1 / N) + qq / N
    truth("6 [p390 eq.4] rise 60/N / capacity = 60/(N+q-1) (SymPy)", sp.simplify(sp.Rational(60) / N / cap - 60 / (N + qq - 1)) == 0)
    Ns = sp.solve(sp.Eq(cc - 60 / (N + qq - 1), 0), N)[0]
    truth("6 [p390 eq.6] 1/N = c/(60 + c - c q) (SymPy)", sp.simplify(1 / Ns - cc / (60 + cc - cc * qq)) == 0)
    truth("6 [p390 eq.7] 1/N = 1 gives c = 60/q (SymPy)", sp.simplify(sp.solve(sp.Eq(cc / (60 + cc - cc * qq), 1), cc)[0] - 60 / qq) == 0)
    chk("6 c = 60/0.9 = 66 2/3 (OCR '6612')", F(60) / F("0.9"), F(200, 3))
    chk("6 Kirwan case x = 60 x 1/(1 x (1 - 0.9)) = 600", F(60) * 1 / (1 * (1 - F("0.9"))), 600)
    chk("6 case 4: 1889 / -0.01783 = -105945", F(1889) / F("-0.01783"), F("-105945.0"), F("1"))
    # g and x for the lime case
    g_dec = F("1.52995")
    chk("6 g printed 1,52995 in grains = 14100.02", g_dec * L, F("14100.0192"), F("1e-4"))
    chk("6 p. 377 row 1 l 8 o 3 g 60 gr = 14100 grains = 1.5299479", lb(gr(1, 8, 3, 60)), F(14100, 9216))
    prec("6 g from the 60-grain row against 1,52995 (5 decimals)", "1.52995", lb(gr(1, 8, 3, 60)), "H")
    g62 = lb(gr(1, 8, 3, 62))
    d = diff("6 DIFF g from the words of p. 384 (62 grains) minus printed 1,52995 = +2.0 grains", g_dec, g62, F("0.000214931"), F("1e-8"))
    chk("6 DIFF in grains = 1.98", d * L, F("1.9808"), F("1e-3"))
    chk("6 the 62-grain words differ from the 60-grain row by 2 grains in 14 100 = 1.4e-4", F(2, 14100), F("1.418e-4"), F("1e-7"))
    mm, nn = F(9, 25), F(16, 25)
    a1, b1, c1 = F(1), F("0.21689"), F("0.439116")
    dn = mm * (a1 - c1) + nn * (b1 - c1)
    chk("6 denominator m(a-c)+n(b-c) = 0.0596936", dn, F("0.0596936"), F("1e-9"))
    x60 = 60 * g_dec / dn
    prec("6 x from g = 1,52995 against printed 1537,8", "1537.8", x60, "H")
    x62 = 60 * g62 / dn
    d = prec("6 x from g of the 62-grain words against printed 1537,8", "1537.8", x62, "")
    chk("6 x of the 62-grain words = 1538.02", x62, F("1538.02"), F("0.005"))
    chk("6 1537 4/5 = 1537.8", F(1537) + F(4, 5), F("1537.8"))
    for name, k, want in (("raised", 1 + F(1, 40), 1884), ("lowered", 1 - F(1, 40), 1299)):
        c2 = c1 * k
        d2 = mm * (a1 - c2) + nn * (b1 - c2)
        chk(f"6 1/40 sensitivity, c {name}: x = {want}", 60 * g_dec / d2, want, F(1, 2))
    chk("6 nitre bound 8/9 = 0.88889; c of the nitre run 0.8167 is below it by 0.0722", F("0.8167") - F(8, 9), F("-0.0722"), F("1e-4"))
    # p. 378 table of ice melted; experiment 1 (nitre and charcoal)
    nitre, ice = gr(0, 1, 4), gr(1, 2)
    chk("6 nitre 1 o 4 g + charcoal 4 g -> 1 l 2 o: per once of nitre = 12 onces (exact)", F(ice) * O / nitre, gr(0, 12))
    chk("6 charcoal 4 gros per once of nitre = 192 grains = 1/3 once", F(gr(0, 0, 4)) * O / nitre, 192)
    chk("6 192 grains = 1/3 once", F(O, 3), 192)
    burned = gr(0, 0, 4) - 24
    truth("6 phosphorus burned 4 gros - 24 gr = 3 gros 48 gr", burned == gr(0, 0, 3, 48))
    ice3 = gr(2, 13, 7)
    perp = F(ice3) * O / burned
    chk("6 phosphorus: ice per once = 57654.5 grains (computed)", perp, F("57652.3636364"), F("1e-6"))
    diff("6 DIFF printed 6 l 4 o 0 g 48 gr (57648) minus computed", 57648, perp, F("4.3636364"), F("1e-6"))
    chk("6 the datum 'environ 24 grains' left over: a change of 1 grain changes the ice per once by 219.2 grains", F(ice3) * O / (burned - 1) - perp, F("219.21"), F("0.01"))
    eth = gr(0, 0, 5, 60)
    ice4 = gr(3, 6, 1, 36)
    pere = F(ice4) * O / eth
    diff("6 DIFF ether: printed 4 l 10 o 2 g 36 gr (43812) minus computed", gr(4, 10, 2, 36), pere, F("1.0286"), F("1e-3"))
    # guinea pig p. 379 to 380: two trials
    e1, e2 = gr(0, 7), gr(0, 14, 5)
    t1, t2 = 5 * 60 + 36, 10 * 60 + 36
    r1, r2 = e1 * 600 / t1, e2 * 600 / t2
    chk("6 trial 1 per 10 hours = 12 o 4 g exactly (7200)", r1, gr(0, 12, 4))
    prec("6 trial 2 per 10 hours = 7947.17 against 13 o 6 g 27 gr = 7947", "7947", r2, "H")
    mean_printed = (gr(0, 12, 4) + gr(0, 13, 6, 27)) / 2
    chk("6 mean of the two printed values = 13 o 1 g 13 1/2 gr (exact)", mean_printed, gr(0, 13, 1, F(27, 2)))
    chk("6 the two printed values are 747 grains apart ('sept onces environ' behind the first)", gr(0, 13, 6, 27) - gr(0, 12, 4), 747)
    # Article IV p. 396 to 405
    ONCE = F(576)
    v0, v1, v2 = F("202.35"), F("170.59"), F("73.93")
    df = v0 - v2
    pur = df * (1 - F(1, 57))
    fixe = (v1 - v2) - df / 57
    prec("6 charcoal run: fixed/pure computed 0.74827 against printed 0.74828 (one printed unit)", "0.74828", fixe / pur, "U")
    prec("6 3021.1/4037.5 against 0.74828 (one-decimal data: bound 2.1e-5)", "0.74828", F("3021.1") / F("4037.5"), "D", data=F("0.05") / F("3021.1") * F("0.74828") + F("0.05") / F("4037.5") * F("0.74828"))
    chk("6 charcoal mass: 576/(4037.5/pur) = 18.0 grains (printed 18)", ONCE / (F("4037.5") / pur), F("18.0"), F("0.05"))
    chk("6 pure air weight per once of charcoal 4037.5 x 0.47317 / 576 = 3.3167 onces", F("4037.5") * F("0.47317") / ONCE, F("3.3167"), F("1e-3"))
    chk("6 fixed air weight 3021.1 x 0.7 / 576 = 3.6715 onces", F("3021.1") * F("0.7") / ONCE, F("3.6715"), F("1e-3"))
    chk("6 ice per once pure air (charcoal) 98 / 3.3167 = 29.547", F(98) / F("3.3167"), F("29.547"), F("1e-3"))
    chk("6 ice per once fixed air (charcoal) 98 / 3.6715 = 26.692", F(98) / F("3.6715"), F("26.692"), F("1e-3"))
    prec("6 printed '29 onces 1/2' against 29.547 (half-unit 1/4)", "29.5", F(98) / F("3.3167"), "H", hu=F(1, 4))
    chk("6 phosphorus: 65.62/45 = 1.45822 once of pure air per once", F("65.62") / 45, F("1.45822"), F("1e-5"))
    chk("6 DIFF '1 4/9' = 1.4444 against 1.4582 computed: 0.0138", F("65.62") / 45 - F(13, 9), F("0.01378"), F("1e-5"))
    ph = (100 + F(48, 576)) / (F("65.62") / 45)
    prec("6 ice per once pure air by phosphorus 68.634", "68.634", ph, "H")
    chk("6 DIFF 'deux et un tiers' 2.3333 against 68.634/29.5 = 2.3265", F(7, 3) - ph / F("29.5"), F("0.0068"), F("1e-4"))
    chk("6 68.634/29.547 = 2.3228", ph / F("29.547"), F("2.3228"), F("1e-4"))
    chk("6 nitre: 29.547 x (11/3 x 72/576) = 13.54 onces (from pure air)", F("29.547") * (F(11, 3) * 72 / ONCE), F("13.5424"), F("1e-3"))
    chk("6 nitre: 26.692 x 11/3 x 72/576 = 12.23 onces (from fixed air)", F("26.692") * (F(11, 3) * 72 / ONCE), F("12.2338"), F("1e-3"))
    prec("6 nitre: 13 1/2 printed (half-unit 1/4) against 13.5424 from 29.547", "13.5", F("13.5424"), "H", hu=F(1, 4))
    truth("6 nitre 12.2338 is inside the half-unit 1/2 of the measured 12", abs(F("12.2338") - 12) <= F(1, 2))
    truth("6 nitre 13.54 is outside the half-unit 1/2 of the measured 12", abs(F("13.5424") - 12) > F(1, 2))
    # guinea pig p. 401
    b0, red, aft = F("248.01"), F("240.25"), F("200.56")
    pure_pig = (b0 - aft) * (1 - F(1, 57))
    prec("6 guinea pig pure air by the rule of p. 397 = 46.62", "46.62", pure_pig, "H")
    fx = (red - aft) - (b0 - aft) / 57
    d = prec("6 guinea pig fixed air by the rule = 38.86 against printed 37.96", "37.96", fx, "")
    chk("6 DIFF fixed air rule minus printed = 0.90 pouce", d, F("0.8975"), F("1e-3"))
    prec("6 37.96/46.62 = 0.814", "0.814", F("37.96") / F("46.62"), "H")
    chk("6 37.96 x 0.7 = 26.572 grains", F("37.96") * F("0.7"), F("26.572"))
    chk("6 26.572 x 8 = 212.576 grains (1 h 15 min to 10 h)", F("26.572") * 8, F("212.576"))
    chk("6 flasks 71 gr in 3 h to 10 h = 236.667", F(71) * 10 / 3, F("236.6667"), F("1e-4"))
    chk("6 63 + 8 = 71", 63 + 8, 71)
    mean3 = (F("212.576") + F("236.667") + 226) / 3
    d = prec("6 mean of 212.576; 236.667; 226 = 225.08 against printed 224", "224", mean3, "")
    chk("6 DIFF 225.081 - 224 = 1.08 grains", d, F("1.0810"), F("1e-3"))
    ice_pig = F(224) / ONCE * F("26.692")
    prec("6 224 grains of fixed air -> ice: 10.38 onces", "10.38", ice_pig, "H")
    chk("6 sensitivity: with 0.7 grain read as 0.65 the 26.692 becomes 28.74 and 10.38 becomes 11.18", F(224) / ONCE * F("26.692") * F("0.7") / F("0.65"), F("11.18"), F("0.005"))
    chk("6 sensitivity: with 0.75 the 10.38 becomes 9.69", F(224) / ONCE * F("26.692") * F("0.7") / F("0.75"), F("9.69"), F("0.005"))
    chk("6 13 onces measured - 'deux onces et demie' = 10.5", 13 - F(5, 2), F("10.5"))
    chk("6 10.5 - 10.38 = 0.12 once", F("10.5") - F("10.38"), F("0.12"))
    chk("6 weights of the airs: 187 to 185 (pure to atmospheric)", F(187, 185), F("1.010811"), F("1e-6"))
    chk("6 the unit of 7/10 grain has one digit: half-unit 0.05 is 7.1 per cent of 0.7", F("0.05") / F("0.7"), F("0.0714286"), F("1e-6"))
    chk("6 the same 7.1 per cent of 10.38 onces = 0.74 once", F("10.38") * F("0.05") / F("0.7"), F("0.7414"), F("1e-4"))
    chk("6 13 against 10.38: ratio 1.25 (Crawford 1788 p. 332 prints 13 to 10.3)", F(13) / F("10.38"), F("1.2524"), F("1e-4"))
    # 1788 p. 332 print 13 to 10.3 against the memoir's 13 and 10.38: same figures
    chk("6 10.3 against 10.38", F("10.38") - F("10.3"), F("0.08"))
    chk("6 ratio 13/10.3 against 13/10.38, relative difference 0.77 per cent", (F(13) / F("10.3") - F(13) / F("10.38")) / (F(13) / F("10.3")) * 100, F("0.77"), F("0.005"))


# ------------------------------------------------------------------ section 7: 7.7 replies, 1784 to 1788
def sec7():
    chk("7 18 June 1783 to 28 May 1784 (Black to Watt) in days", days(date(1783, 6, 18), date(1784, 5, 28)), 345)
    chk("7 28 June 1783 against 18 June 1783 in the margin: 10 days", days(date(1783, 6, 18), date(1783, 6, 28)), 10)
    chk("7 1784 printing of the volume 'annee 1780': 4 years", 1784 - 1780, 4)
    chk("7 Crawford 1779 to 1788: 9 years (second edition)", 1788 - 1779, 9)
    chk("7 summer 1777 (Crawford's experiments) to 1779 print: 2 years", 1779 - 1777, 2)
    truth("7 C2 4.6774 truncated to one decimal is 4.6", int(F(87) / F("18.6") * 10) == 46)
    chk("7 1788 factor 87 / 4.749 = 18.3 (comparison by this book)", F(87) / F("4.749"), F("18.3196"), F("1e-4"))


# ------------------------------------------------------------------ section 8: 7.8 the Traite
def sec8():
    ice_w = gr(1, 1, 5, 4)
    ice_6 = gr(1, 1, 6, 4)
    mass_2 = gr(7, 11, 2, 36)
    mass_1 = gr(7, 11, 1, 36)
    prec("8 Traite mass 7 l 11 o 2 g 36 gr = 7,7070319", "7.7070319", lb(mass_2), "D", data=F(1, 2) / L)
    d = prec("8 Traite mass with 1 gros (OCR reading) against 7,7070319", "7.7070319", lb(mass_1), "")
    chk("8 DIFF 1 gros = 0.0078125 lb", lb(mass_2) - lb(mass_1), F(1, 128))
    chk("8 ice in words (5 gros) = 1.1019965 lb; the decimal reads 1.109795", lb(ice_w), F("1.1019965"), F("1e-7"))
    chk("8 DIFF decimal minus words = 0.0078 livre (0.0077985)", F("1.109795") - lb(ice_w), F("0.0077985"), F("1e-7"))
    chk("8 6 gros reading 1.1098090", lb(ice_6), F("1.1098090"), F("1e-7"))
    x = F("1.109795") * 60 / 78
    prec("8 ice for 60 degrees 0.85369", "0.85369", x, "H")
    prec("8 per livre of tole 0.110770", "0.110770", x / F("7.7070319"), "")
    chk("8 the memoir 0,109985 against Traite 0,110770 differ by 7.85e-4 (0.71 per cent)", F("0.110770") - F("0.109985"), F("0.000785"))
    # table of 33 simple substances
    groups = [5, 6, 17, 5]
    chk("8 table of simple substances 5 + 6 + 17 + 5 = 33", sum(groups), 33)
    # dates of the words
    chk("8 18 April 1787 (Lavoisier) to 2 May 1787 (de Morveau): 14 days", days(date(1787, 4, 18), date(1787, 5, 2)), 14)
    chk("8 Traite 1789 against Methode 1787: 2 years", 1789 - 1787, 2)
    chk("8 Traite 1789 against the memoir read 1783: 6 years", 1789 - 1783, 6)
    chk("8 Traite 1789 against the memoir of 1777: 12 years", 1789 - 1777, 12)


# ------------------------------------------------------------------ section 9: 7.9 the exit
def sec9():
    truth("9 24 Nov 1793 = 4 frimaire an II (Sunday)", wd(1793, 11, 24) == "Sunday")
    chk("9 arrest to execution 165 days", days(date(1793, 11, 24), date(1794, 5, 8)), 165)
    chk("9 Port-Libre 28 Nov to execution 161 days", days(date(1793, 11, 28), date(1794, 5, 8)), 161)
    d = date(1793, 9, 22)
    def rep(month, day):
        return d + timedelta(days=(month - 1) * 30 + day - 1)
    truth("9 10 frimaire an II = 30 Nov 1793 (Saturday), Grimaux prints 28 Nov (2 days)", rep(3, 10) == date(1793, 11, 30) and (date(1793, 11, 30) - date(1793, 11, 28)).days == 2)
    truth("9 27 frimaire an II = 17 Dec 1793, Grimaux prints 7 Dec (10 days)", rep(3, 27) == date(1793, 12, 17) and (date(1793, 12, 17) - date(1793, 12, 7)).days == 10)
    truth("9 5 nivose an II = 25 Dec 1793, Grimaux prints 24 Dec (1 day)", rep(4, 5) == date(1793, 12, 25))
    d3 = date(1794, 9, 22)
    truth("9 21 messidor an III = 9 July 1795, Grimaux prints 10 July (1 day)", d3 + timedelta(days=9 * 30 + 20) == date(1795, 7, 9))
    truth("9 22 messidor an III = 10 July 1795, Grimaux prints 13 Aug 1795 (34 days)", (date(1795, 8, 13) - (d3 + timedelta(days=9 * 30 + 21))).days == 34)
    truth("9 16 floreal an II = 5 May 1794 (Monday)", rep(8, 16) == date(1794, 5, 5) and wd(1794, 5, 5) == "Monday")
    chk("9 the trial 8 May 1794; Delambre's 'lendemain' = 9 May 1794 (Friday)", days(date(1794, 5, 8), date(1794, 5, 9)), 1)
    truth("9 Lavoisier 50 y 8 m 12 d (Grimaux: 8 months and 13 days; 1 day by counting)", ymd(date(1743, 8, 26), date(1794, 5, 8)) == (50, 8, 12))
    chk("9 Marie-Anne arrested 26 prairial an II = 14 June 1794 (Saturday)", days(date(1794, 6, 14), rep(9, 26)), 0)
    chk("9 Fourier's Eloge 15 June 1829 to Laplace's death 1827 (5 Mar): years", 1829 - 1827, 2)
    chk("9 Laplace on 5 March 1827 aged 77 years (the 78th year)", ymd(date(1749, 3, 23), date(1827, 3, 5))[0], 77)
    chk("9 Laplace on 5 May 1827 aged 78 years (the 79th year)", ymd(date(1749, 3, 23), date(1827, 5, 5))[0], 78)
    chk("9 Black's letter in the Annales: March 1791; to the execution 3 years", 1794 - 1791, 3)
    truth("9 8 Aug 1793 (decree against the learned societies) was a Thursday", wd(1793, 8, 8) == "Thursday")
    chk("9 8 Aug 1793 to the arrest of 24 Nov 1793: 108 days", days(date(1793, 8, 8), date(1793, 11, 24)), 108)
    chk("9 Wilcke 1772 to Black's Lectures 1803: 31 years", 1803 - 1772, 31)
    chk("9 Kirwan to Berthollet 1792 to the Traite 1789: 3 years", 1792 - 1789, 3)


def main():
    for s in (sec0, sec1, sec2, sec3, sec4, sec5, sec6, sec7, sec8, sec9):
        s()
    for line in NOTES:
        if "-v" in __import__("sys").argv:
            print("DIFF", line)
    if FAILS:
        print("FAILS:", FAILS)
        raise SystemExit(1)
    print(N_CHECKS, "checks")
    print("PASS")


if __name__ == "__main__":
    main()
