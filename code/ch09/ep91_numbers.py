"""Episode 9.1 (chapter 9): numbers of the text of ch09/ep91.md (the chapter head and the paper of 27 June 1800).
Run from ROOT:  python -X utf8 -I code/ch09/ep91_numbers.py
Sections: A dates, weekdays, intervals, ages; B Experiments 1 to 4 (readings, ratios, bounds); C the rate of the thermometer
(Newton's rule of cooling as a reconstruction, the duration and its bound from ALL raw inputs); D Experiments 7 to 9 (vapour);
E the estimate of p. 523; F the change of bulk for 50 degrees (p. 525) and Experiments 10 and 11; H the numbers of the head
that this file can derive (dates, ages, counts of degrees and rows).
A bound is the worst case over the corners of the box of half-units of EVERY printed input of the quantity (never the half-unit
of the result). Standalone: standard library and SymPy only. The numbers of the head that come from later episodes are
computed by code/ch09/units.py (which prints PASS)."""
import calendar
import itertools
import math
from datetime import date, timedelta
from fractions import Fraction as F

import sympy as sp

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


def corners(fn, centers, halves):
    """Range of fn over the corners of the box of half-units of its raw inputs (fn is monotone in each input here)."""
    vals = [fn(*[c + s * h for c, s, h in zip(centers, sg, halves)]) for sg in itertools.product([-1, 1], repeat=len(centers))]
    return min(vals), max(vals)


# ---------------------------------------------------------------- A. dates, weekdays, intervals, ages
def sec_a():
    DAL = date(1766, 9, 5)          # Dalton's birth (W. C. Henry p. 1; type H)
    ELECT = date(1794, 10, 3)       # election to the Manchester Society (Roscoe p. 71 note)
    PREF = date(1800, 6, 25)        # preface of Davy's Researches
    READ = date(1800, 6, 27)        # Dalton's reading
    ESS = date(1801, 10, 2)         # first of the three readings of the essays
    for nm, d, w in [("birth of Dalton", DAL, "Friday"), ("election", ELECT, "Friday"), ("preface of Davy", PREF, "Wednesday"),
                     ("reading of 1800", READ, "Friday"), ("first reading of 1801", ESS, "Friday")]:
        truth(f"A weekday {nm}", wd(d.year, d.month, d.day) == w)
    chk("A preface to reading", days(PREF, READ), 2)
    chk("A reading of 1800 to the first reading of 1801", days(READ, ESS), 462)
    truth("A 462 days = 1 y 3 m 5 d", ymd(READ, ESS) == (1, 3, 5))
    truth("A Dalton at the reading = 33 y 9 m 22 d", ymd(DAL, READ) == (33, 9, 22))
    truth("A membership at the reading = 5 y 8 m 24 d", ymd(ELECT, READ) == (5, 8, 24))
    chk("A the college post: 1793 to 1799 is six years", 1799 - 1793, 6)
    chk("A the volume of the paper: part II is dated 1802, 2 years after the reading", 1802 - 1800, 2)
    chk("A the three Fridays: 2 and 30 Oct. 1801 are 28 days apart", days(date(1801, 10, 2), date(1801, 10, 30)), 28)


