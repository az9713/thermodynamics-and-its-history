"""Episode 6.2 (chapter 6): numbers of the text of ch06/ep62.md.
Run from ROOT:  python -X utf8 -I code/ch06/ep62_numbers.py
Sections: A Watt's arithmetic (Phil. Trans. 74 pp. 336 to 351); B Priestley's units and four processes (PT 73 pp. 421 to 425);
C dates, weekdays, ages, intervals.  Constants marked [assumption] are the book's."""
from fractions import Fraction as F
from datetime import date

n_chk = 0


def chk(name, got, want, tol=0.0):
    global n_chk
    n_chk += 1
    assert abs(float(got) - float(want)) <= tol, f"{name}: got {got}, want {want}, tol {tol}"


# ---------------------------------------------------------------- A. Watt, pp. 349 to 351 (the numbers of Lavoisier and Laplace are quoted by Watt)
ice_p, ice_c = F(68634, 1000), F(29547, 1000)       # ounces of ice per Paris ounce (576 grains) of air burnt with P or with charcoal
deg = 135                                           # degrees "by Fahrenheit's scale" to melt ice (their value, quoted)
chk("68.634 x 135", ice_p * deg, 9265.590, 1e-9)
chk("printed 9265 is the truncation", int(ice_p * deg), 9265)
chk("rounding would give", round(float(ice_p * deg)), 9266)
chk("29.547 x 135", ice_c * deg, 3988.845, 1e-9)
chk("printed 3988 is the truncation", int(ice_c * deg), 3988)
chk("half of 68.634", ice_p / 2, 34.317, 1e-12)
chk("32 / 34.317", F(32) / (ice_p / 2), 0.9325, 0.0001)
chk("34.317 - 32", ice_p / 2 - 32, 2.317, 1e-9)
chk("half of 29.547", ice_c / 2, 14.7735, 1e-12)
chk("1/9.6 x 2 = 1/4.8", 2 * F(10, 96), 1 / F(48, 10))
chk("576 / 4.8", F(576) / F(48, 10), 120)
fixed, dephl = F(36715, 10000), F(33167, 10000)
gain = fixed - dephl
chk("3.6715 - 3.3167", gain, 0.3548, 1e-12)
chk("2/3 unaccounted (1 - .3548)", 1 - gain, 0.6452, 1e-12)
ph = gain / dephl * 576                              # grains of phlogiston per (Paris) ounce of air turned into fixed air
chk("phlogiston per ounce", ph, 61.617, 0.0005)
chk("printed 61,5 minus computed", F(615, 10) - ph, -0.117, 0.0005)
chk("heat per grain, phosphorus: 9265/120", F(9265, 120), 77.21, 0.005)
chk("heat per grain, charcoal: 3988/61.5", F(3988) / F(615, 10), 64.85, 0.005)
chk("ratio of the two", (F(9265, 120)) / (F(3988) / F(615, 10)), 1.1906, 0.0005)
# the proportion of Watt's nitre experiment: 352 : 120 :: 1395 : 475
x475 = F(120) * 1395 / 352
chk("120 x 1395 / 352", x475, 475.57, 0.005)
chk("475 outside +-0.5 of computed", x475 - 475, 0.568, 0.0005)
assert abs(float(x475) - 475) > 0.5
chk("10 x 60 / 105", F(10 * 60, 105), 5.714, 0.0005)
chk("5.714 vs 5.7 within 0.05", abs(F(600, 105) - F(57, 10)), 0.0143, 0.0001)
assert abs(F(600, 105) - F(57, 10)) < F(5, 100)
chk("50 x 480 / 700", F(50 * 480, 700), 34.29, 0.005)
assert abs(F(50 * 480, 700) - 34) < F(1, 2)
# proportions that Watt's numbers give (comparison by this book): inflammable air 1/4.8 of the weight of dephlogisticated air
chk("share of inflammable air in the water, Watt's 1/4.8", 1 / (F(48, 10) + 1), 0.17241, 0.00001)

chk("61.617 - 61.5 over bound .05", (ph - F(615, 10)) / F(5, 100), 2.34, 0.005)
chk("475.57 - 475 over bound .5", (x475 - 475) / F(1, 2), 1.136, 0.001)
chk("5.714 - 5.7", F(600, 105) - F(57, 10), 0.0143, 0.0001)
chk("34.29 - 34 over bound .5", (F(50 * 480, 700) - 34) / F(1, 2), 0.571, 0.001)
chk("480 - 475 = five grains", 480 - 475, 5)
chk("480 - 475.57", 480 - x475, 4.432, 0.001)
chk("2 x 60 / 105 check: 105 g spirit holds acid of 60 g nitre", F(60, 105), 0.5714, 0.0001)
chk("tenth: 111/116 minus 37/42", F(111, 116) - F(37, 42), 0.0759, 0.0001)
chk("4.8 grains over 103.8", F(48, 10) / F(1038, 10), 0.0462, 0.0001)
chk("8 grains over 302", F(8, 302), 0.0265, 0.0001)
# ---------------------------------------------------------------- B. Priestley's units, PT 73 pp. 421 to 425
OZ = 480
per_om = F(OZ, 800)                       # "an ounce weight of air, or 800 ounce measures" (p. 421), troy ounce [assumption]
chk("grain per ounce measure", per_om, 0.6)
chk("printed 'six grains' is ten times", F(6) / per_om, 10)
DWT = 24


def dg(dwt, gr):
    return dwt * DWT + gr


