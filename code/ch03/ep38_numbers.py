# code/ch03/ep38_numbers.py -- every printed number of episode 3.8 (Black on steam, 1762 to 1765; Watt; Cavendish).
# Run from ROOT:  python -X utf8 code/ch03/ep38_numbers.py      (prints PASS at the end)
# Data are typed inline from Black, Lectures (ed. Robison, 1803), vol. 1, pp. 157-158 and 171-173 (page images, archive.org),
# Robison's preface pp. xlii-xlv (images), Cavendish's manuscript (Thorpe 1921, vol. 2, pp. 345-347; EVIDENCE.md Part 8.3 and
# the table of units.py section 8) and Watt's note (Robison, System of Mechanical Philosophy, ed. Brewster, 1822, vol. 2, p. 116).
# Exact arithmetic with fractions.Fraction; SymPy for the algebra; modern values are labelled [assumption].
import datetime
import statistics
from fractions import Fraction as F

import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


CW = F("4.1855")
L_s_modern_F = F("2256.4") / CW * F(9, 5)
L_f_modern_F = F("333.55") / CW * F(9, 5)

# ------------------------------------------------------------------------------------------------
section("A. The measurement equation L_s = (212 - t0) tau2 / tau1 (p. 158)")
Ls_s, Rr, t1s, t2s, T0s, Tb = sp.symbols("L_s R t1 t2 T0 T_b", positive=True)
# The fire gives R degrees per minute (degrees of one unit mass of water) all the time; tau1 warms the water from T0 to T_b;
# tau2 turns all of it into steam: the heat absorbed is R tau2, per unit mass L_s.
R_from_warmup = (Tb - T0s) / t1s
L_formula = sp.simplify((R_from_warmup * t2s).subs({}))
check(sp.simplify(L_formula - (Tb - T0s) * t2s / t1s) == 0, "A1: L_s = (T_b - T_0) tau2/tau1 from R = (T_b - T_0)/tau1 and L_s = R tau2")
# relative sensitivity: dL/L = d tau2/tau2 - d tau1/tau1
dlogL_t2 = sp.simplify(sp.diff(sp.log(L_formula), t2s) - 1 / t2s)
dlogL_t1 = sp.simplify(sp.diff(sp.log(L_formula), t1s) + 1 / t1s)
check(dlogL_t2 == 0 and dlogL_t1 == 0, "A2: d ln L = d tau2/tau2 - d tau1/tau1")
check(212 - 50 == 162 and F(162, 4) == F("40.5"), "A3: 212 - 50 = 162; 162/4 = 40 1/2 degrees each minute (printed 40 1/2)")


def Ls_trial(t0, tau1, tau2):
    return F(212 - t0) * F(tau2) / F(tau1)


L1 = Ls_trial(50, 4, 20)
check(L1 == 810, "A4: trial 1: 162 x 20/4 = 810 (printed 810)")
L2 = Ls_trial(50, F(7, 2), 18)
check(close(L2, 833.14, 0.005) and F(162 * 18 * 2, 7) == L2, "A5: trial 2: 162 x 18/3.5 = 833.14 (printed 'about 830')")
L3a = Ls_trial(50, F(25, 4), 28)
L3b = Ls_trial(50, F(25, 4), 29)
check(close(L3a, 725.76, 0.005) and close(L3b, 751.68, 0.005), "A6: trial 3: 162 x 28/6.25 = 725.76 and 162 x 29/6.25 = 751.68 (printed 'about 750')")
print("A7 per vessel: Ls = %.2f, %.2f, %.2f, %.2f" % tuple(map(float, (L1, L2, L3a, L3b))))

