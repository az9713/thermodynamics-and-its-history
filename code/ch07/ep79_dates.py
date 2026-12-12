"""code/ch07/ep79_dates.py  --  chapter 7, episode 7.9 (Edinburgh and Paris, 1789 to 1794: Black, Kirwan and the end).
Standalone: dates, ages and intervals only (this episode has no measurement). Every number printed in ch07/ep79.md comes from a
section of this file. Nothing here is a measured finding; the data are dates printed on the page images or in the OCR text of
Grimaux (1888), the Annales de chimie 8 (1791) and Fourier's Eloge (printed 1831), as the notes of ep79.md say.
Calendar: all dates are New Style (Gregorian). Republican dates: [assumption] year II began on 22 Sept. 1793 and has twelve months
of 30 days (vendemiaire = month 1); the page of Grimaux p. 268 (OCR) prints "4 frimaire an II (24 novembre)", which agrees.
Bounds: a date printed as a month or a year only is an interval; the bound is the printed precision (month: 1st to last day;
year: 1 Jan. to 31 Dec.).
Run:  python -X utf8 -I code/ch07/ep79_dates.py     (prints the number of checks, then PASS)
"""
from datetime import date, timedelta
import calendar

N = 0
FAILS = []


def chk(label, got, want):
    global N
    N += 1
    if got != want:
        FAILS.append(f"{label}: got {got!r}, want {want!r}")


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (date(*b) - date(*a)).days


def add_ym(d, years, months):
    mm = d.month - 1 + months
    yy = d.year + years + mm // 12
    mm = mm % 12 + 1
    return date(yy, mm, min(d.day, calendar.monthrange(yy, mm)[1]))   # a day 29 to 31 is cut to the month's last day


def ymd(a, b):
    """years, months, days from a to b by calendar counting"""
    a, b = date(*a), date(*b)
    y = b.year - a.year - ((b.month, b.day) < (a.month, a.day))
    m = 0
    while add_ym(a, y, m + 1) <= b:
        m += 1
    return (y, m, (b - add_ym(a, y, m)).days)


Y2 = date(1793, 9, 22)          # [assumption] first day of year II


def rep(month, day):
    """a day of year II of the republican calendar, as a Gregorian date tuple"""
    d = Y2 + timedelta(days=(month - 1) * 30 + day - 1)
    return (d.year, d.month, d.day)


FRIM, NIV, FLOR, PRAIR, THERM, BRUM = 3, 4, 8, 9, 11, 2

# ---- §0 the calendar of year II ------------------------------------------------------------------
chk("14 brumaire an II = 4 Nov. 1793", rep(BRUM, 14), (1793, 11, 4))
chk("4 frimaire an II = 24 Nov. 1793", rep(FRIM, 4), (1793, 11, 24))
chk("8 frimaire an II = 28 Nov. 1793", rep(FRIM, 8), (1793, 11, 28))
chk("28 frimaire an II = 18 Dec. 1793", rep(FRIM, 28), (1793, 12, 18))
chk("5 nivose an II = 25 Dec. 1793", rep(NIV, 5), (1793, 12, 25))
chk("16 floreal an II = 5 May 1794", rep(FLOR, 16), (1794, 5, 5))
chk("17 floreal an II = 6 May 1794", rep(FLOR, 17), (1794, 5, 6))
chk("18 floreal an II = 7 May 1794", rep(FLOR, 18), (1794, 5, 7))
chk("19 floreal an II = 8 May 1794", rep(FLOR, 19), (1794, 5, 8))
chk("26 prairial an II = 14 June 1794", rep(PRAIR, 26), (1794, 6, 14))
chk("30 thermidor an II = 17 Aug. 1794", rep(THERM, 30), (1794, 8, 17))

# ---- §1 Black's letter and Kirwan's surrender (7.290 context, 7.291) -----------------------------
for (y, m, d), w in [((1790, 7, 5), "Monday"), ((1790, 11, 13), "Saturday")]:
    chk(f"weekday {y}-{m}-{d}", wd(y, m, d), w)