# ---------------------------------------------------------------- B. Experiments 1 to 4
def sec_b():
    h2, h3 = F(1, 20), F(1, 200)                    # half-units of a printed tenth and of a printed hundredth
    room, low, high = F("36.8"), F("34.7"), F("38.9")
    chk("B Exp 1 fall 36.8 - 34.7", room - low, F("2.1"))
    chk("B Exp 1 rise 38.9 - 36.8", high - room, F("2.1"))
    chk("B Exp 1 swing 38.9 - 34.7", high - low, F("4.2"))
    lo, hi = corners(lambda a, b: a - b, [room, low], [h2, h2])
    chk("B fall bound 2.0 to 2.2", (lo, hi) == (F("2.0"), F("2.2")), True)
    lo, hi = corners(lambda a, b: a - b, [high, room], [h2, h2])
    chk("B rise bound 2.0 to 2.2", (lo, hi) == (F("2.0"), F("2.2")), True)
    lo, hi = corners(lambda a, b: a - b, [high, low], [h2, h2])
    chk("B swing bound 4.1 to 4.3", (lo, hi) == (F("4.1"), F("4.3")), True)
    chk("B 120 cubic inches over 40 grains: 3 cubic inches to the grain", F(120, 40), 3)
    # Experiment 2
    vs, vl, ds, dl = F("2.8"), F("2.2"), F("0.35"), F("0.65")
    chk("B Exp 2 ratio of the variations 14/11", vs / vl, F(14, 11))
    truth("B 14/11 = 1.2727", round(float(F(14, 11)), 4) == 1.2727)
    chk("B inverse ratio of the diameters 13/7", dl / ds, F(13, 7))
    truth("B 13/7 = 1.857", round(float(F(13, 7)), 3) == 1.857)
    chk("B observed over inverse-diameter ratio 98/143", (vs / vl) / (dl / ds), F(98, 143))
    truth("B 98/143 = 68.5 per cent", round(100 * float(F(98, 143)), 1) == 68.5)
    lo, hi = corners(lambda a, b: a / b, [vs, vl], [h2, h2])
    truth("B 14/11 bound 1.222 to 1.326", (round(float(lo), 3), round(float(hi), 3)) == (1.222, 1.326))
    lo2, hi2 = corners(lambda a, b: b / a, [ds, dl], [h3, h3])
    truth("B 13/7 bound 1.817 to 1.899", (round(float(lo2), 3), round(float(hi2), 3)) == (1.817, 1.899))
    truth("B the ratio 13/7 lies outside the bound of 14/11", F(13, 7) > hi)
    chk("B surface ratio (7/13)^2", (ds / dl) ** 2, F(49, 169))
    chk("B volume ratio (7/13)^3", (ds / dl) ** 3, F(343, 2197))
    chk("B 169/49 as a decimal 3.449", F(round(float(F(169, 49)), 3)).limit_denominator(1000), F("3.449"))
    chk("B 2197/343 as a decimal 6.405", F(round(float(F(2197, 343)), 3)).limit_denominator(1000), F("6.405"))
    # Layer 2: two bulbs of the same glass, Newton's rule, time constants as the diameters; a short step of the air
    t, tauS, tauL = sp.symbols("t tauS tauL", positive=True)
    ratio = (1 - sp.exp(-t / tauL)) / (1 - sp.exp(-t / tauS))        # reading of the large bulb over the small one
    lim = sp.limit(ratio.subs(tauL, sp.Rational(13, 7) * tauS), t, 0)
    truth("B SymPy: for a short step the large/small reading ratio tends to tauS/tauL = 7/13", sp.simplify(lim - sp.Rational(7, 13)) == 0)
    chk("B the inverse of the short-step ratio is 13/7", 1 / F(7, 13), F(13, 7))
    chk("B the observed small/large ratio is below the short-step limit by the ratio 98/143", F(14, 11) / F(13, 7), F(98, 143))
    # Experiment 3: six numbers
    red = [F("2.45"), F("2.15"), F("1.2")]
    hr = [F(1, 200), F(1, 200), F(1, 20)]
    rai = [F("4.05"), F("2.25"), F("2.8")]
    hh = [F(1, 200), F(1, 200), F(1, 20)]
    for i in range(3):
        truth(f"B Exp 3 case {i + 1}: rise larger than fall", rai[i] > red[i])
        lo, hi = corners(lambda a, b: a - b, [rai[i], red[i]], [hh[i], hr[i]])
        truth(f"B Exp 3 case {i + 1}: the difference rise - fall is positive by the half-units", lo > 0)
    chk("B Exp 3 case 1 rise - fall 1.60", rai[0] - red[0], F("1.60"))
    chk("B Exp 3 case 2 rise - fall 0.10", rai[1] - red[1], F("0.10"))
    chk("B Exp 3 case 3 rise - fall 1.60", rai[2] - red[2], F("1.60"))
    lo, hi = corners(lambda a, b: a - b, [rai[1], red[1]], [F(1, 200), F(1, 200)])
    chk("B Exp 3 case 2 difference bound 0.09 to 0.11", (lo, hi) == (F("0.09"), F("0.11")), True)
    lo, hi = corners(lambda a, b: a - b, [rai[2], red[2]], [F(1, 20), F(1, 20)])
    chk("B Exp 3 case 3 difference bound 1.5 to 1.7", (lo, hi) == (F("1.5"), F("1.7")), True)
    chk("B Exp 3 ratio case 1 = 81/49", rai[0] / red[0], F(81, 49))
    chk("B Exp 3 ratio case 2 = 45/43", rai[1] / red[1], F(45, 43))
    chk("B Exp 3 ratio case 3 = 7/3", rai[2] / red[2], F(7, 3))
    truth("B 81/49 = 1.653, 45/43 = 1.047, 7/3 = 2.333", (round(81 / 49, 3), round(45 / 43, 3), round(7 / 3, 3)) == (1.653, 1.047, 2.333))
    chk("B Exp 3 case 1 fall 2.45 against Exp 2 small bulb 2.8: 0.35", vs - red[0], F("0.35"))
    chk("B Exp 3 case 1 mean of fall and rise 3.25", (red[0] + rai[0]) / 2, F("3.25"))


