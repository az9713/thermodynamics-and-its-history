"""code/ch08/ep89_numbers.py  --  chapter 8, episode 8.9 (1800 to 1850: what the later readers kept).
Standalone: inline data, exact Fractions. Every number printed in ch08/ep89.md comes from a section of this file.
Inputs are printed numbers of Joule, Phil. Trans. 140 (for 1850), pp. 61 to 63 (page images read), of Rumford, Phil. Trans. 88
(1798), pp. 93 and 95 (first printing, page images of the earlier work on the chapter), and the dates of the documents of the episode.
Joule's figure 1034 is Joule's computation of 1849 to 1850. It is not a measurement of Rumford.
Run:  python -X utf8 -I code/ch08/ep89_numbers.py      (add -v to print the values; last line PASS)
Sections: 0 dates and weekdays; 1 Joule's quotient; 2 sensitivities (premises, not bounds); 3 data bounds from the half unit of the
printed inputs; 4 the inequality on a grid (the proof is in ep89_sympy.py); 5 reconstructions for Joule's 772; 6 Davy's printed
temperatures and the pages; 7 counts of years and pages."""
import itertools
import sys
from datetime import date
from fractions import Fraction as F

VERBOSE = "-v" in sys.argv
N = 0
FAILS = []
OUT = {}


def chk(label, got, want, tol=0):
    global N
    N += 1
    ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(f"{label}: got {float(F(got))!r}, want {float(F(want))!r}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def note(key, value):
    OUT[key] = value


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


def corners(fn, centers, halves):
    vals = []
    for s in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]))
    return min(vals), max(vals)


# ---- printed inputs ------------------------------------------------------------------------------------------------
HP = 33000                      # Joule p. 62: "33,000 foot-pounds per minute" (Watt's rating of a horse, as Joule prints it)
MIN = 150                       # "2h 30m" (Joule); "2 hours and 30 minutes" (Rumford p. 93)
XI = F("26.58")                 # pounds of ice-cold water heated 180 degrees (Rumford p. 93; Joule p. 62)
DEG = 180                       # "180 degrees"
JOULE_PRINT = 1034              # Joule p. 62
JOULE_OWN = 772                 # Joule p. 62, his own value
J1843 = 838                     # Joule p. 63, the value announced in 1843
ROWS = {"water": F("15.2"), "cylinder etc.": F("10.37"), "flannel etc.": F("1.01")}   # Rumford p. 93, printed rows of 26.58
ROW_TOTAL_COMPUTED = F("15.625") + F("10.37") + F("1.01")   # with the water row computed from the printed data (chapter 8, 8.2)