# per ounce (trials 2 and 3 print the quantity; trial 1 prints none)
t1_oz = (F(7, 2) / 8, F(25, 4) / 12)
t2_oz = (F(18, 8), F(28, 12), F(29, 12))
print("A8 minutes to boil per ounce: trial 2 %.4f; trial 3 %.4f; minutes to boil off per ounce: %.4f; %.4f; %.4f" % (*map(float, t1_oz), *map(float, t2_oz)))
check(close(t1_oz[0], 0.4375, 0.00005) and close(t1_oz[1], 0.5208, 0.00005), "A8: 0.4375 and 0.5208 minutes per ounce to reach the boil")
check(close(t2_oz[0], 2.25, 1e-9) and close(t2_oz[1], 2.3333, 0.00005) and close(t2_oz[2], 2.4167, 0.00005), "A9: 2.25, 2.33, 2.42 minutes per ounce to boil off")
check(close(t2_oz[1] / t2_oz[0], 1.037, 0.0005) and close(t2_oz[2] / t2_oz[0], 1.074, 0.0005), "A10: trial 3 per ounce is 1.037 and 1.074 times trial 2")
check(close(t1_oz[1] / t1_oz[0], 1.190, 0.0005), "A11: the time to the boil per ounce is 1.190 times larger in trial 3 than in trial 2 (the fire gave less heat per minute)")
R2 = F(162 * 8) / F(7, 2)     # heat rate in degree-ounces per minute of the fire under one vessel of trial 2
R3 = F(162 * 12) / F(25, 4)
print("A12 rate of the fire from the warm-up: trial 2 %.2f, trial 3 %.2f degree-ounces per minute; ratio %.3f" % (float(R2), float(R3), float(R3 / R2)))
check(close(R2, 370.29, 0.005) and close(R3, 311.04, 0.005) and close(R3 / R2, 0.840, 0.0005), "A12: 370.29 and 311.04; ratio 0.840 (a spread of 16 percent in the fire)")
check(close(F(25, 4) / F(7, 2), 1.7857, 0.0001) and F(12, 8) == F(3, 2), "A13: times to the boil 6.25/3.5 = 1.786; quantities 12/8 = 1.5")
check(close(F(18, 1) * F(3, 2), 27, 1e-9) and close(F(28, 18), 1.5556, 0.0001) and close(F(29, 18), 1.6111, 0.0001),
      "A14: times to boil off 28/18 = 1.556 and 29/18 = 1.611 against 1.5")

# Method (d): each printed time may move by 1/2 minute (the frame's rule, 3.171)
lo1 = F(162) * F(39, 2) / F(9, 2)
hi1 = F(162) * F(41, 2) / F(7, 2)
check(close(lo1, 702.0, 0.05) and close(hi1, 948.86, 0.01), "A15: trial 1, method (d): 702.0 to 948.9")
lo2 = F(162) * F(35, 2) / F(4)
hi2 = F(162) * F(37, 2) / F(3)
check(close(lo2, 708.75, 0.005) and close(hi2, 999.0, 0.005), "A16: trial 2, method (d): 708.75 to 999.0")
lo3 = F(162) * F(55, 2) / F(27, 4)
hi3 = F(162) * F(57, 2) / F(23, 4)
check(close(lo3, 660.0, 0.005) and close(hi3, 802.96, 0.01), "A17: trial 3 (28 minutes), method (d): 660.0 to 802.96")
print("A15-17 method (d): %.1f-%.1f ; %.2f-%.2f ; %.2f-%.2f" % (float(lo1), float(hi1), float(lo2), float(hi2), float(lo3), float(hi3)))
# Method (b): scatter of the three results
vals3 = [float(L1), float(L2), float(L3b)]
mean3 = statistics.mean(vals3)
sd3 = statistics.stdev(vals3)
print("A18 method (b): mean %.2f, sample sd %.2f, range %.2f to %.2f" % (mean3, sd3, min(vals3), max(vals3)))
check(close(mean3, 798.27, 0.005) and close(sd3, 41.98, 0.01), "A18: mean 798.27, sample standard deviation 41.98 (n = 3)")
mean3_printed = (810 + 830 + 750) / 3
mean3_two = (float(L1) + float(L2) + (float(L3a) + float(L3b)) / 2) / 3
check(close(mean3_printed, 796.67, 0.005) and close(mean3_two, 793.95, 0.005), "A19: mean of the printed 810, 830, 750 is 796.67; with the mean of the two vessels 793.95")
check(close(sd3 / mean3, 0.0526, 0.0005), "A20: sd/mean = 5.3 percent")
check(close(F(833 - 726, 726), 0.1474, 0.0005) and close(float(L2) - float(L3a), 107.38, 0.005), "A21: the range 725.76 to 833.14 is 107.38 degrees, 14.7 percent of 726")
check(close(float(L3a) / 810, 0.896, 0.0005) and close(float(L2) / 810, 1.0286, 0.0005), "A22: trial 3 (28 minutes) is 0.896 of 810; trial 2 is 1.029 of 810")
# Against the modern value
for nm, val in [("Black 810", 810), ("Black 726", 725.76), ("Black 833", 833.14), ("Irvin 739", 739), ("774", 774), ("750", 750), ("Watt 825", 825), ("Enquiry 790", 790),
                ("Cavendish 960", 960), ("Cavendish 982", 982), ("Cavendish 992", 992.1)]:
    print("  %-14s / modern %.1f = %.3f" % (nm, float(L_s_modern_F), val / float(L_s_modern_F)))
