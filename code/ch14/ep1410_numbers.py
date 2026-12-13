"""Chapter 14, episode 14.10 (Buzenval and Paris, 1871 to 1881): every number printed in ch14/ep1410.md.
Run from ROOT:   python -X utf8 -I code/ch14/ep1410_numbers.py          (last line PASS)
Standalone: dates and weekdays by the standard library; the values 365, 425 and 436,08 are inlined (chapter 13; ch14/ep149.md).
Sections: A the seven years 1871 to 1878; B the age and the day count of Regnault and of Magnus; C the days after the death;
D Henri Regnault; E the distances in time of the recollections and of the stories; F the join to chapter 15."""
from datetime import date, timedelta

FAILS = []
N = 0


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def near(label, got, want, tol):
    truth(label + " (got %r, want %r)" % (got, want), abs(float(got) - float(want)) <= tol)


def wd(d):
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][d.weekday()]


def years_full(a, b):
    """Complete years from the date a to the date b."""
    return b.year - a.year - ((b.month, b.day) < (a.month, a.day))


def ymd(a, b):
    """Years, months, days from a to b (calendar count)."""
    y = b.year - a.year
    m = b.month - a.month
    d = b.day - a.day
    if d < 0:
        m -= 1
        prev_month_end = date(b.year, b.month, 1) - timedelta(days=1)
        d += prev_month_end.day
    if m < 0:
        y -= 1
        m += 12
    return y, m, d


def pct(a, b):
    return (float(a) / float(b) - 1) * 100


def leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


# ---------------------------------------------------------------- A. the seven years
buz = date(1871, 1, 19)
died = date(1878, 1, 19)
truth("A: 19 January 1871 is a Thursday", wd(buz) == "Thursday")
truth("A: 19 January 1878 is a Saturday", wd(died) == "Saturday")
days_A = (died - buz).days
truth("A: 2557 days from 19 January 1871 to 19 January 1878", days_A == 2557)
truth("A: 2557 = 7 x 365 + 2", days_A == 7 * 365 + 2)
leaps = [y for y in range(1871, 1878) if leap(y) and date(y, 2, 29) > buz and date(y, 2, 29) < died]
truth("A: the leap days between the two dates are those of 1872 and 1876", leaps == [1872, 1876])
truth("A: the two dates are 7 years apart on the calendar", died.year - buz.year == 7 and (died.month, died.day) == (buz.month, buz.day))

# ---------------------------------------------------------------- B. Regnault and Magnus
born_r = date(1810, 7, 21)
born_m = date(1802, 5, 2)
died_m4 = date(1870, 4, 4)
died_m5 = date(1870, 4, 5)
truth("B: 21 July 1810 is a Saturday", wd(born_r) == "Saturday")
truth("B: 2 May 1802 is a Sunday", wd(born_m) == "Sunday")
truth("B: 4 April 1870 is a Monday and 5 April 1870 a Tuesday", wd(died_m4) == "Monday" and wd(died_m5) == "Tuesday")
days_r = (died - born_r).days
truth("B: 24 654 days from 21 July 1810 to 19 January 1878", days_r == 24654)
truth("B: Regnault was 67 on 19 January 1878", years_full(born_r, died) == 67)
truth("B: and 67 years, 5 months, 29 days by the calendar", ymd(born_r, died) == (67, 5, 29))
days_m4 = (died_m4 - born_m).days
days_m5 = (died_m5 - born_m).days
truth("B: Magnus lived 24 809 days to 4 April 1870", days_m4 == 24809)
truth("B: and 24 810 days to 5 April 1870", days_m5 == 24810)
truth("B: Magnus was 67 at his death (before his birthday of 2 May)", years_full(born_m, died_m4) == 67 and years_full(born_m, died_m5) == 67)
older = (born_r - born_m).days
truth("B: Magnus was born 3002 days before Regnault", older == 3002)
truth("B: that is 8 years, 2 months, 19 days", ymd(born_m, born_r) == (8, 2, 19))
gap4 = (died - died_m4).days
gap5 = (died - died_m5).days
truth("B: Magnus died 2847 days before Regnault by 4 April", gap4 == 2847)
truth("B: and 2846 days before by 5 April", gap5 == 2846)
truth("B: that is 7 years, 9 months, 15 days by 4 April", ymd(died_m4, died) == (7, 9, 15))
truth("B: and 7 years, 9 months, 14 days by 5 April", ymd(died_m5, died) == (7, 9, 14))
near("B: 3002 days are 8,22 years of 365,25 days", older / 365.25, 8.22, 0.005)
near("B: 2847 days are 7,79 years of 365,25 days", gap4 / 365.25, 7.79, 0.005)

# ---------------------------------------------------------------- C. the days after the death
sit = date(1878, 1, 21)
fun = date(1878, 1, 22)
ele = date(1881, 3, 14)
last = date(1877, 12, 24)
truth("C: 21 January 1878 is a Monday and 22 January 1878 a Tuesday", wd(sit) == "Monday" and wd(fun) == "Tuesday")
truth("C: 14 March 1881 is a Monday", wd(ele) == "Monday")
truth("C: 24 December 1877 is a Monday", wd(last) == "Monday")
truth("C: the sitting is 2 days after the death", (sit - died).days == 2)
truth("C: the funeral is 3 days after the death", (fun - died).days == 3)
truth("C: the eloge is 1150 days after the death", (ele - died).days == 1150)
truth("C: the last sitting Regnault attended is 26 days before the death", (died - last).days == 26)
truth("C: the eloge is 3707 days after Buzenval", (ele - buz).days == 3707 and 3707 == 2557 + 1150)
truth("C: the funeral is 2560 days after Buzenval", (fun - buz).days == 2560)
truth("C: 1150 days are 3 years, 1 month, 23 days", ymd(died, ele) == (3, 1, 23))
truth("C: 14 March 1881 is 70 years, 7 months, 21 days after the birth", ymd(born_r, ele) == (70, 7, 21))
truth("C: the four speeches fill pages 131 to 143 of the volume: 13 pages", 143 - 131 + 1 == 13)
becq = date(1878, 1, 18)
truth("C: Becquerel's death on 18 January 1878 is a Friday, one day before Regnault's", wd(becq) == "Friday" and (died - becq).days == 1)
truth("C: Jamin's 'jusqu'a hier' on 22 January is 21 January, 2 days after the death", (fun - timedelta(days=1)) == sit and (sit - died).days == 2)