# the Traite: "mis en vente au mois de mars" 1789 (month only); Kirwan: "en 1792" (year only)
lo = days((1789, 3, 31), (1792, 1, 1))
hi = days((1789, 3, 1), (1792, 12, 31))
chk("Traite on sale March 1789 to Kirwan's letter 1792: lower bound in days", lo, 1006)
chk("Traite on sale March 1789 to Kirwan's letter 1792: upper bound in days", hi, 1401)
chk("lower bound in years, months, days", ymd((1789, 3, 31), (1792, 1, 1)), (2, 9, 1))
chk("upper bound in years, months, days", ymd((1789, 3, 1), (1792, 12, 31)), (3, 9, 30))
chk("the nominal difference of the printed years 1792 and 1789", 1792 - 1789, 3)
chk("the translation of 1788 to the letter of 1792: nominal years", 1792 - 1788, 4)
chk("the translation of 1788 to the letter of 1792: bound in years (lower)", ymd((1788, 12, 31), (1792, 1, 1))[0], 3)
chk("the translation of 1788 to the letter of 1792: bound in years (upper)", ymd((1788, 1, 1), (1792, 12, 31))[0], 4)
# Black's letter: printed in the issue March 1791 (month only; the letter has no date)
b_lo = days((1791, 3, 31), (1793, 11, 24))
b_hi = days((1791, 3, 1), (1793, 11, 24))
chk("issue March 1791 to the arrest: lower bound in days", b_lo, 969)
chk("issue March 1791 to the arrest: upper bound in days", b_hi, 999)
chk("issue March 1791 to the arrest: nominal years", 1793 - 1791, 2)
chk("March 1789 to March 1791: two years", 1791 - 1789, 2)
chk("Kirwan's letter 1792 against Black's issue of 1791: one year", 1792 - 1791, 1)