check(close(L_s_modern_F, 970.4, 0.1), "A23: modern latent heat of steam: 970.4 Fahrenheit degrees of one unit of water [assumption: 2256.4 kJ/kg; 4.1855 kJ/(kg K)]")
check(close(810 / float(L_s_modern_F), 0.8347, 0.0005) and close(960 / float(L_s_modern_F), 0.9893, 0.0005), "A24: 810 is 0.835 of 970.4; 960 is 0.989 of it")
check(close(float(L_s_modern_F) * 5 / 9, 539.1, 0.1), "A25: 539.1 kelvin-degrees of water")

# ------------------------------------------------------------------------------------------------
section("B. The distillation, 9 October 1764 (pp. 171-173)")
check(F(1110, 256) == F("4.3359375") and 4 * 256 + 5 * 16 + 6 == 1110, "B1: 4 lb 5 oz 6 dr = 1110 dr (16 dr = 1 oz; 16 oz = 1 lb avoirdupois) = 4.3359 lb")
check(52 + 24 == 76 and 100 - 76 == 24 and 123 - 100 == 23 and 24 + 24 + 23 == 71 and 123 - 52 == 71, "B2: refrigeratory 52, 76, 100, 123: rises 24, 24, 23, total 71")
check(F(71 * 38, 3) == F(2698, 3) and close(F(71 * 38, 3), 899.33, 0.005), "B3: 3 : 38 :: 71 : 899 1/3")
check(212 - 52 == 160, "B4: 212 - 52 = 160 (the rise of the 5 measures of still water)")
check(899 - 160 == 739, "B5: 899 - 160 = 739")
check(close(F(2698, 3) - 160, 739.33, 0.005), "B5b: with 899 1/3: 739 1/3")
check(212 - 87 == 125 and close(F(2698, 3) - 125, 774.33, 0.005), "B6: 212 - 87 = 125; 899 1/3 - 125 = 774 1/3")
check(F(52 + 123, 2) == F("87.5") and close(F(2698, 3) - (212 - F("87.5")), 774.83, 0.005), "B7: the mean of 52 and 123 is 87.5; with it: 774.83 (Black prints 'about 87' and 774)")
check(80 == 60 + 20 and 225 == 3 * 60 + 45, "B8: 1 h 20 min = 80 min; 3 h 45 min = 225 min")
check(F(160 * 225, 80) == 450 and F(450 * 5, 3) == 750, "B9: 80 : 225 :: 160 : 450; 450 x 5/3 = 750")
check(F(225, 80) == F("2.8125"), "B10: the boil-off took 225/80 = 2.8125 times the warm-up")
print("B11 minutes: fire lit 40 min before; first drop at 80 min; 3 measures over 225 min; total of the run %d min" % (80 + 225))
check(80 + 225 == 305 and 40 + 80 + 225 == 345, "B11: 80 + 225 = 305 minutes to the end of the distillation; 345 from the lighting of the fire")
check(close(F(2698, 3) / 750, 1.199, 0.001) and close(750 / float(L_s_modern_F), 0.7729, 0.0005) and close(774.33 / float(L_s_modern_F), 0.798, 0.001),
      "B12: 899 1/3 is 1.199 of 750; 750 is 0.773 of 970.4; 774 is 0.798 of it")
