# code/ch05/ep56_numbers.py -- the numbers of episode 5.6 (ch05/ep56.md): Lavoisier's memoir of 1775 (Rozier, May 1775; Mem. 1775,
# printed 1778), the calx of mercury, the weights that Bayen prints, the dates and the ages.
# Exact arithmetic with fractions.Fraction. Data typed inline from EVIDENCE.md Part 10 (REPORT 10.3 parts A, C, F; REPORT 10.4 section 5)
# and LEDGER.md (chapter 5). Units of the poids de marc: 1 once = 8 gros = 576 grains, 1 gros = 72 grains: [assumption], tested below
# against Bayen's printed loss of 54 grains. Modern constants are [assumption] and marked; none is used for a printed value.
# Run from ROOT:  python -X utf8 code/ch05/ep56_numbers.py      (prints PASS at the end)
import datetime
from datetime import date as D
from fractions import Fraction as F

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


def wd(d):
    return d.strftime("%A")


def age(b, d):
    y, m, dd = d.year - b.year, d.month - b.month, d.day - b.day
    if dd < 0:
        m -= 1
        dd += (d.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


GROS = 72
ONCE = 8 * GROS

# ------------------------------------------------------------------------------------------------
section("A. The loss and the weight per pouce cube (Rozier May 1775 p. 432)")
out_gr = 7 * GROS + 18
loss = ONCE - out_gr
check(ONCE == 576 and out_gr == 522 and loss == 54, "1 once = 576 gr; 7 gros 18 gr = 522 gr; the loss is 54 gr")
vol = F(78)
per = F(loss) / vol
check(per == F(9, 13) and close(per, 0.69231, 0.00001), "54/78 = 9/13 = 0.6923 gr per pouce cube")
two_thirds = F(2, 3)
check(per > two_thirds and close(per / two_thirds, 1.0385, 0.0001), "9/13 is above 2/3 and is 1.0385 times it; the print says 'un peu moins de deux tiers'")
check(per - two_thirds == F(1, 39), "9/13 - 2/3 = 1/39 = 0.0256")
print("per = %.4f; 2/3 = %.4f; excess = %.4f" % (float(per), float(two_thirds), float(per - two_thirds)))
# method (d): 54 +- 1/2 over 78 +- 1/2
lo_d = (F(loss) - F(1, 2)) / (vol + F(1, 2))
hi_d = (F(loss) + F(1, 2)) / (vol - F(1, 2))
check(close(lo_d, 0.6815, 0.0001) and lo_d > two_thirds and close(hi_d, 0.7032, 0.0001), "bounds 0.6815 to 0.7032: the whole interval lies above 2/3")
# the three causes, one by one
check(two_thirds * vol == 52, "the loss that gives exactly 2/3 per pouce cube with 78 pouces: 52 gr")
check(F(54) / two_thirds == 81, "the volume that gives exactly 2/3 with 54 gr: 81 pouces")
check(F("0.65") * vol == F("50.7") and F("0.66") * vol == F("51.48"), "'a little under 2/3' = 0.65 to 0.66 needs a loss of 50.7 to 51.48 gr")
# (i) the units: the loss is 8g - (7g + 18) = g - 18 for g grains to the gros (8 gros to the once)
g = 72
check(8 * g - (7 * g + 18) == g - 18 == 54, "with g grains to the gros the loss is g - 18; g = 72 gives 54")
g_exact = 18 + 52
check(g_exact == 70 and F(g_exact - 18, 78) == two_thirds, "g = 70 would give exactly 2/3")
g_lo, g_hi = 18 + F("50.7"), 18 + F("51.48")
check(g_lo == F("68.7") and g_hi == F("69.48"), "g between 68.7 and 69.48 gives 0.65 to 0.66")
# Bayen prints the loss 54 for the same two weights: with the same scale 8 gros to the once, g - 18 = 54 gives g = 72.
check(54 + 18 == 72, "Bayen's printed loss 54 gr for the same two weights gives g = 72, if 8 gros make the once and the loss is the difference of the printed weights")
# apothecary scale (480 gr to the once, 60 to the drachm): loss 480 - (7 x 60 + 18) = 42
loss_ap = 480 - (7 * 60 + 18)
check(loss_ap == 42 and close(F(42, 78), 0.5385, 0.0001) and F(42, 78) < two_thirds, "apothecary scale: loss 42 gr, 42/78 = 0.538: 'a little under 2/3' fails the other way (0.538 is not 'un peu moins')")
# (ii) the common air that the retort held at the start: the retort has "deux pouces cubiques" of capacity (p. 431, p. 432); p. 431 says that the common air driven into the bell
# "à peine monter à un pouce cubique" (an upper bound, "en évaluant tout au plus haut"). Subtracting 1 pouce: 54/77. Subtracting the whole 2 pouces: 54/76.
check(close(F(54, 77), 0.7013, 0.0001) and F(54, 77) > per, "subtracting at most 1 pouce of the common air of the retort (p. 431): 54/77 = 0.7013, farther above 2/3")
check(close(F(54, 76), 0.7105, 0.0001) and F(54, 76) > F(54, 77), "subtracting the whole capacity 2 pouces: 54/76 = 0.7105")
# (iii) the looseness: 'un peu moins' is on the wrong side of 2/3 for any of the values above 2/3
check(per > two_thirds and F(54, 76) > two_thirds and hi_d > two_thirds, "every value computed from the printed weights lies above 2/3")
# against the 0,48 grain per pouce cube of common air of the memoir of 1774 (p. 364)
RHO = F("0.48")
check(close(per / RHO, 1.4423, 0.0001) and close(two_thirds / RHO, 1.3889, 0.0001), "9/13 over 0.48 = 1.442; 2/3 over 0.48 = 1.389")

# ------------------------------------------------------------------------------------------------
section("B. The mercury and the modern end check [assumption]")
hg_frac = F(out_gr, ONCE)
check(hg_frac == F(29, 32) and close(hg_frac, 0.90625, 1e-12), "printed: 522/576 = 29/32 = 0.90625 of the calx is mercury")
HG, OX = F("200.59"), F("15.999")                    # [assumption] atomic weights
frac_modern = HG / (HG + OX)
o_in_calx = F(ONCE) * OX / (HG + OX)
check(close(frac_modern, 0.92613, 0.00002), "modern HgO: mercury fraction 0.9261")
check(close(o_in_calx, 42.55, 0.01), "modern HgO: 1 once (576 gr) holds 42.55 gr of oxygen")
check(close(F(ONCE) - F(ONCE) * frac_modern, 42.55, 0.01), "576 x (1 - 0.92613) = 42.55 gr")
print("modern HgO: Hg fraction %.5f; oxygen in 576 gr: %.2f gr; mercury: %.2f gr (printed 522)" % (float(frac_modern), float(o_in_calx), float(ONCE * frac_modern)))
check(close(F(loss) / o_in_calx, 1.2692, 0.0005), "the printed loss 54 gr is 1.269 times the modern oxygen content of the calx")
check(close(ONCE * frac_modern - out_gr, 11.45, 0.01), "the mercury of the print (522) is 11.45 gr below the modern 533.45")
loss_pct, loss_pct_m = 1 - hg_frac, 1 - frac_modern
check(close(loss_pct, 0.09375, 1e-12) and close(loss_pct_m, 0.07387, 0.00002), "weight lost by the calx: 9.375 per cent (printed weights) against 7.387 per cent (modern HgO)")
# volume of 78 pouces of oxygen at 0 C [assumption: air 1.2929 kg/m3, molar masses air 28.9647, O2 31.998 from O 15.999]
PIED_ROI_MM = F("324.8394")
POUCE_MM = PIED_ROI_MM / 12
POUCE3_CM3 = (POUCE_MM / 10) ** 3
GRAIN_MG = F("489.5058") * 1000 / 9216               # grain de Paris, 53.115 mg [assumption]
air_gr_po3 = F("1.2929") / 1000 * POUCE3_CM3 / (GRAIN_MG / 1000)
M_AIR, M_O2 = F("28.9647"), 2 * OX
check(close(air_gr_po3, 0.4829, 0.0005), "air at 0 C: 0.4829 gr per pouce cube [assumption]")
ratio_o2 = M_O2 / M_AIR
check(close(ratio_o2, 1.1047, 0.0002), "O2 against air at equal volume: 1.1047 [assumption]")
o2_78 = vol * air_gr_po3 * ratio_o2
print("78 pouces of O2 at 0 C: %.2f gr [assumption]" % float(o2_78))
check(close(o2_78, 41.61, 0.05), "78 pouces of pure oxygen at 0 C weigh 41.6 gr [assumption]")
check(close(o2_78 / o_in_calx, 0.978, 0.002), "that is 0.978 of the oxygen in the calx by the modern formula [assumption]")
check(close(per / (o2_78 / vol), 1.298, 0.002), "9/13 is 1.298 times the modern weight of a pouce cube of oxygen at 0 C [assumption]")
check(close(per / RHO / ratio_o2, 1.3055, 0.001), "9/13 over 0.48, divided by the modern O2/air 1.1047, is 1.306")

# ------------------------------------------------------------------------------------------------
section("C. The experiment with charcoal (p. 431) and the fixed air")
check(F(48, ONCE) == F(1, 12), "48 gr of charcoal are 1/12 of the once of calx")
# The weight of the 64 pouces of fixed air is not computed in the text: it would need a density of fixed air that is not in the memoir (the memoir does not use Cavendish's number),
# and 64 pouces is a lower bound ("sans compter la portion ... absorbée par l'eau"). The weight of the charcoal and of the fixed air is not compared in the memoir.

# ------------------------------------------------------------------------------------------------
section("D. Bayen (Rozier III p. 284; V p. 156) [units: poids de marc as above]")
water_1775 = 43 * ONCE
check(water_1775 == 24768, "43 onces of water = 24768 gr")
pouce3_water_gr = POUCE3_CM3 / (GRAIN_MG / 1000)     # weight in grains of 1 pouce cube of water at 1 g/cm3 [assumption]
check(close(pouce3_water_gr, 373.4, 0.1), "1 pouce cube of water weighs 373.4 gr de Paris [assumption: 1 g/cm3]")
po_water = F(water_1775) / pouce3_water_gr
check(close(po_water, 66.32, 0.01), "the 43 onces of water fill 66.32 pouces cubes [assumption]")
check(close(F(78) / po_water, 1.176, 0.001) and close(po_water / 78, 0.850, 0.001), "78 pouces is 1.176 times the water volume of Bayen; the ratio the other way is 0.850")
ratio_75 = F(water_1775, 54)
check(close(ratio_75, 458.67, 0.01), "Bayen 1775: 54 gr of fluid for 24768 gr of water: 24768/54 = 458.67")
# 1774: 2 gros 63 gr of calx -> 2 gros 44 gr of mercury; loss 19; the charcoal lost 4; fluid at least 15 gr; 13 onces 6 gros of water
calx_74, hg_74 = 2 * GROS + 63, 2 * GROS + 44
check(calx_74 == 207 and hg_74 == 188 and calx_74 - hg_74 == 19 and 19 - 4 == 15, "Bayen 1774: 207 - 188 = 19; 19 - 4 = 15 gr")
w74 = 13 * ONCE + 6 * GROS
check(w74 == 7920 and F(w74, 15) == 528, "13 onces 6 gros = 7920 gr; 15 gr of fluid: 1/528 of the water")
check(close(F(800, 528), 1.5152, 0.0001) and close(F(800, 511), 1.5656, 0.0001), "at 800: 800/528 = 1.515 and Cavendish's 800/511 = 1.566")
check(close(ratio_75 / 528, 0.8687, 0.0001) and close(F(528) / ratio_75, 1.1512, 0.0001), "528/458.67 = 1.151: the fluid of 1775 is 1.151 times the weight (per volume of water) of the fluid of 1774")
check(close(F(800) / ratio_75, 1.7442, 0.0001), "Bayen 1775: 458.67 times lighter than water is 1.744 times the weight of common air at d_a = 800 (Cavendish's value for 50 degrees and 29 3/4 inches); 800/528 = 1.515 for 1774")
M_CO2 = F("44.01")
check(close(M_CO2 / M_AIR, 1.5194, 0.0005), "modern CO2/air 1.519 [assumption]")
check(F(15, 7920) == F(1, 528), "15/7920 = 1/528")
# Bayen's age
bay_b, bay_d = D(1725, 2, 7), D(1798, 2, 15)
check(age(bay_b, bay_d) == (73, 0, 8), "Bayen: 73 y 0 m 8 d at death")
check(age(bay_b, D(1775, 2, 7)) == (50, 0, 0), "Bayen is 50 years old on 7 Feb 1775")
check(age(bay_b, D(1774, 2, 1))[0] == 48 and age(bay_b, D(1774, 4, 30))[0] == 49, "Bayen at Feb 1774: 48 or 49 years; at April 1774: 49 years")

# ------------------------------------------------------------------------------------------------
section("E. Dates")
lav_b = D(1743, 8, 26)
dates = {
    "28 Feb 1775": (D(1775, 2, 28), "Tuesday"),
    "2 Mar 1775": (D(1775, 3, 2), "Thursday"),
    "30 Mar 1775": (D(1775, 3, 30), "Thursday"),
    "31 Mar 1775": (D(1775, 3, 31), "Friday"),
    "16 Apr 1775": (D(1775, 4, 16), "Sunday"),
    "26 Apr 1775": (D(1775, 4, 26), "Wednesday"),
    "25 May 1775": (D(1775, 5, 25), "Thursday"),
    "30 June 1775": (D(1775, 6, 30), "Friday"),
    "8 Aug 1778": (D(1778, 8, 8), "Saturday"),
    "12 Nov 1774": (D(1774, 11, 12), "Saturday"),
}
for k, (d, w) in dates.items():
    check(wd(d) == w, "%s was a %s" % (k, w))
    print("%s: %s" % (k, wd(d)))


def days(a, b):
    return (dates[b][0] - dates[a][0]).days


check(days("26 Apr 1775", "8 Aug 1778") == 1200, "26 Apr 1775 to 8 Aug 1778: 1200 days")
check(days("16 Apr 1775", "8 Aug 1778") == 1210, "Easter 1775 to 8 Aug 1778: 1210 days")
check(days("16 Apr 1775", "26 Apr 1775") == 10, "Easter 1775 to 26 Apr 1775: 10 days")
check(days("28 Feb 1775", "26 Apr 1775") == 57, "28 Feb to 26 Apr 1775: 57 days")
check(days("2 Mar 1775", "31 Mar 1775") == 29, "2 Mar to 31 Mar 1775: 29 days")
check(days("31 Mar 1775", "26 Apr 1775") == 26, "31 Mar to 26 Apr 1775: 26 days")
check(days("26 Apr 1775", "25 May 1775") == 29, "26 Apr to 25 May 1775: 29 days")
check(days("12 Nov 1774", "26 Apr 1775") == 165, "12 Nov 1774 (the reading on the tin) to 26 Apr 1775: 165 days")
check(days("30 Mar 1775", "31 Mar 1775") == 1, "the arret of 30 Mar 1775 and the repetition of 31 Mar 1775: one day apart")
check((D(1775, 2, 1) - D(1774, 11, 1)).days == 92, "1 Nov 1774 to 1 Feb 1775: 92 days")
check((D(1775, 4, 26) - D(1775, 2, 28)).days == 57 and (D(1775, 4, 26) - D(1775, 2, 1)).days == 84, "the issue of Feb 1775 (Bayen) lies 57 to 84 days before 26 Apr 1775")
check(age(lav_b, D(1775, 4, 26)) == (31, 8, 0), "Lavoisier at the reading of 26 Apr 1775: 31 y 8 m 0 d")
check(age(lav_b, D(1778, 8, 8)) == (34, 11, 13), "Lavoisier at the second reading, 8 Aug 1778: 34 y 11 m 13 d")
check(age(lav_b, D(1775, 3, 31)) == (31, 7, 5), "Lavoisier on 31 Mar 1775: 31 y 7 m 5 d")

print("\nchecks run:", N)
print("PASS")
