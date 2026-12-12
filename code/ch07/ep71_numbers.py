"""Episode 7.1 (Paris, 1777): numbers of ep71.md. Run from ROOT:  python -X utf8 -I code/ch07/ep71_numbers.py
Standalone (Fractions and datetime only). Every printed number of the episode that is not a quotation is checked here.
Precision rule: a bound comes from the printed precision of the source (half of the last printed unit).
Last line: PASS."""
from fractions import Fraction as F
from datetime import date

N = 0
FAILS = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    if abs(F(got) - F(want)) > F(tol):
        FAILS.append(label)
        print("FAIL", label, float(F(got)), float(F(want)))


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1

    def add(d, years, months):
        mm = d.month - 1 + months
        return date(d.year + years + mm // 12, mm % 12 + 1, d.day)

    m = 0
    while add(d1, y, m + 1) <= d2:
        m += 1
    return y, m, (d2 - add(d1, y, m)).days


# ---------------------------------------------------------------- A. dates, ages, intervals
def secA():
    truth("A 5 Sept 1777 was a Friday", wd(1777, 9, 5) == "Friday")
    y = 1777  # Easter by the Gauss algorithm
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mo, da = (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1
    truth("A Easter 1777 = 30 March", (y, mo, da) == (1777, 3, 30))
    truth("A 30 March 1777 was a Sunday", wd(1777, 3, 30) == "Sunday")
    chk("A 5 Sept 1777 to 18 June 1783 = 2112 days", (date(1783, 6, 18) - date(1777, 9, 5)).days, 2112)
    truth("A 5 Sept 1777 to 18 June 1783 = 5 y 9 m 13 d", ymd(date(1777, 9, 5), date(1783, 6, 18)) == (5, 9, 13))
    truth("A 18 June 1783 was a Wednesday", wd(1783, 6, 18) == "Wednesday")
    chk("A 18 to 24 June 1783 = 6 days", (date(1783, 6, 24) - date(1783, 6, 18)).days, 6)
    chk("A 1789 - 1777 = 12 years", 1789 - 1777, 12)
    chk("A the volume 'annee 1780' printed 1784: 1784 - 1780 = 4", 1784 - 1780, 4)
    truth("A Lavoisier on 5 Sept 1777 = 34 y 0 m 10 d", ymd(date(1743, 8, 26), date(1777, 9, 5)) == (34, 0, 10))
    truth("A Laplace on 5 Sept 1777 = 28 y 5 m 13 d (born 23 March 1749, by Fourier)", ymd(date(1749, 3, 23), date(1777, 9, 5)) == (28, 5, 13))
    chk("A Cullen footnote: 1775 against 1755 = 20 years", 1775 - 1755, 20)
    chk("A pp. 420 to 432 are 13 pages", 432 - 420 + 1, 13)


# ---------------------------------------------------------------- B. the readings of pp. 430-432
def secB():
    lime = [0, 1, 2, 3, 4]                     # gros of lime in the five bottles (the fifth has none)
    rd = [F(-2), F(2), F(3), F(4), F(9, 2)]    # reading change, degrees: -2 is "deux degres complets de refroidissement"
    inc = [rd[i + 1] - rd[i] for i in range(4)]
    chk("B increments 4, 1, 1, 1/2", inc[0], 4)
    chk("B increment 2", inc[1], 1)
    chk("B increment 3", inc[2], 1)
    chk("B increment 4", inc[3], F(1, 2))
    chk("B total from 0 to 4 gros = 13/2 degrees", rd[4] - rd[0], F(13, 2))
    chk("B mean per gros = 13/8", (rd[4] - rd[0]) / 4, F(13, 8))
    truth("B the series is strictly increasing with the lime", all(x < y for x, y in zip(rd, rd[1:])))
    truth("B the increments are not constant", len(set(inc)) > 1)
    truth("B the increments do not increase", all(x >= y for x, y in zip(inc, inc[1:])))
    chk("B the caustic volatile alkali: 16 to 43 = 27 degrees (p. 431)", 43 - 16, 27)
    chk("B 16 + 27 = 43", 16 + 27, 43)
    # the weights printed on p. 430 (poids de marc: 1 once = 8 gros = 576 grains, 1 gros = 72 grains)
    O, G = 576, 72
    chk("B 1 once = 8 gros", O, 8 * G)
    chk("B 2 onces of water = 16 gros", 2 * 8, 16)
    chk("B 2 onces of water = 1152 grains", 2 * O, 1152)
    chk("B 4 gros of alkali = 288 grains", 4 * G, 288)
    chk("B water to alkali = 4 to 1 by weight", F(2 * O, 4 * G), 4)
    chk("B the solubility on p. 431, one part of salt to four of water", F(4 * G, 2 * O), F(1, 4))
    chk("B lime to alkali by weight, 1 gros to 4 gros", F(1, 4), F(lime[1] * G, 4 * G))
    chk("B lime to alkali by weight, 4 gros to 4 gros", F(lime[4] * G, 4 * G), 1)
    chk("B the lime of the five bottles totals 10 gros", sum(lime), 10)


# ---------------------------------------------------------------- C. the ether of 1780 p. 335 (85-part mercury thermometer)
def secC():
    chk("C 32/85 of the interval", F(32, 85), F(32, 85))
    chk("C 32/85 = 0.37647", F(32, 85), F("0.376470588"), F("1e-9"))
    chk("C 33/85 = 0.38824", F(33, 85), F("0.388235294"), F("1e-9"))
    chk("C 35/85 = 0.41176", F(35, 85), F("0.411764706"), F("1e-9"))
    chk("C 36/85 = 0.42353", F(36, 85), F("0.423529412"), F("1e-9"))
    chk("C the bath is at least 35 - 33 = 2 divisions above the boiling of the ether", 35 - 33, 2)
    chk("C the bath is at most 36 - 32 = 4 divisions above it", 36 - 32, 4)
    chk("C 85 - 80 = 5 (the scale of 1784 p. 335 against the 80 parts of the memoir of 1783)", 85 - 80, 5)
    chk("C 28 pouces = 336 lignes (12 lignes to the pouce, as 66 feet = 9504 lignes in chapter 3)", 28 * 12, 336)
    chk("C chapter 3: 66 x 144 = 9504 lignes", 66 * 144, 9504)
    chk("C 144 lignes to the pied = 12 pouces x 12 lignes", 12 * 12, 144)


# ---------------------------------------------------------------- D. the twelve steps
def secD():
    steps = [(420,), (420,), (420, 421), (421,), (422,), (422, 423), (424,), (424, 425), (425,), (425, 429), (429, 431), (431, 432)]
    chk("D 12 steps", len(steps), 12)
    truth("D the steps run from p. 420 to p. 432", steps[0][0] == 420 and steps[-1][-1] == 432)


# ---------------------------------------------------------------- E. the heights of pp. 426-428 (OCR) in lignes and in fractions of 28 pouces
def secE():
    P = 12  # lignes to the pouce
    chk("E 8 pouces = 96 lignes", 8 * P, 96)
    chk("E 10 pouces = 120 lignes", 10 * P, 120)
    chk("E 20 pouces = 240 lignes", 20 * P, 240)
    chk("E 25 pouces = 300 lignes", 25 * P, 300)
    chk("E 1 pouce = 12 lignes", 1 * P, 12)
    chk("E 4 pouces = 48 lignes", 4 * P, 48)
    chk("E 5 pouces = 60 lignes", 5 * P, 60)
    chk("E 8/28 = 0.286", F(8, 28), F("0.2857142857"), F("1e-9"))
    chk("E 10/28 = 0.357", F(10, 28), F("0.3571428571"), F("1e-9"))
    chk("E 20/28 = 0.714", F(20, 28), F("0.7142857143"), F("1e-9"))
    chk("E 25/28 = 0.893", F(25, 28), F("0.8928571429"), F("1e-9"))
    chk("E 8/28 prints 0.286 inside the half-unit 0.0005", F(8, 28), F("0.286"), F("0.0005"))
    chk("E 10/28 prints 0.357 inside the half-unit 0.0005", F(10, 28), F("0.357"), F("0.0005"))
    chk("E 20/28 prints 0.714 inside the half-unit 0.0005", F(20, 28), F("0.714"), F("0.0005"))
    chk("E 25/28 prints 0.893 inside the half-unit 0.0005", F(25, 28), F("0.893"), F("0.0005"))
    chk("E the second boiling needs 19 - 18 = 1 ligne more", 19 - 18, 1)


def main():
    secA(); secB(); secC(); secD(); secE()
    print("checks:", N)
    if FAILS:
        print("FAILS:", FAILS)
        raise SystemExit(1)
    print("PASS")


main()

