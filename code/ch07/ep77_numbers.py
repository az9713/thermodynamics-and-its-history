"""Episode 7.7 (London and Paris, 1783 to 1788. Replies and credits): every number of ch07/ep77.md.

Run from the book root:  python -X utf8 -I code/ch07/ep77_numbers.py
The data are inline. Each check is an exact Fraction or date computation. The script ends with PASS.
A bound is the half unit of the last printed digit (method (d) of the uncertainty table).
"""
from fractions import Fraction as F
import datetime as dt

N = 0
FAILS = []
OUT = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    ok = abs(F(got) - F(want)) <= F(tol)
    OUT.append(("ok  " if ok else "FAIL") + " " + label + " = " + str(float(F(got))))
    if not ok:
        FAILS.append(label)


def truth(label, cond):
    global N
    N += 1
    OUT.append(("ok  " if cond else "FAIL") + " " + label)
    if not cond:
        FAILS.append(label)


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (b - a).days


def half(s):
    """Half unit of the last printed digit of the decimal string s."""
    if "." in s:
        return F(1, 2) / 10 ** len(s.split(".")[1])
    return F(1, 2)


def span(ns, ds):
    """Interval of ns/ds from the half units of the two printed strings."""
    n, d = F(ns), F(ds)
    hn, hd = half(ns), half(ds)
    return (n - hn) / (d + hd), (n + hn) / (d - hd)


# ---------------------------------------------------------------- A: dates (7.241) and intervals
def secA():
    memoir = dt.date(1783, 6, 18)
    crawford = dt.date(1783, 6, 28)
    black = dt.date(1784, 5, 28)
    truth("A 18 June 1783 is a Wednesday (margin of p. 355)", wd(1783, 6, 18) == "Wednesday")
    truth("A 28 June 1783 is a Saturday (Crawford 1788 p. 332)", wd(1783, 6, 28) == "Saturday")
    chk("A 28 June against 18 June 1783: 10 days", days(memoir, crawford), 10)
    truth("A 28 May 1784 is a Friday (Black to Watt)", wd(1784, 5, 28) == "Friday")
    chk("A 18 June 1783 to 28 May 1784: 345 days", days(memoir, black), 345)
    chk("A 28 June 1783 to 28 May 1784: 335 days", days(crawford, black), 335)
    chk("A the volume 'annee 1780' printed 1784: 4 years", 1784 - 1780, 4)
    chk("A memoir read 1783 to Crawford's second edition 1788: 5 years", 1788 - 1783, 5)
    chk("A Crawford 1779 to 1788: 9 years", 1788 - 1779, 9)
    chk("A summer 1777 (Glasgow) to the 1779 print: 2 years", 1779 - 1777, 2)
    chk("A summer 1777 to the second edition 1788: 11 years", 1788 - 1777, 11)
    chk("A Wilcke 1772 to Wilcke 1781: 9 years", 1781 - 1772, 9)
    chk("A Wilcke 1772 to Black's Lectures 1803: 31 years", 1803 - 1772, 31)
    chk("A Wilcke 1781 to the Lectures 1803: 22 years", 1803 - 1781, 22)
    chk("A Wilcke 1781 print to the 1784 print of the memoir: 3 years", 1784 - 1781, 3)
    chk("A the memoir (18 June 1783) is 6 days before 24 June 1783", days(memoir, dt.date(1783, 6, 24)), 6)


