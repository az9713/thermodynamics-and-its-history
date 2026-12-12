# code/ch03/ep37_numbers.py -- every printed number of episode 3.7 (Black on ice and capacity, 1757 to 1762).
# Run from ROOT:  python -X utf8 code/ch03/ep37_numbers.py      (prints PASS at the end)
# Data are typed inline from Black, Lectures on the Elements of Chemistry (ed. Robison, 1803), vol. 1, pp. 79-81 and
# 120-125, read from the page images (archive.org); modern values are labelled [assumption].
# Exact arithmetic with fractions.Fraction where the source prints whole numbers or fractions; float only for
# logarithms and exponentials. The SymPy derivations are in code/ch03/ep37_sympy.py.
import datetime
import itertools
import math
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


# ------------------------------------------------------------------------------------------------
section("A. First experiment (pp. 120-122): the measurement equation L_f = Q_dot tau - (t_x - 32)")
rise_first_half_hour = 40 - 33           # water glass, 33 -> 40 in half an hour (p. 121)
half_hours = 21                           # ice glass: 21 half-hours (p. 122)
total_heat = rise_first_half_hour * half_hours
shown = 40 - 32                           # the ice-water at the end stands at the 40th degree (p. 121-122)
L1 = total_heat - shown
check(rise_first_half_hour == 7 and total_heat == 147, "A1: 7 x 21 = 147 (printed 147)")
check(shown == 8 and L1 == 139, "A2: 147 - 8 = 139 (printed: 'the remaining 139 or 140')")
L1_mid = F(139 + 140, 2)
check(L1_mid == F("139.5"), "A3: midpoint of 139 and 140 is 139.5")
hours = F(half_hours, 2)
check(hours == F("10.5"), "A4: 21 half-hours = 10.5 hours (p. 121: '10 1/2 hours')")
# Method (d): each printed whole number may move by 1/2.
lo = F(13, 2) * F(41, 2) - F(17, 2)
hi = F(15, 2) * F(43, 2) - F(15, 2)
print("A5 method (d) for 7 x 21 - 8: %.2f to %.2f" % (float(lo), float(hi)))
check(lo == F("124.75") and hi == F("153.75"), "A5: method (d): 124.75 to 153.75")
check(F(1, 2) + F(1, 2) == 1 and F(139) - lo == F("14.25") and hi - F(139) == F("14.75"),
      "A6: the bounds lie 14.25 below and 14.75 above 139")
print("A7 width of the method (d) band: %.1f degrees, %.1f %% of 139" % (float(hi - lo), float((hi - lo) / 139 * 100)))
check(hi - lo == 29 and close((hi - lo) / 139, 0.2086, 0.0005), "A7: band 29 degrees = 20.9 % of 139")

# ------------------------------------------------------------------------------------------------
section("B. Reconstruction by this book: Newton's rule as a model of the diminishing rate of p. 122")
T_air, T_ice0, T_w0, T_w1 = 47, 32, 33, 40
kappa = 2 * math.log(2)                   # from: excess 14 -> 7 in 0.5 h; heat in = eps0 - eps1 = 7
check(T_air - T_w0 == 14 and T_air - T_w1 == 7, "B1: excess over the air 14 at the start, 7 after half an hour")
check(close(kappa, 1.3863, 0.0001), "B2: kappa = ln 2 / 0.5 h = 2 ln 2 = 1.386 per hour")
check(close((T_air - T_w0) * (1 - math.exp(-kappa * 0.5)), 7, 1e-12),
      "B3: heat in over the first half hour = 14 (1 - e^(-kappa/2)) = 7 = printed 7")
H = float(hours)
Q_hold40 = kappa * H * (T_air - 40)       # surface water held at 40 the whole time
Q_hold32 = kappa * H * (T_air - 32)       # surface water held at 32 the whole time
print("B4 total heat in 10.5 h: surface held at 40: %.2f; held at 32: %.2f" % (Q_hold40, Q_hold32))
check(close(Q_hold40, 101.9, 0.05) and close(Q_hold32, 218.3, 0.05), "B4: bounds on the total heat: 101.9 and 218.3")
check(close(Q_hold32 - Q_hold40, 116.45, 0.01) and close((Q_hold32 - Q_hold40) / 29, 4.02, 0.01), "B4b: the model bounds are 116.45 degrees apart, 4.0 times the 29 degree method (d) band")
check(close(Q_hold40 - 8, 93.9, 0.05) and close(Q_hold32 - 8, 210.3, 0.05), "B5: minus the 8 degrees: 93.9 and 210.3")
Tm = (T_ice0 + 40) / 2                     # surface water rises linearly 32 -> 40 (assumption of this book)
Q_lin = kappa * H * (T_air - Tm)
print("B6 surface rising linearly 32 -> 40 (assumption): Q = %.2f; L_f = %.2f; ratio to 139.5 = %.3f" % (Q_lin, Q_lin - 8, (Q_lin - 8) / 139.5))
check(close(Q_lin, 160.1, 0.05) and close(Q_lin - 8, 152.1, 0.05) and close((Q_lin - 8) / 139.5, 1.090, 0.001),
      "B6: linear rise: Q = 160.1, L_f = 152.1, 1.09 times 139.5 (illustration only)")