# ---- §0 dates and weekdays -----------------------------------------------------------------------------------------
def sec0():
    truth("0 25 Jan 1798 is a Thursday (Rumford's paper read)", wd(1798, 1, 25) == "Thursday")
    truth("0 2 May 1799 is a Thursday (the weighing paper read)", wd(1799, 5, 2) == "Thursday")
    truth("0 25 June 1800 is a Wednesday (the Researches, preface)", wd(1800, 6, 25) == "Wednesday")
    chk("0 2 May 1799 to 25 June 1800 = 419 days", days(date(1799, 5, 2), date(1800, 6, 25)), 419)
    truth("0 10 April 1812 is a Friday (Davy's letter)", wd(1812, 4, 10) == "Friday")
    truth("0 11 April 1812 is a Saturday (the day after the letter)", wd(1812, 4, 11) == "Saturday")
    truth("0 21 Aug 1814 is a Sunday (Rumford's death)", wd(1814, 8, 21) == "Sunday")
    truth("0 29 May 1829 is a Friday (Davy's death)", wd(1829, 5, 29) == "Friday")
    truth("0 10 Feb 1836 is a Wednesday (Marie-Anne's death)", wd(1836, 2, 10) == "Wednesday")
    truth("0 6 June 1849 is a Wednesday (Joule's paper received)", wd(1849, 6, 6) == "Wednesday")
    truth("0 21 June 1849 is a Thursday (Joule's paper read)", wd(1849, 6, 21) == "Thursday")
    chk("0 6 June 1849 to 21 June 1849 = 15 days", days(date(1849, 6, 6), date(1849, 6, 21)), 15)
    d_r = days(date(1798, 1, 25), date(1849, 6, 21))
    chk("0 25 Jan 1798 to 21 June 1849 = 18,774 days", d_r, 18774)
    truth("0 the same = 51 y 4 m 27 d", ymd(date(1798, 1, 25), date(1849, 6, 21)) == (51, 4, 27))
    truth("0 21 Aug 1814 to 21 June 1849 = 34 y 10 m 0 d (Rumford dead for that time)", ymd(date(1814, 8, 21), date(1849, 6, 21)) == (34, 10, 0))
    truth("0 29 May 1829 to 21 June 1849 = 20 y 0 m 23 d (Davy dead for that time)", ymd(date(1829, 5, 29), date(1849, 6, 21)) == (20, 0, 23))
    chk("0 21 Aug 1814 to 29 May 1829 in years: 14.77", F(days(date(1814, 8, 21), date(1829, 5, 29))) / F("365.25"), F("14.77"), F("0.005"))
    note("d_rumford_joule", d_r)
    # Davy's Researches against the essay and the other books (years only: the print gives a year or a day as stated)
    chk("0 essay 1799 to Elements 1812 = 13 years", 1812 - 1799, 13)
    chk("0 Syllabus 1802 to Elements 1812 = 10 years", 1812 - 1802, 10)
    chk("0 Researches 1800 to Syllabus 1802 = 2 years", 1802 - 1800, 2)
    chk("0 essay 1799 to Joule's reading 1849 = 50 years", 1849 - 1799, 50)
    chk("0 Elements 1812 to Joule's reading 1849 = 37 years", 1849 - 1812, 37)
    chk("0 Davy's death 1829 to the Memoirs 1836 = 7 years", 1836 - 1829, 7)
    chk("0 essay 1799 to the Memoirs 1836 = 37 years", 1836 - 1799, 37)
    chk("0 essay 1799 to the Collected Works 1839 = 40 years", 1839 - 1799, 40)
    chk("0 Rumford's paper 1798 to the volume for 1850 = 52 years", 1850 - 1798, 52)
    chk("0 Rumford's death 1814 to the Complete Works 1870 = 56 years", 1870 - 1814, 56)
    chk("0 Phil. Trans. 140 pp. 61 to 82 = 22 pages", 82 - 61 + 1, 22)
    chk("0 Joule's passage on Rumford and Davy: pp. 61 to 62 = 2 pages (Mayer and the value 838 follow on p. 63)", 62 - 61 + 1, 2)
    chk("0 Elements pp. 94 to 95: the sentence runs over 2 pages", 95 - 94 + 1, 2)
    chk("0 Rumford's paper pp. 80 to 102 = 23 pages", 102 - 80 + 1, 23)
    # John Davy's two statements (8.360): months counted back and forward from August 1799
    def month_shift(y, m, k):
        t = y * 12 + (m - 1) + k
        return t // 12, t % 12 + 1
    truth("0 August 1799 less 20 months is December 1797", month_shift(1799, 8, -20) == (1797, 12))
    truth("0 December 1797 plus 4 months is April 1798 (note-book: 'only four months')", month_shift(1797, 12, 4) == (1798, 4))
    truth("0 December 1797 plus 20 months is August 1799 (the editor's 'twenty months later')", month_shift(1797, 12, 20) == (1799, 8))
    truth("0 January 1799 less 20 months is May 1797 ('early in 1799' read as the finish)", month_shift(1799, 1, -20) == (1797, 5))
    chk("0 25 Jan 1798 to 1 April 1798 = 66 days (the first of the month of the letter to Beddoes)", days(date(1798, 1, 25), date(1798, 4, 1)), 66)
    chk("0 25 Jan 1798 to 30 April 1798 = 95 days", days(date(1798, 1, 25), date(1798, 4, 30)), 95)
    # Davy's age at the Researches
    truth("0 Davy on 25 June 1800 = 21 y 6 m 8 d", ymd(date(1778, 12, 17), date(1800, 6, 25)) == (21, 6, 8))


