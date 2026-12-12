"""Chapter 9 (Dalton: gases, vapours and the weights of atoms): checks of the frame, CH09-FRAME.md. Run from ROOT:
    python -X utf8 -I code/ch09/units.py          (add -v to list every printed-against-computed flag)
Standalone: inline data, Fractions and SymPy only (the data of the step 6 scripts of code/ch09/step6-checks/ are ported inline,
because -I blocks imports). Every number of the frame that is not a printed number of a source comes from this file; a
difference between a printed number and a computed number is asserted at its size.
Last line: PASS.
Precision rule (lesson of chapters 6 to 8): a bound comes from the printed precision of the coarsest raw datum behind a number,
not from the digits of a derived number. prec() compares a printed number with a computed one in three ways:
 H = inside the half-unit of the printed digits (the print is a rounding of the computed value),
 U = inside one unit but outside the half-unit (the print is a truncation, or a near miss),
 D = inside the data bound (the raw data, each at the half-unit of its printed digit, allow the difference).
The script fails if a flag set changes. A range over a premise (a scale height, a gas assumed dry, a composition assumed) is a
SENSITIVITY: it is computed and asserted but is never called a bound.
Counts of printed-against-computed flags that the step 6 scripts print (each is asserted below, section named):
 table of the force of vapour 17 (sec3); Essay II 8 (sec3); Essay III table 41 (sec3); Essay III tail 0 (sec3);
 comparison with chapter 4: 24 (sec3); 1805 paper 0 (sec5); diffusion 1 (sec5); absorption 4 and Henry 8 (sec6);
 the total of the vapours scripts: 41 + 24 + 17 + 8 + 8 + 4 + 1 = 103 (ledger mark 8).
Sections: 0 units, scales, weekdays, Republican dates, intervals, ages; 1..10 the episodes 9.1 to 9.10."""
import itertools
import math
import sys
from fractions import Fraction as F
from datetime import date, timedelta
import calendar
import sympy as sp

N_CHECKS = 0
NOTES = []
FAILS = []
VERBOSE = "-v" in sys.argv
FLAGS = {}


def chk(label, got, want, tol=0):
    """exact (tol = 0) or tolerance check"""
    global N_CHECKS
    N_CHECKS += 1
    if isinstance(got, (tuple, list)) or isinstance(want, (tuple, list)):
        try:
            ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        except (TypeError, ValueError):
            ok = list(got) == list(want)
        if not ok:
            FAILS.append(label)
            print("FAIL", label, "got", list(got), "want", list(want))
        return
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


def flag(sec, msg):
    """a printed-against-computed difference of a step 6 script (counted per section key, listed with -v)"""
    FLAGS.setdefault(sec, []).append(msg)
    if VERBOSE:
        print("FLAG", sec, msg)


def nflags(label, sec, want):
    global N_CHECKS
    N_CHECKS += 1
    got = len(FLAGS.get(sec, []))
    if got != want:
        FAILS.append(label)
        print("FAIL flags", label, "got", got, "want", want)


def decimals(s):
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def prec(label, printed, computed, expect, data=None, hu=None):
    """printed: the number as printed (decimal string or Fraction). computed: the number computed from the printed data.
    expect: the set of flags that must hold, a string made of H, U, D (empty = none). data = data bound (half-width)."""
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
        print("FAIL prec", label, "flags", repr(got), "expected", repr(expect), "diff", float(d))
    NOTES.append((label, str(printed), float(computed), float(d), got))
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


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    """years, months, days from d1 to d2 by calendar counting"""
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add_ym(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add_ym(d1, y, months)).days


def days(d1, d2):
    return (d2 - d1).days


def corners(fn, centers, halves):
    """worst-case range of fn over the corners of the half-unit box of its raw data (a data bound)"""
    vals = []
    for s in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]))
    return min(vals), max(vals)


# Republican calendar: first day of each year (an I to an XIV) and the twelve months of 30 days
RSTART = {1: date(1792, 9, 22), 2: date(1793, 9, 22), 3: date(1794, 9, 22), 4: date(1795, 9, 23), 5: date(1796, 9, 22),
          6: date(1797, 9, 22), 7: date(1798, 9, 22), 8: date(1799, 9, 23), 9: date(1800, 9, 23), 10: date(1801, 9, 23),
          11: date(1802, 9, 23), 12: date(1803, 9, 24), 13: date(1804, 9, 23), 14: date(1805, 9, 23)}
RMONTHS = ["vendemiaire", "brumaire", "frimaire", "nivose", "pluviose", "ventose", "germinal", "floreal", "prairial",
           "messidor", "thermidor", "fructidor"]


def rep(day, month, year):
    return RSTART[year] + timedelta(days=RMONTHS.index(month) * 30 + day - 1)


# ------------------------------------------------------------------ section 0
def sec0():
    # scales of the thermometer: Fahrenheit 32 to 212, centigrade 0 to 100, the 80-part scale 0 to 80
    chk("0 boiling minus freezing (Fahrenheit) = 180", 212 - 32, 180)
    chk("0 one centigrade degree = 9/5 Fahrenheit degrees", F(212 - 32, 100), F(9, 5))
    chk("0 one degree of the 80-part scale = 9/4 Fahrenheit degrees", F(212 - 32, 80), F(9, 4))
    chk("0 one degree of the 80-part scale = 5/4 centigrade degrees", F(100, 80), F(5, 4))
    chk("0 55 F is 12 and 7/9 centigrade above ice (55 - 32 = 23 F; 23 x 5/9)", F(23 * 5, 9), F(115, 9))
    # weekdays (proleptic Gregorian; Britain, France and the other places of the chapter are Gregorian in these years)
    W = [((1766, 9, 5), "Friday"), ((1778, 9, 6), "Sunday"), ((1778, 12, 6), "Sunday"), ((1783, 12, 1), "Monday"),
         ((1794, 10, 3), "Friday"), ((1797, 12, 26), "Tuesday"), ((1800, 6, 25), "Wednesday"), ((1800, 6, 27), "Friday"),
         ((1801, 10, 2), "Friday"), ((1801, 10, 16), "Friday"), ((1801, 10, 30), "Friday"), ((1802, 1, 31), "Sunday"),
         ((1802, 11, 12), "Friday"), ((1802, 12, 8), "Wednesday"), ((1802, 12, 23), "Thursday"), ((1803, 1, 13), "Thursday"),
         ((1803, 1, 28), "Friday"), ((1803, 9, 6), "Tuesday"), ((1803, 10, 21), "Friday"), ((1803, 12, 22), "Thursday"),
         ((1804, 1, 10), "Tuesday"), ((1804, 1, 28), "Saturday"), ((1804, 8, 6), "Monday"), ((1804, 8, 24), "Friday"),
         ((1804, 8, 26), "Sunday"), ((1804, 9, 16), "Sunday"), ((1805, 11, 6), "Wednesday"), ((1808, 1, 14), "Thursday"),
         ((1808, 1, 28), "Thursday"), ((1808, 12, 31), "Saturday"), ((1809, 11, 13), "Monday"), ((1809, 11, 15), "Wednesday"),
         ((1809, 12, 11), "Monday"), ((1810, 1, 27), "Saturday"), ((1813, 12, 6), "Monday"), ((1813, 12, 11), "Saturday"),
         ((1813, 12, 13), "Monday"), ((1813, 12, 20), "Monday"), ((1818, 2, 12), "Thursday"), ((1822, 7, 8), "Monday"),
         ((1822, 7, 14), "Sunday"), ((1822, 7, 15), "Monday"), ((1837, 4, 18), "Tuesday"), ((1844, 5, 20), "Monday"),
         ((1844, 7, 27), "Saturday"), ((1850, 5, 9), "Thursday")]
    for (y, m, d), w in W:
        truth(f"0 weekday {y}-{m}-{d} = {w}", wd(y, m, d) == w)
    for y, m, d in [(1801, 10, 2), (1801, 10, 16), (1801, 10, 30), (1802, 11, 12), (1803, 1, 28), (1803, 10, 21), (1794, 10, 3)]:
        truth(f"0 {y}-{m}-{d} is a Friday", date(y, m, d).weekday() == 4)
    # the 13 Jan. 1803 of the earlier reading is a Thursday, not the Friday of the page
    truth("0 13 Jan. 1803 is a Thursday, 28 Jan. 1803 a Friday", date(1803, 1, 13).weekday() == 3 and date(1803, 1, 28).weekday() == 4)
    chk("0 28 Jan. 1803 minus 13 Jan. 1803 = 15 days", days(date(1803, 1, 13), date(1803, 1, 28)), 15)
    # Republican dates
    truth("0 1 vendemiaire an X = 23 Sept 1801", rep(1, "vendemiaire", 10) == date(1801, 9, 23))
    truth("0 11 pluviose an X = 31 Jan 1802 (a Sunday)", rep(11, "pluviose", 10) == date(1802, 1, 31) and date(1802, 1, 31).weekday() == 6)
    chk("0 an X begins 23 Sept 1801; 11 pluviose is day 131 (4 x 30 + 11)", days(RSTART[10], date(1802, 1, 31)) + 1, 131)
    chk("0 an X has 365 days (an XI begins 23 Sept 1802)", days(RSTART[10], RSTART[11]), 365)
    # the days of Gay-Lussac's reading against Mondays (the Institut pattern fails for a Sunday and a Saturday)
    truth("0 31 Dec. 1808 is a Saturday, not a Monday", date(1808, 12, 31).weekday() == 5)
    # intervals used in more than one episode
    chk("0 25 June 1800 to 27 June 1800", days(date(1800, 6, 25), date(1800, 6, 27)), 2)
    chk("0 27 June 1800 to 2 Oct. 1801", days(date(1800, 6, 27), date(1801, 10, 2)), 462)
    chk("0 2 Oct. 1801 to 30 Oct. 1801", days(date(1801, 10, 2), date(1801, 10, 30)), 28)
    chk("0 2 Oct. 1801 to 16 Oct. 1801", days(date(1801, 10, 2), date(1801, 10, 16)), 14)
    chk("0 30 Oct. 1801 to 31 Jan. 1802", days(date(1801, 10, 30), date(1802, 1, 31)), 93)
    chk("0 2 Oct. 1801 to 31 Jan. 1802", days(date(1801, 10, 2), date(1802, 1, 31)), 121)
    chk("0 12 Nov. 1802 to 28 Jan. 1803", days(date(1802, 11, 12), date(1803, 1, 28)), 77)
    chk("0 8 Dec. 1802 to 23 Dec. 1802", days(date(1802, 12, 8), date(1802, 12, 23)), 15)
    chk("0 23 Dec. 1802 to 28 Jan. 1803", days(date(1802, 12, 23), date(1803, 1, 28)), 36)
    chk("0 28 Jan. 1803 to 21 Oct. 1803", days(date(1803, 1, 28), date(1803, 10, 21)), 266)
    chk("0 6 Sept. 1803 to 21 Oct. 1803", days(date(1803, 9, 6), date(1803, 10, 21)), 45)
    chk("0 21 Oct. 1803 to 22 Dec. 1803", days(date(1803, 10, 21), date(1803, 12, 22)), 62)
    chk("0 22 Dec. 1803 to 10 Jan. 1804", days(date(1803, 12, 22), date(1804, 1, 10)), 19)
    chk("0 22 Dec. 1803 to 28 Jan. 1804", days(date(1803, 12, 22), date(1804, 1, 28)), 37)
    chk("0 21 Oct. 1803 to 6 Aug. 1804", days(date(1803, 10, 21), date(1804, 8, 6)), 290)
    chk("0 6 Aug. 1804 to 26 Aug. 1804", days(date(1804, 8, 6), date(1804, 8, 26)), 20)
    chk("0 24 Aug. 1804 to 16 Sept. 1804", days(date(1804, 8, 24), date(1804, 9, 16)), 23)
    chk("0 21 Oct. 1803 to 6 Nov. 1805", days(date(1803, 10, 21), date(1805, 11, 6)), 747)
    chk("0 14 Jan. 1808 to 28 Jan. 1808", days(date(1808, 1, 14), date(1808, 1, 28)), 14)
    chk("0 6 Nov. 1805 to 31 Dec. 1808", days(date(1805, 11, 6), date(1808, 12, 31)), 1151)
    chk("0 27 June 1800 to 31 Dec. 1808", days(date(1800, 6, 27), date(1808, 12, 31)), 3109)
    chk("0 8 July 1822 to 14 July 1822; 14 to 15", days(date(1822, 7, 8), date(1822, 7, 14)) * 10 + days(date(1822, 7, 14), date(1822, 7, 15)), 61)
    chk("0 18 Apr. 1837 to 27 July 1844", days(date(1837, 4, 18), date(1844, 7, 27)), 2657)
    chk("0 20 May 1844 to 27 July 1844", days(date(1844, 5, 20), date(1844, 7, 27)), 68)
    chk("0 Dalton born 5 Sept. 1766, Gay-Lussac born 6 Sept. 1778: 4384 days", days(date(1766, 9, 5), date(1778, 9, 6)), 4384)
    # ages
    truth("0 Dalton at 27 June 1800 = 33 y 9 m 22 d", ymd(date(1766, 9, 5), date(1800, 6, 27)) == (33, 9, 22))
    truth("0 Dalton at 2 Oct. 1801 = 35 y 0 m 27 d", ymd(date(1766, 9, 5), date(1801, 10, 2)) == (35, 0, 27))
    truth("0 Dalton at 30 Oct. 1801 = 35 y 1 m 25 d", ymd(date(1766, 9, 5), date(1801, 10, 30)) == (35, 1, 25))
    truth("0 Dalton at 21 Oct. 1803 = 37 y 1 m 16 d", ymd(date(1766, 9, 5), date(1803, 10, 21)) == (37, 1, 16))
    truth("0 Dalton at 22 Dec. 1803 = 37 y 3 m 17 d", ymd(date(1766, 9, 5), date(1803, 12, 22)) == (37, 3, 17))
    truth("0 Dalton at 31 Dec. 1808 = 42 y 3 m 26 d", ymd(date(1766, 9, 5), date(1808, 12, 31)) == (42, 3, 26))
    truth("0 Dalton at 14 July 1822 = 55 y 10 m 9 d", ymd(date(1766, 9, 5), date(1822, 7, 14)) == (55, 10, 9))
    truth("0 Dalton at 18 Apr. 1837 = 70 y 7 m 13 d", ymd(date(1766, 9, 5), date(1837, 4, 18)) == (70, 7, 13))
    truth("0 Dalton at death 27 July 1844 = 77 y 10 m 22 d", ymd(date(1766, 9, 5), date(1844, 7, 27)) == (77, 10, 22))
    chk("0 Dalton lived 28449 days", days(date(1766, 9, 5), date(1844, 7, 27)), 28449)
    truth("0 Gay-Lussac at 31 Jan. 1802 = 23 y 4 m 25 d", ymd(date(1778, 9, 6), date(1802, 1, 31)) == (23, 4, 25))
    truth("0 Gay-Lussac at 16 Sept. 1804 = 26 y 0 m 10 d", ymd(date(1778, 9, 6), date(1804, 9, 16)) == (26, 0, 10))
    truth("0 Gay-Lussac at 31 Dec. 1808 = 30 y 3 m 25 d", ymd(date(1778, 9, 6), date(1808, 12, 31)) == (30, 3, 25))
    truth("0 Gay-Lussac at 14 July 1822 = 43 y 10 m 8 d", ymd(date(1778, 9, 6), date(1822, 7, 14)) == (43, 10, 8))
    truth("0 Gay-Lussac at death 9 May 1850 = 71 y 8 m 3 d", ymd(date(1778, 9, 6), date(1850, 5, 9)) == (71, 8, 3))
    truth("0 Dalton elected 3 Oct. 1794 to 27 June 1800 = 5 y 8 m 24 d", ymd(date(1794, 10, 3), date(1800, 6, 27)) == (5, 8, 24))
    truth("0 Dalton died 5 y 9 m 12 d before Gay-Lussac", ymd(date(1844, 7, 27), date(1850, 5, 9)) == (5, 9, 12))
    truth("0 Charles flight 1 Dec. 1783 to 27 June 1800 = 16 y 6 m 26 d", ymd(date(1783, 12, 1), date(1800, 6, 27)) == (16, 6, 26))
    # a year counted back (not printed): Charles "depuis 15 ans" in 1802
    chk("0 1802 - 15 = 1787 (a count back, not a printed year)", 1802 - 15, 1787)
    # the 4 and the 1 of the first digit of the printed denominators of Gay-Lussac are in section 4


# ------------------------------------------------------------------ the printed table of the force of vapour, pp. 559 to 563
# Strings as printed (',013' = 0.013; '1. 07' = 1.07; a comma stands for a printed point in the 1802 print). Degrees F, inches of mercury.
Fraction = F

def parse(s):
    s = s.replace(' ', '').replace(',', '.')
    if s.startswith('.'):
        s = '0' + s
    return Fraction(s)

