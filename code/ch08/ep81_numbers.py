"""Episode 8.1 (chapter 8): numbers of the text of ch08/ep81.md.
Run from ROOT:  python -X utf8 -I code/ch08/ep81_numbers.py
Sections: A dates, weekdays, intervals; B ages; C the terms of the gift (stock, medals); D the Republican date.
Every printed number of the episode that is not a quotation is computed here. Standalone: standard library only."""
import calendar
from datetime import date, timedelta
from fractions import Fraction as F

n_chk = 0


def chk(name, got, want, tol=0):
    global n_chk
    n_chk += 1
    assert abs(F(got) - F(want)) <= F(tol), f"{name}: got {got}, want {want}, tol {tol}"


def truth(name, cond):
    global n_chk
    n_chk += 1
    assert cond, name


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (b - a).days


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


# ---------------------------------------------------------------- A. dates and intervals
EXEC = date(1794, 5, 8)        # execution of Lavoisier (chapter 7)
GIFT = date(1796, 7, 12)       # letter of the gift
LETTER97 = date(1797, 4, 26)   # letter dated Munich (Ellis p. 244)
READ97 = date(1797, 5, 4)      # paper of 1797 read
DIES = date(1802, 4, 2)        # impressions of the dies received by the Council
MEDALS = date(1802, 11, 11)    # first award, to Rumford
READ98 = date(1798, 1, 25)     # paper of 1798 read (episode 8.2)
SEGUIN = date(1796, 7, 18)     # 30 messidor an IV
for nm, d, w in [("execution", EXEC, "Thursday"), ("gift", GIFT, "Tuesday"), ("letter of 26 April 1797", LETTER97, "Wednesday"),
                 ("reading of 1797", READ97, "Thursday"), ("dies", DIES, "Friday"), ("first award", MEDALS, "Thursday"),
                 ("reading of 1798", READ98, "Thursday"), ("18 July 1796", SEGUIN, "Monday")]:
    truth(f"weekday {nm}", wd(d.year, d.month, d.day) == w)
chk("execution to gift", days(EXEC, GIFT), 796)
truth("execution to gift = 2 y 2 m 4 d", ymd(EXEC, GIFT) == (2, 2, 4))
chk("execution to reading of 1797", days(EXEC, READ97), 1092)
truth("execution to reading of 1797 = 2 y 11 m 26 d", ymd(EXEC, READ97) == (2, 11, 26))
chk("gift to reading of 1797", days(GIFT, READ97), 296)
chk("letter of 26 April 1797 to the reading", days(LETTER97, READ97), 8)
chk("reading of 1797 to reading of 1798", days(READ97, READ98), 266)
chk("gift to the dies", days(GIFT, DIES), 2089)
truth("gift to the dies = 5 y 8 m 21 d (Ellis: 'nearly six years')", ymd(GIFT, DIES) == (5, 8, 21))
chk("gift to first award", days(GIFT, MEDALS), 2312)
truth("gift to first award = 6 y 3 m 30 d", ymd(GIFT, MEDALS) == (6, 3, 30))
chk("gift to 18 July 1796", days(GIFT, SEGUIN), 6)
chk("Traite of 1789 to the paper of 1797, in years", 1797 - 1789, 8)
chk("33 simple substances (chapter 7)", 5 + 6 + 17 + 5, 33)

# ---------------------------------------------------------------- B. ages (usual birth dates, not re-opened)
RUM = date(1753, 3, 26)
truth("Rumford on 12 July 1796", ymd(RUM, GIFT) == (43, 3, 16))
truth("Rumford on 26 April 1797", ymd(RUM, LETTER97) == (44, 1, 0))
truth("Rumford on 4 May 1797", ymd(RUM, READ97) == (44, 1, 8))
truth("Rumford on 11 Nov 1802", ymd(RUM, MEDALS) == (49, 7, 16))
LAV = date(1743, 8, 26)
truth("Lavoisier at death", ymd(LAV, EXEC) == (50, 8, 12))

# ---------------------------------------------------------------- C. the terms of the gift (Ellis pp. 242, 243, 246, 247)
chk("60 pounds for two years of interest on 1000 pounds: 30 a year", F(60, 2), 30)
chk("30 on 1000 is 3 per cent a year", F(30, 1000), F(3, 100))
chk("one die cost 105 pounds, 10.5 per cent of the 1000", F(105, 1000), F("0.105"))
chk("50,000 against 1000 times the pressure of the atmosphere (p. 233): 50 times", F(50000, 1000), 50)
chk("1000 grown to 2430 by 1846 (Ellis p. 247): ratio 2.43", F(2430, 1000), F("2.43"))

# ---------------------------------------------------------------- D. the Republican date
# an IV began 23 Sept 1795 (units.py RSTART); messidor is the 10th month, each month has 30 days
an4 = date(1795, 9, 23)
truth("30 messidor an IV = 18 July 1796", an4 + timedelta(days=9 * 30 + 29) == SEGUIN)
print("checks:", n_chk)
print("PASS")