# ---------------------------------------------------------------- B: Crawford 1779 against 1788 (7.240)
def secB():
    # 1779 p. 53: 87 (dephlogisticated), 18.6 (atmospherical), "nearly as 4.6 to 1"
    # 1788 p. 489 table: 4.7490 and 1.7900
    r_pure = F(87) / F("4.7490")
    r_atm = F("18.6") / F("1.7900")
    chk("B 87 / 4.7490 = 18.32", r_pure, F("18.3196462413"), F("1e-9"))
    chk("B 18.6 / 1.79 = 10.39", r_atm, F("10.3910614525"), F("1e-9"))
    lo, hi = span("87", "4.7490")
    chk("B bound of 87/4.7490: lower end 18.2142 (86.5 / 4.74905)", lo, F("18.2142"), F("1e-4"))
    chk("B bound of 87/4.7490: upper end 18.4251 (87.5 / 4.74895)", hi, F("18.4251"), F("1e-4"))
    chk("B 87/4.7490 half width 0.1055", (hi - lo) / 2, F("0.1055"), F("1e-4"))
    lo2, hi2 = span("18.6", "1.7900")
    chk("B bound of 18.6/1.79: lower end 10.3629", lo2, F("10.3629"), F("1e-4"))
    chk("B bound of 18.6/1.79: upper end 10.4192", hi2, F("10.4192"), F("1e-4"))
    chk("B 18.6/1.79 half width about 0.028", (hi2 - lo2) / 2, F("0.0282"), F("1e-3"))
    # the factors are not equal
    chk("B the two factors differ: 18.32 / 10.39 = 1.763", r_pure / r_atm, F("1.7630"), F("1e-3"))
    # the ratio pure/atmospheric air in the two editions
    p79 = F(87) / F("18.6")
    p88 = F("4.7490") / F("1.7900")
    chk("B 1779 ratio 87 / 18.6 = 4.6774", p79, F("4.6774193548"), F("1e-9"))
    chk("B 1788 ratio 4.7490 / 1.79 = 2.6531", p88, F("2.6530726257"), F("1e-9"))
    chk("B the ratio 4.6774 / 2.6531 equals the ratio of the factors 1.763", p79 / p88, r_pure / r_atm, F("1e-9"))
    truth("B the 1779 print 4.6 is a truncation of 4.6774 to one decimal", int(p79 * 10) == 46)
    chk("B printed 4.6 lies 0.0774 under 87/18.6", p79 - F("4.6"), F("0.0774193548"), F("1e-9"))
    lo3, hi3 = span("87", "18.6")
    chk("B bound of 87/18.6 from the half units: lower end 4.6381", lo3, F("4.6381"), F("1e-4"))
    chk("B bound of 87/18.6 from the half units: upper end 4.7170", hi3, F("4.7170"), F("1e-4"))
    truth("B the interval of 87/18.6 reaches the interval of the print '4.6' (4.55 to 4.65) only from 4.6381 to 4.65",
          lo3 > F("4.55") and lo3 < F("4.65") < hi3)
    # the 87 of 1779 p. 52 to 53, used by the memoir on p. 394
    chk("B 1363 x 3/47 = 87 exactly", F(1363) * F(3, 47), 87)
    chk("B 16 x 852 / 10 = 1363.2", F(16 * 852, 10), F("1363.2"))
    chk("B 1363.2 x 3/47 = 87.0128", F("1363.2") * F(3, 47), F("87.0128"), F("1e-4"))
    # the memoir p. 394 reports the number in words: "quatre-vingt-sept fois"
    chk("B quatre-vingt-sept = 4 x 20 + 7 = 87", 4 * 20 + 7, 87)


# ---------------------------------------------------------------- C: Crawford's repeat of the charcoal trial (7.242)
def secC():
    chk("C 1788 p. 338: 138.32 - 107.8 = 30.52 (printed 30.5)", F("138.32") - F("107.8"), F("30.52"), F("1e-9"))
    truth("C the print 30.5 is inside one half unit of 30.52 (0.02 < 0.05)", abs(F("30.52") - F("30.5")) <= half("30.5"))
    chk("C 1788 p. 338: 121.34 French and 138.32 English cubic inches: factor 1.1399", F("138.32") / F("121.34"), F("1.13993"), F("1e-5"))
    chk("C 1788 p. 332: 13 to 10.3 gives 1.2621", F(13) / F("10.3"), F("1.2621359223"), F("1e-9"))
    chk("C the same ratio from 13 and 10.38 (the memoir's figures of 7.6): 1.2524", F(13) / F("10.38"), F("1.2524084778"), F("1e-9"))
    chk("C 10.38 - 10.3 = 0.08", F("10.38") - F("10.3"), F("0.08"), F("1e-12"))
    truth("C 10.3 is 10.38 cut at one decimal (not rounded: rounding gives 10.4)", int(F("10.38") * 10) == 103)
    chk("C 1788 p. 332: 57.8 x 2.1 = 121.38 (the print has 121 for 2.1 degrees)", F("57.8") * F("2.1"), F("121.38"), F("1e-9"))
    truth("C 121.38 rounds to the printed 121 (inside one half unit of a whole number)", abs(F("121.38") - 121) <= half("121"))


# ---------------------------------------------------------------- D: the unit, Kirwan's value (7.243, 7.244)
def secD():
    chk("D 60 / 80 = 3/4 (p. 373: ice melting = three quarters of the heat 0 to 80)", F(60, 80), F(3, 4))
    chk("D the memoir uses 0,9 for ice (p. 385); water is 1: the two differ by 0.1", 1 - F("0.9"), F("0.1"), F("1e-12"))


def main():
    for s in (secA, secB, secC, secD):
        s()
    if "-v" in __import__("sys").argv:
        for line in OUT:
            print(line)
    print("checks:", N)
    if FAILS:
        print("FAILS:", FAILS)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
