"""code/ch09/ep910_numbers.py  --  chapter 9, episode 9.10 (Paris and Manchester, 1813 to 1844: visits).
Standalone: inline data, exact Fractions. Every number printed in ch09/ep910.md that is not a printed number comes from a section of this file.
Inputs are the dates of documents: Journal des mines vol. 35 (1814, OCR of the reprint: the day digits of the reading of 20 Dec. 1813 are damaged and
are read from the other extracts); Dalton's journal of July 1822 as printed by W. C. Henry, pp. 164 to 165 (page images read); Davy's letter of
12 Feb. 1818 and Dalton's reply, W. C. Henry pp. 161 to 162 (page images read); Dalton's election and refusals, W. C. Henry p. 163 (page image read);
Reynolds 1892 on Joule's lessons (OCR); Roscoe and Ransome on the strokes and the death (OCR); Arago 1855 on Gay-Lussac (p. 2 page image; the death, OCR).
Birth dates: Dalton 5 Sept. 1766 (type H); Gay-Lussac 6 Sept. 1778 (Arago, page image) or 6 Dec. 1778 (later texts); Davy 17 Dec. 1778 (as in chapter 8, OCR).
Run:  python -X utf8 -I code/ch09/ep910_numbers.py      (add -v to print the values; last line PASS)
Sections: 0 iodine, 1813; 1 Paris, July 1822; 2 Davy's invitation of 1818 and the Royal Society; 3 Joule's lessons; 4 the strokes and the deaths;
5 ages at each event."""
import sys
from datetime import date
from fractions import Fraction as F