# ---------------------------------------------------------------- C. the rate and Newton's rule (reconstruction by this book)
def sec_c():
    s, D6, D, room, low = F(7, 2), F(50), F(50), F("36.8"), F("34.7")
    rate = 1 / s
    chk("C greatest rate 1 degree in 3 1/2 seconds = 2/7 degree a second", rate, F(2, 7))
    truth("C 2/7 = 0.2857", round(2 / 7, 4) == 0.2857)
    chk("C 3/4 of the effect in 10 s of 30 s: 10/30 of the time", F(10, 30), F(1, 3))
    chk("C 3/4 of the effect in 10 s of 40 s: 10/40 of the time", F(10, 40), F(1, 4))
    # Newton's rule: rate = k x excess, [assumption]; Exp 6: the excess is 50 degrees (D6) and the rate 2/7: k = (2/7)/50
    k = sp.symbols("k", positive=True)
    sol = sp.solve(sp.Eq(k * 50, sp.Rational(2, 7)), k)
    truth("C SymPy: k = 1/175 a second", sol == [sp.Rational(1, 175)])
    chk("C time constant 175 s = 2 min 55 s", F(175), 2 * 60 + 55)
    chk("C 1/k = s x D6 = 3 1/2 x 50 = 175", s * D6, 175)
    # a step of the air by D degrees that lasts t seconds gives the bulb D (1 - exp(-t/175)); solve for the reading fall = 2.1
    t, tau, Ds, r = sp.symbols("t tau D r", positive=True)
    tsol = sp.solve(sp.Eq(Ds * (1 - sp.exp(-t / tau)), r), t)
    truth("C SymPy: t = tau ln(D/(D - r))", len(tsol) == 1 and sp.simplify(tsol[0] - tau * sp.log(Ds / (Ds - r))) == 0)
    r21 = room - low
    chk("C the fall is 2.1 = 21/10", r21, F(21, 10))
    t_a = 175 * math.log(float(D / (D - r21)))
    chk("C duration 175 ln(500/479) = 7.51 s (rounded to 0.01)", F(round(t_a, 2)).limit_denominator(100), F("7.51"))
    truth("C D/(D - r) = 500/479", D / (D - r21) == F(500, 479))
    # THE BOUND from ALL printed inputs: 3 1/2 (1/4 s); the 50 of Exp 6 (1/2); the 50 of the real change (1/2); 36.8 and 34.7 (0.05 each)
    f = lambda s_, d6, d_, rm, lw: s_ * d6 * math.log(d_ / (d_ - (rm - lw)))
    lo, hi = corners(f, [float(s), float(D6), float(D), float(room), float(low)], [0.25, 0.5, 0.5, 0.05, 0.05])
    truth("C duration bound from all five inputs: 6.50 to 8.61 s", (round(lo, 2), round(hi, 2)) == (6.50, 8.61))
    # the earlier bound (6.8 to 8.2 s) used the half-unit of the RESULT 2.1 and one 50 only: it is not used
    lo_old, hi_old = corners(lambda s_, d_, r_: s_ * d_ * math.log(d_ / (d_ - r_)), [3.5, 50.0, 2.1], [0.25, 0.5, 0.05])
    truth("C the smaller set of inputs (3 1/2, one 50, the result 2.1) gives 6.8 to 8.2 s", (round(lo_old, 1), round(hi_old, 1)) == (6.8, 8.2))
    truth("C the bound from all five inputs contains the bound of the smaller set", lo < lo_old and hi > hi_old)
    # sensitivity (not a bound): the printed 3 1/2 s as the duration of a 50-degree step
    chk("C a step of 50 degrees lasting 3 1/2 s gives 50 (1 - exp(-1/50)) = 0.990 degree", F(round(50 * (1 - math.exp(-3.5 / 175)), 3)).limit_denominator(1000), F("0.990"))
    chk("C a step of 50 degrees lasting the 5 s of the filling gives 1.41 degrees", F(round(50 * (1 - math.exp(-5 / 175)), 2)).limit_denominator(100), F("1.41"))
    chk("C 7.51 s against 3 1/2 s: ratio 2.15", F(round(7.51 / 3.5, 2)).limit_denominator(100), F("2.15"))
    chk("C 2.1 is 21/500 of 50 (4.2 per cent)", F("2.1") / 50, F(21, 500))