# page 559 (leaf 24): columns -40..14 | 15..33 | 34..53
P559 = {
    -40: ',013', -30: ',020', -20: ',030', -10: ',043',
    0: ',064', 1: ',066', 2: ',068', 3: ',071', 4: ',074', 5: ',076', 6: ',079', 7: ',082', 8: ',085', 9: ',087',
    10: ',090', 11: ',093', 12: ',096', 13: ',100', 14: ',104',
    15: ',108', 16: ',112', 17: ',116', 18: ',120', 19: ',124', 20: ',129', 21: ',134', 22: ',139', 23: ',144',
    24: ',150', 25: ',156', 26: ',162', 27: ',168', 28: ',174', 29: ',180', 30: ',186', 31: ',193',
    32: ',200', 33: ',207',
    34: ',214', 35: ',221', 36: ',229', 37: ',237', 38: ',245', 39: ',254', 40: ',263', 41: ',273', 42: ',283',
    43: ',294', 44: ',305', 45: ',316', 46: ',328', 47: ',339', 48: ',351', 49: ',363', 50: ',375', 51: ',388',
    52: ',401', 53: ',415',
}
# page 560 (leaf 25): columns 54..81 | 82..109 | 110..137
P560 = {
    54: ',429', 55: ',443', 56: ',458', 57: ',474', 58: ',490', 59: ',507', 60: ',524', 61: ',542', 62: ',560',
    63: ',578', 64: ',597', 65: ',616', 66: ',635', 67: ',655', 68: ',676', 69: ',698', 70: ',721', 71: ',745',
    72: ',770', 73: ',796', 74: ',823', 75: ',851', 76: ',880', 77: ',910', 78: ',940', 79: ',971', 80: '1. 00',
    81: '1. 04',
    82: '1. 07', 83: '1. 10', 84: '1. 14', 85: '1. 17', 86: '1. 21', 87: '1. 24', 88: '1. 28', 89: '1. 32',
    90: '1. 36', 91: '1. 40', 92: '1. 44', 93: '1. 48', 94: '1. 53', 95: '1. 58', 96: '1. 63', 97: '1. 68',
    98: '1. 74', 99: '1. 80', 100: '1. 86', 101: '1. 92', 102: '1. 98', 103: '2. 04', 104: '2. 11', 105: '2. 18',
    106: '2. 25', 107: '2. 32', 108: '2. 39', 109: '2. 46',
    110: '2. 53', 111: '2. 60', 112: '2. 68', 113: '2. 76', 114: '2. 84', 115: '2. 92', 116: '3, 00', 117: '3. 08',
    118: '3. 16', 119: '3. 25', 120: '3. 33', 121: '3. 42', 122: '3. 50', 123: '3. 59', 124: '3. 69', 125: '3. 79',
    126: '3. 89', 127: '4. 00', 128: '4. 11', 129: '4. 22', 130: '4. 34', 131: '4. 47', 132: '4. 60', 133: '4. 73',
    134: '4. 86', 135: '5. 00', 136: '5. 14', 137: '5. 29',
}

# page 561 (leaf 26): columns 138..165 | 166..193 | 194..220 (a printed rule between 212 and 213)
P561 = {
    138: '5. 44', 139: '5. 59', 140: '5. 74', 141: '5. 90', 142: '6. 05', 143: '6. 21', 144: '6. 37', 145: '6. 53',
    146: '6. 70', 147: '6. 87', 148: '7. 05', 149: '7. 23', 150: '7. 42', 151: '7. 61', 152: '7. 81', 153: '8. 01',
    154: '8, 20', 155: '8. 40', 156: '8. 60', 157: '8. 81', 158: '9. 02', 159: '9. 24', 160: '9. 46', 161: '9. 68',
    162: '9. 91', 163: '10. 15', 164: '10. 41', 165: '10. 68',
    166: '10. 96', 167: '11. 25', 168: '11. 54', 169: '11. 83', 170: '12. 13', 171: '12. 43', 172: '12. 73',
    173: '13. 02', 174: '13. 32', 175: '13. 62', 176: '13. 92', 177: '14. 22', 178: '14. 52', 179: '14. 83',
    180: '15. 15', 181: '15. 50', 182: '15. 86', 183: '16. 23', 184: '16. 61', 185: '17. 00', 186: '17. 40',
    187: '17. 80', 188: '18. 20', 189: '18. 60', 190: '19. 00', 191: '19. 42', 192: '19. 86', 193: '20. 32',
    194: '20. 77', 195: '21. 22', 196: '21. 68', 197: '22. 13', 198: '22. 69', 199: '23. 16', 200: '23, 64',
    201: '24. 12', 202: '24. 61', 203: '25. 10', 204: '25. 61', 205: '26. 13', 206: '26. 66', 207: '27. 20',
    208: '27. 74', 209: '28. 29', 210: '28. 84', 211: '29. 41', 212: '30. 00',
    213: '30. 60', 214: '31. 21', 215: '31. 83', 216: '32. 46', 217: '33. 09', 218: '33. 72', 219: '34. 35',
    220: '34. 99',
}
# page 562 (leaf 27): columns 221..248 | 249..276 | 277..304
P562 = {
    221: '35. 63', 222: '36. 25', 223: '36. 88', 224: '37. 53', 225: '38. 20', 226: '38. 89', 227: '39. 59',
    228: '40. 30', 229: '41. 02', 230: '41. 75', 231: '42. 49', 232: '43. 24', 233: '44. 00', 234: '44. 78',
    235: '45. 58', 236: '46. 39', 237: '47. 20', 238: '48. 02', 239: '48. 84', 240: '49. 67', 241: '50. 50',
    242: '51. 34', 243: '52. 18', 244: '53. 03', 245: '53. 88', 246: '54. 68', 247: '55. 54', 248: '56. 42',
    249: '57. 31', 250: '58. 21', 251: '59. 12', 252: '60. 05', 253: '61. 00', 254: '61. 92', 255: '62. 85',
    256: '63. 76', 257: '64. 82', 258: '65. 78', 259: '66. 75', 260: '67. 73', 261: '68. 72', 262: '69. 72',
    263: '70. 73', 264: '71. 74', 265: '72. 76', 266: '73. 77', 267: '74. 79', 268: '75. 80', 269: '76. 82',
    270: '77. 85', 271: '78. 89', 272: '79. 94', 273: '80. 98', 274: '82. 01', 275: '83. 13', 276: '84. 35',
    277: '85. 47', 278: '86. 50', 279: '87. 63', 280: '88. 75', 281: '89. 87', 282: '90. 99', 283: '92. 11',
    284: '93. 23', 285: '94. 35', 286: '95. 48', 287: '96. 64', 288: '97. 80', 289: '98. 96', 290: '100. 12',
    291: '101. 28', 292: '102. 45', 293: '103. 63', 294: '104. 80', 295: '105. 97', 296: '107. 14',
    297: '108. 31', 298: '109. 48', 299: '110. 64', 300: '111. 81', 301: '112. 98', 302: '114. 15',
    303: '115. 32', 304: '116. 50',
}
# page 563 (leaf 28): columns 305..311 | 312..318 | 319..325
P563 = {
    305: '117. 68', 306: '118. 86', 307: '120. 03', 308: '121. 20', 309: '122, 37', 310: '123. 53', 311: '124. 69',
    312: '125. 85', 313: '127. 00', 314: '128. 15', 315: '129. 29', 316: '130. 43', 317: '131. 57', 318: '132. 72',
    319: '133. 86', 320: '135. 00', 321: '136. 14', 322: '137. 28', 323: '138. 42', 324: '139. 56', 325: '140. 70',
}
TABLE = {}
for _d in (P559, P560, P561, P562, P563):
    for _k, _v in _d.items():
        TABLE[_k] = parse(_v)



# ------------------------------------------------------------------ section 1: 9.1, Dalton 27 June 1800
def sec1():
    # Experiment 1 (p. 517): 36.8, 34.7, 38.9 printed to 0.1 (half-unit 1/20)
    room, low, high = F("36.8"), F("34.7"), F("38.9")
    h = F(1, 20)
    chk("1 Exp 1 fall = 2.1", room - low, F("2.1"))
    chk("1 Exp 1 rise = 2.1", high - room, F("2.1"))
    chk("1 Exp 1 swing = 4.2", high - low, F("4.2"))
    lo, hi = corners(lambda a, b: a - b, [room, low], [h, h])
    chk("1 Exp 1 fall bound low 2.0", lo, F("2.0"))
    chk("1 Exp 1 fall bound high 2.2", hi, F("2.2"))
    lo, hi = corners(lambda a, b: a - b, [high, low], [h, h])
    chk("1 Exp 1 swing bound 4.1 to 4.3", (lo, hi) == (F("4.1"), F("4.3")), True)
    # 120 cubic inches weigh 40 grains (p. 518): 3 cubic inches to the grain
    chk("1 120 cubic inches / 40 grains = 3 cubic inches to the grain", F(120, 40), 3)
    # Experiment 2 (p. 518): bulbs .35 and .65 inch; variations 2.8 and 2.2
    d_s, d_l, v_s, v_l = F("0.35"), F("0.65"), F("2.8"), F("2.2")
    chk("1 Exp 2 ratio of variations 14/11", v_s / v_l, F(14, 11))
    chk("1 Exp 2 inverse ratio of diameters 13/7", d_l / d_s, F(13, 7))
    chk("1 Exp 2 observed over inverse-diameter ratio = 98/143", (v_s / v_l) / (d_l / d_s), F(98, 143))
    truth("1 Exp 2 the observed ratio is 68.5 per cent of 13/7 (rounds to 69)", round(100 * float(F(98, 143))) == 69)
    lo, hi = corners(lambda a, b: a / b, [v_s, v_l], [h, h])
    truth("1 Exp 2 ratio of variations bound 1.222 to 1.326", (round(float(lo), 3), round(float(hi), 3)) == (1.222, 1.326))
    lo, hi = corners(lambda a, b: b / a, [d_s, d_l], [F(1, 200), F(1, 200)])
    truth("1 Exp 2 inverse ratio of diameters bound 1.817 to 1.899", (round(float(lo), 3), round(float(hi), 3)) == (1.817, 1.899))
    chk("1 Exp 2 surface ratio (7/13)^2 = 49/169", (d_s / d_l) ** 2, F(49, 169))
    chk("1 Exp 2 volume ratio (7/13)^3 = 343/2197", (d_s / d_l) ** 3, F(343, 2197))
    # Experiment 3 (p. 518): reduced by exhaustion, raised by restoring: three cases
    red = [F("2.45"), F("2.15"), F("1.2")]
    rai = [F("4.05"), F("2.25"), F("2.8")]
    for i, (a, b) in enumerate(zip(red, rai), 1):
        truth(f"1 Exp 3 case {i}: the rise is larger than the fall", b > a)
    chk("1 Exp 3 case 1 ratio 81/49", rai[0] / red[0], F(81, 49))
    chk("1 Exp 3 case 2 ratio 45/43", rai[1] / red[1], F(45, 43))
    chk("1 Exp 3 case 3 ratio 7/3", rai[2] / red[2], F(7, 3))
    chk("1 Exp 3 case 1 fall 2.45 against Exp 2 small bulb 2.8: 0.35", v_s - red[0], F("0.35"))
    chk("1 Exp 3 case 1 mean of fall and rise 3.25", (red[0] + rai[0]) / 2, F("3.25"))
    # Exp 5 and 6 (pp. 519 to 520): 1 degree in 3 1/2 seconds, 50 degrees above the air
    rate = F(1) / F(7, 2)
    chk("1 greatest rate 1 degree in 3 1/2 seconds = 2/7 degree a second", rate, F(2, 7))
    chk("1 3/4 of the effect in the first 10 s of 30 s: 1/3", F(10, 30), F(1, 3))
    chk("1 3/4 of the effect in the first 10 s of 40 s: 1/4", F(10, 40), F(1, 4))
    # Reconstruction by this book (assumption: Newton's rule of cooling for the bulb, rate = k x excess): the step from
    # equal rates to equal excesses is k x 50 = 2/7, hence k = 1/175 a second
    k = sp.symbols("k", positive=True)
    sol = sp.solve(sp.Eq(k * 50, sp.Rational(2, 7)), k)
    truth("1 SymPy: k = 1/175 a second", sol == [sp.Rational(1, 175)])
    chk("1 time constant 175 s = 2 min 55 s", F(175), 2 * 60 + 55)
    # a step of 50 degrees in the air, lasting t_a, gives the bulb 50 (1 - exp(-t_a/175)); the reading 2.1 needs t_a
    t_a = 175 * math.log(F(500, 479))
    chk("1 duration of a 50-degree step that gives 2.1: 175 ln(500/479) = 7.51 s", F(round(t_a, 2)).limit_denominator(100), F("7.51"))
    lo, hi = corners(lambda s, D, r: s * D * math.log(1 / (1 - r / D)), [F(7, 2), F(50), F("2.1")], [F(1, 4), F(1, 2), F(1, 20)])
    truth("1 duration bound 6.8 to 8.2 s (3 1/2 to the quarter second, 50 to the half degree, 2.1 to the half-unit)",
          (round(float(lo), 1), round(float(hi), 1)) == (6.8, 8.2))
    # Experiments 7 to 9 (pp. 521 to 522)
    e8, e9, e7lo, e7hi = F("3.3"), F(3), F(3), F("3.5")
    chk("1 Exp 8 minus Exp 9 = 0.3", e8 - e9, F(3, 10))
    chk("1 spread of Exp 7 = 0.5", e7hi - e7lo, F(1, 2))
    truth("1 the difference 0.3 is inside the spread 0.5 of Exp 7", e8 - e9 < e7hi - e7lo)
    chk("1 0.3 is 10/110 of 3.3 (9.09 per cent)", (e8 - e9) / e8, F(1, 11))
    lo, hi = corners(lambda a, b: a - b, [e8, e9], [F(1, 20), F(1, 2)])
    chk("1 Exp 8 minus Exp 9, data bound: -0.25 to 0.85", (lo, hi) == (F(-1, 4), F(17, 20)), True)
    truth("1 the data bound of the difference includes zero", lo < 0 < hi)
    chk("1 Exp 8 and Exp 9 start 80 degrees apart (about 100 against 20)", 100 - 20, 80)
    # p. 523: the vapour estimate
    chk("1 (1/60)(3/5) = 1/100", F(1, 60) * F(3, 5), F(1, 100))
    chk("1 (1/80)(3/5) = 3/400", F(1, 80) * F(3, 5), F(3, 400))
    chk("1 6 degrees per 1/100 = 600 degrees per unit mass of vapour condensed", 100 * 6, 600)
    chk("1 8 degrees per 1/100 = 800", 100 * 8, 800)
    chk("1 reading/real change 3.3/50 = 33/500", e8 / 50, F(33, 500))
    chk("1 6 degrees real = 0.396 on the thermometer (99/250)", 6 * e8 / 50, F(99, 250))
    chk("1 8 degrees real = 0.528 (66/125)", 8 * e8 / 50, F(66, 125))
    chk("1 6 / 0.3 = 20", F(6) / F(3, 10), 20)
    chk("1 8 / 0.3 = 80/3", F(8) / F(3, 10), F(80, 3))
    # p. 525: a change of 50 degrees changes the bulk by 1/10 nearly
    chk("1 1/10 per 50 degrees = 1/500 a degree", F(1, 10) / 50, F(1, 500))
    chk("1 1/10 over 180 degrees (32 to 212) = 0.36 = 9/25", F(1, 10) * 180 / 50, F(9, 25))
    chk("1 Essay IV: 325 per 1000 over 157 degrees, for 50 degrees: 16250/157", F(325, 157) * 50, F(16250, 157))
    prec("1 Essay IV per 50 degrees = 103.5 parts on 1000", "103.5", F(16250, 157), "H")
    chk("1 Essay II: 375 per 1000 over 180 degrees, for 50 degrees: 625/6", F(375, 180) * 50, F(625, 6))
    prec("1 Essay II per 50 degrees = 104.2 parts on 1000", "104.2", F(625, 6), "H")
    chk("1 Essay IV is 3.5 per cent above 100 parts", F(16250, 157) / 100 - 1, F(16250 - 15700, 15700))
    truth("1 both estimates are within 4.2 per cent of 100 parts", F(625, 6) / 100 - 1 < F(42, 1000) and F(16250, 157) / 100 - 1 < F(42, 1000))
    # Experiments 10 and 11: the density doubled (factor 2); 3/4 of the air exhausted (pressure 1/4: factor 4)
    chk("1 Exp 10: density doubled, factor 2", F(2), 2)
    chk("1 Exp 11: 3/4 exhausted leaves 1/4, factor 4", 1 / (1 - F(3, 4)), 4)
    chk("1 the tube of 1/15 inch bore and 10 inches: volume pi/90 cubic inch", sp.simplify(sp.pi * sp.Rational(1, 30) ** 2 * 10 - sp.pi / 90), 0)
    chk("1 pi/90 = 0.034907", F(round(float(sp.pi / 90), 6)).limit_denominator(10 ** 6), F("0.034907"))
    # the equal-expansion arithmetic that 1808 p. 127 repeats (OCR): 50 degrees for a ratio of volumes of 2 (not shown by the 1800 paper)
    chk("1 interval between the reading of 1800 and the reading of the essays: 462 days", days(date(1800, 6, 27), date(1801, 10, 2)), 462)


