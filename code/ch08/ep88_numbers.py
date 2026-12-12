"""code/ch08/ep88_numbers.py -- chapter 8, episode 8.8 (Paris, 1805 to 1809: the marriage of Rumford and Marie-Anne Paulze Lavoisier).
Every number printed in ch08/ep88.md that is not a printed number of a source comes from this file (sections A to D).
Standalone: inline data, Fractions only (no SymPy: the episode has no equation of Layer 1). Run from the book root:
    python -X utf8 -I code/ch08/ep88_numbers.py      (prints PASS)
Sections: A dates, weekdays, Republican dates and intervals; B ages and the difference of age.
Sources of the inline data (page images seen by the writer of 8.8): Ellis, Memoir of Sir Benjamin Thompson, Count Rumford (1871),
pp. 548, 560, 564; Guizot, Memoires pour servir a l'histoire de mon temps, tome 2, pp. 418, 419; Grimaux, Lavoisier (1888), p. 334.
Dates of birth and death (Rumford 26 Mar. 1753 and 21 Aug. 1814; Marie-Anne 20 Jan. 1758 and 10 Feb. 1836; the first marriage
16 Dec. 1771; Lavoisier's death 8 May 1794) are the usual records, type H, not re-opened in a register.
Calendar-month ages use calendar counting (ymd); intervals in years divide the days by 365.25.
"""
import sys
from datetime import date, timedelta
from fractions import Fraction as F

