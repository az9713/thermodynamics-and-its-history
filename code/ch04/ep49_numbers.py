# code/ch04/ep49_numbers.py -- every number of ch04/ep49.md (episode 4.9, the suits, 1792 to 1800) that is not a printed number of a source.
# Calendar arithmetic with datetime and with the integer Julian-day formula written out in the text; no modern data. Data are typed inline
# from ch04/CH04-FRAME.md (Part 2, 4.9), EVIDENCE.md REPORT 9.3 sections G, H and LEDGER.md rows L-X4-12 to L-X4-17, L-V4-15, L-V4-16, L-V4-22.
# Run from ROOT:  python -X utf8 code/ch04/ep49_numbers.py      It prints PASS at the end.
import datetime
import math
from fractions import Fraction as F

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def section(t):
    print("\n== " + t + " ==")


def ymd(a, b):
    """Whole years, months, days from date a to date b (a <= b)."""
    y = b.year - a.year
    m = b.month - a.month
    d = b.day - a.day
    if d < 0:
        m -= 1
        d += (b.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return (y, m, d)


D = datetime.date

# ---------------------------------------------------------------------------------------------------
section("A. The weekday of a date from the Julian day number (the worked derivation of the text, equation (4.260))")


def jdn(y, m, d):
    """Fliegel and Van Flandern (1968) integer formula; the Gregorian calendar; '/' is integer division towards zero as in Fortran.
    Gregorian dates only: Britain changed in September 1752, so every date of this episode is after the change."""
    a = int((m - 14) / 12)                       # -1 for January and February, 0 otherwise
    t1 = (1461 * (y + 4800 + a)) // 4
    t2 = (367 * (m - 2 - 12 * a)) // 12
    t3 = (3 * ((y + 4900 + a) // 100)) // 4
    return t1 + t2 - t3 + d - 32075


def weekday_from_jdn(n):
    """0 = Sunday ... 6 = Saturday (the day number n begins at noon; the civil day of n has weekday (n + 1) mod 7)."""
    return (n + 1) % 7


NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
check(jdn(2000, 1, 1) == 2451545, "the formula gives the Julian day number 2451545 for 1 Jan. 2000 (a known value)")
check(D(2000, 1, 1).toordinal() + 1721425 == 2451545, "datetime ordinal + 1721425 is the Julian day number")
# the worked example of the text: 22 June 1793
y, m, d = 1793, 6, 22
a_ = int((m - 14) / 12)
t1_ = (1461 * (y + 4800 + a_)) // 4
t2_ = (367 * (m - 2 - 12 * a_)) // 12
t3_ = (3 * ((y + 4900 + a_) // 100)) // 4
print("22 June 1793: a = %d, term1 = %d, term2 = %d, term3 = %d, JDN = %d, (JDN + 1) mod 7 = %d = %s"
      % (a_, t1_, t2_, t3_, t1_ + t2_ - t3_ + d - 32075, (t1_ + t2_ - t3_ + d - 32075 + 1) % 7, NAMES[(t1_ + t2_ - t3_ + d - 32075 + 1) % 7]))
check(a_ == 0 and t1_ + t2_ - t3_ + d - 32075 == jdn(1793, 6, 22), "worked example agrees with the function")
DATES = {
    "Bull tried": (D(1793, 6, 22), "Saturday"),
    "judges divided": (D(1795, 5, 16), "Saturday"),
    "Hornblower and Maberly tried": (D(1796, 12, 16), "Friday"),
    "King's Bench": (D(1799, 1, 25), "Friday"),
    "assignment to Boulton": (D(1777, 9, 5), None),
    "Hornblower's patent": (D(1781, 7, 13), None),
    "Watt's patent granted": (D(1782, 3, 12), None),
    "specification of 1769 enrolled": (D(1769, 4, 29), None),
    "Watt to his father": (D(1775, 5, 8), None),
    "bill in Parliament": (D(1775, 2, 22), None),
    "Watt to Boulton, the cause won": (D(1799, 1, 25), "Friday"),
    "specification of 1782 signed, witness Southern": (D(1782, 7, 3), None),
}
WD = {}
for k, (dt, wd) in DATES.items():
    w = NAMES[weekday_from_jdn(jdn(dt.year, dt.month, dt.day))]
    WD[k] = w
    check(w == dt.strftime("%A"), "weekday of %s %s by the formula equals datetime: %s" % (k, dt, w))
    if wd:
        check(w == wd, "%s was a %s" % (k, wd))
print({k: v for k, v in WD.items()})

# ---------------------------------------------------------------------------------------------------
section("B. The intervals (equations (4.261), (4.262), (4.265), (4.267) and the others of the text)")
bull_t, bull_j, hm_t, kb = D(1793, 6, 22), D(1795, 5, 16), D(1796, 12, 16), D(1799, 1, 25)
check(ymd(bull_t, bull_j) == (1, 10, 24), "(4.261) Bull: trial to the division of the judges: 1 year 10 months 24 days")
check((bull_j - bull_t).days == 693, "(4.261) the same interval in days: 693")
check(ymd(hm_t, kb) == (2, 1, 9) and (kb - hm_t).days == 770, "(4.262) (4.267) Hornblower and Maberly: trial to the judgment of the King's Bench: 2 years 1 month 9 days = 770 days")
check(ymd(bull_t, kb) == (5, 7, 3), "Bull trial to the King's Bench judgment: 5 years 7 months 3 days (two different suits; the interval is the span of the chapter's two courts)")
check(ymd(bull_j, hm_t) == (1, 7, 0), "division of the judges to the trial of Hornblower and Maberly: 1 year 7 months 0 days")
spec69 = D(1769, 4, 29)
check(ymd(spec69, bull_t) == (24, 1, 24), "enrolment of the specification of 1769 to the trial of Bull: 24 years 1 month 24 days")
check(ymd(spec69, kb) == (29, 8, 27), "enrolment of the specification of 1769 to the King's Bench: 29 years 8 months 27 days")
assign = D(1777, 9, 5)
check(ymd(assign, bull_t) == (15, 9, 17), "assignment of two thirds to Boulton (5 Sept. 1777) to the trial of Bull: 15 years 9 months 17 days")
hpat, wpat = D(1781, 7, 13), D(1782, 3, 12)
check(ymd(hpat, hm_t) == (15, 5, 3), "Hornblower's patent (13 July 1781) to the trial of 16 Dec. 1796: 15 years 5 months 3 days")
check(ymd(hpat, kb) == (17, 6, 12), "Hornblower's patent to the King's Bench: 17 years 6 months 12 days")
check((wpat - hpat).days == 242, "Hornblower's patent to Watt's grant of 12 Mar. 1782: 242 days (the value of (4.131))")

# the term of the Act (frame (4.265)) -- the day of passing is not found
bill, letter = D(1775, 2, 22), D(1775, 5, 8)
check((letter - bill).days == 75, "(4.133) 22 Feb. to 8 May 1775: 75 days")
end_lo, end_hi = D(1800, 2, 22), D(1800, 5, 8)
check(end_lo == bill.replace(year=bill.year + 25) and end_hi == letter.replace(year=letter.year + 25), "25 years from 22 Feb. 1775 and from 8 May 1775")
print("term end window:", end_lo, "to", end_hi)
for lab, dt in (("Bull trial", bull_t), ("judges divided", bull_j), ("Hornblower trial", hm_t), ("King's Bench", kb)):
    print("%s to the earliest end %s and to the latest end %s: %s ; %s" % (lab, end_lo, end_hi, ymd(dt, end_lo), ymd(dt, end_hi)))
check(ymd(bull_t, end_lo) == (6, 8, 0) and ymd(bull_t, end_hi) == (6, 10, 16), "Bull trial to the end of the term: from 6 years 8 months 0 days to 6 years 10 months 16 days")
check(ymd(bull_j, end_lo) == (4, 9, 6) and ymd(bull_j, end_hi) == (4, 11, 22), "division of the judges to the end of the term: from 4 years 9 months 6 days to 4 years 11 months 22 days")
check(ymd(kb, end_lo) == (1, 0, 28) and ymd(kb, end_hi) == (1, 3, 13), "King's Bench to the end of the term: from 1 year 0 months 28 days to 1 year 3 months 13 days")
# the articles of partnership run 25 years from 1 June 1775 (Boulton to Watt, July 1776, head 9): a different date
art = D(1775, 6, 1)
check(art.replace(year=1800) == D(1800, 6, 1) and ymd(bull_j, D(1800, 6, 1)) == (5, 0, 16), "(4.265) 25 years from 1 June 1775 is 1 June 1800; 16 May 1795 is 5 years 0 months 16 days before it")
check(end_hi < D(1800, 6, 1), "the latest end of the Act's term (8 May 1800) is before the end of the articles (1 June 1800): two terms, not one")
check(ymd(D(1769, 1, 5), D(1783, 1, 5)) == (14, 0, 0), "fourteen years from the grant of 5 Jan. 1769 end on 5 Jan. 1783 (the term of the Letters Patent, (4.61))")

# ---------------------------------------------------------------------------------------------------
section("C. Regnal years, ages, counts")


def regnal_year_g3(dt):
    y = dt.year - 1759
    return y if dt >= D(dt.year, 10, 25) else y - 1


check(regnal_year_g3(kb) == 39, "(4.263) 25 Jan. 1799 is in the 39th year of George III (Muirhead's '59 Geo. III' is a misprint)")
check(regnal_year_g3(D(1775, 5, 8)) == 15, "(4.263) 8 May 1775 is in the 15th year (15 Geo. III c. 61)")
check(regnal_year_g3(D(1775, 2, 22)) == 15 and regnal_year_g3(D(1774, 10, 24)) == 14 and regnal_year_g3(D(1774, 10, 25)) == 15, "the 15th regnal year runs 25 Oct. 1774 to 24 Oct. 1775")
check(regnal_year_g3(D(1769, 1, 5)) == 9, "5 Jan. 1769 is in the 9th year ('in the ninth year of our reign', the Letters Patent)")
check(regnal_year_g3(D(1793, 6, 22)) == 33 and regnal_year_g3(D(1796, 12, 16)) == 37, "Bull trial in the 33rd year; Hornblower and Maberly trial in the 37th year")
giddy = ymd(D(1767, 3, 6), bull_t)
check(giddy[0] == 26, "(4.266) Davies Giddy (born 6 Mar. 1767) was 26 at the trial of Bull")
witnesses_1793 = ["De Luc", "Herschel", "Lind", "Southern", "Mylne", "Cumming", "Murdock", "More", "Rennie", "Ramsden"]
check(len(witnesses_1793) == 10 and len(set(witnesses_1793)) == 10, "Muirhead 1858 p. 404 names 10 witnesses for the plaintiffs (list of the book, R)")
bench = {"Eyre CJ": "for", "Rooke J.": "for", "Heath J.": "against", "Buller J.": "against"}
check(sum(v == "for" for v in bench.values()) == 2 and sum(v == "against" for v in bench.values()) == 2, "the Common Pleas of 16 May 1795: 2 for the patent, 2 against: no judgment")
kbench = ["Kenyon CJ", "Ashhurst J.", "Grose J.", "Lawrence J."]
check(len(kbench) == 4, "the King's Bench of 25 Jan. 1799: 4 judges, unanimous")
check(1796 - 1765 == 31 and 1796 - 1758 == 38 and 1814 - 1765 == 49, "Black's statement and Robison's narrative (1796-97, 1796) are 31 years after 1765 and 38 after 1758; Watt's note (about 1814) is 49 after 1765")

# ---------------------------------------------------------------------------------------------------
section("D. The seven articles against Eyre's sentence (the table of (4.268))")
ART = {1: "cylinder kept as hot as the steam (case of wood; surrounded by steam; nothing colder to touch it)",
       2: "condensers, vessels distinct from the cylinder, kept as cold as the air",
       3: "air and other vapour not condensed drawn out by pumps",
       4: "steam pressure in place of the pressure of the atmosphere",
       5: "hollow rings for motion round an axis",
       6: "a degree of cold that contracts the steam without condensing it",
       7: "oils, wax, resinous bodies, fat of animals, quicksilver in place of water as packing"}
method_p203 = {1, 2, 3, 6}       # Eyre, p. 203: "the first, second, third, and sixth appear to me to belong to this method"
loose_p203 = {4, 5}              # Eyre, p. 203: "I believe they are the fourth and fifth articles" (either very loosely described or not very accurately conceived)
clauses_p200 = {"condensing the steam out of the cylinder": {2},
                "protecting the cylinder from the external air": {1},
                "keeping the cylinder hot to the degree of steam-heat": {1}}
check(method_p203 | loose_p203 == {1, 2, 3, 4, 5, 6} and not (method_p203 & loose_p203), "p. 203 sorts six of the seven articles: 4 into the method, 2 into the loose ones")
unnamed = set(ART) - method_p203 - loose_p203
check(unnamed == {7}, "article 7 is not named on p. 203 (in the pages read)")
covered = set().union(*clauses_p200.values())
check(covered == {1, 2}, "the three clauses of the sentence of p. 200 stand for articles 1 and 2 only (this book's reading)")
check(method_p203 - covered == {3, 6}, "articles 3 and 6 are counted by Eyre as part of the method on p. 203 and have no clause in the sentence of p. 200")
check(len(clauses_p200) == 3 and len(method_p203) == 4 and len(ART) == 7, "3 clauses, 4 articles of the method, 7 articles in all")
# the one number against the effect clause "will lessen the consumption of steam": the steam of one stroke on Roebuck's engine (4.1 to 4.2 of the frame)
import math as _m
Vcyl = _m.pi * (8 / 3) ** 2 * (26 / 5) / 4
Vst = 629 / 5
ns = Vst / Vcyl
check(abs(Vcyl - 29.0423) < 1e-3 and abs(ns - 4.332) < 0.001 and abs(1 / ns - 0.2308) < 0.0005, "(4.1) (4.2) 29.04 cubic feet; 4.33 cylinder volumes; one cylinder-full is 0.231 of the steam of the stroke ((4.62), a bound of the model)")
check(F(629, 5) == F("125.8"), "125 4/5 = 125.8")

# ---------------------------------------------------------------------------------------------------
section("E. The term of the patent and of the Act (Rooke J.: 'six years after the patent had been granted ... from eight years then to come to twenty-five years')")
grant = D(1769, 1, 5)
patent_end = grant.replace(year=1783)
check(ymd(grant, patent_end) == (14, 0, 0), "14 years from 5 Jan. 1769 end on 5 Jan. 1783")
check(patent_end.year - 1775 == 8 and 1775 - grant.year == 6, "six years after the grant is 1775; from 1775 to 1783 is eight years to come")
check(1800 - patent_end.year == 17, "the term of 25 years from 1775 ends in 1800, 17 years after the end of the patent")
check(ymd(hm_t, end_lo) == (3, 2, 6) and ymd(hm_t, end_hi) == (3, 4, 22), "trial of Hornblower and Maberly to the end of the term: from 3 years 2 months 6 days to 3 years 4 months 22 days")
check(ymd(D(1775, 5, 8), end_hi) == (25, 0, 0), "8 May 1775 + 25 years = 8 May 1800")
# the term of the Act is 25 years 'from and after the passing'; the letter of 8 May 1775 says the Bill has been in Parliament since 22 Feb.
check(end_lo < end_hi and (end_hi - end_lo).days == 75, "the window of the end of the term is 75 days wide")
# Eyre CJ sat at both trials and gave an opinion on 16 May 1795; the King's Bench has four judges, all for the plaintiffs
check(len([j for j in bench if j.startswith("Eyre")]) == 1, "Eyre CJ is one of four judges of the Common Pleas of 1795")
# the pages of Heath J.'s opinion: it begins on p. 176 and Buller J.'s begins on p. 181
check(181 - 176 == 5, "Heath J. spans pp. 176 to 181 (the opinion ends on p. 181 where Buller J. begins)")
print("\nPASS (%d checks)" % N_CHECKS)