chk("1 oz 4 dwt 12 gr", OZ + dg(4, 12), 588)
chk("741 x 0.6", 741 * per_om, 444.6, 1e-9)
chk("18 dwt 12 gr", dg(18, 12), 444)
chk("444/588", F(444, 588), 0.7551, 0.0001)
chk("444.6/588", 741 * per_om / 588, 0.7561, 0.0001)
chk("741 x 6 grains", 741 * 6, 4446)
chk("4446 = 9 oz 5 dwt 6 gr", 9 * OZ + dg(5, 6), 4446)
chk("15 dwt 18 gr", dg(15, 18), 378)
chk("556 x 0.6", 556 * per_om, 333.6, 1e-9)
chk("13 dwt 21 gr", dg(13, 21), 333)
chk("333 : 378", F(333, 378), F(37, 42))
chk("37/42", F(37, 42), 0.8810, 0.0001)
chk("111 : 126", F(111, 126), F(37, 42))
chk("printed 111 : 116", F(111, 116), 0.9569, 0.0001)
chk("'nine to ten'", F(9, 10), 0.9)
chk("12 dwt 4 gr", dg(12, 4), 292)
chk("173 x 0.6", 173 * per_om, 103.8, 1e-9)
chk("4 dwt 3 gr", dg(4, 3), 99)
chk("103.8 - 99", 173 * per_om - 99, 4.8, 1e-9)
chk("8 dwt 3 gr", dg(8, 3), 195)
chk("99 + 195", 99 + 195, 294)
chk("12 dwt 14 gr", dg(12, 14), 302)
chk("302 - 294", 302 - 294, 8)
chk("302 - 292", 302 - 292, 10)
chk("99/101", F(99, 101), 0.9802, 0.0001)
chk("101 - 2", 101 - 2, 99)
chk("800 om x 0.6 = 480 = 1 oz", 800 * per_om, OZ)
chk("air of the retort: 100 om", 100 * per_om, 60)

# ---------------------------------------------------------------- C. dates, weekdays, ages, intervals
WD = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def days(a, b):
    return (b - a).days


def age(born, on):
    y, m, dd = on.year - born.year, on.month - born.month, on.day - born.day
    if dd < 0:
        m -= 1
        py, pm = (on.year, on.month - 1) if on.month > 1 else (on.year - 1, 12)
        nxt = date(py + (pm == 12), pm % 12 + 1, 1)
        dd += (nxt - date(py, pm, 1)).days
    if m < 0:
        y -= 1
        m += 12
    return (y, m, dd)


D = dict(a21=date(1783, 4, 21), a22=date(1783, 4, 22), a26=date(1783, 4, 26), a27=date(1783, 4, 27), a28=date(1783, 4, 28),
         a29=date(1783, 4, 29), m2=date(1783, 5, 2), j23=date(1783, 6, 23), j24=date(1783, 6, 24), j26=date(1783, 6, 26),
         n26=date(1783, 11, 26), r22=date(1784, 4, 22), r29=date(1784, 4, 29), r30=date(1784, 4, 30), r6=date(1784, 5, 6),
         p26=date(1784, 11, 26))
for key, wd in [("a21", "Monday"), ("a22", "Tuesday"), ("a26", "Saturday"), ("a27", "Sunday"), ("a28", "Monday"),
                ("a29", "Tuesday"), ("m2", "Friday"), ("j23", "Monday"), ("j24", "Tuesday"), ("j26", "Thursday"),
                ("n26", "Wednesday"), ("r22", "Thursday"), ("r29", "Thursday"), ("r6", "Thursday")]:
    assert WD[D[key].weekday()] == wd, key
    n_chk += 1
chk("21 -> 26 Apr 1783", days(D["a21"], D["a26"]), 5)
chk("26 -> 28 Apr 1783", days(D["a26"], D["a28"]), 2)
chk("26 Apr -> 24 June 1783", days(D["a26"], D["j24"]), 59)
chk("23 -> 24 June 1783", days(D["j23"], D["j24"]), 1)
chk("26 Apr 1783 -> 22 Apr 1784", days(D["a26"], D["r22"]), 362)
chk("21 Apr -> 26 June 1783", days(D["a21"], D["j26"]), 66)
chk("23 -> 26 June 1783", days(D["j23"], D["j26"]), 3)
chk("26 Nov 1783 -> 29 Apr 1784", days(D["n26"], D["r29"]), 155)
chk("29 Apr -> 26 Nov 1784", days(D["r29"], D["p26"]), 211)
chk("26 Apr -> 2 May 1783", days(D["a26"], D["m2"]), 6)
chk("2 May -> 23 June 1783", days(D["m2"], D["j23"]), 52)
chk("22 Apr -> 29 Apr 1784", days(D["r22"], D["r29"]), 7)
watt, pri = date(1736, 1, 19), date(1733, 3, 24)     # Priestley: 13 March 1733 Old Style = 24 March New Style
assert age(watt, D["a26"]) == (47, 3, 7)
assert age(watt, D["j23"]) == (47, 5, 4)
assert age(watt, D["r29"]) == (48, 3, 10)
assert age(pri, D["j26"]) == (50, 3, 2)
n_chk += 4

chk("23 Dec 1782 -> 21 Apr 1783", days(date(1782, 12, 23), D["a21"]), 119)
chk("0.957 - 0.900", F(111, 116) - F(9, 10), 0.0569, 0.0001)
chk("0.900 - 0.881", F(9, 10) - F(37, 42), 0.0190, 0.0001)
assert age(date(1736, 1, 30), D["a26"]) == (47, 2, 27)
n_chk += 1
if __name__ == "__main__":
    print("checks:", n_chk)
    print("PASS")