# ---- §1 Joule's quotient (8.361) ----------------------------------------------------------------------------------
def sec1():
    W = F(HP) * MIN
    chk("1 33000 x 150 = 4,950,000 foot-pounds", W, 4950000)
    Q = XI * DEG
    chk("1 26.58 x 180 = 4784.4 lb-degrees", Q, F("4784.4"))
    K = W / Q
    chk("1 K = 1375000/1329 exactly", K, F(1375000, 1329))
    chk("1 K = 1034.6125 (to four decimals)", K, F("1034.6125"), F("5e-5"))
    chk("1 K = 1034.61 to the cent (printed digits of the book)", K, F("1034.61"), F("0.005"))
    truth("1 1375000 and 1329 have no common factor (the fraction is reduced)", __import__("math").gcd(1375000, 1329) == 1)
    chk("1 1329 = 3 x 443", 3 * 443, 1329)
    # the lines of the division as the text writes them
    chk("1 33000 x 100 = 3,300,000", 33000 * 100, 3300000)
    chk("1 33000 x 50 = 1,650,000", 33000 * 50, 1650000)
    chk("1 26.58 x 100 = 2658", F("26.58") * 100, 2658)
    chk("1 26.58 x 80 = 2126.4", F("26.58") * 80, F("2126.4"))
    chk("1 4,950,000 x 10 = 49,500,000", 4950000 * 10, 49500000)
    chk("1 4784.4 x 10 = 47,844", F("4784.4") * 10, 47844)
    truth("1 49,500,000 and 47,844 are both multiples of 36", 49500000 % 36 == 0 and 47844 % 36 == 0)
    chk("1 49,500,000 / 36 = 1,375,000", F(49500000, 36), 1375000)
    chk("1 47,844 / 36 = 1329", F(47844, 36), 1329)
    chk("1 1329 x 1034 = 1,374,186", 1329 * 1034, 1374186)
    chk("1 1,375,000 - 1,374,186 = 814", 1375000 - 1374186, 814)
    chk("1 814/1329 = 0.6125 (to four decimals)", F(814, 1329), F("0.6125"), F("5e-5"))
    d = K - JOULE_PRINT
    chk("1 Joule's 1034 is 0.6125 below the quotient", d, F("0.6125"), F("5e-5"))
    truth("1 0.6125 is more than half a unit and less than one unit of the printed 1034 (a truncation, not a rounding)", F(1, 2) < d < 1)
    # per minute
    chk("1 heat count per minute: 4784.4/150 = 31.896 lb-degrees a minute", Q / MIN, F("31.896"))
    chk("1 33000/31.896 = 1034.6125 (the same quotient)", F(HP) / (Q / MIN), K)
    note("K", K)
    note("W", W)
    note("Q", Q)


