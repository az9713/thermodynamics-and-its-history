"""Section 25.6: compute every number of the text on gallium, 1875 to 1879."""

from datetime import date, timedelta
from fractions import Fraction as F
from math import sqrt


def near(value, printed, places=3):
    assert round(float(value), places) == printed, (float(value), printed)


def mean(values):
    return sum(values) / len(values)


def standard_error(values):
    m = mean(values)
    s = sqrt(float(sum((v - m) ** 2 for v in values) / (len(values) - 1)))
    return s, s / sqrt(len(values))


def calendar():
    found = date(1875, 8, 27)
    assert found.weekday() == 4                      # Friday
    assert date(1875, 8, 30).weekday() == 0
    assert date(1875, 11, 22).weekday() == 0
    assert date(1878, 4, 15).weekday() == 0
    assert (date(1876, 5, 1) - found).days == 248
    assert (date(1876, 9, 18) - date(1876, 5, 1)).days == 140
    assert (date(1878, 4, 15) - found).days == 962
    assert date(1879, 1, 11) + timedelta(days=12) == date(1879, 1, 23)
    born = date(1838, 4, 18)
    assert found.year - born.year - ((found.month, found.day) < (born.month, born.day)) == 37


def spectrum_and_yield():
    assert 417 - 404 == 13
    near(F("0.1") / F("0.431"), 0.232)               # gram of metal per tonne of ore


def chloride_and_volume():
    metal = F(68) / (68 + 3 * F("35.5"))
    near(metal * 100, 38.97, 2)
    near((1 - metal) * 100, 61.03, 2)
    assert F(9 + 14, 2) == F("11.5")
    near(68 / F("11.5"), 5.913)
    near(F("69.865") / F("5.935"), 11.77, 2)
    near(F("69.865") / F("5.956"), 11.73, 2)
    near(F("69.865") / F("5.935") - F("11.5"), 0.27, 2)


def density():
    near(F(64) / F("4.7"), 13.617)
    near(F("63.5") / F("4.75"), 13.368)
    near(F("64.5") / F("4.65"), 13.871)
    d_may = F("4.7")
    assert (d_may - F("4.8")) / F("4.8") == F(-1, 48)
    assert (d_may - 6) / 6 == F(-13, 60)
    assert (d_may - F("5.9")) / F("5.9") == F(-12, 59)
    pair = [F("5.90"), F("5.97")]
    d_sep = mean(pair)
    assert d_sep == F("5.935")
    assert (d_sep - 6) / 6 == F(-13, 1200)
    assert (d_sep - F("5.9")) / F("5.9") == F(7, 1180)
    assert F("5.956") - d_sep == F("0.021")
    assert F("5.9") - F("4.8") == F("1.1")
    assert d_sep - F("5.1") == F("0.835")
    void = (d_sep - d_may) / d_sep
    assert void == F(247, 1187)
    near(void * 100, 20.81, 2)
    s, se = standard_error(pair)
    near(s, 0.0495, 4)
    near(se, 0.035)
    assert F(580) / d_sep == F(116000, 1187)
    near(580 / d_sep, 97.725)
    near(F(580, 64), 9.0625, 4)


def melting():
    t = list(map(F, "30.14 30.16 30.14 30.15 30.16 30.16".split()))
    assert sum(t) == F("180.91")
    near(mean(t), 30.1517, 4)
    assert max(t) - min(t) == F("0.02")
    s, se = standard_error(t)
    near(s, 0.0098, 4)
    near(se, 0.004)
    assert F("30.15") - F("29.5") == F("0.65")
    assert 150 < 0.65 / se < 175


def alum_weight(oxide, alum):
    # (2A + 48) / (2A + 852) = oxide / alum
    b = oxide / alum
    return (426 * b - 24) / (1 - b)


def metal_weight(metal, oxide):
    return 24 * metal / (oxide - metal)