# ---- §2 the dates of the end (7.290, 7.295) ------------------------------------------------------
chk("8 Aug. 1793 was a Thursday", wd(1793, 8, 8), "Thursday")
chk("24 Nov. 1793 was a Sunday", wd(1793, 11, 24), "Sunday")
chk("28 Nov. 1793 was a Thursday", wd(1793, 11, 28), "Thursday")
chk("8 May 1794 was a Thursday", wd(1794, 5, 8), "Thursday")
chk("5 May 1794 was a Monday", wd(1794, 5, 5), "Monday")
chk("4 Nov. 1793 was a Monday", wd(1793, 11, 4), "Monday")
# 8 Aug. to 24 Nov. 1793, written as a sum: rest of August + September + October + 24 days of November
chk("8 Aug. to 24 Nov. 1793: (31-8) + 30 + 31 + 24", (31 - 8) + 30 + 31 + 24, 108)
chk("8 Aug. to 24 Nov. 1793 = 108 days", days((1793, 8, 8), (1793, 11, 24)), 108)
# 24 Nov. 1793 to 8 May 1794 (1794 is not a leap year): (30-24) + 31 + 31 + 28 + 31 + 30 + 8
chk("24 Nov. 1793 to 8 May 1794: (30-24) + 31 + 31 + 28 + 31 + 30 + 8", (30 - 24) + 31 + 31 + 28 + 31 + 30 + 8, 165)
chk("24 Nov. 1793 to 8 May 1794 = 165 days", days((1793, 11, 24), (1794, 5, 8)), 165)
chk("1794 is not a leap year", calendar.isleap(1794), False)
chk("8 Aug. 1793 to 8 May 1794 = 273 days", days((1793, 8, 8), (1794, 5, 8)), 273)
chk("108 + 165 = 273", 108 + 165, 273)
# the places, in the order Grimaux gives them (OCR): Port-Libre from 8 frimaire, Hotel des fermes from 5 nivose,
# Conciergerie from the evening of 16 floreal
chk("Port-Libre 28 Nov. to Hotel des fermes 25 Dec. 1793", days((1793, 11, 28), (1793, 12, 25)), 27)
chk("Hotel des fermes 25 Dec. 1793 to the Conciergerie 5 May 1794", days((1793, 12, 25), (1794, 5, 5)), 131)
chk("Conciergerie 5 May to 8 May 1794", days((1794, 5, 5), (1794, 5, 8)), 3)
chk("27 + 131 + 3 = 161", 27 + 131 + 3, 161)
chk("28 Nov. 1793 to 8 May 1794 = 161 days", days((1793, 11, 28), (1794, 5, 8)), 161)
chk("24 Nov. to 28 Nov. 1793 = 4 days", days((1793, 11, 24), (1793, 11, 28)), 4)
chk("4 + 161 = 165", 4 + 161, 165)
# Grimaux p. 266 (IMG) prints "14 novembre (4 frimaire an II)"
chk("Grimaux's 14 Nov. against 24 Nov. 1793: 10 days", days((1793, 11, 14), (1793, 11, 24)), 10)
chk("14 Nov. 1793 was a Thursday", wd(1793, 11, 14), "Thursday")
# the Convention's decree and the weights commission
chk("18 Dec. 1793 was a Wednesday", wd(1793, 12, 18), "Wednesday")
chk("25 Dec. 1793 was a Wednesday", wd(1793, 12, 25), "Wednesday")
chk("Grimaux's 24 Dec. for 5 nivose: 1 day", days((1793, 12, 24), (1793, 12, 25)), 1)
chk("19 floreal an II to 24 Nov. 1793: 8 May 1794 minus 24 Nov. 1793 = 165", days((1793, 11, 24), rep(FLOR, 19)), 165)
chk("4 + 27 + 131 + 3 = 165", 4 + 27 + 131 + 3, 165)
# bound on the custody days: Grimaux prints 24 Dec. for the move to the Hotel des fermes, the calendar rule gives 25 Dec.
chk("Port-Libre 28 Nov. to 24 Dec. 1793", days((1793, 11, 28), (1793, 12, 24)), 26)
chk("Hotel des fermes 24 Dec. 1793 to 5 May 1794", days((1793, 12, 24), (1794, 5, 5)), 132)
chk("4 + 26 + 132 + 3 = 165", 4 + 26 + 132 + 3, 165)
# the petitions
chk("4 floreal an II = 23 Apr. 1794", rep(FLOR, 4), (1794, 4, 23))
chk("23 Apr. 1794 was a Wednesday", wd(1794, 4, 23), "Wednesday")
chk("23 Apr. to 8 May 1794 = 15 days", days((1794, 4, 23), (1794, 5, 8)), 15)
chk("29 frimaire an II = 19 Dec. 1793", rep(FRIM, 29), (1793, 12, 19))
chk("19 Dec. 1793 was a Thursday", wd(1793, 12, 19), "Thursday")
chk("18 Dec. 1793 to 8 May 1794", days((1793, 12, 18), (1794, 5, 8)), 141)
# the bounds on the spans written as sums (7.291, 7.296)
chk("31 Mar. 1789 to 31 Mar. 1792: 3 x 365 + 1 (29 Feb. 1792)", 3 * 365 + 1, 1096)
chk("1 Jan. to 31 Mar. 1792: 31 + 29 + 30", 31 + 29 + 30, 90)
chk("lower bound 1096 - 90", 1096 - 90, 1006)
chk("1 Mar. to 31 Dec. 1792: 31+30+31+30+31+31+30+31+30+30", 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 30, 305)
chk("upper bound 1096 + 305", 1096 + 305, 1401)
chk("31 Dec. 1777 to 31 Dec. 1793: 16 x 365 + 4 leap days (1780, 1784, 1788, 1792)", 16 * 365 + 4, 5844)
chk("31 Dec. 1793 to 8 May 1794: 31 + 28 + 31 + 30 + 8", 31 + 28 + 31 + 30 + 8, 128)
chk("lower bound 5844 + 128", 5844 + 128, 5972)
chk("1 Jan. 1777 to 1 Jan. 1794: 17 x 365 + 4 leap days", 17 * 365 + 4, 6209)
chk("1 Jan. to 8 May 1794: 31 + 28 + 31 + 30 + 7", 31 + 28 + 31 + 30 + 7, 127)
chk("upper bound 6209 + 127", 6209 + 127, 6336)
# ages
chk("Lavoisier on 24 Nov. 1793", ymd((1743, 8, 26), (1793, 11, 24)), (50, 2, 29))
chk("Lavoisier on 8 May 1794", ymd((1743, 8, 26), (1794, 5, 8)), (50, 8, 12))
chk("Grimaux's 8 months and 13 days against 12: 1 day", 13 - 12, 1)
chk("26 Aug. 1793 to 8 May 1794 = 255 days", days((1793, 8, 26), (1794, 5, 8)), 255)
chk("Laplace on 24 Nov. 1793", ymd((1749, 3, 23), (1793, 11, 24)), (44, 8, 1))
chk("Laplace on 8 May 1794", ymd((1749, 3, 23), (1794, 5, 8)), (45, 1, 15))
chk("18 June 1783 to 8 May 1794", ymd((1783, 6, 18), (1794, 5, 8)), (10, 10, 20))
chk("the memoir of 18 June 1783 to the execution: days", days((1783, 6, 18), (1794, 5, 8)), 3977)
# the joint work, first dated 1777 (year only)
j_lo = days((1777, 12, 31), (1794, 5, 8))
j_hi = days((1777, 1, 1), (1794, 5, 8))
chk("joint memoir 1777 to the execution: lower bound in days", j_lo, 5972)
chk("joint memoir 1777 to the execution: upper bound in days", j_hi, 6336)
chk("joint memoir 1777 to the execution: lower bound in y m d", ymd((1777, 12, 31), (1794, 5, 8)), (16, 4, 8))
chk("joint memoir 1777 to the execution: upper bound in y m d", ymd((1777, 1, 1), (1794, 5, 8)), (17, 4, 7))
chk("1777 to 1794: nominal years", 1794 - 1777, 17)
chk("the Hotel-Dieu commission of 1785 to 1793: nominal years", 1793 - 1785, 8)
# the death of Lavoisier to the later documents
chk("execution 8 May 1794 to Delambre's 'lendemain' 9 May 1794", days((1794, 5, 8), (1794, 5, 9)), 1)
chk("9 May 1794 was a Friday", wd(1794, 5, 9), "Friday")
chk("1794 to the reading of Delambre's notice in 1813: nominal years", 1813 - 1794, 19)
chk("1794 to Fourier's Eloge read on 15 June 1829: nominal years", 1829 - 1794, 35)