# ---- §2 sensitivities: premises, not bounds (8.362) ----------------------------------------------------------------
def sec2():
    W = F(HP) * MIN
    K = W / (XI * DEG)
    chk("2 rows printed: 15.2 + 10.37 + 1.01 = 26.58", sum(ROWS.values()), XI)
    chk("2 rows with the water row 15.625: 27.005", ROW_TOTAL_COMPUTED, F("27.005"))
    chk("2 the water row differs by 0.425 lb", F("15.625") - F("15.2"), F("0.425"))
    chk("2 with 27.00: 1018.5185", W / (F("27.00") * DEG), F("1018.5185"), F("5e-5"))
    chk("2 with 27.005: 1018.3299", W / (ROW_TOTAL_COMPUTED * DEG), F("1018.3299"), F("5e-5"))
    chk("2 with two horses at 33000 each: 2069.2250", 2 * K, F("2069.2250"), F("5e-5"))
    chk("2 K / 772 = 1.3402", K / JOULE_OWN, F("1.3402"), F("5e-5"))
    chk("2 K - 772 = 262.6125", K - JOULE_OWN, F("262.6125"), F("5e-5"))
    chk("2 (K - 772)/772 = 0.3402 (34 per cent of 772)", (K - JOULE_OWN) / JOULE_OWN, F("0.3402"), F("5e-5"))
    chk("2 K / 838 (Joule's value of 1843) = 1.2346", K / J1843, F("1.2346"), F("5e-5"))
    chk("2 838 / 772 = 1.0855", F(J1843, JOULE_OWN), F("1.0855"), F("5e-5"))
    chk("2 1034.61 - 838 = 196.61", K - J1843, F("196.6125"), F("5e-5"))
    # the rating of the horse as a premise: nearest thousand
    lo = F(HP - 500) * MIN / (XI * DEG)
    hi = F(HP + 500) * MIN / (XI * DEG)
    chk("2 sensitivity: Watt's 33,000 read as a rounding to the nearest thousand: low 1018.9", lo, F("1018.9"), F("0.05"))
    chk("2 sensitivity: the same, high 1050.3", hi, F("1050.3"), F("0.05"))
    chk("2 the same sensitivity is 1.515 per cent each way", F(500, HP), F("0.01515"), F("5e-6"))
    # the horse as a rating of chapter 4: Watt to Boulton, 27 Aug. 1784: 200 lb at 1 1/2 miles an hour (chapter 4)
    r = F(200) * F(3, 2) * 5280 / 60
    chk("2 200 lb at 1 1/2 miles an hour = 26,400 foot-pounds a minute (5280 feet to the mile, 60 minutes to the hour: assumption of this book)", r, 26400)
    chk("2 with 26,400 instead of 33,000: 827.69", r * MIN / (XI * DEG), F("827.69"), F("0.005"))
    chk("2 26,400 / 33,000 = 0.8", r / HP, F("0.8"))
    chk("2 K / 778 (a modern reference value) = 1.3298", K / 778, F("1.3298"), F("5e-5"))