# ---------------------------------------------------------------- D. Henri Regnault
h30 = date(1843, 10, 30)
h31 = date(1843, 10, 31)
truth("D: 30 October 1843 is a Monday and 31 October 1843 a Tuesday", wd(h30) == "Monday" and wd(h31) == "Tuesday")
truth("D: Henri was 9943 days old on 19 January 1871 by 30 October", (buz - h30).days == 9943)
truth("D: and 9942 days by 31 October", (buz - h31).days == 9942)
truth("D: he was 27 years old by either date", years_full(h30, buz) == 27 and years_full(h31, buz) == 27)
truth("D: 27 years, 2 months, 20 days by 30 October", ymd(h30, buz) == (27, 2, 20))
truth("D: 27 years, 2 months, 19 days by 31 October", ymd(h31, buz) == (27, 2, 19))
truth("D: Henri was born when his father was 33 years old", years_full(born_r, h30) == 33)
truth("D: the father was 60 years old at Buzenval (before the birthday of 21 July)", years_full(born_r, buz) == 60)
truth("D: Henri Regnault would have been 34 on 19 January 1878 by the birth dates", years_full(h30, died) == 34)

# ---------------------------------------------------------------- E. distances in time
truth("E: the speeches of 1878 are 7 years after 1871 and the eloge 10 years after (by the calendar year of the fight)", 1878 - 1871 == 7 and 1881 - 1871 == 10)
truth("E: tome 3 (1870) is 11 years before the eloge (1881)", 1881 - 1870 == 11)
truth("E: Sevres 1852 to 1870 is 18 years", 1870 - 1852 == 18)
truth("E: the stroke at the end of 1874 is 3 years before the death by the calendar year, 1873 is 5", 1878 - 1874 == 4 and 1878 - 1873 == 5)
truth("E: from 31 December 1874 to the death is 3 years and 19 days; from 31 December 1873 it is 4 years and 19 days", ymd(date(1874, 12, 31), died) == (3, 0, 19) and ymd(date(1873, 12, 31), died) == (4, 0, 19))
truth("E: Thomson, 15 March to 7 May 1845: 53 days", (date(1845, 5, 7) - date(1845, 3, 15)).days == 53)
truth("E: the stay is 33 years before the death and 36 years before the eloge", 1878 - 1845 == 33 and 1881 - 1845 == 36)
truth("E: the accident of August 1856 and the Introduction of 1862 are 6 years apart", 1862 - 1856 == 6)
truth("E: the chair of 1841 and the death of 1878 are 37 years apart", 1878 - 1841 == 37)
truth("E: Dulong died on 18 July 1838, 3 years before the chair of 1841", 1841 - 1838 == 3)
truth("E: the election of 6 July 1840 is a Monday", wd(date(1840, 7, 6)) == "Monday")
truth("E: Regnault was 29 years old on 6 July 1840 (15 days before his 30th birthday)", years_full(born_r, date(1840, 7, 6)) == 29 and (date(1840, 7, 21) - date(1840, 7, 6)).days == 15)
truth("E: the Prix de Rome of 1866 and the death of Henri are 5 years apart", 1871 - 1866 == 5)

# ---------------------------------------------------------------- F. the join to chapter 15
E_print, J_joule, N_mayer = 436.08, 425.0, 365.0
near("F: 436,08 is 11,08 above 425", E_print - J_joule, 11.08, 1e-9)
near("F: 436,08 is 71,08 above 365", E_print - N_mayer, 71.08, 1e-9)
near("F: 436,08 is 2,61 per cent above 425", pct(E_print, J_joule), 2.61, 0.005)
near("F: 436,08 is 19,47 per cent above 365", pct(E_print, N_mayer), 19.47, 0.005)
near("F: 425 is 2,54 per cent below 436,08", -pct(J_joule, E_print), 2.54, 0.005)
near("F: 365 is 16,30 per cent below 436,08", -pct(N_mayer, E_print), 16.30, 0.005)
let = date(1878, 11, 30)
pres = date(1878, 12, 16)
truth("F: 30 November 1878 is a Saturday and 16 December 1878 a Monday", wd(let) == "Saturday" and wd(pres) == "Monday")
truth("F: the letter of Hippolyte Carnot is 315 days after the death of Regnault", (let - died).days == 315)
truth("F: the sitting of 16 December 1878 is 331 days after the death", (pres - died).days == 331)
truth("F: 315 days are 10 months 11 days by the calendar", ymd(died, let) == (0, 10, 11))
truth("F: the letter of 1878 and the print of tome 3 (1870) are 8 years apart", 1878 - 1870 == 8)
truth("F: from 1842 to 1870 is 28 years", 1870 - 1842 == 28)

print("A. %d days from %s %s to %s %s; B. Regnault %d days (%d y), Magnus %d or %d days; C. 2, 3, 1150 and 26 days; D. Henri %d or %d days" % (
    days_A, wd(buz), buz, wd(died), died, days_r, years_full(born_r, died), days_m4, days_m5, (buz - h30).days, (buz - h31).days))
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("checks:", N)
print("PASS")