# ---- §3 Laplace's death (7.293, 7.296) -----------------------------------------------------------
chk("5 March 1827 was a Monday", wd(1827, 3, 5), "Monday")
chk("5 May 1827 was a Saturday", wd(1827, 5, 5), "Saturday")
chk("5 March to 5 May 1827: 61 days", days((1827, 3, 5), (1827, 5, 5)), 61)
chk("31 - 5 + 30 + 5 = 61", (31 - 5) + 30 + 5, 61)
a_mar, a_may = ymd((1749, 3, 23), (1827, 3, 5)), ymd((1749, 3, 23), (1827, 5, 5))
chk("Laplace on 5 March 1827", a_mar, (77, 11, 10))
chk("Laplace on 5 May 1827", a_may, (78, 1, 12))
chk("birth 23 March 1749 was a Sunday", wd(1749, 3, 23), "Sunday")
# the page prints "dans la 78me annee de son age"
# ordinal reading [assumption A]: the n-th year of age runs from the (n-1)-th birthday to the n-th birthday: completed years = n - 1
# cardinal reading [assumption B]: "in the 78th year of age" = aged 78 completed years
chk("ordinal reading: 5 March fits the 78th year", a_mar[0] + 1, 78)
chk("ordinal reading: 5 May is in the 79th year", a_may[0] + 1, 79)
chk("cardinal reading: 5 March is aged 77", a_mar[0], 77)
chk("cardinal reading: 5 May is aged 78", a_may[0], 78)
chk("Fourier read the Eloge on 15 June 1829, a Monday", wd(1829, 6, 15), "Monday")
chk("5 March 1827 to 15 June 1829", ymd((1827, 3, 5), (1829, 6, 15)), (2, 3, 10))
chk("5 May 1827 to 15 June 1829", ymd((1827, 5, 5), (1829, 6, 15)), (2, 1, 10))
chk("1827 to 1829: nominal years", 1829 - 1827, 2)

# ---- §4 the supporting persons: years only (7.294) -----------------------------------------------
chk("Crawford 1748 to 1795, years only", 1795 - 1748, 47)
chk("Wilcke 1732 to 1796, years only", 1796 - 1732, 64)
chk("Magellan 1722 to 1790, years only", 1790 - 1722, 68)
chk("Kirwan 1733 to 1812, years only", 1812 - 1733, 79)
chk("Crawford's death year to Thomson's History: 1831 - 1795", 1831 - 1795, 36)

# ---- §5 Marie-Anne Paulze Lavoisier after the execution; the hand-on to chapter 8 ----------------
chk("14 June 1794 was a Saturday", wd(1794, 6, 14), "Saturday")
chk("17 Aug. 1794 was a Sunday", wd(1794, 8, 17), "Sunday")
chk("8 May to 14 June 1794: 37 days", days((1794, 5, 8), (1794, 6, 14)), 37)
chk("(31-8) + 14 = 37", (31 - 8) + 14, 37)
chk("14 June to 17 Aug. 1794: 64 days", days((1794, 6, 14), (1794, 8, 17)), 64)
chk("(30-14) + 31 + 17 = 64", (30 - 14) + 31 + 17, 64)
chk("the execution to the year of Rumford's experiments of 1798: nominal years", 1798 - 1794, 4)
chk("the Traite (1789) to the year 1798: nominal years", 1798 - 1789, 9)

if __name__ == "__main__":
    for f in FAILS:
        print("FAIL", f)
    print(f"checks: {N}")
    assert not FAILS, f"{len(FAILS)} checks failed"
    print("PASS")