# ---- §3 data bounds from the half unit of the printed inputs (8.365) ---------------------------------------------
def sec3():
    def K(P, T, X, D):
        return P * T / (X * D)
    centers = [F(HP), F(MIN), XI, F(DEG)]
    # bound 1: each of Joule's four printed inputs at the half unit of its last printed digit
    h1 = [F(1, 2), F(1, 2), F("0.005"), F(1, 2)]
    lo1, hi1 = corners(K, centers, h1)
    chk("3 bound 1 low 1028.10", lo1, F("1028.10"), F("0.005"))
    chk("3 bound 1 high 1041.16", hi1, F("1041.16"), F("0.005"))
    # bound 2: 26.58 replaced by the sum of the half units of its three printed rows (0.05 + 0.005 + 0.005)
    hrows = F("0.05") + F("0.005") + F("0.005")
    chk("3 half unit of the sum of the rows = 0.06 lb", hrows, F("0.06"))
    h2 = [F(1, 2), F(1, 2), hrows, F(1, 2)]
    lo2, hi2 = corners(K, centers, h2)
    chk("3 bound 2 low 1025.98", lo2, F("1025.98"), F("0.005"))
    chk("3 bound 2 high 1043.32", hi2, F("1043.32"), F("0.005"))
    # bound 3: as bound 2 with the interval of 180 degrees exact (a defined interval, 212 - 32)
    h3 = [F(1, 2), F(1, 2), hrows, F(0)]
    lo3, hi3 = corners(K, centers, h3)
    chk("3 bound 3 low 1028.83", lo3, F("1028.83"), F("0.005"))
    chk("3 bound 3 high 1040.43", hi3, F("1040.43"), F("0.005"))
    k0 = K(*centers)
    for lab, lo, hi in (("1", lo1, hi1), ("2", lo2, hi2), ("3", lo3, hi3)):
        truth(f"3 bound {lab}: Joule's 1034 is inside", lo <= JOULE_PRINT <= hi)
        truth(f"3 bound {lab}: the quotient is inside", lo <= k0 <= hi)
        truth(f"3 bound {lab}: 1018.52 (with 27.00) is outside", not (lo <= F("1018.5185") <= hi))
        truth(f"3 bound {lab}: 772 is outside", not (lo <= JOULE_OWN <= hi))
        truth(f"3 bound {lab}: 838 is outside", not (lo <= J1843 <= hi))
    # relative shares of each input in the half-width of bound 2
    shares = {"33,000 (0.5)": F(1, 2) / HP, "150 min (0.5 min)": F(1, 2) / MIN, "26.58 by rows (0.06 lb)": hrows / XI, "180 (0.5)": F(1, 2) / DEG}
    tot = sum(shares.values())
    chk("3 largest relative share: 150 min, 0.3333 per cent", shares["150 min (0.5 min)"], F("0.003333"), F("5e-7"))
    chk("3 rows share: 0.2257 per cent", shares["26.58 by rows (0.06 lb)"], F("0.002257"), F("5e-7"))
    chk("3 180 share: 0.2778 per cent", shares["180 (0.5)"], F("0.002778"), F("5e-7"))
    chk("3 33,000 share: 0.001515 per cent", shares["33,000 (0.5)"], F("0.0000152"), F("5e-8"))
    chk("3 total relative half-width of bound 2 (first order) 0.838 per cent", tot, F("0.00838"), F("5e-6"))
    chk("3 half-width of bound 2 in the unit of K: 8.67", (hi2 - lo2) / 2, F("8.67"), F("0.005"))
    chk("3 half-width of bound 1: 6.53", (hi1 - lo1) / 2, F("6.53"), F("0.005"))
    chk("3 half-width of bound 3: 5.80", (hi3 - lo3) / 2, F("5.80"), F("0.005"))
    chk("3 print 1034 differs from the quotient by 0.6125, 0.0706 of the half-width 8.67 (bound 2)", (k0 - JOULE_PRINT) / ((hi2 - lo2) / 2), F("0.0706"), F("0.00005"))
    # the half unit of the printed result, for contrast (the result's own digits do not set the bound)
    chk("3 for contrast: half unit of the printed 1034 is 0.5, 17.35 times smaller than the half-width 8.67", ((hi2 - lo2) / 2) / F(1, 2), F("17.35"), F("0.005"))
    note("b1", (lo1, hi1)); note("b2", (lo2, hi2)); note("b3", (lo3, hi3))


# ---- §4 the inequality on a grid (8.366); the proof is in ep89_sympy.py ---------------------------------------------
def sec4():
    W1 = F(HP) * MIN
    Qc = XI * DEG
    K1 = W1 / Qc
    cnt = 0
    for w in (F(1, 10), F(1, 2), F(3, 4), F(1)):
        for q in (F(1), F("1.01"), F("1.1"), F(2), F(10)):
            K = (w * W1) / (q * Qc)
            truth(f"4 grid w={w} q={q}: K <= Joule's quotient", K <= K1)
            cnt += 1
    chk("4 grid has 20 points", cnt, 20)
    truth("4 equality only at w = 1 and q = 1", (F(1) * W1) / (F(1) * Qc) == K1)
    truth("4 a lower bound: none, K tends to 0 as w tends to 0 (the print gives no lower limit of the work)", (F(1, 1000) * W1) / Qc < F("1.04"))