VERBOSE = "-v" in sys.argv
N = 0
FAILS = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    if isinstance(got, (tuple, list)):
        ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        if not ok:
            FAILS.append(f"{label}: got {got!r}, want {want!r}")
    elif abs(F(got) - F(want)) > F(tol):
        FAILS.append(f"{label}: got {float(F(got))!r}, want {float(F(want))!r}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def say(*a):
    if VERBOSE:
        print(*a)


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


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


def days(d1, d2):
    return (d2 - d1).days


DALTON = date(1766, 9, 5)       # type H
GL_SEP = date(1778, 9, 6)       # Arago, p. 2 (image)
GL_DEC = date(1778, 12, 6)      # later texts
DAVY = date(1778, 12, 17)       # as in chapter 8


# ---- §0 iodine, 1813 ----------------------------------------------------------------------------------------------------------
def sec0():
    truth("0 6, 13 and 20 Dec. 1813 are Mondays; 11 Dec. 1813 is a Saturday; 29 Nov. 1813 is a Monday",
          [wd(1813, 12, d) for d in (6, 13, 20, 11)] == ["Monday", "Monday", "Monday", "Saturday"] and wd(1813, 11, 29) == "Monday")
    chk("0 Gay-Lussac's reading (6 Dec.) to Davy's letter being read (13 Dec.): 7 days; to Gay-Lussac's note (20 Dec.): 14 days",
        (days(date(1813, 12, 6), date(1813, 12, 13)), days(date(1813, 12, 6), date(1813, 12, 20))), (7, 14))
    chk("0 Davy's letter (written 11 Dec.) to its reading (13 Dec.): 2 days; to Gay-Lussac's note (20 Dec.): 9 days",
        (days(date(1813, 12, 11), date(1813, 12, 13)), days(date(1813, 12, 11), date(1813, 12, 20))), (2, 9))
    chk("0 6 Dec. to 11 Dec.: 5 days (Davy wrote 5 days after Gay-Lussac's first reading)", days(date(1813, 12, 6), date(1813, 12, 11)), 5)
    chk("0 Clement's naming at the Institut: 29 Nov. (secondary texts) against 6 Dec. (Arago): 7 days apart", days(date(1813, 11, 29), date(1813, 12, 6)), 7)
    truth("0 1 Aug. 1814 (Gay-Lussac's full memoir, Arago and secondary texts) is a Monday", wd(1814, 8, 1) == "Monday")
    chk("0 6 Dec. 1813 to 1 Aug. 1814 = 238 days; 20 Dec. 1813 to 1 Aug. 1814 = 224 days",
        (days(date(1813, 12, 6), date(1814, 8, 1)), days(date(1813, 12, 20), date(1814, 8, 1))), (238, 224))
    truth("0 the three readings of Dec. 1813 are on Mondays, as is 21 Jan. 1805 and as are 8 and 15 July 1822; 31 Jan. 1802 is a Sunday",
          [wd(1805, 1, 21), wd(1822, 7, 8), wd(1822, 7, 15)] == ["Monday"] * 3 and wd(1802, 1, 31) == "Sunday")
    truth("0 Gay-Lussac at 6 Dec. 1813: 35 y 3 m 0 d by Arago's date, 35 y 0 m 0 d by the later date",
          (ymd(GL_SEP, date(1813, 12, 6)), ymd(GL_DEC, date(1813, 12, 6))) == ((35, 3, 0), (35, 0, 0)))
    truth("0 Davy at 11 Dec. 1813: 34 y 11 m 24 d", ymd(DAVY, date(1813, 12, 11)) == (34, 11, 24))


# ---- §1 Paris, July 1822 -----------------------------------------------------------------------------------------------------
def sec1():
    truth("1 6 July 1822 is a Saturday, 7 July a Sunday, 8 July a Monday, 14 July a Sunday, 15 July a Monday",
          [wd(1822, 7, d) for d in (6, 7, 8, 14, 15)] == ["Saturday", "Sunday", "Monday", "Sunday", "Monday"])
    chk("1 8 July to 14 July: 6 days; 14 July to 15 July: 1 day; 7 July to 8 July: 1 day; 8 July to 15 July: 7 days; 6 July to 15 July: 9 days",
        (days(date(1822, 7, 8), date(1822, 7, 14)), days(date(1822, 7, 14), date(1822, 7, 15)), days(date(1822, 7, 7), date(1822, 7, 8)),
         days(date(1822, 7, 8), date(1822, 7, 15)), days(date(1822, 7, 6), date(1822, 7, 15))), (6, 1, 1, 7, 9))
    chk("1 the journal as printed has 5 dated entries (6, 7, 8, 14, 15 July) in 10 days counted from the 6th to the 15th inclusive", (5, days(date(1822, 7, 6), date(1822, 7, 15)) + 1), (5, 10))
    # the times Dalton writes: 8 July half an hour; 14 July an hour (Gay-Lussac and Humboldt); 15 July an hour
    chk("1 the hours that Dalton writes with Gay-Lussac in the three entries: 0.5 + 1 + 1 = 2.5 (14 July shared with Humboldt)", F(1, 2) + 1 + 1, F(5, 2))
    chk("1 the sitting of the Institut on 8 July: 'from 3 to 5 o'clock' = 2 hours", 5 - 3, 2)
    names = ["Breguet", "Arago", "Fresnel", "Bonsdorf", "Nordenskiold", "Abbe Gregoire", "Laplace", "Berthollet", "Biot", "Fourier", "Gay-Lussac",
             "Humboldt", "Thenard", "Edwards", "Ampere", "Welter", "Cuvier", "Pelletan", "Vauquelin", "Payant"]
    chk("1 persons named as seen, visited or dined with in the entries of pp. 164 to 165 (a count by this book): 20", len(set(names)), 20)
    truth("1 Dalton at 7, 8 and 14 July 1822: 55 y 10 m 2 d, 55 y 10 m 3 d, 55 y 10 m 9 d",
          [ymd(DALTON, date(1822, 7, d)) for d in (7, 8, 14)] == [(55, 10, 2), (55, 10, 3), (55, 10, 9)])
    truth("1 Dalton at 15 July 1822: 55 y 10 m 10 d", ymd(DALTON, date(1822, 7, 15)) == (55, 10, 10))
    truth("1 Gay-Lussac at 14 July 1822: 43 y 10 m 8 d by Arago's birth date; 43 y 7 m 8 d by the later date",
          (ymd(GL_SEP, date(1822, 7, 14)), ymd(GL_DEC, date(1822, 7, 14))) == ((43, 10, 8), (43, 7, 8)))
    truth("1 Dalton is older than Gay-Lussac by 12 y 0 m 1 d (Arago's date) or 12 y 3 m 1 d (the later date)",
          (ymd(DALTON, GL_SEP), ymd(DALTON, GL_DEC)) == ((12, 0, 1), (12, 3, 1)))
    truth("1 Dalton a member of the Manchester Society (elected 3 Oct. 1794) for 27 y 9 m 11 d on 14 July 1822", ymd(date(1794, 10, 3), date(1822, 7, 14)) == (27, 9, 11))
    truth("1 3 Oct. 1794 is a Friday", wd(1794, 10, 3) == "Friday")
    chk("1 the election to the Royal Society, 'not earlier than March 1822' (Henry): at most 129 days before 8 July 1822", days(date(1822, 3, 1), date(1822, 7, 8)), 129)
    chk("1 the French Academy: elected 1816 (Henry) against Dalton's letter of 30 Oct. 1817 ('lately'; diploma 'a few months ago'): 1 year apart in the two statements", 1817 - 1816, 1)
    chk("1 from the Academy (1816 by Henry) to the visit of 1822: 6 calendar years; from 30 Oct. 1817 to 8 July 1822: 1712 days",
        (1822 - 1816, days(date(1817, 10, 30), date(1822, 7, 8))), (6, 1712))
    truth("1 30 Oct. 1817 is a Thursday", wd(1817, 10, 30) == "Thursday")


# ---- §2 Davy's invitation of 1818 and the Royal Society --------------------------------------------------------------------------
def sec2():
    truth("2 12 Feb. 1818 is a Thursday", wd(1818, 2, 12) == "Thursday")
    chk("2 400 or 500 pounds a year: range 100 and mean 450 (printed alternatives, not a measurement)", (500 - 400, F(400 + 500, 2)), (100, 450))
    chk("2 'the 12th instant' means the same month: Dalton's reply is dated 12 to 28 Feb. 1818, 0 to 16 days after Davy's letter", days(date(1818, 2, 12), date(1818, 2, 28)), 16)
    chk("2 Davy: the voyage 'may last from one to two years', 'most probably only three or four months', the whole year's salary 'will be allowed'; for a voyage of 3 to 4 months and a whole year's salary of 400 to 500 pounds, the pay for each month of voyage is 100 to 166.67 pounds",
        (F(400, 4), F(500, 3)), (100, F(500, 3)))
    truth("2 Davy at 12 Feb. 1818: 39 y 1 m 26 d; Dalton at 12 Feb. 1818: 51 y 5 m 7 d", (ymd(DAVY, date(1818, 2, 12)), ymd(DALTON, date(1818, 2, 12))) == ((39, 1, 26), (51, 5, 7)))
    chk("2 Dalton: 'In 1810 I was solicited by Davy' and 'In 1822 some of my friends proposed me': 12 calendar years apart; the Addenda are of 1840, 18 years after 1822",
        (1822 - 1810, 1840 - 1822), (12, 18))
    chk("2 the dedication of Henry's sixth edition is of Oct. 1810; from 23 Dec. 1802 (Henry's paper) it is at least 7 y 9 m 8 d, that is at least 2839 days", days(date(1802, 12, 23), date(1810, 10, 1)), 2839)
    truth("2 the 2839 days are 7 y 9 m 8 d", ymd(date(1802, 12, 23), date(1810, 10, 1)) == (7, 9, 8))


# ---- §3 Joule's lessons --------------------------------------------------------------------------------------------------------
def sec3():
    truth("3 18 Apr. 1837 is a Tuesday", wd(1837, 4, 18) == "Tuesday")
    truth("3 Dalton at 18 Apr. 1837: 70 y 7 m 13 d", ymd(DALTON, date(1837, 4, 18)) == (70, 7, 13))
    chk("3 18 Apr. 1837 to 27 July 1844 = 2657 days = 7 y 3 m 9 d", days(date(1837, 4, 18), date(1844, 7, 27)), 2657)
    truth("3 the same interval is 7 y 3 m 9 d", ymd(date(1837, 4, 18), date(1844, 7, 27)) == (7, 3, 9))
    chk("3 from the stroke of 18 Apr. 1837 to the second seizure of 20 May 1844: 7 y 1 m 2 d = 2589 days", days(date(1837, 4, 18), date(1844, 5, 20)), 2589)
    truth("3 the same interval is 7 y 1 m 2 d", ymd(date(1837, 4, 18), date(1844, 5, 20)) == (7, 1, 2))
    # twice a week, one hour, for two years (Reynolds): an upper count of hours if no week were missed
    chk("3 Reynolds: 'twice a week for one hour' and 'at the end of two years': at most 2 x 52 x 2 = 208 hours, with 'some short breaks' fewer", 2 * 52 * 2, 208)
    truth("3 1834 to 18 Apr. 1837: from 2 y 4 m 17 d (if the lessons began on 1 Dec. 1834) to 3 y 3 m 17 d (if on 1 Jan. 1834); the day of the first lesson is not printed",
          (ymd(date(1834, 12, 1), date(1837, 4, 18)), ymd(date(1834, 1, 1), date(1837, 4, 18))) == ((2, 4, 17), (3, 3, 17)))
    chk("3 the diary entry of 12 Apr. 1838 is 359 days after the stroke", days(date(1837, 4, 18), date(1838, 4, 12)), 359)
    truth("3 12 Apr. 1838 is a Thursday", wd(1838, 4, 12) == "Thursday")


# ---- §4 the strokes and the deaths -------------------------------------------------------------------------------------------------
def sec4():
    truth("4 20 May 1844 is a Monday; 27 July 1844 is a Saturday; 15 July 1844 is a Monday", (wd(1844, 5, 20), wd(1844, 7, 27), wd(1844, 7, 15)) == ("Monday", "Saturday", "Monday"))
    chk("4 the second seizure of 20 May 1844 is 68 days before the death of 27 July 1844", days(date(1844, 5, 20), date(1844, 7, 27)), 68)
    chk("4 the last entry in the account book (15 July 1844) is 12 days before the death", days(date(1844, 7, 15), date(1844, 7, 27)), 12)
    chk("4 Dalton lived 28449 days", days(DALTON, date(1844, 7, 27)), 28449)
    truth("4 Dalton at death: 77 y 10 m 22 d", ymd(DALTON, date(1844, 7, 27)) == (77, 10, 22))
    truth("4 9 May 1850 is a Thursday; 11 May 1850 is a Saturday", (wd(1850, 5, 9), wd(1850, 5, 11)) == ("Thursday", "Saturday"))
    chk("4 death of Dalton to death of Gay-Lussac: 2112 days", days(date(1844, 7, 27), date(1850, 5, 9)), 2112)
    truth("4 the same interval is 5 y 9 m 12 d", ymd(date(1844, 7, 27), date(1850, 5, 9)) == (5, 9, 12))
    truth("4 Gay-Lussac at death: 71 y 8 m 3 d by Arago's date, 71 y 5 m 3 d by the later date",
          (ymd(GL_SEP, date(1850, 5, 9)), ymd(GL_DEC, date(1850, 5, 9))) == ((71, 8, 3), (71, 5, 3)))
    chk("4 Gay-Lussac lived 26177 days by Arago's date and 26086 by the later date", (days(GL_SEP, date(1850, 5, 9)), days(GL_DEC, date(1850, 5, 9))), (26177, 26086))
    chk("4 Arago writes 'soixante-dix ans'; Gay-Lussac was 71 by both dates, 1 y 8 m 3 d or 1 y 5 m 3 d past 70", (ymd(date(1778, 9, 6), date(1850, 5, 9))[0] - 70, ymd(date(1778, 12, 6), date(1850, 5, 9))[0] - 70), (1, 1))
    truth("4 the funeral of Gay-Lussac on 11 May 1850 is 2 days after the death", days(date(1850, 5, 9), date(1850, 5, 11)) == 2)
    chk("4 Dalton's life: 1766 to 1844 is 78 calendar years; Gay-Lussac's 1778 to 1850 is 72", (1844 - 1766, 1850 - 1778), (78, 72))
    # Davy (dates of chapter 8) and Joule's reading (chapter 8)
    truth("4 29 May 1829 (Davy's death at Geneva) is a Friday and 21 June 1849 (Joule's reading) is a Thursday", (wd(1829, 5, 29), wd(1849, 6, 21)) == ("Friday", "Thursday"))
    truth("4 Davy at death: 50 y 5 m 12 d; Davy's death to Dalton's death: 15 y 1 m 28 d", (ymd(DAVY, date(1829, 5, 29)), ymd(date(1829, 5, 29), date(1844, 7, 27))) == ((50, 5, 12), (15, 1, 28)))
    chk("4 Dalton's death (27 July 1844) to Joule's reading (21 June 1849): 1790 days; Joule's reading to Gay-Lussac's death (9 May 1850): 322 days",
        (days(date(1844, 7, 27), date(1849, 6, 21)), days(date(1849, 6, 21), date(1850, 5, 9))), (1790, 322))
    truth("4 the first of those intervals is 4 y 10 m 25 d", ymd(date(1844, 7, 27), date(1849, 6, 21)) == (4, 10, 25))
    truth("4 the order of the deaths: Davy 1829, Dalton 1844, Gay-Lussac 1850", date(1829, 5, 29) < date(1844, 7, 27) < date(1850, 5, 9))


# ---- §5 ages at each event ---------------------------------------------------------------------------------------------------------
def sec5():
    ev = {"iodine 6 Dec. 1813": date(1813, 12, 6), "Davy's invitation 12 Feb. 1818": date(1818, 2, 12), "Paris 14 July 1822": date(1822, 7, 14),
          "stroke 18 Apr. 1837": date(1837, 4, 18), "seizure 20 May 1844": date(1844, 5, 20)}
    for k, d in ev.items():
        say("5", k, "Dalton", ymd(DALTON, d), "Gay-Lussac", ymd(GL_SEP, d))
    truth("5 Dalton at 6 Dec. 1813: 47 y 3 m 1 d", ymd(DALTON, date(1813, 12, 6)) == (47, 3, 1))
    truth("5 Dalton at 20 May 1844: 77 y 8 m 15 d", ymd(DALTON, date(1844, 5, 20)) == (77, 8, 15))
    chk("5 Dalton at 6 Dec. 1813 is 12 years older than Gay-Lussac by whole years (47 against 35)", ymd(DALTON, date(1813, 12, 6))[0] - ymd(GL_SEP, date(1813, 12, 6))[0], 12)


def main():
    for f in (sec0, sec1, sec2, sec3, sec4, sec5):
        f()
    print(N, "checks")
    if FAILS:
        for x in FAILS:
            print("FAIL", x)
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