check(close(739.33 / float(L_s_modern_F), 0.7619, 0.0005), "B13: 739 1/3 is 0.762 of 970.4")
check(close(F(38, 3) / 2, 6.333, 0.001), "B13b: a half-degree in the 71 moves 71 x 38/3 by 38/3 x 1/2 = 6.33")
# Preface (Robison 1803, pp. xlii-xlv)
check(F(212 - 50) * 5 == 810 and 20 * 40 == 800, "B14: preface: five times as long: 162 x 5 = 810; 20 degrees to 40 pounds: 20 x 40 = 800")
check(5 * 158 == 790 and 54 + 158 == 212, "B14b: the Enquiry: 54 + 158 = 212; 5 x 158 = 790")
check(close(F(850, 825), 1.0303, 0.0001) and 850 - 825 == 25, "B14c: Robison's 'not less than 850' is 1.030 of the 825 that Black prints for Watt's trials: 25 degrees more")
check(F(790, 810) == F(79, 81) and close(F(790, 810), 0.9753, 0.0001), "B15: the Enquiry's 790 is 0.975 of 810")
check(close(850 / float(L_s_modern_F), 0.8760, 0.0005) and close(825 / float(L_s_modern_F), 0.8502, 0.0005), "B16: 850 is 0.876 of 970.4; 825 is 0.850 of it")
check(close(800 / float(L_s_modern_F), 0.8244, 0.0005), "B17: 800 is 0.824 of 970.4")
# Irvine 1805 p. 47: about 800; Watt 900 to 950; Lavoisier 1000
check(close(900 / float(L_s_modern_F), 0.9274, 0.0005) and close(950 / float(L_s_modern_F), 0.9790, 0.0005) and close(1000 / float(L_s_modern_F), 1.0305, 0.0005),
      "B18: 900, 950 and 1000 are 0.927, 0.979 and 1.031 of 970.4")

# ------------------------------------------------------------------------------------------------
section("C. Watt's tea-kettle experiment (Brewster 1822, vol. 2, p. 116, as Watt quotes his own earlier account)")
# 'water converted into steam can heat about six times its own weight of well-water to 212'
for tw in (40, 50, 55):
    print("C1 well-water at %d F: heat per unit mass of steam 6 x (212 - %d) = %d" % (tw, tw, 6 * (212 - tw)))
check(6 * (212 - 50) == 972, "C1: with well-water at 50 degrees (this book's assumption; Watt prints no temperature): 972")
check(F(212) - F(810, 6) == 77, "C2: for 810 the well-water would have been at 212 - 810/6 = 77")
check(F(1, 6) * 6 == 1 and close(1 / (1 + 1 / 6.0), 0.857, 0.001), "C3: an addition of one sixth: the vessel's water ends at 7/6 of its first weight (6 : 1)")
check(6 * (212 - 77) == 810, "C4: 6 x (212 - 77) = 810")
check(close(972 / 810, 1.2, 1e-9), "C5: 972 is 1.2 times 810")

# ------------------------------------------------------------------------------------------------
section("D. Cavendish's steam (MS pp. 345-347; Thorpe 1921, vol. 2)")


def sec(h, mnt, sc):
    return h * 3600 + mnt * 60 + sc