Tm_black = T_air - 147 / (kappa * H)       # the mean surface temperature that reproduces Black's 147
print("B7 mean surface temperature that gives Black's 147: %.2f F" % Tm_black)
check(close(Tm_black, 36.90, 0.01), "B7: Black's 147 needs a mean surface temperature of 36.90")
check(close((Tm_black - 32) / 8, 0.6125, 0.001), "B7b: that is 61 % of the way from 32 to 40")
per_degree = kappa * H
check(close(per_degree, 14.56, 0.01), "B8: one degree of mean surface temperature shifts the total heat by kappa x 10.5 = 14.56")
# The frame's case (3.137): the surface stays at 32 while ice remains, the water warms 32 -> 40 afterwards.
t_warm = math.log((T_air - 32) / (T_air - 40)) / kappa
t_melt = H - t_warm
L_frame = kappa * (T_air - 32) * t_melt
print("B9 frame (3.137): warm-up %.4f h; melt %.4f h; L_f = %.1f" % (t_warm, t_melt, L_frame))
check(close(t_warm, 0.5498, 0.00005) and close(t_melt, 9.9502, 0.00005) and close(L_frame, 206.9, 0.05),
      "B9: warm-up 0.5498 h, melting 9.9502 h, L_f = 206.9")
check(close(L_frame + 8, 214.9, 0.05) and L_frame + 8 < Q_hold32 and L_frame + 8 > Q_hold40,
      "B10: that case has a total heat of 214.9, inside the bounds 101.9 to 218.3")
check(close(L_frame / 139.5, 1.483, 0.001), "B11: 206.9 / 139.5 = 1.48")
check(close(143 / (kappa * (T_air - 32)) + t_warm, 7.43, 0.01) and close((143 / (kappa * 15) + t_warm) * 2, 14.85, 0.005),
      "B12: with L_f = 143 the frame case needs 7.43 h = 14.85 half-hours, not 21 (the frame prints 14.8)")
# Black's own words (p. 122): the ice glass receives heat 'with the same celerity (very nearly)': mean rate in the two glasses.
mean_rate_ice = 147 / H                    # per hour, from Black's numbers
mean_rate_water = 14 * (1 - math.exp(-kappa * 0.5)) / 0.5   # first half-hour of the water glass, per hour
print("B13 mean rate of heat into the ice glass %.2f per hour; into the water glass in its first half hour %.2f per hour" % (mean_rate_ice, mean_rate_water))
check(close(mean_rate_ice, 14.0, 1e-9) and close(mean_rate_water, 14.0, 1e-9),
      "B13: 147/10.5 = 14 per hour; 7 per half hour = 14 per hour (equal by construction of Black's rule)")
rate_water_end = kappa * (T_air - 40)
print("B14 rate into the water glass at its 40th degree: %.2f per hour = %.2f of its initial rate" % (rate_water_end, rate_water_end / (kappa * 14)))
check(close(rate_water_end / (kappa * 14), 0.5, 1e-12), "B14: the rate at 40 degrees is half the rate at 33 degrees")

# ------------------------------------------------------------------------------------------------
section("C. The vessel (assumption (c)): L_f = (1 + g) x 139 if the glass of water equivalent G has g = G / M")
for g in (0, F(1, 20), F(1, 10), F(1, 5)):
    print("C: g = %s gives L_f = %.2f" % (g, float((1 + g) * 139)))