# ---- §5 reconstructions for Joule's own 772 (8.367) ---------------------------------------------------------------
def sec5():
    W1 = F(HP) * MIN
    Qc = XI * DEG
    Qg = W1 / JOULE_OWN
    chk("5 heat that W1 would give at 772: 6411.9171 lb-degrees", Qg, F("6411.9171"), F("5e-5"))
    unc = Qg - Qc
    chk("5 uncounted heat: 1627.5171 lb-degrees", unc, F("1627.5171"), F("5e-5"))
    chk("5 as a share of the generated heat: 25.38 per cent", unc / Qg, F("0.2538"), F("5e-5"))
    chk("5 as a share of the counted heat: 34.02 per cent", unc / Qc, F("0.3402"), F("5e-5"))
    chk("5 in pounds of ice-cold water through 180 degrees: 9.0418 lb", unc / DEG, F("9.0418"), F("5e-5"))
    chk("5 the counted heat is 74.62 per cent of the generated heat", Qc / Qg, F("0.7462"), F("5e-5"))
    # the other way: all heat counted, work smaller
    Wn = JOULE_OWN * Qc
    chk("5 work that gives 772 with the heat as counted: 3,693,556.8 foot-pounds", Wn, F("3693556.8"), F("5e-2"))
    chk("5 per minute: 24,623.712 foot-pounds a minute", Wn / MIN, F("24623.712"), F("5e-3"))
    chk("5 in horses of 33,000: 0.7462", Wn / MIN / HP, F("0.7462"), F("5e-5"))
    chk("5 the two reconstructions are the same ratio: 772/K = 0.7462", F(JOULE_OWN) / (W1 / Qc), F("0.7462"), F("5e-5"))
    # for Joule's 838 of 1843 (a value that chapter 15 proves; here only the printed number)
    Qg838 = W1 / J1843
    chk("5 at 838: heat 5906.9 lb-degrees", Qg838, F("5906.9"), F("0.05"))
    chk("5 uncounted at 838: 1122.5 lb-degrees (23.46 per cent of the counted heat)", (Qg838 - Qc) / Qc, F("0.2346"), F("5e-5"))
    # the work of Rumford's own estimate of the horses (two employed, one needed): ratio of the two power figures
    chk("5 with two horses employed the work is at most 2 x W1 only if both worked at full rating: 9,900,000", 2 * W1, 9900000)


# ---- §6 Davy's printed temperatures, and Joule's sentence on them -------------------------------------------------
def sec6():
    chk("6 Experiment III: 32 at the start, near 33 at the end: 1 degree (if Fahrenheit: 1 above freezing)", 33 - 32, 1)
    chk("6 Experiment II: ice 29, water 35: 6 degrees apart (scale not named)", 35 - 29, 6)
    truth("6 if Fahrenheit: 29 is 3 below and 35 is 3 above 32", (32 - 29, 35 - 32) == (3, 3))
    truth("6 the coldest part of the machine at the end (near 33) is not below 32 on a Fahrenheit reading", 33 > 32)
    chk("6 Experiment III's wax: 18 grains (the print); in pounds avoirdupois 0.0025714 (7000 grains a pound, assumption)", F(18, 7000), F("0.0025714"), F("5e-8"))
    truth("6 essay pages of Experiment II: p. 16 (1 page); Experiment III: pp. 18 to 20 (3 pages)", (16 - 16 + 1, 20 - 18 + 1) == (1, 3))


# ---- §7 counts ------------------------------------------------------------------------------------------------------
def sec7():
    chk("7 Joule quotes Rumford's paper in the Abridged edition: p. 283 (table) and p. 286 (the sentence on motion): 3 pages apart", 286 - 283, 3)
    chk("7 first printing: table p. 93, horses p. 95: 2 pages apart", 95 - 93, 2)
    chk("7 first printing: horses p. 95, the sentence on MOTION p. 99: 4 pages apart", 99 - 95, 4)
    chk("7 Joule's five differences of quotation from the first printing (counted in the text): 5", len(["2h 30m", "the experiment", "no estimate was made", "In the next page", "motion in lower case"]), 5)


def main():
    for f in (sec0, sec1, sec2, sec3, sec4, sec5, sec6, sec7):
        f()
    if VERBOSE:
        for k, v in OUT.items():
            print(k, v if not isinstance(v, tuple) else tuple(float(x) for x in v), float(v) if isinstance(v, F) else "")
    print(N, "checks")
    if FAILS:
        print("FAILED:", len(FAILS))
        for f in FAILS:
            print("  ", f)
        sys.exit(1)
    print("PASS")


main()