# ---------------------------------------------------------------- D. Experiments 7 to 9
def sec_d():
    e8, e9 = F("3.3"), F(3)
    chk("D spread of Exp 7: 3 to 3.5 is 0.5", F("3.5") - F(3), F(1, 2))
    chk("D Exp 8 minus Exp 9 = 0.3", e8 - e9, F(3, 10))
    truth("D 0.3 is inside the spread 0.5", e8 - e9 < F(1, 2))
    chk("D 0.3 / 3.3 = 1/11", (e8 - e9) / e8, F(1, 11))
    truth("D 1/11 = 9.09 per cent", round(100 / 11, 2) == 9.09)
    lo, hi = corners(lambda a, b: a - b, [e8, e9], [F(1, 20), F(1, 2)])
    chk("D difference bound -0.25 to +0.85", (lo, hi) == (F(-1, 4), F(17, 20)), True)
    truth("D the bound contains zero", lo < 0 < hi)
    chk("D the two start about 80 degrees apart: 100 - 20", 100 - 20, 80)


# ---------------------------------------------------------------- E. the estimate of p. 523
def sec_e():
    chk("E (1/60)(3/5) = 1/100", F(1, 60) * F(3, 5), F(1, 100))
    chk("E (1/80)(3/5) = 3/400", F(1, 80) * F(3, 5), F(3, 400))
    truth("E 1/100 is the printed value only for the reading 1/60", F(1, 60) * F(3, 5) == F(1, 100) and F(1, 80) * F(3, 5) != F(1, 100))
    chk("E 6 degrees per 1/100: 600 degrees per unit mass of vapour condensed", 6 * 100, 600)
    chk("E 8 degrees per 1/100: 800", 8 * 100, 800)
    chk("E the reading over the real change 3.3/50 = 33/500", F("3.3") / 50, F(33, 500))
    chk("E 6 degrees real on the thermometer 0.396 = 99/250", 6 * F(33, 500), F(99, 250))
    chk("E 8 degrees real on the thermometer 0.528 = 66/125", 8 * F(33, 500), F(66, 125))
    truth("E 99/250 = 0.396 and 66/125 = 0.528", (float(F(99, 250)), float(F(66, 125))) == (0.396, 0.528))
    chk("E 6 / 0.3 = 20", F(6) / F(3, 10), 20)
    chk("E 8 / 0.3 = 80/3", F(8) / F(3, 10), F(80, 3))
    truth("E 80/3 = 26.7", round(80 / 3, 1) == 26.7)
    chk("E the difference 0.3 against 0.396 and 0.528: both larger", F(3, 10) < F(99, 250), True)
    truth("E 0.396 and 0.528 are 1.3 and 1.8 times 0.3 (1.32 and 1.76)",
          (round(float(F(99, 250) / F(3, 10)), 1), round(float(F(66, 125) / F(3, 10)), 1)) == (1.3, 1.8))