N = 0
FAILS = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    if abs(F(got) - F(want)) > F(tol):
        FAILS.append(f"{label}: got {float(F(got))} want {float(F(want))}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def wd(d):
    return d.strftime("%A")


def days(a, b):
    return (b - a).days


def add_ym(d, years, months):
    import calendar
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


RSTART = {3: date(1794, 9, 22), 12: date(1803, 9, 24), 13: date(1804, 9, 23), 14: date(1805, 9, 23)}
RMONTHS = ["vendemiaire", "brumaire", "frimaire", "nivose", "pluviose", "ventose", "germinal", "floreal", "prairial",
           "messidor", "thermidor", "fructidor"]


def rep(day, month, year):
    return RSTART[year] + timedelta(days=RMONTHS.index(month) * 30 + day - 1)


RUM_B, RUM_D = date(1753, 3, 26), date(1814, 8, 21)
MA_B, MA_D = date(1758, 1, 20), date(1836, 2, 10)
M1 = date(1771, 12, 16)           # Marie-Anne's first marriage
LAV_D = date(1794, 5, 8)          # Lavoisier's death
WED = date(1805, 10, 24)          # the marriage, from Rumford's letter of 25 Oct. 1805 ("yesterday")
GUIZOT_WED = date(1805, 10, 22)   # the date in Guizot
SEP = date(1809, 6, 30)           # the separation, Guizot p. 419


def secA():
    """Dates, weekdays, Republican dates (8.330 to 8.335)"""
    truth("24 Oct. 1805 is a Thursday", wd(WED) == "Thursday")
    truth("22 Oct. 1805 is a Tuesday", wd(GUIZOT_WED) == "Tuesday")
    truth("25 Oct. 1805 is a Friday", wd(date(1805, 10, 25)) == "Friday")
    truth("30 June 1809 is a Friday", wd(SEP) == "Friday")
    truth("21 Aug. 1814 is a Sunday", wd(RUM_D) == "Sunday")
    truth("an XIV begins 23 Sept. 1805", RSTART[14] == date(1805, 9, 23))
    truth("2 Brumaire an XIV = 24 Oct. 1805", rep(2, "brumaire", 14) == WED)
    truth("30 Vendemiaire an XIV = 22 Oct. 1805", rep(30, "vendemiaire", 14) == GUIZOT_WED)
    chk("22 Oct. against 24 Oct. 1805: 2 days", days(GUIZOT_WED, WED), 2)
    truth("22 Fructidor an XIII = 9 Sept. 1805", rep(22, "fructidor", 13) == date(1805, 9, 9))
    truth("22 Fructidor an III = 8 Sept. 1795 (an III begins 22 Sept. 1794)", rep(22, "fructidor", 3) == date(1795, 9, 8))
    truth("21 Thermidor an XIII = 9 Aug. 1805 (the date that would agree with the month printed on p. 334)", rep(21, "thermidor", 13) == date(1805, 8, 9))
    truth("an XII ends on 22 Sept. 1804 (the day before An XIII begins)", RSTART[13] - timedelta(days=1) == date(1804, 9, 22))
    chk("17 Sept. 1805 (Ellis: the Count again in Paris) to the marriage on 24 Oct. 1805: 37 days", days(date(1805, 9, 17), WED), 37)
    truth("17 Sept. 1805 is a Tuesday", wd(date(1805, 9, 17)) == "Tuesday")
    chk("9 Aug. 1805 (as printed) against 9 Sept. 1805 (by computation): 31 days", days(date(1805, 8, 9), date(1805, 9, 9)), 31)
    chk("9 Sept. 1805 to the marriage on 24 Oct. 1805: 45 days", days(date(1805, 9, 9), WED), 45)
    chk("22 Jan. 1804 (Rumford to Sarah) to 7 Feb. 1804 (the contract): 16 days", days(date(1804, 1, 22), date(1804, 2, 7)), 16)
    chk("7 Feb. 1804 to 24 Oct. 1805: 625 days", days(date(1804, 2, 7), WED), 625)
    chk("22 Jan. 1804 to 24 Oct. 1805: 641 days", days(date(1804, 1, 22), WED), 641)
    chk("24 Oct. 1805 to 15 Jan. 1806: 83 days", days(WED, date(1806, 1, 15)), 83)
    chk("24 Oct. 1805 to 20 Dec. 1805: 57 days", days(WED, date(1805, 12, 20)), 57)
    chk("24 Oct. 1805 to 12 Apr. 1808: 901 days", days(WED, date(1808, 4, 12)), 901)
    chk("12 Apr. 1808 to 30 June 1809: 444 days", days(date(1808, 4, 12), SEP), 444)
    chk("24 Oct. 1805 to 30 June 1809: 1345 days", days(WED, SEP), 1345)
    chk("1345 days in years = 3.68", F(1345) / F("365.25"), F("3.6824"), F("5e-5"))
    truth("24 Oct. 1805 to 30 June 1809 = 3 y 8 m 6 d", ymd(WED, SEP) == (3, 8, 6))
    chk("24 Apr. 1809 to 24 Oct. 1809: 183 days", days(date(1809, 4, 24), date(1809, 10, 24)), 183)
    chk("24 Apr. 1809 to 30 June 1809: 67 days", days(date(1809, 4, 24), SEP), 67)
    chk("30 June 1809 to 24 Oct. 1809: 116 days", days(SEP, date(1809, 10, 24)), 116)
    chk("the marriage to Rumford's death: 3223 days", days(WED, RUM_D), 3223)
    truth("the marriage to Rumford's death = 8 y 9 m 28 d", ymd(WED, RUM_D) == (8, 9, 28))
    truth("Rumford on 21 Aug. 1814 = 61 y 4 m 26 d", ymd(RUM_B, RUM_D) == (61, 4, 26))
    chk("Rumford's death to Marie-Anne's death in years = 21.47", F(days(RUM_D, MA_D)) / F("365.25"), F("21.47"), F("0.005"))
    chk("the separation to Marie-Anne's death in years = 26.61", F(days(SEP, MA_D)) / F("365.25"), F("26.61"), F("0.005"))
    truth("the separation to Marie-Anne's death = 26 y 7 m 11 d", ymd(SEP, MA_D) == (26, 7, 11))
    chk("Guizot's 'vingt-sept ans' against 26.61 years: 0.39 year", F(27) - F(days(SEP, MA_D)) / F("365.25"), F("0.39"), F("0.005"))
    chk("the house of the Rue d'Anjou pulled down in 1841: 36 years after 1805", 1841 - 1805, 36)
    chk("the house pulled down in 1841: 5 years after Marie-Anne's death in 1836 (years only)", 1841 - 1836, 5)


def secB():
    """Ages and the difference of age (8.330, 8.335, the first paragraph)"""
    truth("Rumford on 24 Oct. 1805 = 52 y 6 m 28 d", ymd(RUM_B, WED) == (52, 6, 28))
    truth("Marie-Anne on 24 Oct. 1805 = 47 y 9 m 4 d", ymd(MA_B, WED) == (47, 9, 4))
    truth("Marie-Anne on 10 Feb. 1836 = 78 y 0 m 21 d", ymd(MA_B, MA_D) == (78, 0, 21))
    truth("Marie-Anne on 16 Dec. 1771 = 13 y 10 m 26 d", ymd(MA_B, M1) == (13, 10, 26))
    truth("Marie-Anne on 22 Jan. 1804 = 46 y 0 m 2 d", ymd(MA_B, date(1804, 1, 22)) == (46, 0, 2))
    chk("Rumford is 1761 days older than Marie-Anne", days(RUM_B, MA_B), 1761)
    chk("1761 days in years = 4.82", F(1761) / F("365.25"), F("4.8214"), F("5e-5"))
    truth("the first marriage lasted 22 y 4 m 22 d (16 Dec. 1771 to 8 May 1794)", ymd(M1, LAV_D) == (22, 4, 22))
    truth("Marie-Anne a widow for 11 y 5 m 16 d on 24 Oct. 1805", ymd(LAV_D, WED) == (11, 5, 16))
    chk("the widowhood in days", days(LAV_D, WED), 4186)
    chk("the widowhood in years = 11.46", F(days(LAV_D, WED)) / F("365.25"), F("11.46"), F("0.005"))
    chk("Lavoisier's death to Marie-Anne's death in years = 41.76", F(days(LAV_D, MA_D)) / F("365.25"), F("41.76"), F("0.005"))
    chk("the first marriage: 22.4 years against the second: 3.68 years until the separation (ratio 6.1)",
        round((F(days(M1, LAV_D)) / F("365.25")) / (F(1345) / F("365.25")), 1), F("6.1"))


def main():
    for f in (secA, secB):
        f()
    print(f"checks: {N}")
    if FAILS:
        for x in FAILS:
            print("FAIL", x)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