check((1 + F(1, 10)) * 139 == F("152.9"), "C1: g = 0.1 gives 152.9 (illustration: glass of p. 124, 8 half-drachms of water, against 5 oz)")
g_p124 = F(4, 8) / 5
print("C4 water equivalent of the p. 124 glass (1/2 oz) against 5 oz of water: g = %.2f -> L_f = %.1f" % (float(g_p124), float((1 + g_p124) * 139)))
check(g_p124 == F(1, 10) and (1 + g_p124) * 139 == F("152.9"),
      "C4: p. 124 glass is 16 half-drachms = 1 oz of glass = 1/2 oz of water; against 5 oz: g = 0.1, 152.9 (a different glass from p. 120)")
check(F(16, 2) / 8 == 1, "C5: 16 half-drachms = 8 drachms = 1 oz")

# ------------------------------------------------------------------------------------------------
section("D. Second experiment (pp. 123-125): ice in warm water")
ice, hot, glass = 119, 135, 16            # half-drachms (p. 124)
Gw = F(glass, 2)
check(ice + hot == 254 and hot + Gw == 143 and ice + hot + Gw == 262, "D1: 119 + 135 = 254; 135 + 8 = 143; 254 + 8 = 262")
check(190 - 32 == 158 and 53 - 32 == 21, "D2: 190 - 32 = 158; 53 - 32 = 21")
expected = F(158 * 143, 262)
check(expected == F(11297, 131) and close(expected, 86.24, 0.005), "D3: expected rise 158 x 143/262 = 86.24 (printed 86)")
lost = 86 - 21
check(lost == 65 and close(F(65 * 262, 119), 143.11, 0.005), "D4: lost 65; 65 x 262/119 = 143.11 (printed 143)")
L_unrounded = F((expected - 21) * 262, 119)
check(close(L_unrounded, 143.63, 0.005), "D5: with 86.24 unrounded: 143.63")
check(close(F((135 + 8) * (190 - 53), 119) - 21, 143.63, 0.005), "D6: heat balance (135 + 8)(190 - 53)/119 - 21 = 143.63")
print("D6 = (143 x 137)/119 - 21 = %.4f - 21 = %.4f" % (143 * 137 / 119, 143 * 137 / 119 - 21))
check(F(143 * 137, 119) - 21 == F(19591, 119) - 21 and close(F(143 * 137, 119), 164.63, 0.005), "D7: 143 x 137/119 = 164.63")
check(176 - 32 == 144, "D8: p. 125: water at 176 gives ice-water ready to freeze: 176 - 32 = 144")
check(close(F(86 * 262, 158 * 119) , 1.1985, 0.0005), "D9: the 86 against the whole available rise (see sympy for the sign): 86 x 262 / (158 x 119) = 1.1985")
# Method (d) on the heat balance: each printed whole number moves by 1/2 (thermometer, glass, masses).
def Lf_bal(Mw, G, tw, tx, Mi):
    return (Mw + G) * (tw - tx) / Mi - (tx - 32)


vals = [(F(Mw), F(G), F(tw), F(tx), F(Mi))
        for Mw, G, tw, tx, Mi in itertools.product((F(269, 2), F(271, 2)), (F(15, 2), F(17, 2)), (F(379, 2), F(381, 2)), (F(105, 2), F(107, 2)), (F(237, 2), F(239, 2)))]
Ls = [Lf_bal(*v) for v in vals]
print("D10 method (d) on the balance, five quantities each moved by 1/2: %.2f to %.2f" % (float(min(Ls)), float(max(Ls))))
check(close(min(Ls), 140.11, 0.005) and close(max(Ls), 147.20, 0.005), "D10: method (d): 140.11 to 147.20")
check(close(Lf_bal(135, 8, 190, 53, 119), 143.63, 0.005), "D11: central value 143.63")
# Black's p. 125: centre of the ice colder than the surface by one or two degrees.
for cice in (F(1, 2), F(1)):
    print("D12: heat of 1 or 2 degrees of ice at capacity %s: %s" % (cice, [float(d * cice) for d in (1, 2)]))
check(F(143) - F("139.5") == F("3.5") and close(F(143) - 139, 4, 1e-9) and close(F("143.11") - 139, 4.11, 1e-9),
      "D13: the difference between the two experiments: 3.5 (143 and 139.5), 4 (143 and 139), 4.11 (143.11 and 139)")
check(close(2 / 3.5, 0.571, 0.001), "D14: at capacity 1, 2 degrees explain at most 57 % of the 3.5 difference")
check(close(1 / 3.5, 0.2857, 0.0005), "D15: 1 degree explains 29 % of it")

# ------------------------------------------------------------------------------------------------
section("E. Capacity (pp. 79-81): mercury and water")
check(F(150 - 120) == 30 and F(120 - 100) == 20 and F(120 - 100, 150 - 120) == F(2, 3),
      "E1: mercury loses 30, water gains 20; ratio of the capacities per measure 2/3")
