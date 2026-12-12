"""code/ch06/ep68_cavendish1785.py -- chapter 6, episode 6.8 (Cavendish, "Experiments on Air", Phil. Trans. 75, pp. 372 to 384, read 2 June 1785;
the visit to Birmingham, Aug. 1785; the dinner of 21 Oct. 1785; the certificate of 24 Nov. 1785; Berthollet).
Every number printed in ch06/ep68.md that is not a printed number of a source comes from this file.
Standalone, inline data. Run:  python -X utf8 -I code/ch06/ep68_cavendish1785.py   (prints PASS).
Printed data (page images seen): p. 376 "five parts of pure dephlogisticated air mixed with three parts of common air";
"common air consists of one part of dephlogisticated air, mixed with four of phlogisticated"; "seven parts ... with three of phlogisticated";
p. 377 "1 4/10 gr. of salt"; p. 380 soap-lees "yield one-tenth of their weight of nitre when saturated"; p. 381 "35 measures", "416 ... 914", "178 measures", "1920 ... 4860";
p. 382 "not more than 1/120"; p. 383 "only 1/20 of its bulk", "lost 43/200 of its bulk", "three or four times the bulk of the phlogisticated air".
"""
import calendar
import datetime as dt
from fractions import Fraction as F
import sympy as sp