# ---------------------------------------------------------------- F. the bulk for 50 degrees; Experiments 10 and 11
def sec_f():
    chk("F 1/10 for 50 degrees = 1/500 a degree", F(1, 10) / 50, F(1, 500))
    chk("F 1/10 over 32 to 212: 180/500 = 9/25 = 0.36", F(1, 10) * 180 / 50, F(9, 25))
    chk("F 55 + 157 = 212 (the printed interval)", 55 + 157, 212)
    chk("F 325 on 1000 over 157 degrees, for 50 degrees: 16250/157", F(325, 157) * 50, F(16250, 157))
    truth("F 16250/157 = 103.5 per 1000", round(16250 / 157, 1) == 103.5)
    chk("F 375 on 1000 over 180 degrees, for 50 degrees: 625/6", F(375, 180) * 50, F(625, 6))
    truth("F 625/6 = 104.2 per 1000", round(625 / 6, 1) == 104.2)
    truth("F 103.5 is 3.5 per cent above 100", round((16250 / 157 / 100 - 1) * 100, 1) == 3.5)
    truth("F 104.2 is 4.2 per cent above 100", round((625 / 6 / 100 - 1) * 100, 1) == 4.2)
    chk("F Exp 10: the density doubled, factor 2", F(2), 2)
    chk("F Exp 11: 3/4 exhausted leaves 1/4, factor 4", 1 / (1 - F(3, 4)), 4)
    chk("F the tube 1/15 inch bore, 10 inches long: pi/90 cubic inch", sp.simplify(sp.pi * sp.Rational(1, 30) ** 2 * 10 - sp.pi / 90), 0)
    chk("F pi/90 = 0.034907", F(round(float(sp.pi / 90), 6)).limit_denominator(10 ** 6), F("0.034907"))
    chk("F the sum of the pressure after exhausting 3/4: 1/4 of the first pressure", F(1) - F(3, 4), F(1, 4))


# ---------------------------------------------------------------- H. numbers of the head (derivable here)
def sec_h():
    # 1805: printing of the papers of 1802 to 1803
    chk("H 21 Oct. 1803 to 6 Nov. 1805", days(date(1803, 10, 21), date(1805, 11, 6)), 747)
    for nm, d, w in [("born Gay-Lussac", date(1778, 9, 6), "Sunday"), ("6 Dec. 1778", date(1778, 12, 6), "Sunday"),
                     ("death Dalton", date(1844, 7, 27), "Saturday"), ("death Gay-Lussac", date(1850, 5, 9), "Thursday"),
                     ("11 pluviose an X", date(1802, 1, 31), "Sunday"), ("reading 12 Nov. 1802", date(1802, 11, 12), "Friday"),
                     ("Henry 23 Dec. 1802", date(1802, 12, 23), "Thursday"), ("diffusion 28 Jan. 1803", date(1803, 1, 28), "Friday"),
                     ("absorption 21 Oct. 1803", date(1803, 10, 21), "Friday"), ("Advertisement 6 Nov. 1805", date(1805, 11, 6), "Wednesday"),
                     ("1 pluviose: the 11th pluviose is day 131 of an X", date(1802, 1, 31), "Sunday")]:
        truth(f"H weekday {nm}", wd(d.year, d.month, d.day) == w)
    truth("H Dalton at death 77 y 10 m 22 d", ymd(date(1766, 9, 5), date(1844, 7, 27)) == (77, 10, 22))
    chk("H Dalton lived 28449 days", days(date(1766, 9, 5), date(1844, 7, 27)), 28449)
    truth("H Gay-Lussac at death 71 y 8 m 3 d (Arago's date)", ymd(date(1778, 9, 6), date(1850, 5, 9)) == (71, 8, 3))
    chk("H an X began 23 Sept. 1801; 31 Jan. 1802 is day 131", days(date(1801, 9, 23), date(1802, 1, 31)) + 1, 131)
    chk("H 4 x 30 + 11 = 131 (pluviose is the 5th month)", 4 * 30 + 11, 131)
    # counts of degrees and rows of the table of the force of vapour
    chk("H the printed table runs from -40 to 325: 365 degrees", 325 - (-40), 365)
    chk("H the measured part runs from 32 to 212: 180 degrees", 212 - 32, 180)
    chk("H rows of the table: -40, -30, -20, -10, then 0 to 325 by 1: 4 + 326 = 330", 4 + (325 - 0 + 1), 330)
    chk("H 1000 + 325 = 1325 for the expansion of air (1321 + 4 added for the glass)", 1321 + 4, 1325)
    chk("H 21/57 = 7/19", F(21, 57), F(7, 19))
    chk("H 23 Sept. 1801 to 31 Jan. 1802 minus the day count of 11 pluviose", days(date(1801, 9, 23), date(1802, 1, 31)), 130)


def main():
    for fn in (sec_a, sec_b, sec_c, sec_d, sec_e, sec_f, sec_h):
        fn()
    print(f"checks: {n_chk}")
    print("PASS")


main()