def atomic_weight():
    # formula weight of the ammonium alum without its two Ga: N 14, H 1, S 32, O 16
    sulfate = 32 + 4 * 16
    rest = 2 * (14 + 4) + sulfate + 3 * sulfate + 24 * 18
    assert rest == 852
    alum, oxide = F("3.1044"), F("0.5885")
    a = alum_weight(oxide, alum)
    near(oxide / alum, 0.18957, 5)
    near(a, 70.033)                                  # printed 70.032
    metal, gross, blank = F("0.4481"), F("0.60345"), F("0.00105")
    net = gross - blank
    assert net == F("0.6024")
    b = metal_weight(metal, net)
    near(b, 69.698)
    near(metal_weight(metal, gross), 69.227)         # without the blank
    near(b - metal_weight(metal, gross), 0.471)
    assert (F("70.032") + F("69.698")) / 2 == F("69.865")
    near((a + b) / 2, 69.865)
    assert F("70.032") - F("69.698") == F("0.334")
    assert (F("70.032") - F("69.698")) / 2 == F("0.167")

    # rounding bounds: half a unit of the last printed digit
    h4, h5 = F("0.00005"), F("0.000005")
    a_lo = alum_weight(oxide - h4, alum + h4)
    a_hi = alum_weight(oxide + h4, alum - h4)
    near(a_lo, 70.021)
    near(a_hi, 70.044)
    net_half = 2 * h5                                # gross and blank, five places
    b_lo = metal_weight(metal - h4, net + net_half)
    b_hi = metal_weight(metal + h4, net - net_half)
    near(b_lo, 69.663)
    near(b_hi, 69.733)
    near((a_lo + b_lo) / 2, 69.842)
    near((a_hi + b_hi) / 2, 69.889)

    # direction of a loss of oxide
    step = F("0.0001")
    assert alum_weight(oxide - step, alum) < a
    assert metal_weight(metal, net - step) > b
    near(402 / (1 - oxide / alum) ** 2 / alum * step, 0.0197, 4)
    near(b / (net - metal) * step, 0.0452, 4)


def comparisons():
    found = F("69.865")
    four = (65 + 72 + F("27.3") + 113) / 4
    assert four == F("69.325")
    assert (65 + 75 + F("27.3") + 113) / 4 == F("70.075")
    pair = F(65 + 75, 2)
    assert pair == 70
    assert found - 68 == F("1.865")
    near((found - 68) / 68 * 100, 2.74, 2)
    assert found - four == F("0.54")
    near((found - four) / four * 100, 0.78, 2)
    assert found - pair == F("-0.135")
    near((found - pair) / pair * 100, -0.19, 2)
    for single in (F("69.698"), F("70.032")):        # ranking holds for each method
        assert abs(single - pair) < abs(single - four) < abs(single - 68)
    lo, hi = F("69.66"), F("69.97")
    near((lo + hi) / 2, 69.815)                      # printed mean 69.82
    assert found - F("69.82") == F("0.045")
    assert found - F("69.86") == F("0.005")
    assert lo < found < hi


def small_numbers_and_problem():
    near(1 / (F(64) / F("4.7")) * 100, 7.34, 2)      # one milligram of water in May
    near(F("0.00105") / F("0.60345") * 100, 0.17, 2)
    d = F("5.935")
    near((d - F("4.7")) / (d - 1) * 100, 25.03, 2)   # water-filled cavities
    near(F("1.1") / F("0.05"), 22.0)
    near(F("1.1") / F("0.035"), 31.43, 2)
    near((d - F("5.9")) / F("0.035"), 1.0)
    near((6 - d) / F("0.035"), 1.857)
    # problem for the chapter end
    alum, oxide = F("2.0000"), F("0.3790")
    near(alum_weight(oxide, alum), 69.99, 2)
    near(402 / (1 - oxide / alum) ** 2 / alum * F("0.0001"), 0.0306, 4)


def more_numbers():
    assert (date(1875, 11, 22) - date(1875, 9, 20)).days == 63      # nine weeks
    near((580 / F("5.935")) / (64 / F("4.7")), 7.18, 2)
    near((F("69.865") / F("5.935") - F("11.5")) / F("11.5") * 100, 2.36, 2)
    assert F("5.90") - F("5.1") == F("0.8")
    metal, net = F("0.4481"), F("0.6024")
    assert 16 * metal / (net - metal) == F(2, 3) * metal_weight(metal, net)  # oxide GaO
    assert 68 + 3 * F("35.5") == F("174.5")
    assert 132 + 288 + 432 == 852
    near(alum_weight(F("0.5885"), F("3.1044")), 70.03275, 5)


def main():
    calendar()
    spectrum_and_yield()
    chloride_and_volume()
    density()
    melting()
    atomic_weight()
    comparisons()
    small_numbers_and_problem()
    more_numbers()
    print("PASS")


if __name__ == "__main__":
    main()