N = 0
FAILS = []
OUT = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    ok = (tuple(got) == tuple(want)) if isinstance(got, tuple) else abs(float(got) - float(want)) <= float(tol) + 1e-9
    if not ok:
        FAILS.append(f"{label}: got {got!r} want {want!r}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def ymd(a, b):
    ya, ma, da = a
    yb, mb, db = b
    y, m, d = yb - ya, mb - ma, db - da
    if d < 0:
        mb2 = mb - 1 or 12
        yb2 = yb if mb != 1 else yb - 1
        d += calendar.monthrange(yb2, mb2)[1]
        m -= 1
    if m < 0:
        m += 12
        y -= 1
    return (y, m, d)


def r(x, n):
    return round(float(x), n)


# ---------------------------------------------------------------------------------------------
# A. The proportions of the spark (6.221)
# ---------------------------------------------------------------------------------------------
def secA():
    # common air: 1 part dephlogisticated, 4 phlogisticated (p. 376). 5 of pure dephlogisticated + 3 of common air:
    d = F(5) + F(3) * F(1, 5)
    ph = F(3) * F(4, 5)
    chk("5 + 3/5 = 28/5", d, F(28, 5))
    chk("3 x 4/5 = 12/5", ph, F(12, 5))
    chk("28/5 : 12/5 = 7 : 3", d / ph, F(7, 3))
    chk("7 + 3 = 10 parts", 7 + 3, 10)
    chk("check of the printed words, 'seven parts with three': (5 + 3/5)*5/4 = 7", d * F(5, 4), 7)
    chk("check: 12/5 * 5/4 = 3", ph * F(5, 4), 3)
    # the two absorptions of p. 381
    a1d, a1p, m1 = 914, 416, 35
    a2d, a2p, m2 = 4860, 1920, 178
    chk("914/416 = 2.197", r(F(a1d, a1p), 3), 2.197)
    chk("4860/1920 = 2.531", r(F(a2d, a2p), 3), 2.531)
    chk("7/3 = 2.333", r(F(7, 3), 3), 2.333)
    chk("2.197 against 7/3: -5.8 per cent", r((F(a1d, a1p) / F(7, 3) - 1) * 100, 1), -5.8)
    chk("2.531 against 7/3: +8.5 per cent", r((F(a2d, a2p) / F(7, 3) - 1) * 100, 1), 8.5)
    chk("the two together: 5774/2336 = 2.472", r(F(a1d + a2d, a1p + a2p), 3), 2.472)
    chk("together against 7/3: +5.9 per cent", r((F(a1d + a2d, a1p + a2p) / F(7, 3) - 1) * 100, 1), 5.9)
    chk("exp 1 total 1330", a1d + a1p, 1330)
    chk("exp 2 total 6780", a2d + a2p, 6780)
    chk("exp 1 total per measure of lees: 38.0", r(F(a1d + a1p, m1), 1), 38.0)
    chk("exp 2 total per measure of lees: 38.1", r(F(a2d + a2p, m2), 1), 38.1)
    chk("exp 1 phlogisticated per measure: 11.9", r(F(a1p, m1), 1), 11.9)
    chk("exp 2 phlogisticated per measure: 10.8", r(F(a2p, m2), 1), 10.8)
    chk("exp 1 dephlogisticated per measure: 26.1", r(F(a1d, m1), 1), 26.1)
    chk("exp 2 dephlogisticated per measure: 27.3", r(F(a2d, m2), 1), 27.3)
    # what 7 : 3 would give for the same totals
    chk("exp 1 at 7:3, dephlogisticated = 931", F(7, 10) * (a1d + a1p), 931)
    chk("exp 1 at 7:3, phlogisticated = 399", F(3, 10) * (a1d + a1p), 399)
    chk("exp 1 printed minus 7:3: -17 and +17", (a1d - 931, a1p - 399), (-17, 17))
    chk("exp 1: 17 is 1.8 per cent of 931", r(F(17, 931) * 100, 1), 1.8)
    chk("exp 2 at 7:3, dephlogisticated = 4746", F(7, 10) * (a2d + a2p), 4746)
    chk("exp 2 at 7:3, phlogisticated = 2034", F(3, 10) * (a2d + a2p), 2034)
    chk("exp 2 printed minus 7:3: +114 and -114", (a2d - 4746, a2p - 2034), (114, -114))
    chk("exp 2: 114 is 2.4 per cent of 4746", r(F(114, 4746) * 100, 1), 2.4)
    chk("exp 2: 114 is 5.6 per cent of 2034", r(F(114, 2034) * 100, 1), 5.6)
    # the phlogiston bookkeeping of the model of the time (reconstruction by this book)
    a, b, fd, fh = sp.symbols("a b f_d f_p", positive=True)
    sol = sp.solve(sp.Eq(a * fd, b * fh), a)[0]
    truth("sympy: a = b f_p / f_d", sp.simplify(sol - b * fh / fd) == 0)
    # D = W - phi ; Ph = N + phi ; D + Ph = W + N (dilute acid)
    W, Nn, phi = sp.symbols("W N phi")
    D = W - phi
    Ph = Nn + phi
    truth("sympy: D + Ph = W + N", sp.simplify(D + Ph - (W + Nn)) == 0)
    # 7:3 as a ratio of volumes a:b means f_h/f_d = a/b = 7/3
    chk("a/b = 7/3 gives f_h/f_d = 7/3", F(7, 3), F(7, 3))


# ---------------------------------------------------------------------------------------------
# B. The weight of the nitre and the soap-lees (6.223)
# ---------------------------------------------------------------------------------------------
def secB():
    nitre = F(14, 10)                 # p. 377: "1 4/10 gr." of salt
    tenth = F(1, 10)                  # p. 380: lees yield one-tenth of their weight of nitre
    lees = nitre / tenth
    chk("1 4/10 gr. of salt at one tenth: lees of 14 grains", lees, 14)
    per_measure = lees / 178
    chk("14 grains in 178 measures: 0.0787 grain per measure", r(per_measure, 4), 0.0787)
    # a measure = the bulk of one grain of quicksilver (p. 381)
    hg = F(136, 10)                   # quicksilver 13.6 times water: [assumption]
    water_per_measure = 1 / hg
    chk("one measure of water at 13.6: 0.0735 grain", r(water_per_measure, 4), 0.0735)
    chk("lees against water: 1.07", r(per_measure / water_per_measure, 2), 1.07)
    chk("1.07 / 13.6 = 0.0787", r(F(107, 100) / hg, 4), 0.0787)
    # the nitre of the first experiment (35 measures) at the same density
    lees1 = 35 * per_measure
    chk("35 measures: 2.75 grains of lees", r(lees1, 2), 2.75)
    chk("35 measures: 0.275 grain of nitre", r(lees1 * tenth, 3), 0.275)
    chk("the salt of the larger run is 1.4 grains = 1/10 of 14", nitre, F(14, 10))
    chk("178 / 35 = 5.09 (the text: 'about five times')", r(F(178, 35), 2), 5.09)
    # in volumes: total air absorbed per grain of lees, p. 381
    chk("6780 measures of air for 14 grains of lees: 484", r(F(6780) / 14, 0), 484)
    chk("1330 measures for 2.75 grains: 483", r(F(1330) / lees1, 0), 483)


# ---------------------------------------------------------------------------------------------
# C. The bubble and the diminution (6.224, 6.225)
# ---------------------------------------------------------------------------------------------
def secC():
    chk("1/120 = 0.00833", r(F(1, 120), 5), 0.00833)
    chk("1/120 as per cent = 0.833", r(F(100, 120), 3), 0.833)
    chk("1/20 = 0.05", F(1, 20), F("0.05"))
    chk("43/200 = 0.215", F(43, 200), F("0.215"))
    chk("43/200 over 1/20 = 4.3", F(43, 200) / F(1, 20), F("4.3"))
    chk("3 times 1/20 = 0.15", 3 * F(1, 20), F("0.15"))
    chk("4 times 1/20 = 0.20", 4 * F(1, 20), F("0.20"))
    chk("0.215 minus 0.20 = 0.015", F(43, 200) - 4 * F(1, 20), F("0.015"))
    chk("0.015 over 0.20 = 7.5 per cent", (F(43, 200) - F(1, 5)) / F(1, 5) * 100, F("7.5"))
    # the other reading: 2 or 3 times its bulk of dephlogisticated air is taken with each volume of phlogisticated air
    chk("a volume of phlogisticated air with 2 to 3 of dephlogisticated gives a diminution of 3 to 4", (1 + 2, 1 + 3), (3, 4))
    # the phlogisticated fraction that would give 43/200 at 3 and at 4 times its bulk
    chk("43/200 over 4 = 43/800 = 0.0538", F(43, 800), 0.0538, 0.0001)
    chk("43/200 over 3 = 43/600 = 0.0717", r(F(43, 600), 4), 0.0717)
    chk("43/800 is 1/18.6", r(F(800, 43), 1), 18.6)
    chk("43/600 is 1/14.0", r(F(600, 43), 1), 14.0)
    chk("43/800 minus 1/20 = 0.00375", F(43, 800) - F(1, 20), 0.00375, 0.00001)
    # the journal extracts printed by Wilson 1851 p. 162 note, typed from the page image (journal page: text)
    ext = {
        32: "At Birmingham we were informed by Dr. Withering and Mr. Watt, that the part of the road through which we descended off the Lichny on the north side, when fresh cut, appeared evidently to be a granulated quartz",
        34: "The fashionable excellence of gilt buttons is, that they may look red, much like copper. For this purpose the gilt button, scarce polished up, is dipped into a solution of some salts, amounting, as Mr. Watt said, to a kind of aqua regia",
        35: "Mr. Watt's new method of giving a circular motion by the steam-engine is by making a small wheel fastened at the bottom of the bar suspended to the beam of the steam-engine, pass round a larger wheel, without revolving at all on its own axis",
        36: "Mr. Watt mentioned, that having found that some steam is condensed in the cylinder of the steam-engine, though surrounded with steam, he made an experiment to discover what happened",
        37: "Mr. Watt thinks to have ascertained by experiment, that the less heat water is converted into steam with, the more latent heat it requires to assume the elastic form",
        38: "Mr. Watt considers the heat of steam at 212 both sensible and latent, as near 1160",
        45: "The engine was of Watt's construction",
        58: "The steam-engine at Bradley was upon Watt's construction",
        62: "Mr. Watt has contrived a furnace to burn the smoke, which he means to apply to the steam-engine. The draught of air is conducted backward",
    }
    chk("nine extracts", len(ext), 9)
    chk("seven of them name the steam or the engine", len([k for k, t in ext.items() if "steam" in t or "engine" in t]), 7)
    chk("pages of those seven", tuple(k for k, t in ext.items() if "steam" in t or "engine" in t), (35, 36, 37, 38, 45, 58, 62))
    chk("the word water occurs in one extract", len([k for k, t in ext.items() if "water" in t.lower()]), 1)
    chk("that extract is journal p. 37", tuple(k for k, t in ext.items() if "water" in t.lower()), (37,))
    chk("the word air occurs in one extract", len([k for k, t in ext.items() if " air" in t.lower()]), 1)
    chk("that extract is journal p. 62", tuple(k for k, t in ext.items() if " air" in t.lower()), (62,))
    allt = " ".join(ext.values()).lower()
    for w in ("phlogist", "inflammable", "hydrogen", "oxygen", "compos", "lavoisier", "berthollet", "blagden", "dephlog"):
        chk(f"the word stem {w} is in no extract", allt.count(w), 0)
    chk("journal pages 32 to 62 span 31 pages", max(ext) - min(ext) + 1, 31)
    chk("the extracts of journal pages 32 to 38: 6", len([x for x in ext if x <= 38]), 6)
    chk("all nine extracts name Watt", len([k for k, t in ext.items() if "Watt" in t]), 9)
    # the modern ratio for comparison: N2 + 5/2 O2 + H2O -> 2 HNO3 (nitrogen 2, hydrogen 2, oxygen 6 on each side)
    n2, o2, h2o, hno3 = 1, F(5, 2), 1, 2
    chk("modern balance: oxygen atoms 2*(5/2) + 1 = 6 = 2*3", 2 * o2 + h2o, 2 * 3)
    chk("modern balance: nitrogen atoms 2 on each side", 2 * n2, hno3)
    chk("modern ratio O2 : N2 = 5/2 = 2.5", o2 / n2, F(5, 2))
    chk("d + p = 28/5 + 12/5 = 8", F(28, 5) + F(12, 5), 8)
    chk("8 times 5/4 = 10", 8 * F(5, 4), 10)
    chk("half of the last printed unit on 1 4/10 grain: 0.05 over 1.4 is 3.6 per cent", r(F(5, 100) / F(14, 10) * 100, 1), 3.6)
    chk("2.472 against 2.5: -1.1 per cent", r((F(5774, 2336) / o2 - 1) * 100, 1), -1.1)
    chk("2.197 against 2.5: -12.1 per cent", r((F(914, 416) / o2 - 1) * 100, 1), -12.1)
    chk("2.531 against 2.5: +1.2 per cent", r((F(4860, 1920) / o2 - 1) * 100, 1), 1.2)
    chk("7/3 against 2.5: -6.7 per cent", r((F(7, 3) / o2 - 1) * 100, 1), -6.7)
    chk("per measure of lees 38.0 and 38.1 differ by 0.2 per cent", r((F(6780, 178) / F(1330, 35) - 1) * 100, 1), 0.2)
    # styles of the birth dates (not printed in the sources)
    chk("Watt on 21 Oct. 1785 if 19 Jan. 1736 were Old Style (30 Jan. NS)", ymd((1736, 1, 30), (1785, 10, 21)), (49, 8, 21))
    chk("Cavendish on 2 June 1785 if 10 Oct. 1731 were Old Style (21 Oct. NS)", ymd((1731, 10, 21), (1785, 6, 2)), (53, 7, 12))


# ---------------------------------------------------------------------------------------------
# D. Dates, ages, intervals, weekdays (6.226 to 6.228)
# ---------------------------------------------------------------------------------------------
def secD():
    truth("2 June 1785 Thursday", wd(1785, 6, 2) == "Thursday")
    chk("Cavendish on 2 June 1785 (b. 10 Oct. 1731)", ymd((1731, 10, 10), (1785, 6, 2)), (53, 7, 23))
    chk("22 Feb. 1785 to 2 June 1785", days((1785, 2, 22), (1785, 6, 2)), 100)
    chk("10 Mar. 1785 to 2 June 1785", days((1785, 3, 10), (1785, 6, 2)), 84)
    truth("10 Mar. 1785 Thursday", wd(1785, 3, 10) == "Thursday")
    chk("21 Apr. 1784 to 2 June 1785", days((1784, 4, 21), (1785, 6, 2)), 407)
    truth("6 Aug. 1785 Saturday", wd(1785, 8, 6) == "Saturday")
    chk("2 June to 6 Aug. 1785", days((1785, 6, 2), (1785, 8, 6)), 65)
    chk("Berthollet on 6 Aug. 1785 (b. 9 Dec. 1748)", ymd((1748, 12, 9), (1785, 8, 6)), (36, 7, 28))
    chk("Berthollet at death 6 Nov. 1822", ymd((1748, 12, 9), (1822, 11, 6)), (73, 10, 28))
    truth("21 Oct. 1785 Friday", wd(1785, 10, 21) == "Friday")
    chk("Watt on 21 Oct. 1785 (b. 19 Jan. 1736)", ymd((1736, 1, 19), (1785, 10, 21)), (49, 9, 2))
    truth("24 Nov. 1785 Thursday", wd(1785, 11, 24) == "Thursday")
    chk("21 Oct. to 24 Nov. 1785", days((1785, 10, 21), (1785, 11, 24)), 34)
    chk("6 Aug. to 24 Nov. 1785", days((1785, 8, 6), (1785, 11, 24)), 110)
    chk("6 Aug. to 21 Oct. 1785", days((1785, 8, 6), (1785, 10, 21)), 76)
    chk("2 June to 21 Oct. 1785", days((1785, 6, 2), (1785, 10, 21)), 141)
    chk("Cavendish at death 24 Feb. 1810", ymd((1731, 10, 10), (1810, 2, 24)), (78, 4, 14))
    chk("Cavendish elected to the Council 1785 to 1809: 25 elections", 1809 - 1785 + 1, 25)
    chk("30 Nov. 1765 to 2 June 1785", ymd((1765, 11, 30), (1785, 6, 2)), (19, 6, 3))
    chk("Cavendish on 21 Oct. 1785", ymd((1731, 10, 10), (1785, 10, 21)), (54, 0, 11))
    chk("Blagden on 2 June 1785 (b. 17 Apr. 1748)", ymd((1748, 4, 17), (1785, 6, 2)), (37, 1, 16))
    chk("Watt on 24 Nov. 1785", ymd((1736, 1, 19), (1785, 11, 24)), (49, 10, 5))
    chk("Watt to Kirwan 1 Dec. 1783 to the visit of 6 Aug. 1785 (two dates only)", days((1783, 12, 1), (1785, 8, 6)), 614)
    chk("Watt's letter of 27 Apr. 1787 weekday: Friday", 1 if wd(1787, 4, 27) == "Friday" else 0, 1)
    chk("21 Oct. 1785 to 26 Oct. 1788", days((1785, 10, 21), (1788, 10, 26)), 1101)
    chk("6 Aug. 1785 to 26 Oct. 1788", days((1785, 8, 6), (1788, 10, 26)), 1177)
    chk("24 Nov. 1785 to 26 Oct. 1788", days((1785, 11, 24), (1788, 10, 26)), 1067)
    truth("26 Oct. 1788 Sunday", wd(1788, 10, 26) == "Sunday")
    truth("31 July 1785 Sunday", wd(1785, 7, 31) == "Sunday")
    chk("Journey: 2 June to 31 July 1785", days((1785, 6, 2), (1785, 7, 31)), 59)


def main():
    secA(); secB(); secC(); secD()
    for line in OUT:
        print("NOTE", line)
    print(f"checks: {N}")
    if FAILS:
        for f in FAILS:
            print("FAIL", f)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