times = [sec(0, 55, 2), sec(0, 56, 5), sec(0, 57, 10), sec(0, 58, 15), sec(0, 59, 18), sec(1, 0, 20), sec(1, 1, 26), sec(1, 2, 27), sec(1, 3, 30),
         sec(1, 4, 34), sec(1, 5, 38), sec(1, 6, 43), sec(1, 7, 48), sec(1, 8, 52), sec(1, 9, 57), sec(1, 11, 0), sec(1, 12, 8), sec(1, 13, 18),
         sec(1, 14, 23), sec(1, 15, 33), sec(1, 16, 41), sec(1, 17, 49), sec(1, 18, 55), sec(1, 20, 0)]
degrees = list(range(95, 215, 5))
check(len(times) == 24 and degrees[0] == 95 and degrees[-1] == 210, "D1: 24 rows of the table, 95 to 210 'called' degrees by 5")
t95, t165, t195 = times[0], times[14], times[20]
check(degrees[14] == 165 and degrees[20] == 195, "D2: rows 14 and 20 are 165 and 195")
tb_, toff_ = sec(1, 20, 22), sec(1, 40, 15)
check(toff_ - tb_ == 1193 and divmod(toff_ - tb_, 60) == (19, 53), "D3: boil began 1 h 20 m 22 s, off at 1 h 40 m 15 s: 19 min 53 s = 1193 s")
W0, Wl = F("15.696"), F("1.469")
check(close(W0 / Wl, 10.685, 0.001), "D4: water 15.696 oz, lost 1.469 oz: ratio 10.685")
# the thermometer corrections of p. 345: 'called 195' is 196.1; 'called 165' is 165.7; 95 true
r_a = F(t195 - t95) / (F("196.1") - 95)
r_b = F(t195 - t165) / (F("196.1") - F("165.7"))
r_u = F(t195 - t95, 100)
print("D5 seconds per degree: %.3f (95 to 196.1), %.3f (165.7 to 196.1), %.3f (uncorrected, 95 to 195)" % (float(r_a), float(r_b), float(r_u)))
check(t195 - t95 == 1299 and t195 - t165 == 404 and t195 == 4601 and t95 == 3302 and t165 == 4197, "D4b: 4601 - 3302 = 1299 s; 4601 - 4197 = 404 s")
check(close(F("196.1") - 95, 101.1, 1e-9) and close(F("196.1") - F("165.7"), 30.4, 1e-9), "D4c: 196.1 - 95 = 101.1 degrees; 196.1 - 165.7 = 30.4 degrees")
check(close(r_a, 12.848, 0.001) and close(r_b, 13.289, 0.001) and close(r_u, 12.99, 0.01), "D5: 12.85, 13.29 and 12.99 s per degree")


def L_cav(rate):
    return F(toff_ - tb_) / rate * W0 / Wl