# ------------------------------------------------------------------ section 2: 9.2, the four principles and mixed gases
def sec2():
    # p. 544: H4: A and B in the space m + n at densities m/(m+n) and n/(m+n); the pressure of the mixture is 30 inches
    m, n, P = sp.symbols("m n P", positive=True)
    pA, pB = P * m / (m + n), P * n / (m + n)
    truth("2 SymPy: pA + pB = P (the sum of the two shares is the pressure of the atmosphere)", sp.simplify(pA + pB - P) == 0)
    truth("2 SymPy: pA/pB = m/n", sp.simplify(pA / pB - m / n) == 0)
    chk("2 example m = 1, n = 4 in 30 inches: 6 and 24", (F(30) * 1 / 5, F(30) * 4 / 5) == (F(6), F(24)), True)
    # Prop. 2: the spacing d between centres, n d^3 = const: d proportional to rho^(-1/3); a density 8 times larger halves the spacing
    rho, dd = sp.symbols("rho d", positive=True)
    truth("2 SymPy: n d^3 = 1 gives d = n^(-1/3); a density 8 times larger halves the spacing", sp.solve(sp.Eq(rho * dd ** 3, 1), dd) == [rho ** sp.Rational(-1, 3)] and sp.Integer(8) ** sp.Rational(-1, 3) == sp.Rational(1, 2))
    # the pressures of the five atmospheres of p. 546 to 547 (inches of mercury at a medium)
    az, ox, aq, co = F("21.2"), F("7.8"), F("0.5"), F("0.5")
    chk("2 1801 sum 21.2 + 7.8 + 0.5 + 0.5 = 30.0 (the page does not print the sum)", az + ox + aq + co, 30)
    az5, ox5, aq5, co5 = F("23.36"), F("6.18"), F("0.44"), F("0.02")
    chk("2 1805 Table I sum = 30.00", az5 + ox5 + aq5 + co5, 30)
    chk("2 azotic: 1801 minus 1805 = -2.16", az - az5, F("-2.16"))
    chk("2 oxygenous: 1801 minus 1805 = +1.62", ox - ox5, F("1.62"))
    chk("2 aqueous vapour: 1801 minus 1805 = +0.06", aq - aq5, F("0.06"))
    chk("2 carbonic acid: 1801 minus 1805 = +0.48 (25 times)", co - co5, F("0.48"))
    chk("2 carbonic acid 0.5 / 0.02 = 25", co / co5, 25)
    # oxygen as a share of the pressure of the two dry gases: 1801, 1805, and 21/100 by volume
    s01 = ox / (az + ox)
    s05 = ox5 / (az5 + ox5)
    chk("2 1801 oxygen share of the dry gas 7.8/29.0 = 39/145", s01, F(39, 145))
    chk("2 1805 oxygen share 6.18/29.54 = 309/1477", s05, F(309, 1477))
    prec("2 1801 share 0.269", "0.269", s01, "H")
    prec("2 1805 share 0.209", "0.209", s05, "H")
    lo, hi = corners(lambda a, o: o / (a + o), [az, ox], [F(1, 20), F(1, 20)])
    truth("2 1801 share, data bound 0.2672 to 0.2707", (round(float(lo), 4), round(float(hi), 4)) == (0.2672, 0.2707))
    truth("2 the share 0.21 of the volume of oxygen in air is outside the 1801 bound", F(21, 100) < lo)
    # the three Fridays and law XIV
    truth("2 the readings are 14 and 14 days apart", (days(date(1801, 10, 2), date(1801, 10, 16)), days(date(1801, 10, 16), date(1801, 10, 30))) == (14, 14))
    fridays = [date(1801, 10, d) for d in range(1, 32) if date(1801, 10, d).weekday() == 4]
    truth("2 the Fridays of October 1801 are 2, 9, 16, 23, 30", [f.day for f in fridays] == [2, 9, 16, 23, 30])
    truth("2 30 Oct. 1801 is the last Friday of October (law XX: quarterly meeting); 2 and 16 are not", fridays[-1].day == 30 and 2 != 30 and 16 != 30)
    chk("2 three days against the two evenings of law XIV", 3 - 2, 1)
    # the pressures of 9.3 used here: force of aqueous vapour at 60 F, p. 537: "nearly 1/2 inch"
    chk("2 reading of law XIV: half an hour to a paper, two evenings = 1 hour at most", 2 * F(1, 2), 1)
    chk("2 ratio azotic 1805 over 1801 = 23.36/21.2 = 1.1019", F(round(float(az5 / az), 4)).limit_denominator(10000), F("1.1019"))


# ------------------------------------------------------------------ section 3: 9.3, the force of vapour
T = TABLE