check(3 * F(2, 3) == 2, "E2: 3 measures of mercury = 2 of water")


def mix(t_w, t_m, kap, m_w=1, m_m=1):
    """Degree of the mixture of water (measure m_w, degree t_w) and mercury (measure m_m, degree t_m), capacity of a mercury measure kap."""
    return (m_w * t_w + m_m * kap * t_m) / (m_w + m_m * kap)


check(mix(F(150), F(100), F(2, 3)) == 130, "E3: water 150, mercury 100: 130 (printed 130)")
check(mix(F(100), F(150), F(2, 3)) == 120, "E4: water 100, mercury 150: 120 (printed 120)")
check(mix(F(100), F(150), F(2, 3), 2, 3) == 125, "E5: 2 water at 100, 3 mercury at 150: 125 (printed 125)")
check(mix(F(100), F(150), F(1)) == 125, "E6: equal measures, capacity by volume (kappa = 1): 125 (the rule 'heat goes by space')")
k_mass = F("13.575")
r_mass = mix(F(100), F(150), k_mass)
print("E7 equal measures, capacity by mass (kappa = 13.575): %.2f" % float(r_mass))
check(close(r_mass, 146.57, 0.005) and close(F(13575, 14575), 0.9314, 0.00005), "E7: by mass: 146.57; fraction 13575/14575 = 0.9314")
check(close(100 + F(50) * F(2, 5), 120, 1e-12), "E8: 3 : 2 ratio: fraction 2/5 of the way: 100 + 50 x 2/5 = 120")
print("E9 error of each rule against the printed 120: by mass %.2f (%.0f %% of the 50 degree range); by volume %.2f (%.0f %%)" %
      (float(r_mass - 120), float((r_mass - 120) / 50 * 100), 5.0, 10.0))
check(close((r_mass - 120) / 50, 0.5314, 0.0005) and F(125 - 120, 50) == F(1, 10), "E9: by mass 26.57 = 53 % of 50; by volume 5 = 10 % of 50")
check(close(float(r_mass - 120) / 5, 5.31, 0.01), "E10: the by-mass error is 5.3 times the by-volume error")
# Per mass (book's conversion with the density of mercury of Cavendish, 13.575; label [assumption])
kappa_mass_black = F(2, 3) / k_mass
CW = F("4.1855")
C_HG = F("0.1395")
RHO_HG20 = F("13.546")
kappa_modern = RHO_HG20 * C_HG / CW
c_mass_modern = C_HG / CW
print("E11 per mass: Black 2/3 / 13.575 = %.4f; modern 0.1395/4.1855 = %.4f; ratio %.2f" % (float(kappa_mass_black), float(c_mass_modern), float(kappa_mass_black / c_mass_modern)))
check(close(kappa_mass_black, 0.04911, 0.00005) and close(c_mass_modern, 0.03333, 0.00005) and close(kappa_mass_black / c_mass_modern, 1.473, 0.002),
      "E11: per mass Black 0.0491, modern 0.0333: 1.47 times")
check(close(kappa_modern, 0.4515, 0.0005), "E12: modern capacity per volume 0.4515 [assumption: 0.1395 kJ/(kg K); 13.546 g/cm3; 4.1855 kJ/(kg K)]")
check(close(F(2, 3) / kappa_modern, 1.4767, 0.002), "E13: 2/3 is 1.48 times 0.4515")
mix_modern = mix(F(100), F(150), kappa_modern)
print("E14 modern capacity: equal measures, water 100, mercury 150 -> %.2f" % float(mix_modern))
check(close(mix_modern, 115.55, 0.01), "E14: modern kappa gives 115.55, not 120")
check(close(120 - mix_modern, 4.45, 0.01), "E15: the difference 120 - 115.55 = 4.45 degrees")
check(close(mix(F(100), F(150), kappa_modern, 2, 3), 120.19, 0.005), "E16: 2 water + 3 mercury with the modern kappa: 120.19 (printed 125)")
check(close(mix(F(150), F(100), kappa_modern), 134.45, 0.005), "E17: water 150, mercury 100 with the modern kappa: 134.45 (printed 130)")
# Cavendish's 13.575/30.1 and 13.575/30.36 (cited in the frame as 3.76 / 3.140)
check(close(F("13.575") / F("30.1"), 0.451, 0.0005) and close(F("13.575") / F("30.36"), 0.447, 0.0005), "E18: 13.575/30.1 = 0.451; 13.575/30.36 = 0.447")
# Robison p. 506: c_B = W (m - w)/(B (b - m)); gold example
check(F(5, 95) == F(1, 19) and close(F(1, 19), 0.0526, 0.0001), "E19: gold example 5/95 = 1/19 = 0.0526")
C_AU = F("0.129")
check(close(C_AU / CW, 0.0308, 0.0002) and close(F(1, 19) / (C_AU / CW), 1.707, 0.01),
      "E20: modern gold 0.0308 [assumption: 0.129 kJ/(kg K)]; 1/19 is 1.71 times it")