check(close(L_cav(r_a), 992.1, 0.1) and close(L_cav(r_b), 959.2, 0.1) and close(L_cav(r_u), 981.3, 0.1), "D6: L = 992.1, 959.2, 981.3")
check(close((r_b - r_a) / r_a, 0.0344, 0.0005), "D7: the rates differ by 3.4 percent")
check(close((L_cav(r_a) - L_cav(r_b)) / L_cav(r_b), 0.0343, 0.0005), "D8: 992.1 and 959.2 differ by 3.4 percent")
check(abs(float(L_cav(r_u)) - 982) < 1.0 and abs(float(L_cav(r_b)) - 960) < 1.0 and abs(float(L_cav(r_a)) - 982) > 5, "D9: 982 is reproduced only by the uncorrected rate (981.3); 960 by the 165.7 to 196.1 rate (959.2); 992.1 is not printed")
dts = [b - a for a, b in zip(times, times[1:])]
check(close(sum(dts[:20]) / 20 / 5, 12.99, 0.01), "D10: mean of the 20 intervals of 5 degrees from 95 to 195: 12.99 s per degree")
print("D10 seconds per 5 degrees:", dts)
d20 = dts[:20]
check(min(d20) == 61 and max(d20) == 70 and d20[0] == 63, "D11: the 20 intervals of 5 degrees (95 to 195) run from 61 s to 70 s; the first is 63 s")
first5, last5 = sum(d20[:5]) / 5 / 5, sum(d20[-5:]) / 5 / 5
print("D11 s per degree: first five intervals (95 to 120) %.3f; last five (170 to 195) %.3f; ratio %.3f" % (first5, last5, last5 / first5))
check(close(first5, 12.72, 0.005) and close(last5, 13.64, 0.005) and close(last5 / first5, 1.072, 0.001), "D11b: 12.72 s per degree at the start, 13.64 at the end: the time for one degree rises by 7.2 percent (called degrees)")
check(close(float(L_cav(r_b)) / float(L_s_modern_F), 0.9885, 0.0005) and close(float(L_cav(r_a)) / float(L_s_modern_F), 1.0224, 0.0005), "D12: 959.2 is 0.989 of 970.4; 992.1 is 1.022 of it")
check(close(float(L_cav(r_u)) / float(L_s_modern_F), 1.0112, 0.0005), "D13: 981.3 is 1.011 of 970.4")
# Cavendish and Black: 960/810
check(close(960 / 810, 1.185, 0.001) and close(982 / 810, 1.212, 0.001), "D14: Cavendish's 960 is 1.185 of Black's 810; 982 is 1.212 of it")
# Cavendish's snow value: about 170 in the MS, 'rather more than 150' in 1783
check(close(170 / float(L_f_modern_F), 1.185, 0.001) and close(150 / float(L_f_modern_F), 1.0458, 0.0005), "D15: 170 is 1.185 of the modern 143.4; 150 is 1.046 of it (cited from 3.9)")

# ------------------------------------------------------------------------------------------------
section("E. The join to chapter 2: the heat of steam grows with the volume (3.181)")
v_ratios = {"13 365": 13365, "14 000": 14000, "4000": 4000, "2669.4": F("2669.4")}
rho_s, V, Lsym = sp.symbols("rho_s V L_s", positive=True)
Q_walls = Lsym * rho_s * V
check(sp.simplify(Q_walls.subs(V, 2 * V) / Q_walls) == 2, "E1: the heat set free per fill is L_s rho_s V: doubling V doubles it")
for nm, v in v_ratios.items():
    print("E2 volume ratio %s: heat set free per unit volume of steam, in degrees of one unit mass of water: 810/%s = %.4f" % (nm, nm, float(F(810) / v)))
check(close(F(810) / 13365, 0.06061, 0.00001) and close(F(810) / 14000, 0.05786, 0.00001) and close(F(810) / 4000, 0.2025, 1e-9) and close(F(810) / F("2669.4"), 0.30344, 0.00001),
      "E2: 810/13365 = 0.0606; 810/14000 = 0.0579; 810/4000 = 0.2025; 810/2669.4 = 0.3034")
check(close(F(14000, 2669), 5.245, 0.001) and close(F(13365, 4000), 3.341, 0.001) and close(F(14000, 4000), 3.5, 1e-9), "E3: spread of the four volume ratios: 14 000 / 2669.4 = 5.24 (the largest); 14 000 / 4000 = 3.5")
check(close(14000 / 2669.4, 5.245, 0.002), "E3b: 14 000 / 2669.4 = 5.245")
# the fire of chapter 2 (2.71): heat set free by one fill of a tube of volume V; Black's rate is per unit mass
check(F(810) * 1 == 810, "E4: one unit of mass of water in the tube takes 810 degrees-of-mass to become steam (Black's 810)")