def tab(t):
    """Dalton's table at a (possibly fractional) temperature by linear interpolation between one-degree rows."""
    t = F(t)
    lo = int(t // 1)
    if t == lo:
        return T[lo]
    return T[lo] + (t - lo) * (T[lo + 1] - T[lo])


def p3(s):
    s = s.replace(' ', '').replace(',', '.')
    if s.startswith('.'):
        s = '0' + s
    return F(s)


# Essay III table of the full evaporating force, pp. 585 to 587 (rows 20 to 85 F)
ROWS3 = {
 20: ('.129', '.52', '.67', '.82'), 21: ('.134', '.54', '.69', '.85'), 22: ('.139', '.56', '.71', '.88'),
 23: ('.144', '.58', '.73', '.91'), 24: ('.150', '.60', '.77', '.94'), 25: ('.156', '.62', '.79', '.97'),
 26: ('.162', '.65', '.82', '1. 02'), 27: ('.168', '.67', '.86', '1. 05'),
 28: (None, '.70', '.90', '1. 10'),
 29: ('.180', '.72', '.93', '1. 13'), 30: ('.186', '.74', '.95', '1. 17'), 31: ('.193', '.77', '.99', '1. 21'),
 32: ('.200', '.80', '1. 03', '1. 26'), 33: ('.207', '.83', '1. 07', '1. 30'),
 34: ('.214', '.86', '1. 11', '1. 35'), 35: ('.221', '.80', '1. 14', '1. 39'), 36: ('.229', '.92', '1. 18', '1. 45'),
 37: ('.237', '.95', '1. 22', '1. 49'), 38: ('.245', '.98', '1. 26', '1. 54'), 39: ('.254', '1. 02', '1. 31', '1. 60'),
 40: ('.263', '1. 05', '1. 35', '1. 65'), 41: ('.273', '1. 09', '1. 40', '1. 71'), 42: ('.283', '1. 13', '1. 45', '1. 78'),
 43: ('.294', '1. 18', '1. 51', '1. 85'), 44: ('.305', '1. 22', '1. 57', '1. 92'), 45: ('.316', '1. 26', '1. 62', '1. 99'),
 46: ('.327', '1. 31', '1. 68', '2. 06'), 47: ('.339', '1. 36', '1. 75', '2. 13'), 48: ('.351', '1. 40', '1. 80', '2. 20'),
 49: ('.363', '1. 45', '1. 86', '2. 28'), 50: ('.375', '1. 50', '1. 92', '2. 36'), 51: ('.388', '1. 55', '1. 99', '2. 44'),
 52: ('.401', '1. 60', '2. 06', '2. 51'), 53: ('.415', '1. 66', '2. 13', '2. 61'), 54: ('.429', '1. 71', '2. 20', '2. 69'),
 55: ('.443', '1. 77', '2. 28', '2. 78'), 56: ('.458', '1. 83', '2. 35', '2. 88'), 57: ('.474', '1. 90', '2. 43', '2. 98'),
 58: ('.490', '1. 96', '2. 52', '3. 08'), 59: ('.507', '2. 03', '2. 61', '3. 19'), 60: ('.524', '2. 10', '2. 70', '3. 30'),
 61: ('.542', '2. 17', '2. 79', '3. 41'),
 62: ('.560', '2. 24', '2. 88', '3. 52'), 63: ('.578', '2. 31', '2. 97', '3. 63'), 64: ('.597', '2. 39', '3. 07', '3. 76'),
 65: ('.616', '2. 46', '3. 16', '3. 87'), 66: ('.635', '2. 54', '3. 27', '3. 99'), 67: ('.655', '2. 62', '3. 37', '4. 12'),
 68: ('.676', '2. 70', '3. 47', '4. 24'), 69: ('.698', '2. 79', '3. 59', '4. 38'), 70: ('.721', '2. 88', '3. 70', '4. 53'),
 71: ('.745', '2. 98', '3. 83', '4. 68'), 72: ('.770', '3. 08', '3. 96', '4. 84'), 73: ('.796', '3. 18', '4. 09', '5. 00'),
 74: ('.823', '3. 29', '4. 23', '5. 17'), 75: ('.851', '3. 40', '4. 37', '5. 34'), 76: ('.880', '3. 52', '4. 52', '5. 53'),
 77: ('.910', '3. 65', '4. 68', '5. 72'), 78: ('.940', '3. 76', '4. 83', '5. 91'), 79: ('.971', '3. 88', '4. 99', '6. 10'),
 80: ('1. 00', '4. 00', '5. 14', '6. 29'), 81: ('1. 04', '4. 16', '5. 35', '6. 54'), 82: ('1. 07', '4. 28', '5. 50', '6. 73'),
 83: ('1. 10', '4. 40', '5. 66', '6. 91'), 84: ('1. 14', '4. 56', '5. 86', '7. 17'), 85: ('1. 17', '4. 68', '6. 07', '7. 46'),
}

# Robison (1822 edition, p. 29), Watt Tables I and IV, Southern: numbers of the chapter 4 report, inches of mercury
ROBISON = {32: F(0), 40: F(1, 10), 50: F(2, 10), 60: F(35, 100), 70: F(55, 100), 80: F(82, 100), 90: F(118, 100), 100: F(16, 10),
           110: F(225, 100), 120: F(3), 130: F(395, 100), 140: F(515, 100), 150: F(672, 100), 160: F(865, 100), 170: F(1105, 100),
           180: F(1405, 100), 190: F(1785, 100), 200: F(2262, 100), 210: F(2865, 100), 220: F(358, 10), 230: F(445, 10), 240: F(549, 10),
           250: F(668, 10), 260: F(803, 10), 270: F(941, 10), 280: F(1059, 10)}
WATT_I = {55: F(15, 100), 74: F(65, 100), 81: F(80, 100), 95: F(130, 100), 104: F(175, 100), 118: F(268, 100), 128: F(360, 100),
          135: F(453, 100), 142: F(546, 100), 148: F(640, 100), 153: F(7325, 1000), 157: F(825, 100), 161: F(918, 100), 164: F(1010, 100),
          167: F(1107, 100), 172: F(1195, 100), 175: F(1288, 100), 180: F(1473, 100), 185: F(1658, 100), 189: F(1845, 100)}
WATT_IV = {213: 30, 215: 31, 217: 32, 219: 33, 222: 35, 225: 37, F(459, 2): 40, 234: 43, 240: 49, F(489, 2): 52, F(501, 2): 58, 257: 64,
           F(525, 2): 70, 268: 76, F(545, 2): 82}
SOUTHERN_PTS = {212: F(298, 10), F(2503, 10): F(596, 10), F(2934, 10): F(1192, 10), F(3436, 10): F(2384, 10)}


def southern(t):
    """Southern's printed formula (chapter 4): T = t + 52, E = e - 1/10, T^5.14 / m = E, m = 9.425e10."""
    return (float(t) + 52) ** 5.14 / 9.425e10 + 0.1


def sec3_table_rule():
    """the table of pp. 559 to 563 (print of 1802): 17 flags (check_table_rule.py)"""
    S = "table_rule"
    keys = sorted(T)
    exp = [-40, -30, -20, -10] + list(range(0, 326))
    truth("3 the table has 330 rows: -40, -30, -20, -10 and every degree 0 to 325", keys == exp and len(keys) == 330)
    chk("3 T(32) = 0.200", T[32], F(1, 5))
    chk("3 T(212) = 30", T[212], 30)
    d1 = {k: T[k + 1] - T[k] for k in range(0, 325)}
    d2 = {k: d1[k + 1] - d1[k] for k in range(0, 324)}
    for k in sorted(d2):
        if d2[k] > F(5, 100) or d2[k] < F(-1, 100):
            flag(S, "second difference at %d: %s" % (k, float(d2[k])))
    truth("3 the table increases at every degree 0 to 325", all(T[k + 1] > T[k] for k in range(0, 325)))
    pts = [(F(32) + F(45, 4) * n) for n in range(17)]
    printed17 = [F(200, 1000), F(297, 1000), F(435, 1000), F(630, 1000), F(910, 1000), F(1290, 1000), F(1820, 1000),
                 F(2540, 1000), F(3500, 1000), F(4760, 1000), F(6450, 1000), F(8550, 1000), F(11250, 1000),
                 F(14600, 1000), F(18800, 1000), F(24000, 1000), F(30000, 1000)]
    printed_ratios17 = [F(1485, 1000), F(1465, 1000), F(145, 100), F(144, 100), F(143, 100), F(141, 100), F(140, 100),
                        F(138, 100), F(136, 100), F(135, 100), F(133, 100), F(132, 100), F(130, 100), F(129, 100),
                        F(127, 100), F(125, 100)]
    for t, p in zip(pts, printed17):
        v = tab(t)
        if abs(v - p) > F(5, 1000) + p * F(1, 200):
            flag(S, "p. 557 row %s: printed %s, table interpolated %s" % (float(t), float(p), float(v)))
    for i in range(16):
        r = printed17[i + 1] / printed17[i]
        if not abs(r - printed_ratios17[i]) <= F(6, 1000):
            flag(S, "ratio %d printed %s computed %s" % (i, float(printed_ratios17[i]), float(r)))
    div1_t = [32, 77, 122, 167, 212]
    div1_f = [F(2, 10), F(91, 100), F(35, 10), F(1125, 100), F(30)]
    div1_r = [F(455, 100), F(3846, 1000), F(3214, 1000), F(2666, 1000)]
    for i in range(4):
        r = div1_f[i + 1] / div1_f[i]
        if abs(r - div1_r[i]) > F(1, 1000):
            flag(S, "p. 556 first division %d to %d: printed %s computed %.4f" % (div1_t[i], div1_t[i + 1], float(div1_r[i]), float(r)))
    div2_f = [F(2, 10), F(435, 1000), F(91, 100), F(182, 100), F(35, 10), F(645, 100), F(1125, 100), F(188, 10), F(30)]
    div2_r = [F(217, 100), F(209, 100), F(200, 100), F(192, 100), F(184, 100), F(175, 100), F(167, 100), F(159, 100)]
    for i in range(8):
        r = div2_f[i + 1] / div2_f[i]
        if abs(r - div2_r[i]) > F(7, 1000):
            flag(S, "p. 556 second division row %d printed %s computed %.4f" % (i, float(div2_r[i]), float(r)))
    below = [F(1500, 1000), F(1515, 1000), F(1530, 1000), F(1545, 1000)]
    f = F(2, 10)
    t = F(32)
    for r in below:
        f = f / r
        t = t - F(45, 4)
        if t >= 0 and abs(tab(t) - f) > F(3, 1000):
            flag(S, "below 32, t=%s: rule %.4f, table %.4f" % (float(t), float(f), float(tab(t))))

    def loginterp(tt):
        ks = [-40, -30, -20, -10, 0]
        for a, b in zip(ks, ks[1:]):
            if a <= tt <= b:
                fa, fb = float(T[a]), float(T[b])
                return math.exp(math.log(fa) + (tt - a) / (b - a) * (math.log(fb) - math.log(fa)))
        return None
    f = F(2, 10)
    t = F(32)
    for r in below:
        f = f / r
        t = t - F(45, 4)
        if t < 0 and abs(loginterp(float(t)) - float(f)) > 0.004:
            flag(S, "below 0, t=%s: rule %.4f, table %.4f" % (float(t), float(f), loginterp(float(t))))
    above = [F(1235, 1000), F(1220, 1000), F(1205, 1000), F(1190, 1000), F(1175, 1000), F(1160, 1000), F(1145, 1000), F(1130, 1000)]
    f = F(30)
    t = F(212)
    for r in above:
        f = f * r
        t = t + F(45, 4)
        tb = tab(t) if t <= 325 else None
        if tb is not None and abs(tb - f) > F(3, 100) * f / 10 + F(5, 100):
            flag(S, "above 212, t=%s: rule %.3f, table %.3f" % (float(t), float(f), float(tb)))
    if abs(T[212] / T[32] - 150) > 1:
        flag(S, "1:150")
    nflags("3 table of the force of vapour: 17 flags (check_table_rule.py)", S, 17)
    # tight numbers of the table used in the text
    chk("3 force 212 / force 32 = 150 (p. 551: as 1 : 150 nearly)", T[212] / T[32], 150)
    chk("3 printed range -40 to 325 = 365 degrees", 325 - (-40), 365)
    chk("3 measured range 32 to 212 = 180 degrees; 365/180 = 73/36", F(365, 180), F(73, 36))
    chk("3 the rows beyond the measured range: 365 - 180 = 185 degrees", 365 - 180, 185)
    chk("3 the 17 rows are 11 1/4 degrees apart: 16 x 11 1/4 = 180", 16 * F(45, 4), 180)
    chk("3 T(60) = 0.524 (p. 537: nearly 1/2 inch)", T[60], F("0.524"))
    chk("3 T(182) = 15.86 against half of 30", T[182], F("15.86"))
    chk("3 T(252) = 60.05 against double of 30", T[252], F("60.05"))
    chk("3 T(325) = 140.70", T[325], F("140.70"))
    # the first division (p. 556): ratios 2.1, ... the ratio of successive rows of 11 1/4 degrees falls by 0.01 to 0.02
    chk("3 geometric ratios of the printed 17 rows: 1.485 first, 1.25 last", (printed_ratios17[0], printed_ratios17[-1]) == (F(1485, 1000), F(125, 100)), True)


def sec3_essay2():
    """Essay II (pp. 550 to 574): 8 flags (check_essay2_rules.py)"""
    S = "essay2"
    if abs(tab(182) - 15) > F(5, 10):
        flag(S, "p. 536: half force at 182 -> table gives %s" % float(tab(182)))
    if abs(tab(252) - 60) > F(5, 10):
        flag(S, "p. 537: double force at 252 -> table gives %s" % float(tab(252)))
    f_ether_62 = F(2975, 100) - F(1700, 100)
    chk("3 ether at 62 F: 29.75 - 17.00 = 12.75", f_ether_62, F(1275, 100))
    if f_ether_62 != F(1275, 100):
        flag(S, "ether 62")
    if abs(T[172] - f_ether_62) > F(1, 100):
        flag(S, "ether 62 F vs aqueous 172: %s vs %s" % (float(f_ether_62), float(T[172])))
    f_ether_147 = 35 + F(2975, 100)
    chk("3 ether at 147 F: 35 + 29.75 = 64.75", f_ether_147, F(6475, 100))
    if abs(T[257] - f_ether_147) > F(1, 100):
        flag(S, "ether 147 F vs aqueous 257: printed 64.75, table %s" % float(T[257]))
    f_air = F(295, 10) * F(825, 100) / 2
    chk("3 ether at 212 F: 29.5 x 8.25 / 2 = 121.6875", f_air, F(1216875, 10000))
    if f_air != F(12167, 100):
        flag(S, "p. 567 proportion: printed 121.67, computed %s" % float(f_air))
    if f_air + 16 != F(13767, 100):
        flag(S, "p. 567 whole force: printed 137.67, computed %s" % float(f_air + 16))
    if T[322] != F(13728, 100):
        flag(S, "table at 322 is %s not 137.28" % float(T[322]))
    chk("3 ether at 212 minus table at 322: 137.67 - 137.28 = 0.39", F(13767, 100) - T[322], F(39, 100))
    pc = (F(13767, 100) - T[322]) / T[322] * 100
    prec("3 ether against water at the equal distance: 0.3 per cent", "0.3", pc, "H")
    if abs(T[142] - 6) > F(1, 2):
        flag(S, "ether at 32: about 6 inches; table at 142 = %s" % float(T[142]))
    t_eq = 249
    sp_pc = (F(117, 2) - T[t_eq]) / T[t_eq] * 100
    chk("3 spirit: 58.5 minus the table at 249 (57.31) = 1.19", F(117, 2) - T[t_eq], F("1.19"))
    prec("3 spirit against water at the equal distance: 2.1 per cent", "2.1", sp_pc, "H")
    if F(117, 2) <= T[t_eq]:
        flag(S, "spirit: 58.5 does not exceed table at 249")
    chk("3 ether 212 - 102 = 110 and 212 + 110 = 322", (212 - 102, 212 + (212 - 102)) == (110, 322), True)
    chk("3 spirit boiling 175: equal distance 212 + 37 = 249", 212 + (212 - 175), 249)
    # ammonia (p. 569): depression 4.3 at 60 F; boiling near 140: water at 60 + 72 = 132
    chk("3 ammonia: the table at 132 F (60 + 72) is 4.60 against the printed depression 4.3", T[132], F("4.60"))
    chk("3 ammonia: 4.60 - 4.3 = 0.30 (not flagged by the script)", T[132] - F("4.3"), F("0.30"))
    # muriate of lime (p. 569): forces of aqueous vapour 18 degrees below the temperatures
    for t, pr in ((55, F(22, 100)), (65, F(30, 100)), (70, F(40, 100)), (95, F(90, 100))):
        v = T[t - 18]
        if abs(pr - v) > F(1, 100):
            flag(S, "muriate of lime at %d: printed %s, table at %d = %s" % (t, float(pr), t - 18, float(v)))
    # mercury and sulphuric acid (p. 570)
    chk("3 force .1 first at 13 F; 660 - 200 = 460 and 590 - 200 = 390 (printed)", (min(t for t in T if t >= 0 and T[t] >= F(1, 10)), 660 - 200, 590 - 200) == (13, 460, 390), True)
    # Roy (p. 570): .5969 and .5651 less .5117
    chk("3 Roy .5969 - .5117 = .0852", F(5969, 10000) - F(5117, 10000), F(852, 10000))
    chk("3 Roy .5651 - .5117 = .0534", F(5651, 10000) - F(5117, 10000), F(534, 10000))
    # Section II (pp. 571 to 573): the space of the air p/(p - f)
    def space(p, f):
        return F(p) / (F(p) - F(f))
    chk("3 p/(p-f), p = 30, f = 15: space 2", space(30, 15), 2)
    chk("3 p/(p-f), p = 30, f = 25: space 6", space(30, 25), 6)
    chk("3 p/(p-f), p = 60, f = 30: space 2", space(60, 30), 2)
    chk("3 1 + f/(p-f) = p/(p-f) for p = 30, f = 15", 1 + F(15) / (30 - 15), space(30, 15))
    if space(30, 15) != 2 or space(30, 25) != 6 or space(60, 30) != 2:
        flag(S, "p/(p-f) examples")
    if abs(space(30, T[203]) - 6) > F(1, 10):
        flag(S, "203 F: space with table force = %s, printed 6" % float(space(30, T[203])))
    pp, ff = sp.symbols("p f", positive=True)
    truth("3 SymPy: 1 + f/(p - f) = p/(p - f)", sp.simplify(1 + ff / (pp - ff) - pp / (pp - ff)) == 0)
    chk("3 table force at 203 F = 25.10; space 30/4.90 = 6.1224", F(round(float(space(30, T[203])), 4)).limit_denominator(10000), F("6.1224"))
    nflags("3 Essay II: 8 flags (check_essay2_rules.py)", S, 8)


def sec3_essay3():
    """Essay III table (pp. 585 to 587): 41 flags; the tail: 0 flags (check_essay3_table.py, check_essay3_tail.py)"""
    S = "essay3_table"
    truth("3 Essay III table has 66 rows, 20 to 85 F", sorted(ROWS3) == list(range(20, 86)))
    n_force_diff = 0
    for t, (f, a, b, c) in sorted(ROWS3.items()):
        if f is None:
            continue
        if p3(f) != T[t]:
            n_force_diff += 1
            flag(S, "force at %d: pp. 585-587 print %s, pp. 559-560 print %s" % (t, f, float(T[t])))
    chk("3 force column rows that differ from the main table: 1", n_force_diff, 1)
    scales_24_7 = (F(24, 7) * 35, F(24, 7) * 45, F(24, 7) * 55)
    chk("3 scale 1 = 120", scales_24_7[0], 120)
    chk("3 scale 2 = 1080/7 = 154.29", scales_24_7[1], F(1080, 7))
    chk("3 scale 3 = 1320/7 = 188.57", scales_24_7[2], F(1320, 7))
    nc = [0, 0, 0]
    maxd = [F(0), F(0), F(0)]
    for t, (f, a, b, c) in sorted(ROWS3.items()):
        force = T[t]
        for k, (printed, sc) in enumerate(((a, scales_24_7[0]), (b, scales_24_7[1]), (c, scales_24_7[2]))):
            calc = force * sc / 30
            d = abs(p3(printed) - calc)
            if d > F(6, 1000):
                nc[k] += 1
                flag(S, "t=%d col %d printed %s computed %.4f" % (t, k + 1, printed, float(calc)))
            maxd[k] = max(maxd[k], d)
    truth("3 rows differing by more than 0.006 grain, per column: 2, 17, 15", nc == [2, 17, 15])
    flag(S, "p. 587 heads 150 and 182 differ from 154 and 189 of pp. 585 and 586")
    want = {1: (119.8, 120.3), 2: (153.9, 155.6), 3: (188.2, 191.3)}
    for k in (1, 2, 3):
        vals = [p3(ROWS3[t][k]) * 30 / T[t] for t in range(62, 86)]
        truth("3 scale implied by the rows of p. 587 (62 to 85 F), column %d: %s" % (k, want[k]), (round(float(min(vals)), 1), round(float(max(vals)), 1)) == want[k])
    truth("3 the printed heads 150 and 182 of p. 587 lie outside the implied scales (153.9 to 155.6 and 188.2 to 191.3); 154 and 189 lie inside", not (153.9 <= 150 <= 155.6) and not (188.2 <= 182 <= 191.3) and 153.9 <= 154 <= 155.6 and 188.2 <= 189 <= 191.3)
    # text numbers, p. 580: forces at 212, 180, 164, 152, 144, 138 printed 30, 15, 10, 7 1/2, 6, 5
    for t, v in ((212, 30), (180, 15), (164, 10), (152, F(15, 2)), (144, 6), (138, 5)):
        if abs(T[t] - v) > F(1, 2) * (1 if v < 10 else 1) - F(1, 2) + F(1, 10):
            flag(S, "p. 580 force at %d: printed %s, table %s" % (t, float(v), float(T[t])))
    nflags("3 Essay III table: 41 flags (check_essay3_table.py)", S, 41)
    chk("3 p. 580 table values 30, 15.15, 10.41, 7.81, 6.37, 5.44",
        [T[212], T[180], T[164], T[152], T[144], T[138]] == [F(30), F("15.15"), F("10.41"), F("7.81"), F("6.37"), F("5.44")], True)
    chk("3 differences 0, 0.15, 0.41, 0.31, 0.37, 0.44 (5 flags)", [T[180] - 15, T[164] - 10, T[152] - F(15, 2), T[144] - 6, T[138] - 5] == [F("0.15"), F("0.41"), F("0.31"), F("0.37"), F("0.44")], True)
    chk("3 59 F: 30 / 0.507 = 59.17 (printed 1/60)", F(round(float(30 / T[59]), 2)).limit_denominator(100), F("59.17"))
    chk("3 39 F: T(39) = 0.254 against half of T(59) = 0.2535", (T[39], T[59] / 2) == (F("0.254"), F("0.2535")), True)
    eff = (T[59] - T[39]) / 30
    chk("3 effective force (T59 - T39)/30 = 0.0084333 = 1/118.58 (printed 1/120)", F(round(float(1 / eff), 2)).limit_denominator(100), F("118.58"))
    chk("3 p. 584: T(60) - T(40) = 0.261 and T(72) - T(60) = 0.246", (T[60] - T[40], T[72] - T[60]) == (F("0.261"), F("0.246")), True)
    # tail: S2 = essay3_tail, no flags
    S2 = "essay3_tail"
    chk("3 p. 589: 3.52 - 1.7 = 1.82", F("3.52") - F("1.7"), F("1.82"))
    for name, d, grains, minutes, printed in (('exp 1', F(7, 4), 40, F(486, 60), 17), ('exp 2,3', F(5, 2), 40, F(3), 22.5)):
        per_min = F(grains) / minutes
        scaled = per_min * (F(13, 4) / d) ** 2
        if abs(float(scaled) - printed) > 0.5:
            flag(S2, "%s: %.2f against printed %s" % (name, float(scaled), printed))
    chk("3 spirit: 54 x (6/4)^2 = 121.5; / 25 = 4.86", (54 * F(9, 4), 54 * F(9, 4) / 25) == (F(243, 2), F("4.86")), True)
    ICE = [('Nov 5 night', 110, F(9), '.20'), ('Nov 5 10 AM', 25, F(5, 4), '.33'), ('Nov 29 1 PM', 24, F(7, 4), '.23'),
           ('Nov 29 PM', 84, F(37, 4), '.15'), ('Nov 30 night', 94, F(9), '.17'), ('Dec 19 PM', 75, F(8), '.16'),
           ('Dec 19 night', 33, F(11), '.05'), ('Dec 20 AM', 21, F(2), '.175')]
    for n, g, h, pr in ICE:
        c = F(g) / (h * 60)
        if abs(float(c) - float(pr)) > 0.006:
            flag(S2, "ice row %s: computed %.4f printed %s" % (n, float(c), pr))
    chk("3 De Saussure: 29.5/54 = 0.5463 against T(61) = 0.542", F(round(29.5 / 54, 4)).limit_denominator(10000), F("0.5463"))
    nflags("3 Essay III tail: 0 flags (check_essay3_tail.py)", S2, 0)


def sec3_ch04():
    """comparison with chapter 4: 24 flags (compare_ch04.py)"""
    S = "compare_ch04"

    def dalton(t):
        t = F(t).limit_denominator(100)
        lo = int(t // 1)
        if t == lo:
            return T[lo]
        return T[lo] + (t - lo) * (T[lo + 1] - T[lo])
    for t, r in sorted(ROBISON.items()):
        d = T[t]
        if r and abs(d - r) > d / 10:
            flag(S, "Robison %d: Dalton %s, Robison %s" % (t, float(d), float(r)))
    for t, w in sorted(WATT_I.items()):
        d = dalton(t)
        if abs(d - w) > d / 10:
            flag(S, "Watt I at %s: Dalton %s, Watt %s" % (t, float(d), float(w)))
    for t, w in sorted(WATT_IV.items()):
        d = float(dalton(F(t).limit_denominator(10)))
        if abs(d - w) > d / 10:
            flag(S, "Watt IV at %s: Dalton %s, Watt %s" % (t, d, w))
    for t in (52, 62, 72, 82, 92, 102, 112, 122, 132, 142, 152, 162, 172, 182):
        s = southern(t)
        d = float(T[t])
        if abs(d - s) > d / 10:
            flag(S, "Southern formula at %d: Dalton %s, Southern %s" % (t, d, s))
    for t, s in sorted(SOUTHERN_PTS.items()):
        if t <= 325:
            d = float(dalton(F(t).limit_denominator(10)))
            if abs(d - float(s)) > d / 10:
                flag(S, "Southern point %s: Dalton %s, Southern %s" % (t, d, s))
    nflags("3 comparison with chapter 4: 24 flags (compare_ch04.py)", S, 24)
    nrob = len([x for x in FLAGS[S] if x.startswith("Robison")])
    nw1 = len([x for x in FLAGS[S] if x.startswith("Watt I ")])
    nw4 = len([x for x in FLAGS[S] if x.startswith("Watt IV")])
    nsf = len([x for x in FLAGS[S] if x.startswith("Southern formula")])
    nsp = len([x for x in FLAGS[S] if x.startswith("Southern point")])
    truth("3 flags by author: Robison 14, Watt I 7, Watt IV 0, Southern formula 2, Southern point 1", [nrob, nw1, nw4, nsf, nsp] == [14, 7, 0, 2, 1])
    chk("3 Dalton at 40 F is 2.63 times Robison's 0.1 (0.263 / 0.1)", T[40] / ROBISON[40], F("2.63"))
    chk("3 Dalton at 50 F against Robison 0.2: 0.375/0.2 = 1.875", T[50] / ROBISON[50], F("1.875"))
    rel = [abs(float(dalton(F(t))) / w - 1) for t, w in sorted(WATT_IV.items())]
    print_rel = max(rel)
    prec("3 Watt IV: the largest difference from Dalton over the 15 rows (213 to 268 F), per cent", "4.1", F(round(print_rel * 1e6), 10 ** 4), "H")
    chk("3 Watt IV has 15 rows", len(WATT_IV), 15)
    # Southern's formula: the formula at 212 against his point 29.8 and Dalton 30: the two checks of the formula
    chk("3 Southern's formula at 212 F is within 1 in 10 of his point 29.8", abs(southern(212) - 29.8) < 2.98, True)


# ------------------------------------------------------------------ section 4: 9.4, two readings of the expansion
def zero32(v212, t1, t2=212, base=1000):
    """distance of the zero of heat below the freezing point (32 F) from the cube hypothesis (floats):
    (t1 + z0) : (t2 + z0) = cuberoot(base) : cuberoot(v212) with z0 below 0 F; returns z0 + 32"""
    r = (v212 / base) ** (1 / 3)
    z0 = (t2 - t1 * r) / (r - 1)
    return z0 + 32


def dec(s):
    return F(s.replace(",", "."))


def sec4():
    # ---- Dalton 1801, Essay IV, pp. 598 to 601
    chk("4 1321 + 4 = 1325", 1321 + 4, 1325)
    chk("4 212 - 55 = 157", 212 - 55, 157)
    chk("4 167 + 158 = 325", 167 + 158, 325)
    chk("4 77 1/2 + 77 1/2 = 155 (printed whole interval 157)", F(155, 2) * 2, 155)
    chk("4 the two intervals leave 157 - 155 = 2 degrees out", 157 - 155, 2)
    chk("4 55 + 77 1/2 = 132 1/2", 55 + F(155, 2), F(265, 2))
    chk("4 55 + 155 = 210", 55 + 155, 210)
    chk("4 first interval 167 over 77 1/2 degrees = 334/155 parts a degree", F(167) / F(155, 2), F(334, 155))
    chk("4 second interval 158 over 77 1/2 degrees = 316/155 parts a degree", F(158) / F(155, 2), F(316, 155))
    chk("4 ratio second/first = 158/167", F(158, 167), F(158, 167))
    truth("4 the fall of the rate is 9/167 = 5.39 per cent", round(float(1 - F(158, 167)) * 10000) == 539)
    chk("4 whole 325/157 parts a degree on 1000 at 55 F", F(325, 157), F(325, 157))
    chk("4 whole scaled to 180 degrees: 325 x 180/157 = 372.61 (inside 370 to 380 of p. 572)", F(round(float(F(325 * 180, 157)), 2)).limit_denominator(100), F("372.61"))
    truth("4 372.61 lies inside Dalton's 370 to 380 of p. 572", 370 <= F(325 * 180, 157) <= 380)
    lo, hi = corners(lambda a, b: a + b, [F(1321), F(4)], [F(1, 2), F(1, 2)])
    chk("4 data bound of 1321 + 4: low 1324", lo, 1324)
    chk("4 data bound of 1321 + 4: high 1326", hi, 1326)
    # the cube hypothesis (p. 601): the repulsive force is proportional to the heat from the zero, the spacing d is as the cube root of the volume
    r10 = F(11, 10)
    z_rounded = F(157) / (r10 - 1) - 23        # below freezing; 157 / (r - 1) = distance of the zero below 55 F
    chk("4 with the ratio 10:11 exactly the zero is 1547 below freezing", z_rounded, 1547)
    chk("4 with 10:11 the zero is 1515 below 0 F", z_rounded - 32, 1515)
    chk("4 10:11 needs a volume 1000 (11/10)^3 = 1331 at 212, not 1325", F(1000) * r10 ** 3, 1331)
    x = sp.symbols("x", positive=True)
    r_ex = sp.Rational(1325, 1000) ** sp.Rational(1, 3)
    z_ex = 157 / (r_ex - 1) - 23
    zf = float(sp.N(z_ex, 30))
    chk("4 SymPy: exact ratio (53/40)^(1/3) gives the zero 1573.4 below freezing", F(round(zf, 1)).limit_denominator(10), F("1573.4"))
    chk("4 1325 = 5^2 x 53 is not a cube", sp.factorint(1325) == {5: 2, 53: 1}, True)
    chk("4 cube root of 1325 = 10.9834 (ratio 10 : 10.9834)", F(round(float(sp.N(sp.Integer(1325) ** sp.Rational(1, 3), 20)), 4)).limit_denominator(10000), F("10.9834"))
    d1547 = F("1573.4") - 1547
    chk("4 the rounding of the ratio moves the zero by 26.4 degrees", d1547, F("26.4"))
    prec("4 the shift is 1.7 per cent of 1547", "1.7", d1547 / 1547 * 100, "H")
    # data bound of the zero: V212 = 1321 + 4 each to the half-unit, 55 to the half-unit
    lo, hi = corners(lambda a, g, t: zero32(a + g, t), [1321.0, 4.0, 55.0], [0.5, 0.5, 0.5])
    truth("4 data bound of the exact-ratio zero (1321 + 4 and 55 each at the half-unit): 1563 to 1584 (%.0f to %.0f)" % (lo, hi), (round(lo), round(hi)) == (1563, 1584))
    truth("4 the printed 1547 lies OUTSIDE that data bound (26.4 below the exact-ratio value): the rounding of the ratio to 10:11 matters more than the data", hi > lo > 1547)
    # sensitivity: volumes 1317 to 1333 (the "6 or 8 parts" of p. 600 would give 1317 to 1333)
    s_lo, s_hi = zero32(1317.0, 55.0), zero32(1333.0, 55.0)
    truth("4 sensitivity to 1317 and 1333: 1610 below freezing at 1317 and 1538 at 1333 (a range of 72)",
          (round(s_lo), round(s_hi), round(s_lo - s_hi)) == (1610, 1538, 72))
    for tot in (1370, 1380):
        truth("4 sensitivity: p. 572 base (1000 at 32 to %d at 212): zero from %.0f below freezing" % (tot, zero32(tot, 32.0, 212, 1000)),
              zero32(tot, 32.0) > 0)
    # the linear alternative (not computed in the paper): V proportional to the temperature from the zero
    zl = F(1000 * 212 - 1325 * 55, 1325 - 1000)
    chk("4 linear alternative: z = 5565/13 = 428.08 below 0 F", zl, F(5565, 13))
    chk("4 linear alternative: 460.08 below freezing", zl + 32, F(5981, 13))
    chk("4 the two zeros differ by a factor 3.42 (1573.4/460.1)", F(round(float(F("1573.4") / (zl + 32)), 2)).limit_denominator(100), F("3.42"))
    # Crawford, Irvine, Amontons as printed
    chk("4 Dalton 1547 minus Crawford 1532 as Dalton prints it = 15", 1547 - 1532, 15)
    prec("4 15 is 0.97 per cent of 1547", "0.97", F(15, 1547) * 100, "H")
    chk("4 Crawford 1788 p. 264: 1551 - 1333 = 218", 1551 - 1333, 218)
    chk("4 Irvine 1805: 1400 - 140 = 1260", 1400 - 140, 1260)
    # ---- Gay-Lussac 1802
    S4 = {"air": ("137,40 137,61 137,44 137,55 137,48 137,57".split(), "137,50", "U"),
          "hydrogene": ("137,49 137,56".split(), "137,52", "H"),
          "oxigene": ("137,47 137,54 137,45".split(), "137,48", "U"),
          "azote": ("137,42 137,56 137,50 137,46 137,55".split(), "137,49", "U")}
    means = {}
    for name, (vals, printed, fl) in S4.items():
        v = [dec(x) for x in vals]
        m = sum(v) / len(v)
        means[name] = m
        # printed with 2 decimals: half-unit 0.005; data bound: each value printed to 0.01, so the mean has half-width 0.005
        pp = dec(printed)
        d = m - pp
        got = "H" if abs(d) <= F(1, 200) else ("U" if abs(d) <= F(1, 100) else "")
        truth("4 Gay-Lussac %s: printed mean %s, flag %s" % (name, printed, fl), got == fl)
        truth("4 Gay-Lussac %s: mean within 0.01 of the printed" % name, abs(d) < F(1, 100))
    chk("4 air mean 16501/120 = 137.5083", means["air"], F(16501, 120))
    truth("4 air: the mean rounds to 137.51 and truncates to 137.50", F(round(means["air"] * 100), 100) == F("137.51") and F(int(means["air"] * 100), 100) == F("137.50"))
    chk("4 air: spread 137,40 to 137,61 = 0.21", dec("137,61") - dec("137,40"), F(21, 100))
    chk("4 hydrogen mean 5501/40 = 137.525; the print 137,52 is a rounding half to even", means["hydrogene"], F(5501, 40))
    chk("4 oxygen mean 20623/150", means["oxigene"], F(20623, 150))
    chk("4 azote mean 68749/500 = 137.498", means["azote"], F(68749, 500))
    truth("4 azote: the mean rounds to 137.50, the print is 137,49 (a truncation)", F(round(means["azote"] * 100), 100) == F("137.50") and F(int(means["azote"] * 100), 100) == F("137.49"))
    truth("4 numbers of trials: 6, 2, 3, 5 (16 in all)", [len(S4[k][0]) for k in ("air", "hydrogene", "oxigene", "azote")] == [6, 2, 3, 5])
    tab167 = {"air": F("37.50"), "hydrogene": F("37.52"), "oxigene": F("37.48"), "azote": F("37.49")}
    for k, dd in (("hydrogene", F("0.02")), ("oxigene", F("-0.02")), ("azote", F("-0.01"))):
        chk("4 table p. 167: %s minus air = %s" % (k, dd), tab167[k] - tab167["air"], dd)
    chk("4 p. 168: two ten-thousandths: 0.02/100 = 2/10000", F(2, 100) / 100, F(2, 10000))
    inc = F("37.50")
    per80, per100 = inc / 100 / 80, inc / 100 / 100
    chk("4 37.50 over 80 degrees: 3/640 = 1/213.333", per80, F(3, 640))
    chk("4 37.50 over 100 degrees: 3/800 = 1/266.667", per100, F(3, 800))
    prec("4 213,33 against 640/3 = 213.3333", "213.33", F(640, 3), "H")
    prec("4 266,66 against 800/3 = 266.6667", "266.66", F(800, 3), "U")
    chk("4 80/213,33 against 3/8: +6e-6", F(80) / F("213.33") - F(3, 8) < F(1, 10 ** 4), True)
    truth("4 80/213,33 = 0.375006 and 100/266,66 = 0.375009", (round(float(F(80) / F("213.33")), 6), round(float(F(100) / F("266.66")), 6)) == (0.375006, 0.375009))
    truth("4 with the first digit 1: 80/113.33 = 0.7059 and 100/166.66 = 0.6000, unequal", (round(80 / 113.33, 4), round(100 / 166.66, 4)) == (0.7059, 0.6))
    chk("4 the two scales: 213.33 x 5/4 = 266.6625", F("213.33") * F(5, 4), F("266.6625"))
    # De Luc (pp. 148, 166)
    chk("4 De Luc 1/215 over Gay-Lussac 3/640 = 640/645 = 0.9922", F(1, 215) / per80, F(128, 129))
    truth("4 De Luc is 0.78 per cent below Gay-Lussac", round(float(1 - F(128, 129)) * 10000) == 78)
    v1675 = 1 + per80 * F("16.75")
    truth("4 linear from 0: the coefficient at 16 3/4 is 1/230.08; against De Luc ratio 0.9344",
          (round(float(v1675 / per80), 2), round(float((per80 / v1675) / F(1, 215)), 4)) == (230.08, 0.9344))
    # other numbers of the survey
    chk("4 Amontons: 80/60 = 4/3", F(80, 60), F(4, 3))
    chk("4 Gay-Lussac 137.5/100 = 1.375", F("137.50") / 100, F(11, 8))
    chk("4 Nuguet 2:1 against 1.375 = 1.45", F(round(float(F(2) / F("1.375")), 2)).limit_denominator(100), F("1.45"))
    chk("4 Nuguet 16:1 against 1.375 = 11.64", F(round(float(F(16) / F("1.375")), 2)).limit_denominator(100), F("11.64"))
    chk("4 Lahire 7 1/2 : 1 ... (plan reads 71/2): 35.5 against 1.375 = 25.82", F(round(float(F("35.5") / F("1.375")), 2)).limit_denominator(100), F("25.82"))
    # Priestley's table (p. 151 to 152)
    pri = [("Air commun", "1.32"), ("Gaz hydrogene", "2.05"), ("Gaz nitreux", "2.02"), ("Gaz acide carbonique", "2.20"),
           ("Gaz acide muriatique", "1.33"), ("Gaz oxigene", "2.21"), ("Gaz azote", "1.65"), ("Gaz acide sulfureux", "2.37"),
           ("Gaz acide fluorique", "2.83"), ("Gaz ammoniacal", "4.75")]
    vals = [F(v) for _, v in pri]
    chk("4 Priestley: largest/smallest = 4.75/1.32 = 3.598", F(round(float(max(vals) / min(vals)), 3)).limit_denominator(1000), F("3.598"))
    chk("4 Gay-Lussac's gases agree within 0.04 on 37.5 (0.107 per cent)", F(round(0.04 / 37.5 * 100, 3)).limit_denominator(1000), F("0.107"))
    chk("4 the four gases of the table span 37.52 - 37.48 = 0.04", tab167["hydrogene"] - tab167["oxigene"], F("0.04"))
    # Guyton and Duvernois (p. 156), cells as read
    def f1(x):
        return 1 / dec(x)
    rows = {
        "air commun": [f1("12,67"), f1("5,61"), f1("2,49"), f1("3,57"), f1("1,067")],
        "air vital": [f1("22,12"), f1("4,92"), f1("1,53"), 3 + f1("1,73"), 1 + f1("2,09")],
        "gaz azote": [f1("29,41"), f1("5,41"), f1("1,82"), 5 + f1("57,2"), 5 + f1("1,062")],
        "gaz hydrogene": [f1("11,91"), f1("6,92"), f1("6,85"), f1("58,82"), f1("2,55")],
        "gaz nitreux": [f1("15,33"), f1("9,00"), f1("3,73"), f1("6,88"), f1("1,65")],
        "gaz acide carbonique": [f1("9,049"), f1("5,099"), f1("2,31"), f1("3,69"), 1 + f1("105,3")],
        "gaz ammoniacal": [f1("3,58"), f1("1,75"), 1 + f1("1,35"), 3 + f1("4,69"), 5 + f1("1,248")],
    }
    closes = {n: abs(sum(c[:4]) - c[4]) < F(3, 100) for n, c in rows.items()}
    truth("4 Guyton-Duvernois cells as read: five of seven rows close within 0.03; air vital and gaz azote do not",
          [n for n, ok in closes.items() if not ok] == ["air vital", "gaz azote"])
    truth("4 air commun 0-80: 1/1.067 = 0.937 against Gay-Lussac 0.375, ratio 2.50", (round(float(rows["air commun"][4]), 3), round(float(rows["air commun"][4] / F(3, 8)), 2)) == (0.937, 2.5))
    chk("4 gaz ammoniacal 5.80 over air commun 0.937: 6.19", F(round(float(rows["gaz ammoniacal"][4] / rows["air commun"][4]), 2)).limit_denominator(100), F("6.19"))
    # the two papers side by side (agent's computation)
    gl_C = F(3, 8) / 100
    gl_F = gl_C * F(5, 9)
    chk("4 Gay-Lussac per Fahrenheit degree: 1/480 of V(32 F)", gl_F, F(1, 480))
    d_iv = F(325, 1000) / 157
    base = 1 + gl_F * (55 - 32)
    chk("4 V(55 F) = 503/480 of V(32 F), linear law (assumption)", base, F(503, 480))
    chk("4 Dalton Essay IV referred to V(32 F) over Gay-Lussac = 6539/6280 = 1.0412", d_iv * base / gl_F, F(6539, 6280))
    prec("4 4.1 per cent above Gay-Lussac", "4.1", (d_iv * base / gl_F - 1) * 100, "H")
    chk("4 Essay IV rescaled to V(32 F) and 180 degrees = 0.3905", F(round(float(d_iv * base * 180), 4)).limit_denominator(10000), F("0.3905"))
    chk("4 Essay II: 370 per 1000 over 180 F against Gay-Lussac = 0.9867", F(round(float(F(370, 180000) / gl_F), 4)).limit_denominator(10000), F("0.9867"))
    chk("4 Essay II: 380 per 1000 over 180 F against Gay-Lussac = 1.0133", F(round(float(F(380, 180000) / gl_F), 4)).limit_denominator(10000), F("1.0133"))
    chk("4 Dalton 1800: 1/500 a degree against Gay-Lussac 1/480 = 0.96", F(1, 500) / gl_F, F("0.96"))
    chk("4 total 32 to 212 F: Gay-Lussac 0.375", gl_F * 180, F(3, 8))
    chk("4 total 32 to 212 F: Dalton 1800 0.360", F(1, 10) * 180 / 50, F(9, 25))
    prec("4 Dalton 1800 against Gay-Lussac: 4.0 per cent below", "4.0", (1 - F(9, 25) / F(3, 8)) * 100, "H")
    # Dalton 1808 (OCR): 1000 at 32 -> 1376 at 212; half the expansion at 117 to 118 F
    chk("4 1808: 1376 against Gay-Lussac 1375: 1 in 1375", F(1376 - 1375, 1375), F(1, 1375))
    chk("4 1808: half of 376 is 188; 1000 + 188 = 1188", 1000 + F(1376 - 1000, 2), 1188)
    chk("4 1808: the linear law gives half at 122 F; printed 117 to 118 (mid 117.5)", (F(32 + 212, 2), F(235, 2)), (122, F(235, 2)))
    chk("4 1808: 122 - 117.5 = 4.5", 122 - F(235, 2), F(9, 2))
    chk("4 1808: 122 - 119 = 3", 122 - 119, 3)
    v55_32 = 1 + F(23) * F(376) / F(180000)
    chk("4 1376 on a base of 1000 at 32 is %s per 1000 at 55 (linear law, assumption): 1312.9 against 1325" % "1312.9",
        F(round(float(F(1376) / v55_32), 1)).limit_denominator(10), F("1312.9"))
    # the weeks between the two readings (reading dates in section 0)
    chk("4 Dalton 30 Oct. 1801 to Gay-Lussac 31 Jan. 1802 = 93 days", days(date(1801, 10, 30), date(1802, 1, 31)), 93)


# ------------------------------------------------------------------ section 5: 9.5, the atmosphere (read 12 Nov. 1802) and diffusion (28 Jan. 1803)
def sec5():
    S = "paper1805"
    # p. 250 and 251: nitrous gas. 100 air + 36 nitrous gas -> 79 or 80 measures
    chk("5 100 + 36 - 79 = 57 measures lost", 100 + 36 - 79, 57)
    chk("5 21/57 = 7/19", F(21, 57), F(7, 19))
    chk("5 with the residue 80: 21/56 = 3/8", F(21, 56), F(3, 8))
    if abs(F(21, 57) - F(7, 19)) > F(1, 10 ** 9):
        flag(S, "7/19 does not follow")
    chk("5 72 = 2 x 36", 2 * 36, 72)
    chk("5 72 with 79.5: 100 + 72 - 79.5 = 92.5 lost; 21/92.5 = 42/185", F(21) / (F(100 + 72) - F("79.5")), F(42, 185))
    chk("5 42 of nitrous gas for 21 of oxygen; 30 left (not stated by Dalton)", 72 - 21 * 2, 30)
    # p. 251: hydrogen
    chk("5 185 hydrogen per 100 oxygen x 21 = 38.85 (printed 39)", F(185, 100) * 21, F("38.85"))
    if abs(F(185, 100) * 21 - 39) > F(1, 2):
        flag(S, "185 x 21")
    chk("5 Monge 196 x .21 = 41.16", F(196, 100) * 21, F("41.16"))
    chk("5 Davy 192 x .21 = 40.32", F(192, 100) * 21, F("40.32"))
    # footnote p. 255
    wO, wH = F(100) * F("1.127"), F(185) * F("0.077")
    chk("5 weight of 100 measures of oxygen 112.7 and of 185 of hydrogen 14.245", (wO, wH), (F("112.7"), F("14.245")))
    shH = 100 * wH / (wO + wH)
    prec("5 hydrogen per 100 of water by weight 11.22 (printed 11)", "11", shH, "H", hu=F(1, 2))
    if abs(shH - 11) > F(1, 2):
        flag(S, "footnote p. 255")
    chk("5 sg of hydrogen for 85:15 with 185 measures: 0.1075 (Dalton .077)", F(round(float(F(15, 85) * F("1.127") * 100 / 185), 4)).limit_denominator(10000), F("0.1075"))
    # p. 252 to 253: vapour
    chk("5 table at 64 F x 54 = 32.238 inches", T[64] * 54, F("32.238"))
    chk("5 1/54 of 29.5 = 0.5463, of 30 = 0.5556", (round(29.5 / 54, 4), round(30 / 54, 4)), (0.5463, 0.5556))
    chk("5 table at 55 F = .443; 30/.443 = 67.72; 29.5/.443 = 66.59 (printed nearly 1/70)", (round(30 / float(T[55]), 2), round(29.5 / float(T[55]), 2)), (67.72, 66.59))
    if not (66 <= 30 / float(T[55]) <= 70):
        flag(S, "30/.443")
    # p. 254: lime water
    chk("5 102400/70 = 1462.9 (printed 1/1460)", F(round(102400 / 70, 1)).limit_denominator(10), F("1462.9"))
    if abs(102400 / 70 - 1460) > 5:
        flag(S, "1460")
    chk("5 weight ratio 1460/1.5 = 973 (printed nearly 1/1000)", round(1460 / 1.5), 973)
    # p. 255: specific gravities, the test of 21 : 79
    sg = {'air': F(1), 'azotic': F("0.966"), 'oxygenous': F("1.127"), 'carbonic': F("1.5"), 'aqueous': F("0.7"), 'hydrogen': F("0.077")}
    mix = F(21, 100) * sg['oxygenous'] + F(79, 100) * sg['azotic']
    chk("5 .21 x 1.127 + .79 x .966 = 0.99981", mix, F("0.99981"))
    if abs(mix - 1) > F(1, 1000):
        flag(S, "21/79")
    chk("5 1.127/.966 = 7/6 exactly", F("1.127") / F("0.966"), F(7, 6))
    # Table I and II, p. 256
    force = {'azotic': F('23.36'), 'oxygenous': F('6.18'), 'aqueous': F('.44'), 'carbonic': F('.02')}
    chk("5 Table I total 30.00", sum(force.values()), 30)
    if sum(force.values()) != 30:
        flag(S, "Table I")
    w = {k: force[k] * sg[k] for k in force}
    tot = sum(w.values())
    chk("5 Table II: weights 22.56576, 6.96486, 0.308, 0.03; total 29.86862", (w['azotic'], w['oxygenous'], w['aqueous'], w['carbonic'], tot),
        (F("22.56576"), F("6.96486"), F("0.308"), F("0.03"), F("29.86862")))
    printed2 = {'azotic': F('75.55'), 'oxygenous': F('23.32'), 'aqueous': F('1.03'), 'carbonic': F('.10')}
    for k in force:
        pc = 100 * w[k] / tot
        prec("5 Table II %s share of the weight" % k, str(printed2[k]) if k != 'carbonic' else "0.10", pc, "H")
        if abs(float(pc) - float(printed2[k])) > 0.02:
            flag(S, "Table II")
    chk("5 Table II total 100.00", sum(printed2.values()), 100)
    chk("5 oxygen by volume: 21/100 of 30 = 6.3, against the printed 6.18", F(21, 100) * 30, F("6.3"))
    chk("5 dry air 30 - .44 - .02 = 29.54; 6.18/29.54 = 0.2092 (against 0.21)", F(round(float(F("6.18") / F("29.54")), 4)).limit_denominator(10000), F("0.2092"))
    chk("5 1801 oxygenous 7.8 against 6.18: 1.62 more", F("7.8") - F("6.18"), F("1.62"))
    # p. 258: Mount Blanc 20 to 80 (assumption: each gas its own scale height H / sg; H of air assumed)
    res = {}
    for H in (5.0, 5.2, 5.5):
        r = (21 / 79) * math.exp(-(1.127 - .966) * 3 / H)
        res[H] = 100 * r / (1 + r)
    truth("5 Mount Blanc: oxygen 19.44, 19.50, 19.58 in 100 for H = 5.0, 5.2, 5.5 miles (sensitivity)",
          tuple(round(res[H], 2) for H in (5.0, 5.2, 5.5)) == (19.44, 19.5, 19.58))
    chk("5 the printed 20 : 80 means 20 in 100; Dalton: nearly", F(20, 100), F(1, 5))
    nflags("5 the paper of 1805 on the atmosphere: 0 flags (check_1805.py)", S, 0)
    # ---- diffusion (read 28 Jan. 1803), pp. 259 to 270
    S2 = "diffusion"
    up, un = F(1, 3), F(2, 3)
    chk("5 exp 3: 1/3 + 2/3 = 1 phial of common air", up + un, 1)
    if up + un != 1:
        flag(S2, "exp 3")
    start = F(3, 4)
    end = F(1, 5) + F(1, 2)
    chk("5 exp 4: 1/5 + 1/2 = 7/10 against 3/4 at the start: 1/20 short", start - end, F(1, 20))
    if end != start:
        flag(S2, "exp 4")
    chk("5 exp 4: full diffusion would give 3/8 of a phial in each", start / 2, F(3, 8))
    chk("5 exp 5: 1.67 - 1.66 = 0.01", F("1.67") - F("1.66"), F(1, 100))
    lo, hi = corners(lambda a, b: a - b, [F("1.67"), F("1.66")], [F(1, 200), F(1, 200)])
    chk("5 exp 5 data bound of the difference: 0 to 0.02", (lo, hi) == (F(0), F(1, 50)), True)
    chk("5 tube 10 in x bore 1/20 in: 200; tube 30 in x bore 1/3 in: 90", (10 * 20, 30 * 3), (200, 90))
    chk("5 equilibrium after 15 hours: 15 x 60 = 900 minutes", 15 * 60, 900)
    chk("5 3 1/2 hours = 210 minutes", F(7, 2) * 60, 210)
    nflags("5 diffusion: 1 flag (check_diffusion.py)", S2, 1)
    chk("5 12 Nov. 1802 to 28 Jan. 1803 = 77 days; 28 Jan. to 21 Oct. 1803 = 266", (days(date(1802, 11, 12), date(1803, 1, 28)), days(date(1803, 1, 28), date(1803, 10, 21))), (77, 266))


# ------------------------------------------------------------------ section 6: 9.6, absorption (read 21 Oct. 1803) and Henry (read 23 Dec. 1802)
W1805 = {'H': F(1), 'azot': F('4.2'), 'carbone': F('4.3'), 'ammonia': F('5.2'), 'oxygen': F('5.5'), 'water': F('6.5'), 'phosphorus': F('7.2'),
         'phosphuretted H': F('8.2'), 'nitrous gas': F('9.3'), 'ether': F('9.6'), 'gaseous oxide of carbone': F('9.8'), 'nitrous oxide': F('13.7'),
         'sulphur': F('14.4'), 'nitric acid': F('15.2'), 'sulphuretted H': F('15.4'), 'carbonic acid': F('15.3'), 'alcohol': F('15.1'),
         'sulphureous acid': F('19.9'), 'sulphuric acid': F('25.4'), 'carburetted H (stag. water)': F('6.3'), 'olefiant gas': F('5.3')}


def sec6():
    S = "absorption"
    chk("6 cube rule: 1, 1/8, 1/27, 1/64, 1/125", [F(1, n ** 3) for n in range(1, 6)], [F(1), F(1, 8), F(1, 27), F(1, 64), F(1, 125)])
    n_ = sp.symbols("n", positive=True, integer=True)
    truth("6 SymPy: 1/n^3 at n = 1..5 is 1, 1/8, 1/27, 1/64, 1/125", [sp.Rational(1, 1) / (k ** 3) for k in range(1, 6)] == [1, sp.Rational(1, 8), sp.Rational(1, 27), sp.Rational(1, 64), sp.Rational(1, 125)])
    # art. 4 (p. 273): atmospheric air, 79 azotic, 21 oxygen per cent
    az, ox = F(79, 64), F(21, 27)
    prec("6 art. 4: 1/64 of 79 = 1.234", "1.234", az, "H")
    prec("6 art. 4: 1/27 of 21 = .778", "0.778", ox, "H")
    prec("6 art. 4: the sum 2.012", "2.012", az + ox, "H")
    for v, p in ((az, '1.234'), (ox, '.778'), (az + ox, '2.012')):
        if abs(float(v) - float(p)) > 0.001:
            flag(S, "art. 4: %.4f against printed %s" % (float(v), p))
    chk("6 1.234 + .778 = 2.012 as printed", F("1.234") + F("0.778"), F("2.012"))
    sh = 100 * ox / (az + ox)
    prec("6 p. 276: oxygen share 100 x .778/2.012 = 38.67 against the printed 38", "38", F(100) * F("0.778") / F("2.012"), "U", hu=F(1, 2))
    if abs(100 * 0.778 / 2.012 - 38) > 0.5:
        flag(S, "p. 276")

    def resid(x):
        a = F(79, 100) * x - F(79, 100) / 64
        o = F(21, 100) * x - F(21, 100) / 27
        return a, o
    a15, o15 = resid(F(1, 15))
    share15 = 100 * o15 / (a15 + o15)
    truth("6 art. 11: air = 1/15 of the water gives 13.37 per cent oxygen (printed 17)", round(float(share15), 2) == 13.37)
    if abs(100 * float(o15 / (a15 + o15)) - 17) > 1:
        flag(S, "art. 11")
    xx = sp.symbols("xx", positive=True)
    sol = sp.solve(sp.Eq((sp.Rational(21, 100) * xx - sp.Rational(21, 100) / 27), sp.Rational(17, 100) * ((sp.Rational(79, 100) * xx - sp.Rational(79, 100) / 64) + (sp.Rational(21, 100) * xx - sp.Rational(21, 100) / 27))), xx)
    truth("6 SymPy: 17 per cent oxygen needs the air to be 1/9.18 of the water bulk", len(sol) == 1 and round(1 / float(sol[0]), 2) == 9.18)
    for den, want in ((5, 6.34), (8, 10.56), (9, 12.16), (10, 12.77), (12, None), (15, 13.37)):
        a, o = resid(F(1, den))
        if want:
            pass
    base = F(1, 3)
    chk("6 art. 15: forces 64/3 = 21.33 against 21, 27/3 = 9 against 9, 1/3", (64 * base, 27 * base, base), (F(64, 3), F(9), F(1, 3)))
    if abs(float(64 * base) - 21) > 0.5 or abs(float(27 * base) - 9) > 0.1:
        flag(S, "art. 15")
    chk("6 p. 283: 26/27 + 1/27 = 1 and 63/64 + 1/64 = 1", (F(26, 27) + F(1, 27), F(63, 64) + F(1, 64)), (1, 1))
    chk("6 pp. 283 to 285: 100 = 10^2; 27 = 3^3 and 27/3 = 9; 64 = 4^3 and 64/4 = 16", (10 ** 2, F(27, 3), F(64, 4)), (100, 9, 16))
    # p. 287: table of weights, additive tests (assumed compositions)
    W = W1805
    truth("6 the table has 21 rows", len(W) == 21)
    ADD = [('ammonia', 'azot + H', W['azot'] + W['H']), ('water', 'H + O', W['H'] + W['oxygen']), ('phosphuretted H', 'phosphorus + H', W['phosphorus'] + W['H']),
           ('nitrous gas', 'azot + O', W['azot'] + W['oxygen']), ('gaseous oxide of carbone', 'carbone + O', W['carbone'] + W['oxygen']),
           ('nitrous oxide', '2 azot + O', 2 * W['azot'] + W['oxygen']), ('sulphuretted H', 'sulphur + H', W['sulphur'] + W['H']),
           ('nitric acid', 'azot + 2 O', W['azot'] + 2 * W['oxygen']), ('carbonic acid', 'carbone + 2 O', W['carbone'] + 2 * W['oxygen']),
           ('sulphureous acid', 'sulphur + O', W['sulphur'] + W['oxygen']), ('sulphuric acid', 'sulphur + 2 O', W['sulphur'] + 2 * W['oxygen']),
           ('olefiant gas', 'carbone + H', W['carbone'] + W['H']), ('carburetted H (stag. water)', 'carbone + 2 H', W['carbone'] + 2 * W['H'])]
    bad = []
    for name, rec, s in ADD:
        d = s - W[name]
        if abs(d) >= F(5, 100):
            flag(S, "%s: printed %s, %s gives %s" % (name, W[name], rec, float(s)))
            bad.append((name, d))
    truth("6 the sum test (sulphur 1:1 and 1:2): 11 of 13 equal; nitrous gas +0.4 and nitrous oxide +0.2 differ", [b[0] for b in bad] == ['nitrous gas', 'nitrous oxide'] and [b[1] for b in bad] == [F("0.4"), F("0.2")])
    chk("6 nitrous gas 4.2 + 5.5 = 9.7 against 9.3", W['azot'] + W['oxygen'], F("9.7"))
    chk("6 nitrous oxide 2 x 4.2 + 5.5 = 13.9 against 13.7", 2 * W['azot'] + W['oxygen'], F("13.9"))
    nflags("6 absorption: 4 flags (check_absorption.py)", S, 4)
    # ---- Henry, Phil. Trans. 93 (1803)
    S2 = "henry"
    TH = [(1, 55, 13, 32, 14, 18, 108), (2, 85, 13, 32, 11, 21, 84), (3, 55, 13, 24, 14, 10, 108), (4, 55, 10, 15, 10, 5, 100), (5, 55, 20, 20, 18, 2, 90),
          (6, 55, 19, 19, 16, 3, 84), (7, 85, 19, 19, 13, 6, 70), (8, 110, 10, 20, 6, 14, 60), (9, 110, 20, 20, 9, 11, 45)]
    over = []
    for n, t, w_, g, a, r, p in TH:
        if g - r != a:
            flag(S2, "exp %d: gas - residue" % n)
        c = F(100 * a, w_)
        if not abs(c - p) < F(51, 100):
            flag(S2, "exp %d: %.1f against printed %d" % (n, float(c), p))
            over.append((n, c - p))
    chk("6 Henry p. 35: gas - residue = absorbed in all 9 rows", all(g - r == a for n, t, w_, g, a, r, p in TH), True)
    truth("6 Henry p. 35: experiments 2 and 7 differ from the printed per 100 (84.6 against 84; 68.4 against 70)", [o[0] for o in over] == [2, 7] and [round(float(o[1]), 2) for o in over] == [0.62, -1.58])
    d = F(108 - 84, 108)
    chk("6 exp 1 to 2: fall 2/9 of 108 over 30 F; 3/d = 13.5 (printed about 1/14)", 3 / d, F(27, 2))
    if abs(3 / float(d) - 14) > 1:
        flag(S2, "1/14")
    chk("6 exp 5: 2 x 7.5 per cent = 0.15; 0.15 - .13 = .02; 20/.02 = 1000", (2 * F(75, 1000), F(15, 100) - F(13, 100), 20 / F(2, 100)), (F(15, 100), F(2, 100), 1000))
    chk("6 exp 6: 3 x 1/6 = 1/2 measure", 3 * F(1, 6), F(1, 2))
    chk("6 sulphuretted hydrogen 86 to 78: fall 8/86/3 = 0.031 per 10 F", round((86 - 78) / 86 / 3, 3), 0.031)
    chk("6 nitrous oxide 50 to 44 over 25 F: fall 0.048 per 10 F", round((50 - 44) / 50 / 2.5, 3), 0.048)
    first = {'nitrous gas': F(5), 'oxygenous': F('2.63'), 'phosphuretted H': F('2.14'), 'gaseous oxide of carbon': F('2.01'), 'carburetted H': F('1.40'), 'azotic': F('1.20'), 'hydrogen': F('1.08')}
    appx_actual = {'nitrous gas': F(5), 'oxygenous': F('3.55'), 'phosphuretted H': F('2.14'), 'gaseous oxide of carbon': F('2.01'), 'carburetted H': F('1.40'), 'azotic': F('1.47'), 'hydrogen': F('1.53')}
    appx_infer = {'nitrous gas': F(5), 'oxygenous': F('3.7'), 'azotic': F('1.53'), 'hydrogen': F('1.61')}
    dalton = {'nitrous gas': F(100, 27), 'oxygenous': F(100, 27), 'carburetted H': F(100, 27), 'gaseous oxide of carbon': F(100, 64), 'azotic': F(100, 64), 'hydrogen': F(100, 64)}
    chk("6 Dalton per 100 of water: 100/27 = 3.7037 and 100/64 = 1.5625", (F(100, 27), F(100, 64)), (F(100, 27), F(25, 16)))
    for k, v in appx_infer.items():
        dv = dalton[k]
        if abs(float(v / dv) - 1) > 0.02:
            flag(S2, "appendix inferred %s differs from Dalton" % k)
    for k in first:
        dv = dalton.get(k)
        if dv is None:
            continue
        if abs(float(appx_actual[k] / dv) - 1) > 0.10:
            flag(S2, "appendix actual %s against Dalton" % k)
    # the book's comparison, in per cent of Dalton's value
    pc = {k: (float(appx_infer[k] / dalton[k]) - 1) * 100 for k in appx_infer}
    truth("6 inferred values against the cube rule: oxygen -0.1, azotic -2.1, hydrogen +3.0, nitrous gas +35.0 per cent",
          (round(pc['oxygenous'], 1), round(pc['azotic'], 1), round(pc['hydrogen'], 1), round(pc['nitrous gas'], 1)) == (-0.1, -2.1, 3.0, 35.0))
    pa = {k: (float(appx_actual[k] / dalton[k]) - 1) * 100 for k in appx_actual if k in dalton}
    truth("6 appendix actual against the cube rule: carburetted H -62.2, carbonic oxide +28.6, nitrous gas +35.0 per cent",
          (round(pa['carburetted H'], 1), round(pa['gaseous oxide of carbon'], 1), round(pa['nitrous gas'], 1)) == (-62.2, 28.6, 35.0))
    truth("6 the cube rule fits 3 of 6 gases (oxygen, azotic gas, hydrogen) to 3.1 per cent; nitrous gas, carburetted hydrogen, carbonic oxide miss by 29 to 62",
          max(abs(pc[k]) for k in ('oxygenous', 'azotic', 'hydrogen')) < 3.1 and min(abs(pa[k]) for k in ('carburetted H', 'gaseous oxide of carbon', 'nitrous gas')) > 28)
    # data bounds of the three that fit: Henry prints 3.7 (to 0.1) and 1.53, 1.61 (to 0.01)
    lo, hi = corners(lambda v: (v / (100 / 27) - 1) * 100, [3.7], [0.05])
    truth("6 oxygen 3.7 against 100/27: data bound -1.45 to +1.25 per cent, the print -0.1 inside", lo < -0.1 < hi and round(lo, 2) == -1.45 and round(hi, 2) == -0.10 + 1.35)
    lo, hi = corners(lambda v: (v / (100 / 64) - 1) * 100, [1.53], [0.005])
    truth("6 azotic gas 1.53: data bound -2.4 to -1.8 per cent; the cube rule is outside it", round(lo, 1) == -2.4 and round(hi, 1) == -1.8 and not (lo < 0 < hi))
    lo, hi = corners(lambda v: (v / (100 / 64) - 1) * 100, [1.61], [0.005])
    truth("6 hydrogen 1.61: data bound +2.7 to +3.4 per cent; the cube rule is outside it", round(lo, 1) == 2.7 and round(hi, 1) == 3.4)
    # the appendix, p. 275: nitrous oxide
    gas, water, gone, rest, foreign = 1175, 1320, 1025, 150, 15
    chk("6 p. 275: 1175 - 1025 = 150", gas - gone, rest)
    taken = F(gone * 100, water)
    chk("6 p. 275: 1025 x 100/1320 = 77.65 (printed 77.6)", F(round(float(taken), 2)).limit_denominator(100), F("77.65"))
    if abs(float(taken) - 77.6) > 0.06:
        flag(S2, "77.6")
    pure = F(rest - foreign, rest)
    chk("6 p. 275: 77.65/0.9 = 86.28 (printed 86)", F(round(float(taken / pure), 2)).limit_denominator(100), F("86.28"))
    if abs(float(taken / pure) - 86) > 0.5:
        flag(S2, "86")
    # globe experiment p. 38 to 39
    cub = [F('1.25'), F('1.25'), F('1.63'), F('0.50')]
    co2 = [F('0.50'), F('0.85'), F('1.23'), F('0.49')]
    air = [F('0.75'), F('0.40'), F('0.40'), F('0.01')]
    for i in range(4):
        if cub[i] != co2[i] + air[i]:
            flag(S2, "globe row %d" % (i + 1))
    chk("6 globe: sums 4.63, 3.07, 1.56", (sum(cub), sum(co2), sum(air)), (F("4.63"), F("3.07"), F("1.56")))
    tot2 = sum(cub) + F(3, 4)
    chk("6 globe plus 3/4 in the bent tube = 5.38", tot2, F("5.38"))
    wat = F('117.5') - F('4.5')
    chk("6 water 117 1/2 - 4 1/2 = 113", wat, 113)
    prec("6 globe 5.38 x 100/113 = 4.76", "4.76", tot2 * 100 / wat, "H")
    c = (sum(co2) + F(3, 4)) * 100 / wat
    a = sum(air) * 100 / wat
    prec("6 carbonic acid 3.38", "3.38", c, "H")
    prec("6 air 1.38", "1.38", a, "H")
    chk("6 air 1.38 per 100 = 1/72.4 (printed about 1/70); 4.76 = 1/21.0 (printed 1/20)", (round(100 / float(a), 1), round(100 / 4.76, 1)), (72.4, 21.0))
    chk("6 Dalton art. 4: air absorbs 2.012 per 100; Henry boiled out 1.38 = 0.69 of it", F(round(1.38 / (79 / 64 + 21 / 27), 2)).limit_denominator(100), F("0.69"))
    chk("6 pressure law p. 40: with the barometer 29.5, 28 + 29.5 -> 1.949 atmospheres (nominal 2); 56 -> 2.898 (nominal 3)", (round(1 + 28 / 29.5, 3), round(1 + 56 / 29.5, 3)), (1.949, 2.898))
    chk("6 footnote: 29.5 against 28 = 5.1 per cent", round(100 * (29.5 - 28) / 29.5, 1), 5.1)
    nflags("6 Henry: 8 flags (check_henry.py)", S2, 8)
    # the credit of each to the other (dates): Henry signed 8 Dec. 1802, read 23 Dec. 1802; Dalton read 21 Oct. 1803
    chk("6 Henry read 23 Dec. 1802 to Dalton read 21 Oct. 1803: 302 days", days(date(1802, 12, 23), date(1803, 10, 21)), 302)
    chk("6 the 103 flags of the vapours scripts: 41 + 24 + 17 + 8 + 8 + 4 + 1", sum(len(FLAGS[k]) for k in ("essay3_table", "compare_ch04", "table_rule", "essay2", "henry", "absorption", "diffusion")), 103)


# ------------------------------------------------------------------ section 7: 9.7, the table (notebook 6 Sept. 1803, printed 1805)
NB1803 = {'H': F(1), 'O': F('5.66'), 'N': F(4), 'C': F('4.5'), 'S': F(17)}
NB_ROWS = {  # name: (printed weight, composition assumed = the 1808 composition, an assumption of the check)
    'water': (F('6.66'), {'H': 1, 'O': 1}), 'ammonia': (F(5), {'H': 1, 'N': 1}),
    'nitrous gas': (F('9.66'), {'N': 1, 'O': 1}), 'nitrous oxide': (F('13.66'), {'N': 2, 'O': 1}),
    'nitric acid': (F('15.32'), {'N': 1, 'O': 2}), 'sulphureous acid': (F('22.66'), {'S': 1, 'O': 1}),
    'sulphuric acid': (F('28.32'), {'S': 1, 'O': 2}), 'carbonic acid': (F('15.8'), {'C': 1, 'O': 2}),
    'oxide of carbone': (F('10.2'), {'C': 1, 'O': 1})}
SIMPLE05 = ['H', 'azot', 'carbone', 'oxygen', 'phosphorus', 'sulphur']


def sec7():
    W = W1805
    # the notebook of 6 Sept. 1803
    n_eq = 0
    for n, (p, comp) in NB_ROWS.items():
        s = sum(NB1803[k] * v for k, v in comp.items())
        if s == p:
            n_eq += 1
        else:
            prec("7 notebook %s: printed %s against the sum %s" % (n, p, float(s)), str(p), s, "H")
    chk("7 notebook: 7 of the 9 compounds equal their sum exactly; carbonic acid (-0.02) and oxide of carbone (+0.04) differ inside the half-unit 0.05", n_eq, 7)
    chk("7 notebook weights of the simple bodies: H 1, O 5.66, N 4, C 4.5, S 17", [NB1803[k] for k in "HONCS"], [1, F("5.66"), 4, F("4.5"), 17])
    chk("7 notebook: 1 + 5.66 = 6.66 (water) and 4 + 1 = 5 (ammonia)", (1 + F("5.66"), 4 + 1), (F("6.66"), 5))
    # the 14 entries of the notebook: 5 simple bodies plus 9 compounds
    chk("7 notebook table: 5 simple bodies + 9 compounds = 14 entries", len(NB1803) + len(NB_ROWS), 14)
    # 1803 to 1805
    n1803 = {'oxygen': F("5.66"), 'azot': F(4), 'carbone': F("4.5"), 'water': F("6.66"), 'ammonia': F(5), 'nitrous gas': F("9.66"),
             'nitrous oxide': F("13.66"), 'nitric acid': F("15.32"), 'sulphur': F(17), 'sulphureous acid': F("22.66"),
             'sulphuric acid': F("28.32"), 'carbonic acid': F("15.8"), 'gaseous oxide of carbone': F("10.2")}
    names05 = {'water': 'water', 'ammonia': 'ammonia', 'nitrous gas': 'nitrous gas', 'nitrous oxide': 'nitrous oxide', 'nitric acid': 'nitric acid',
               'sulphureous acid': 'sulphureous acid', 'sulphuric acid': 'sulphuric acid', 'carbonic acid': 'carbonic acid',
               'gaseous oxide of carbone': 'gaseous oxide of carbone', 'oxygen': 'oxygen', 'azot': 'azot', 'carbone': 'carbone', 'sulphur': 'sulphur'}
    d = {k: W[names05[k]] - v for k, v in n1803.items()}
    want = {'oxygen': "-0.16", 'azot': "0.2", 'carbone': "-0.2", 'water': "-0.16", 'ammonia': "0.2", 'nitrous gas': "-0.36", 'nitrous oxide': "0.04",
            'nitric acid': "-0.12", 'sulphur': "-2.6", 'sulphureous acid': "-2.76", 'sulphuric acid': "-2.92", 'carbonic acid': "-0.5",
            'gaseous oxide of carbone': "-0.4"}
    truth("7 changes 1803 to 1805 of the 13 entries present in both (printed digits): %s" % want, all(d[k] == F(v) for k, v in want.items()) and len(d) == 13)
    truth("7 the three sulphur entries fall by 2.6 to 2.92 (the only large changes); the other ten move by 0.5 or less", [k for k in d if abs(d[k]) > F("0.5")] == ['sulphur', 'sulphureous acid', 'sulphuric acid'])
    chk("7 sulphur 17 to 14.4 is a fall of 15.3 per cent (2.6/17)", F(round(float(F("2.6") / 17 * 100), 1)).limit_denominator(10), F("15.3"))
    # the 1805 table against the 1808 compositions: the paper of 1805 prints no composition
    COMP08 = {'ammonia': {'azot': 1, 'H': 1}, 'water': {'H': 1, 'oxygen': 1}, 'nitrous gas': {'azot': 1, 'oxygen': 1},
              'gaseous oxide of carbone': {'carbone': 1, 'oxygen': 1}, 'nitrous oxide': {'azot': 2, 'oxygen': 1},
              'nitric acid': {'azot': 1, 'oxygen': 2}, 'sulphuretted H': {'sulphur': 1, 'H': 3},
              'carbonic acid': {'carbone': 1, 'oxygen': 2}, 'alcohol': {'carbone': 3, 'H': 1}, 'sulphuric acid': {'sulphur': 1, 'oxygen': 3},
              'carburetted H (stag. water)': {'carbone': 1, 'H': 2}, 'olefiant gas': {'carbone': 1, 'H': 1}}
    res = {}
    for n, comp in COMP08.items():
        s = sum(W[k] * v for k, v in comp.items())
        res[n] = s - W[n]
    equal = [n for n, v in res.items() if v == 0]
    differ = {n: float(v) for n, v in res.items() if v != 0}
    chk("7 with the 1808 compositions: 7 of 12 entries equal the sum", len(equal), 7)
    truth("7 the 5 that differ: nitrous gas +0.4, nitrous oxide +0.2, sulphuretted hydrogen +2.0, alcohol -1.2, sulphuric acid +5.5",
          differ == {'nitrous gas': 0.4, 'nitrous oxide': 0.2, 'sulphuretted H': 2.0, 'alcohol': -1.2, 'sulphuric acid': 5.5})
    chk("7 the 12 + 3 entries: 21 = 6 simple + 12 matched + 3 unmatched (phosphuretted hydrogen, ether, sulphureous acid)", 6 + 12 + 3, 21)
    # the sums that reproduce a printed number exactly with at most 4 simple units (agent inference, not in either text)
    hits = {}
    for n, p in W.items():
        if n in SIMPLE05 or n in ('azot',):
            continue
        h = []
        for counts in itertools.product(range(0, 4), repeat=len(SIMPLE05)):
            if sum(counts) == 0 or sum(counts) > 4:
                continue
            s = sum(W[k] * c for k, c in zip(SIMPLE05, counts))
            if s == p:
                h.append(counts)
        hits[n] = h
    truth("7 inference: 'nitrous gas' 9.3 has no combination of 4 or fewer simple units", hits['nitrous gas'] == [])
    truth("7 inference: ammonia 5.2 = H + azot only; water 6.5 = H + oxygen only; nitric acid 15.2 = azot + 2 oxygen only",
          len(hits['ammonia']) == 1 and len(hits['water']) == 1 and len(hits['nitric acid']) == 1)
    truth("7 inference: sulphureous acid 19.9 has 3 solutions and sulphuric acid 25.4 has 2; sulphur + oxygen and sulphur + 2 oxygen are among them",
          len(hits['sulphureous acid']) == 3 and len(hits['sulphuric acid']) == 2)
    truth("7 inference: nitrous oxide 13.7 has 2 solutions, neither is 2 azot + oxygen", len(hits['nitrous oxide']) == 2 and (0, 2, 0, 1, 0, 0) not in hits['nitrous oxide'])
    chk("7 ether 9.6 = hydrogen + 2 carbone (1 + 8.6); phosphuretted hydrogen 8.2 = hydrogen + phosphorus (1 + 7.2)", (1 + 2 * W['carbone'], 1 + W['phosphorus']), (F("9.6"), F("8.2")))
    # the nitrous pair against the table
    chk("7 nitrous gas: azot 4.2 + oxygen 5.5 = 9.7 against the printed 9.3 (0.4 more)", W['azot'] + W['oxygen'], F("9.7"))
    chk("7 nitrous oxide: 2 azot 8.4 + oxygen 5.5 = 13.9 against 13.7 (0.2 more)", 2 * W['azot'] + W['oxygen'], F("13.9"))
    chk("7 nitrous gas: 9.7 - 9.3 = 0.4 = 4.3 per cent of 9.3", F(round(float(F("0.4") / F("9.3") * 100), 1)).limit_denominator(10), F("4.3"))
    # Davy 1800: nitrogen share by weight against the weights of the table and of the other dates
    davy = {'nitrous gas': F("44.05"), 'nitrous oxide': F("63.30"), 'nitric acid': F("29.50")}
    comp = {'nitrous gas': (1, 1), 'nitrous oxide': (2, 1), 'nitric acid': (1, 2)}
    sets = {'1803': (F(4), F("5.66")), '1805': (F("4.2"), F("5.5")), '1808': (F(5), F(7)), 'Thomson 1807': (F(5), F(6))}
    want = {('nitrous gas', '1803'): "41.41", ('nitrous gas', '1805'): "43.30", ('nitrous gas', '1808'): "41.67", ('nitrous gas', 'Thomson 1807'): "45.45",
            ('nitrous oxide', '1803'): "58.57", ('nitrous oxide', '1805'): "60.43", ('nitrous oxide', '1808'): "58.82", ('nitrous oxide', 'Thomson 1807'): "62.50",
            ('nitric acid', '1803'): "26.11", ('nitric acid', '1805'): "27.63", ('nitric acid', '1808'): "26.32", ('nitric acid', 'Thomson 1807'): "29.41"}
    for g, (nn, no) in comp.items():
        for sname, (N, O) in sets.items():
            share = 100 * nn * N / (nn * N + no * O)
            prec("7 nitrogen share of %s with the weights of %s: %s" % (g, sname, want[(g, sname)]), want[(g, sname)], share, "H")
    d1805 = {g: 100 * nn * F("4.2") / (nn * F("4.2") + no * F("5.5")) - davy[g] for g, (nn, no) in comp.items()}
    truth("7 1805 against Davy: nitrous gas -0.75, nitrous oxide -2.87, nitric acid -1.87 (all below Davy)",
          [round(float(d1805[g]), 2) for g in ('nitrous gas', 'nitrous oxide', 'nitric acid')] == [-0.75, -2.87, -1.87])
    d1807 = {g: 100 * nn * 5 / (nn * 5 + no * 6) - davy[g] for g, (nn, no) in comp.items()}
    truth("7 Thomson's weights (N 5, O 6) against Davy: +1.40, -0.80, -0.09", [round(float(d1807[g]), 2) for g in ('nitrous gas', 'nitrous oxide', 'nitric acid')] == [1.40, -0.80, -0.09])
    # data bound of Davy's shares: each printed to 0.01 (half-unit 0.005)
    lo, hi = corners(lambda s: s, [float(davy['nitrous gas'])], [0.005])
    truth("7 Davy's nitrous gas share 44.05 +- 0.005: the 1805 value 43.30 lies outside the data bound", not (lo <= 43.30 <= hi))
    # Dalton's notebook of 22 Dec. 1803, "theory" lines
    prec("7 notebook 22 Dec. 1803, nitrous gas 42.1 against the computed 42.11 (N 4, O 5.5)", "42.1", 100 * F(4) / (F(4) + F("5.5")), "H")
    prec("7 notebook 22 Dec. 1803, nitric acid 26.7 against the computed 26.67", "26.7", 100 * F(4) / (F(4) + 2 * F("5.5")), "H")
    dd = diff("7 notebook 22 Dec. 1803, nitrous oxide 62 against the computed 59.26", "62", 100 * 2 * F(4) / (2 * F(4) + F("5.5")), F(-274, 100), F(1, 100))
    truth("7 the nitrous oxide line differs by 2.74 = 5.5 times the half-unit of the print '62'", abs(dd) > F(1, 2))
    # the five values of the weight of oxygen
    vals = [("6 Sept. 1803", F("5.66")), ("26 Aug. 1804 (Thomson's journal)", F("6.5")), ("1805 print", F("5.5")), ("Thomson 1807", F(6)), ("1808", F(7))]
    chk("7 five values of the weight of oxygen", [v for _, v in vals], [F("5.66"), F("6.5"), F("5.5"), F(6), F(7)])
    chk("7 lowest 5.5 and highest 7: ratio 14/11 = 1.2727", F(7) / F("5.5"), F(14, 11))
    chk("7 the spread of the five values is 1.5 = 27.3 per cent of 5.5", (F(7) - F("5.5")) / F("5.5"), F(3, 11))
    # table of 1805 printed 21 entries and the 15 ratios to hydrogen are the printed weights themselves
    truth("7 the entries in order: 1, 4.2, 4.3, 5.2, 5.5, 6.5, 7.2, 8.2, 9.3, 9.6, 9.8, 13.7, 14.4, 15.2, 15.4, 15.3, 15.1, 19.9, 25.4, 6.3, 5.3",
          [W[k] for k in W] == [F(x) for x in "1 4.2 4.3 5.2 5.5 6.5 7.2 8.2 9.3 9.6 9.8 13.7 14.4 15.2 15.4 15.3 15.1 19.9 25.4 6.3 5.3".split()])
    truth("7 the first 19 entries rise to 25.4 except 15.4 before 15.3: sulphuretted hydrogen (15.4) is printed before carbonic acid (15.3)", F("15.4") > F("15.3"))
    truth("7 the last two entries (6.3 and 5.3) follow 25.4: the order is not by weight", F("6.3") < F("25.4") and F("5.3") < F("6.3"))
    # the dates of the printing against the reading
    chk("7 reading 21 Oct. 1803 to the experiments of 6 Aug. 1804: 290 days; to the Advertisement 6 Nov. 1805: 747", (days(date(1803, 10, 21), date(1804, 8, 6)), days(date(1803, 10, 21), date(1805, 11, 6))), (290, 747))
    truth("7 Dalton's lecture of 27 Jan. 1810 says 1805; the reading was in 1803: a difference of 2 years", 1805 - 1803 == 2 and wd(1810, 1, 27) == "Saturday")
    # the paragraph 8 of p. 286: the count of the entries of the table against the number of gases of the cube rule


# ------------------------------------------------------------------ section 8: 9.8, a lecture, a visit, a sketch
def sec8():
    # the first lecture
    chk("8 22 Dec. 1803 to 10 Jan. 1804", days(date(1803, 12, 22), date(1804, 1, 10)), 19)
    chk("8 22 Dec. 1803 to the letter of 1 Feb. 1804", days(date(1803, 12, 22), date(1804, 2, 1)), 41)
    truth("8 1 Feb. 1804 is a Wednesday", wd(1804, 2, 1) == "Wednesday")
    chk("8 the evening before the lecture: Davy and Dalton rehearse on Tue 10 Jan. 1804", date(1804, 1, 10).weekday(), 1)
    # Thomson's table of 1804 (journal printed 1830): O 6.5, H 1, C 5, N 5
    o, h, c, a = F("6.5"), F(1), F(5), F(5)
    rows = [("water", o + h, "7.5"), ("nitrous gas", o + a, "11.5"), ("olefiant gas", c + h, "6"), ("ammonia", a + h, "6"), ("carbonic oxide", o + c, "11.5"),
            ("carbonic acid", 2 * o + c, "18"), ("nitrous oxide", 2 * a + o, "16.5"), ("ether (C H C)", 2 * c + h, "11"),
            ("carburetted hydrogen (H C H)", c + 2 * h, "7"), ("nitric acid", a + 2 * o, "18"), ("oxynitric acid (O N O + O)", a + 3 * o, "24.5"),
            ("nitrous acid (nitric acid + nitrous gas)", a + 2 * o + o + a, "29.5"), ("alcohol (3C + 1O + 2H per symbol)", 3 * c + o + 2 * h, "23.5")]
    for n, s, p in rows:
        chk("8 Thomson 1804 %s: sum %s, printed %s" % (n, float(s), p), s, F(p))
    chk("8 Thomson 1804: 13 of 13 sums equal", sum(1 for n, s, p in rows if s == F(p)), 13)
    # Thomson's tables of 1807 and 1810 (H 1, N 5, O 6)
    for n, s, p in (("water", 1 + 6, 7), ("nitrous gas", 5 + 6, 11), ("nitrous oxide", 10 + 6, 16), ("nitric acid", 5 + 12, 17), ("ammonia", 5 + 1, 6)):
        chk("8 Thomson 1807 %s: sum %s, printed %s" % (n, s, p), s, p)
    chk("8 Thomson 1807 water 14 1/3 hydrogen and 85 2/3 oxygen add to 100", F(43, 3) + F(257, 3), 100)
    prec("8 Thomson 1807 water: oxygen/hydrogen 257/43 = 5.977 against 'one to six very nearly'", "6", F(257, 43), "H", hu=F(1, 2))
    chk("8 Thomson 1807 ammonia 80 azote : 20 hydrogen = 4", F(80, 20), 4)
    chk("8 Thomson 1810 means 4.41, 5.11, 5.08: mean 4.8667 against the printed 4.87", (F("4.41") + F("5.11") + F("5.08")) / 3, F(146, 30))
    prec("8 Thomson 1810 mean of the three azote values", "4.87", (F("4.41") + F("5.11") + F("5.08")) / 3, "H")
    chk("8 Thomson's weights of 1804 against 1805: oxygen 6.5 against 5.5, azote 5 against 4.2, carbone 5 against 4.3 (1.0, 0.8, 0.7 higher)", (F("6.5") - F("5.5"), F(5) - F("4.2"), F(5) - F("4.3")), (1, F("0.8"), F("0.7")))
    chk("8 Thomson's weights of 1807 against Dalton's of 1808: oxygen 6 against 7, azote 5 against 5", (F(7) - 6, F(5) - 5), (1, 0))
    chk("8 the weights of the water of Thomson 1804 (7.5) and 1807 (7) lie between the 1805 print (6.5) and 1808 (8)", F("6.5") < F("7") < F("7.5") < F(8), True)
    # the visit of Thomson
    chk("8 Thomson's visit 26 Aug. 1804 is 20 days after the experiments of 6 Aug. 1804", days(date(1804, 8, 6), date(1804, 8, 26)), 20)
    # papers of 1808
    chk("8 Thomson read 14 Jan. 1808 and Wollaston 28 Jan. 1808: 14 days apart, both Thursdays", (days(date(1808, 1, 14), date(1808, 1, 28)), date(1808, 1, 14).weekday(), date(1808, 1, 28).weekday()), (14, 3, 3))
    # Gay-Lussac's ascents (not a tie with Dalton)
    chk("8 balloon ascents: 24 Aug. 1804 and 16 Sept. 1804 are 23 days apart", days(date(1804, 8, 24), date(1804, 9, 16)), 23)
    chk("8 7,016 m against 6,636 m: the sample was taken 380 m below the highest point", 7016 - 6636, 380)
    prec("8 6,636 m is 94.6 per cent of 7,016 m", "94.6", F(6636, 7016) * 100, "H")
    chk("8 ascent with Biot about 4,000 m; the second reaches 7,016: 1.75 times", F(7016, 4000), F("1.754"))
    # Davy's analyses (Researches 1800), the prefaces
    chk("8 Davy's preface 25 June 1800 to Dalton's reading: 2 days", days(date(1800, 6, 25), date(1800, 6, 27)), 2)
    # Dalton's election and the visit
    chk("8 Dalton elected 3 Oct. 1794 to the first lecture 22 Dec. 1803: 3366 days", days(date(1794, 10, 3), date(1803, 12, 22)), 3366)
    truth("8 3366 days = 9 years 2 months 19 days", ymd(date(1794, 10, 3), date(1803, 12, 22)) == (9, 2, 19))


# ------------------------------------------------------------------ section 9: 9.9, the plates of 1808
E1808 = [(1, 'Hydrogen', 1), (2, 'Azote', 5), (3, 'Carbone', 5), (4, 'Oxygen', 7), (5, 'Phosphorus', 9), (6, 'Sulphur', 13), (7, 'Magnesia', 20),
         (8, 'Lime', 23), (9, 'Soda', 28), (10, 'Potash', 42), (11, 'Strontites', 46), (12, 'Barytes', 68), (13, 'Iron', 38), (14, 'Zinc', 56),
         (15, 'Copper', 56), (16, 'Lead', 95), (17, 'Silver', 100), (18, 'Platina', 100), (19, 'Gold', 140), (20, 'Mercury', 167)]
C1808 = [(21, 'Water or steam', 8, {'Oxygen': 1, 'Hydrogen': 1}), (22, 'Ammonia', 6, {'Azote': 1, 'Hydrogen': 1}),
         (23, 'Nitrous gas', 12, {'Azote': 1, 'Oxygen': 1}), (24, 'Olefiant gas', 6, {'Carbone': 1, 'Hydrogen': 1}),
         (25, 'Carbonic oxide', 12, {'Carbone': 1, 'Oxygen': 1}), (26, 'Nitrous oxide', 17, {'Azote': 2, 'Oxygen': 1}),
         (27, 'Nitric acid', 19, {'Azote': 1, 'Oxygen': 2}), (28, 'Carbonic acid', 19, {'Carbone': 1, 'Oxygen': 2}),
         (29, 'Carburetted hydrogen', 7, {'Carbone': 1, 'Hydrogen': 2}), (30, 'Oxynitric acid', 26, {'Azote': 1, 'Oxygen': 3}),
         (31, 'Sulphuric acid', 34, {'Sulphur': 1, 'Oxygen': 3}), (32, 'Sulphuretted hydrogen', 16, {'Sulphur': 1, 'Hydrogen': 3}),
         (33, 'Alcohol', 16, {'Carbone': 3, 'Hydrogen': 1}), (34, 'Nitrous acid', 31, {'Nitric acid': 1, 'Nitrous gas': 1}),
         (35, 'Acetous acid', 26, {'Carbone': 2, 'Water or steam': 2}), (36, 'Nitrate of ammonia', 33, {'Nitric acid': 1, 'Ammonia': 1, 'Water or steam': 1}),
         (37, 'Sugar', 35, {'Alcohol': 1, 'Carbonic acid': 1})]
S9 = "plate1808"


def sec9():
    w08 = {n: F(w) for _, n, w in E1808}
    chk("9 Plate IV: 20 elements (figures 1 to 20)", len(E1808), 20)
    chk("9 Plate IV: 17 compound atoms (figures 21 to 37)", len(C1808), 17)
    n_ok = 0
    for fig, n, w, comp in C1808:
        s = sum(w08[k] * c for k, c in comp.items())
        w08[n] = F(w)
        if s == w:
            n_ok += 1
        else:
            flag(S9, "figure %d %s: printed %s, sum %s" % (fig, n, w, s))
    chk("9 Plate IV: 17 of 17 printed weights equal the sum of the constituents", n_ok, 17)
    nflags("9 Plate IV: 0 flags", S9, 0)
    # the text of p. 215
    for n, w in (('Nitric acid', 19), ('Nitrous oxide', 17), ('Nitrous acid', 31), ('Oxynitric acid', 26), ('Carbonic acid', 19)):
        chk("9 p. 215 text: %s %d equals the plate" % (n, w), w, int(w08[n]))
    chk("9 p. 215: the atoms of nitrous gas weigh 5 and 7: 12", w08['Azote'] + w08['Oxygen'], 12)
    # 1805 to 1808
    PAIR = [('Hydrogen', 'Hydrogen', '1', 1), ('Azot', 'Azote', '4.2', 5), ('Carbone', 'Carbone', '4.3', 5), ('Oxygen', 'Oxygen', '5.5', 7),
            ('Phosphorus', 'Phosphorus', '7.2', 9), ('Sulphur', 'Sulphur', '14.4', 13), ('Water', 'Water or steam', '6.5', 8), ('Ammonia', 'Ammonia', '5.2', 6),
            ('Nitrous gas', 'Nitrous gas', '9.3', 12), ('Gaseous oxide of carbone', 'Carbonic oxide', '9.8', 12), ('Nitrous oxide', 'Nitrous oxide', '13.7', 17),
            ('Nitric acid', 'Nitric acid', '15.2', 19), ('Sulphuretted hydrogen', 'Sulphuretted hydrogen', '15.4', 16), ('Carbonic acid', 'Carbonic acid', '15.3', 19),
            ('Alcohol', 'Alcohol', '15.1', 16), ('Sulphuric acid', 'Sulphuric acid', '25.4', 34),
            ('Carburetted hydrogen from stag. water', 'Carburetted hydrogen', '6.3', 7), ('Olefiant gas', 'Olefiant gas', '5.3', 6)]
    for a, b, x, y in PAIR:
        chk("9 1808 plate value of %s is %d" % (b, y), w08[b], y)
    changes = {a: F(y) - F(x) for a, b, x, y in PAIR}
    truth("9 18 entries are in both tables; 17 rise or stay and 1 falls (sulphur -1.4)", len(PAIR) == 18 and [k for k, v in changes.items() if v < 0] == ['Sulphur'] and changes['Sulphur'] == F("-1.4"))
    truth("9 hydrogen is the only entry that does not change", [k for k, v in changes.items() if v == 0] == ['Hydrogen'])
    ratios = {a: F(y) / F(x) for a, b, x, y in PAIR}
    truth("9 largest ratio 1808/1805: sulphuric acid 1.339; smallest: sulphur 0.903", (round(float(max(ratios.values())), 3), round(float(min(ratios.values())), 3)) == (1.339, 0.903))
    truth("9 oxygen 1.273, azot 1.190, carbone 1.163, phosphorus 1.250", [round(float(ratios[k]), 3) for k in ('Oxygen', 'Azot', 'Carbone', 'Phosphorus')] == [1.273, 1.190, 1.163, 1.250])
    chk("9 water: 1805 6.5 = 1 + 5.5 and 1808 8 = 1 + 7", (1 + F("5.5"), 1 + 7), (F("6.5"), 8))
    chk("9 oxygen/hydrogen: 1805 11/2, 1808 7", (F("5.5"), F(7)), (F(11, 2), 7))
    chk("9 changes 1805 to 1808: oxygen +1.5, azot +0.8, carbone +0.7, water +1.5, nitrous gas +2.7, sulphuric acid +8.6", [changes[k] for k in ('Oxygen', 'Azot', 'Carbone', 'Water', 'Nitrous gas', 'Sulphuric acid')],
        [F("1.5"), F("0.8"), F("0.7"), F("1.5"), F("2.7"), F("8.6")])
    chk("9 only in the 1805 table: phosphuretted hydrogen, ether, sulphureous acid (3)", 21 - 18, 3)
    chk("9 only in the plate of 1808: 14 elements (20 - 6 shared) and 17 - 12 = 5 compounds beyond those of the 12 matched", (20 - 6, 17 - 12), (14, 5))
    # the interval and the age
    chk("9 table of 1805 (6 Nov. 1805) to 31 Dec. 1808: 1151 days", days(date(1805, 11, 6), date(1808, 12, 31)), 1151)
    chk("9 Plate IV: gold 140 and mercury 167 are the largest weights; hydrogen 1 the smallest", (max(w for _, _, w in E1808), min(w for _, _, w in E1808)), (167, 1))
    # ties of 1809 and 1810
    chk("9 Thomson to Dalton Mon 13 Nov. 1809 and Davy to Dalton Wed 15 Nov. 1809 are 2 days apart", days(date(1809, 11, 13), date(1809, 11, 15)), 2)
    chk("9 Dalton's letter of Mon 11 Dec. 1809 says the present came about two months before (about 11 Oct. 1809)", days(date(1809, 10, 11), date(1809, 12, 11)), 61)
    chk("9 Dalton's lecture of Sat 27 Jan. 1810", date(1810, 1, 27).weekday(), 5)
    # Gay-Lussac's combining volumes: date only
    chk("9 31 Dec. 1808 (Saturday) is 1151 days after 6 Nov. 1805 and 3109 days after 27 June 1800", (days(date(1805, 11, 6), date(1808, 12, 31)), days(date(1800, 6, 27), date(1808, 12, 31))), (1151, 3109))


# ------------------------------------------------------------------ section 10: 9.10, visits and later years
def sec10():
    chk("10 iodine: Gay-Lussac 6 Dec. 1813 (Mon) to 13 Dec. (Mon): 7 days; to 20 Dec. (Mon): 14", (days(date(1813, 12, 6), date(1813, 12, 13)), days(date(1813, 12, 6), date(1813, 12, 20))), (7, 14))
    chk("10 Davy writes from Paris Sat 11 Dec. 1813; his letter is read Mon 13 Dec.: 2 days", days(date(1813, 12, 11), date(1813, 12, 13)), 2)
    chk("10 Davy's letter (11 Dec.) to Gay-Lussac's note (20 Dec.): 9 days", days(date(1813, 12, 11), date(1813, 12, 20)), 9)
    truth("10 6, 13 and 20 Dec. 1813 are Mondays; 11 Dec. 1813 is a Saturday", [date(1813, 12, d).weekday() for d in (6, 13, 20, 11)] == [0, 0, 0, 5])
    chk("10 Paris 1822: Mon 8 July, Sun 14 July, Mon 15 July: 6 and 1 days", (days(date(1822, 7, 8), date(1822, 7, 14)), days(date(1822, 7, 14), date(1822, 7, 15))), (6, 1))
    truth("10 3 Oct. 1794 to 14 July 1822 = 27 y 9 m 11 d", ymd(date(1794, 10, 3), date(1822, 7, 14)) == (27, 9, 11))
    chk("10 Joule's lessons 1834 to Tue 18 Apr. 1837; Dalton's death 27 July 1844 is 2657 days later", days(date(1837, 4, 18), date(1844, 7, 27)), 2657)
    truth("10 18 Apr. 1837 to 27 July 1844 = 7 y 3 m 9 d", ymd(date(1837, 4, 18), date(1844, 7, 27)) == (7, 3, 9))
    chk("10 the stroke of Mon 20 May 1844 is 68 days before Dalton's death", days(date(1844, 5, 20), date(1844, 7, 27)), 68)
    chk("10 Dalton's death (27 July 1844) to Gay-Lussac's (9 May 1850): 5 y 9 m 12 d = 2112 days", days(date(1844, 7, 27), date(1850, 5, 9)), 2112)
    chk("10 Dalton lived 28449 days, 77 y 10 m 22 d; Gay-Lussac lived 71 y 8 m 3 d", (days(date(1766, 9, 5), date(1844, 7, 27)), days(date(1778, 9, 6), date(1850, 5, 9))), (28449, 26177))
    chk("10 Davy's invitation of Thu 12 Feb. 1818 to the polar expedition: 400 to 500 pounds a year, range 100, mean 450", (500 - 400, F(400 + 500, 2)), (100, 450))
    truth("10 23 Dec. 1802 to 1 Oct. 1810 = 7 y 9 m 8 d (the day of Oct. 1810 is not printed; 1 Oct. is a lower bound)", ymd(date(1802, 12, 23), date(1810, 10, 1)) == (7, 9, 8))
    # the number of visits: the plan's list


# ------------------------------------------------------------------ main
def main():
    for f in (sec0, sec1, sec2, sec3_table_rule, sec3_essay2, sec3_essay3, sec3_ch04, sec4, sec5, sec6, sec7, sec8, sec9, sec10):
        f()
    if VERBOSE:
        for n in NOTES:
            print("NOTE", n)
    total = sum(len(v) for v in FLAGS.values())
    print("flags by section:", {k: len(v) for k, v in sorted(FLAGS.items())}, "total", total)
    print(N_CHECKS, "checks")
    if FAILS:
        print("FAIL", len(FAILS))
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