# Boerhaave's inference, p. 81 (Black's reading): 'two thirds of its bulk'
check(F(2, 3) * 3 == 2, "E21: two thirds of its bulk: 3 measures of mercury act as 2 of water")
# Black's illustration p. 80: 100 and 150 with 'let us suppose': 120; equal quantity rule would give 125

# ------------------------------------------------------------------------------------------------
section("F. Modern end checks (Black's unit: Fahrenheit degrees of one unit mass of water) [assumption]")
L_f_modern_K = F("333.55") / CW
L_f_modern_F = L_f_modern_K * F(9, 5)
print("F1 modern latent heat of fusion: %.2f K = %.2f F-degrees of one unit of water" % (float(L_f_modern_K), float(L_f_modern_F)))
check(close(L_f_modern_F, 143.4, 0.1), "F1: 143.4")
check(close(139.5 / float(L_f_modern_F), 0.9728, 0.0005) and close(143 / float(L_f_modern_F), 0.9972, 0.0005),
      "F2: 139.5 is 0.973 of 143.4; 143 is 0.997 of it")
check(close(143.63 / float(L_f_modern_F), 1.0016, 0.0005) and close(144 / float(L_f_modern_F), 1.0041, 0.0005),
      "F3: 143.63 is 1.002 of 143.4; 144 is 1.004 of it")
check(close(152.1 / float(L_f_modern_F), 1.0607, 0.0005), "F4: 152.1 is 1.061 of 143.4")

# Values printed by Robison's preface (pp. xxxvi-xxxviii): 'somewhat more than 140' and 145
check(close(145 / float(L_f_modern_F), 1.0108, 0.0005) and close(145 - 139.5, 5.5, 1e-9) and close(145 - 143, 2, 1e-9),
      "F6: Robison's 145 is 1.011 of 143.4, 5.5 above Black's 139.5 and 2 above his 143")
check(close(L_f_modern_F * 9 / 9, 143.45, 0.01) and close(float(L_f_modern_F) * 5 / 9, 79.69, 0.01), "F7: modern value 143.45 (printed 143.4) = 79.69 kelvin-degrees of water")

# ------------------------------------------------------------------------------------------------
section("G. Dates")
check(datetime.date(1762, 4, 23).strftime("%A") == "Friday" and datetime.date(1760, 3, 28).strftime("%A") == "Friday",
      "G1: 23 April 1762 and 28 March 1760 were Fridays")
check(datetime.date(1799, 11, 26).strftime("%A") == "Tuesday", "G2: 26 November 1799 was a Tuesday")
check(datetime.date(1780, 3, 15).strftime("%A") == "Wednesday" and datetime.date(1780, 3, 9).strftime("%A") == "Thursday",
      "G3: 15 March 1780 was a Wednesday; 9 March 1780 a Thursday")
check((datetime.date(1780, 3, 15) - datetime.date(1780, 3, 9)).days == 6, "G4: Watt's letter of 9 March 1780 and Black's of 15 March: 6 days")
check(1780 - 1758 == 22 and 1780 - 1757 == 23 and 1780 - 1756 == 24, "G5: 1780 is 22 years after 1758, 23 after 1757, 24 after 1756")
check(1762 - 1757 == 5 and 1762 - 1760 == 2, "G6: 1762 is 5 years after the lectures began (1757) and 2 after 'anno 1760'")
check(1762 - 1756 == 6, "G7: 1762 is 6 years after the paper of 1756")
check(datetime.date(1761, 12, 31) < datetime.date(1762, 4, 23), "G8: 'December 1761' precedes 23 April 1762")
check((datetime.date(1762, 4, 23) - datetime.date(1760, 3, 28)).days == 756, "G9: 28 March 1760 to 23 April 1762: 756 days")

print("\nPASS  ep37_numbers.py  (%d checks)" % N)