# the time to fill a tube with steam: fixed heat flux q per unit area of the base, height h, area A
A_, h_, q_ = sp.symbols("A h q", positive=True)
tau_fill = Lsym * rho_s * (A_ * h_) / (q_ * A_)
check(sp.simplify(tau_fill - Lsym * rho_s * h_ / q_) == 0 and sp.simplify(sp.diff(tau_fill, A_)) == 0, "E5: the time to fill a tube is L_s rho_s h / q: independent of the area A, in proportion to the height h")
check(sp.simplify(tau_fill.subs(h_, 4 * h_) / tau_fill) == 4 and F(4, 2) == 2, "E6: a tube twice as high takes twice as long (4 pedes against 2)")

# ------------------------------------------------------------------------------------------------
section("G. Watt's own numbers (Brewster 1822, vol. 2, 'On Steam', p. 10 and notes)")
# p. 10 (IMG, leaf 32): 63679 grains of water and so on heated 9.25 degrees by 540 grains of condensed steam
w_ = F(63679) * F("9.25")
check(w_ == F("589030.75"), "G1: 63679 x 9.25 = 589 030.75 (printed)")
g1 = w_ / 540
check(close(g1, 1090.80, 0.005), "G2: 589 030.75 / 540 = 1090.80 (Watt prints 1090.79, truncated)")
check(close(g1 + 62, 1152.79, 0.015) and close(g1 + 62 - 146, 1006.79, 0.015), "G3: + 62 = 1152.79; - 146 = 1006.79 (printed 1006.79): the latent heat at that temperature")
# the experiment of 23 February 1781 (OCR; page image not seen): 17 500 grains warmed 46 degrees (+ 0.5 for the pan) by 760 grains of steam
g2 = F(17500) * F("46.5") / 760
print("G4 (OCR) heat per unit mass of the condensed steam: %.2f (Watt prints 1070)" % float(g2))
check(close(g2, 1070.72, 0.005) and 1070 + F("89.5") == F("1159.5") and F("1159.5") - 212 == F("947.5"), "G4: 1070 + 89.5 = 1159.5; - 212 = 947.5 (Watt's OCR value of 947.5)")
check(close(947.5 / float(L_s_modern_F), 0.9764, 0.0005) and close(1006.79 / float(L_s_modern_F), 1.0376, 0.0005) and close(1200 / float(L_s_modern_F), 1.2366, 0.0005),
      "G5: 947.5 is 0.976 of 970.4; 1006.79 is 1.038 of it (at a lower temperature); 'above 1200' is above 1.237 of it")
check(close(F(1200, 825), 1.4545, 0.0001), "G6: Watt's 'above 1200' of 1765 against the 825 that Black prints for Watt's trials of 1764: 1.45")

# ------------------------------------------------------------------------------------------------
section("F. Dates")
d1, d2, d0 = datetime.date(1762, 10, 4), datetime.date(1764, 10, 9), datetime.date(1762, 4, 23)
check(d1.strftime("%A") == "Monday" and d2.strftime("%A") == "Tuesday", "F1: 4 October 1762 a Monday; 9 October 1764 a Tuesday")
check((d1 - d0).days == 164, "F2: 23 April 1762 to 4 October 1762: 164 days")
check((d2 - d1).days == 736, "F3: 4 October 1762 to 9 October 1764: 736 days")
check(d2 - d1 == datetime.timedelta(days=736) and 2 * 365 + 6 == 736, "F4: 2 years and 5 days = 736 days (1764 is a leap year; 29 February 1764 lies between)")
check(datetime.date(1780, 3, 15).strftime("%A") == "Wednesday", "F5: 15 March 1780 a Wednesday")
check(1780 - 1764 == 16 and 1814 - 1764 == 50 and 1814 - 1780 == 34, "F7: Watt's letter of May 1814 is 50 years after 1764 and 34 after 1780")
check(1803 - 1764 == 39 and 1803 - 1762 == 41, "F8: Robison's edition of 1803 is 39 years after 1764 and 41 after 1762")
check(1770 - 1764 == 6, "F9: the Enquiry of 1770 is 6 years after 1764")

print("\nPASS  ep38_numbers.py  (%d checks)" % N)
