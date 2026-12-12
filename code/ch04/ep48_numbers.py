# code/ch04/ep48_numbers.py -- every number printed in ch04/ep48.md (episode 4.8, the volume of steam). Run from ROOT:
#   python -X utf8 code/ch04/ep48_numbers.py        (prints PASS at the end)
# Data are typed inline from the page images read for the episode: Desaguliers 1744 vol. 2 pp. 469, 533-534 (Beighton);
# Robison 1822 vol. II pp. 67, 114-116 (Watt's flask) and 160-163 (Southern's letter; p. 161 and p. 162 read on the images);
# Muirhead 1854 vol. 2 letter 264 p. 196 and letter 300 p. 237. NIST rows: saturated water, WebBook, copied from code/ch04/units.py.
import datetime
import math
from fractions import Fraction as F

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


# NIST (v_f ft3/lbm, v_g ft3/lbm) at the four degrees of the episode [NIST WebBook; same rows as units.py]
NIST = {212: (0.0167148, 26.7702), 229: (0.0168374, 19.7065), 270: (0.0171701, 10.0551), 295: (0.0174, 6.93983)}
RHO_W = F(125, 2)    # [assumption] 62.5 lb per cubic foot of water (cold water)


def R_hot(T):    # frame convention: volume of steam over volume of water AT the steam's own heat
    return NIST[T][1] / NIST[T][0]


def R_cold(T):   # like-for-like with a weighing of cold water: volume of steam over volume of the same mass of cold water
    return NIST[T][1] * float(RHO_W)


print("== A. Beighton and Watt (4.230 to 4.235) ==")
check(113 * 16 == 1808 and close(F(1808) / F("38.2"), 47.3298, 0.001), "(4.230) 113 x 16 = 1808; 1808/38.2 = 47.33")
check(int(F("47.3") * 282) == 13338, "(4.231) 47.3 x 282 = 13,338.6; printed 13,338")
r5 = F(1808) * 282 / (5 * F("38.2"))
check(close(r5, 2669.4, 0.05), "(4.232) on the printed data 2669.4")
check(close(F(13338) / r5, 4.9969, 0.0005), "(4.233) 13,338 / 2669.4 = 4.997")
check(F(14000, 1800) == F(70, 9) and close(F(14000, 1800), 7.7778, 0.0001), "(4.234) 14,000/1800 = 70/9 = 7.78")
check(close(F(13338, 1800), 7.41, 0.005) and close(r5 / 1800, 1.483, 0.0005) and close(F(14000, 2000), 7.0, 1e-9), "(4.235) 7.41; 1.48; 7.0")
print("  14000/2000 = %.1f, 14000/1800 = %.2f; 13338/2669.4 = %.4f" % (14000 / 2000, 14000 / 1800, float(F(13338) / r5)))

print("== B. the two conventions for the ratio against NIST (4.236, 4.244) ==")
print("  R_hot(212) = %.1f; R_cold(212) = %.1f (62.5 lb/ft3); ratio %.4f; chapter 2 prints 1671.8" % (R_hot(212), R_cold(212), R_cold(212) / R_hot(212)))
check(close(R_hot(212), 1601.6, 0.05), "(4.236) frame: v_g/v_f at 212 F = 1601.6")
check(close(R_cold(212), 1673.1, 0.05) and close(R_cold(212) / R_hot(212), 1.0447, 0.0002) and close(R_cold(212) / 1671.8, 1.0008, 0.0002),
      "(4.244) cold water, 62.5: 1673.1 = 1.0447 of 1601.6 and 1.0008 of chapter 2's 1671.8")
for lab, val in (("Watt 1800", 1800), ("Beighton 13,338", 13338), ("2669.4", 2669.4), ("Desaguliers 14,000", 14000)):
    print("  %s: %.3f of 1601.6; %.3f of %.1f" % (lab, val / R_hot(212), val / R_cold(212), R_cold(212)))
check(close(1800 / R_hot(212), 1.124, 0.0005) and close(13338 / R_hot(212), 8.328, 0.0005) and close(2669 / R_hot(212), 1.6665, 0.0006) and close(14000 / R_hot(212), 8.74, 0.005),
      "(4.236) against 1601.6: 1.124; 8.33; 1.67; 8.74")
check(close(1800 / R_cold(212), 1.0759, 0.0005) and close(13338 / R_cold(212), 7.972, 0.0005) and close(2669.4 / R_cold(212), 1.5955, 0.0005) and close(14000 / R_cold(212), 8.368, 0.0005),
      "(4.244) against 1673.1: 1.076; 7.97; 1.60; 8.37")
for T in (229, 270, 295):
    print("  T=%d: R_hot %.1f; R_cold %.1f; R_cold/R_hot %.4f" % (T, R_hot(T), R_cold(T), R_cold(T) / R_hot(T)))
check([round(R_cold(T) / R_hot(T) - 1, 3) for T in (212, 229, 270)] == [0.045, 0.052, 0.073] and close(R_cold(295) / R_hot(295) - 1, 0.0875, 0.0005),
      "(4.244) the two conventions differ by 4.5, 5.2, 7.3, 8.7 per cent at 212, 229, 270, 295 F")

print("== C. the flask (4.237 to 4.240, 4.246, 4.248) ==")
OZ = F(875, 2)   # 437.5 grains in the avoirdupois ounce [assumption; implied by 'pounds avoirdupois, or 17,500 grains' on p. 7]
flask = {f: (17 + f) * OZ / (4 + f) for f in (F(0), F(1, 8), F(1, 4), F(3, 8), F(1, 2))}
print("  same fraction f after 17 and after 4:", {str(k): round(float(v), 1) for k, v in flask.items()})
check([round(float(flask[f])) for f in (F(0), F(1, 8), F(1, 4), F(3, 8), F(1, 2))] == [1859, 1816, 1776, 1738, 1701], "(4.237) f = 0, 1/8, 1/4, 3/8, 1/2: 1859, 1816, 1776, 1738, 1701")
r_a = F("17.5") * OZ / F("4.25")
r_b = F("17.5") * OZ / F("4.5")
print("  17 1/2 oz with 4 1/4 gr: %.2f; with 4 1/2 gr: %.2f" % (float(r_a), float(r_b)))
check(close(r_a, 1801.47, 0.005) and close(r_b, 1701.39, 0.005), "(4.238) 17 1/2 oz, 4 1/4 gr: 1801.5; 17 1/2 oz, 4 1/2 gr: 1701.4")
check(close(0.25 / 4.25, 0.0588, 0.0005) and close(0.25 / 4.5, 0.0556, 0.0005), "(4.239) a quarter of a grain is 5.9 per cent of 4 1/4 and 5.6 per cent of 4 1/2")
check(close(float(r_a) * 17 / 17.5, 1750.0, 0.5), "(4.240) 1801.5 x 17/17.5 = 1750")
check(close(float(r_a) / float(r_b), 1.0588, 0.0005), "(4.239) 1801.47 / 1701.39 = 1.0588")
# printed 'about 17' and 'rather more than four grains': R of the mass ratio. The mass of the flask's water of 17 1/2 oz in grains
check(F("17.5") * OZ == F("7656.25"), "(4.238) 17.5 oz = 7656.25 grains")
for lab, val in (("1701.4", float(r_b)), ("1750", 1750.0), ("1776", float(flask[F(1, 4)])), ("1801.5", float(r_a)), ("1859", float(flask[F(0)]))):
    print("  flask %s: %.3f of 1601.6; %.3f of 1673.1" % (lab, val / R_hot(212), val / R_cold(212)))
check(close(1701.4 / R_cold(212), 1.0169, 0.0005) and close(1859.1 / R_cold(212), 1.1111, 0.0005) and close(1750 / R_cold(212), 1.0460, 0.0005) and close(float(r_a) / R_cold(212), 1.0767, 0.0005),
      "(4.246) flask against the cold-water bound: 1.017 to 1.111; 1.046 (not full); 1.077")
check(close(1701.4 / R_hot(212), 1.0623, 0.0005) and close(1859.1 / R_hot(212), 1.1607, 0.0005), "(4.246) flask against 1601.6: 1.062 to 1.161")
# the weight of water in the flask volume: steam of 212 F at v_g fills the flask; the flask holds 17.5 oz of water
vol_in3 = 7656.25 / 7000 * 27.65       # cubic inches of cold water in 17.5 oz (7000 gr to the pound; 27.65 in3 a pound)
print("  flask volume (17.5 oz of cold water): %.2f in3; mass of steam %.3f gr" % (vol_in3, 4.25))
check(close(vol_in3, 30.24, 0.01), "(4.248) 17.5 oz of cold water is 30.24 in3 (7000 grains a pound, 27.65 in3 a pound) [assumption]")
check(close(2 * 0.25 + 4, 4.5, 1e-12), "(4.239) arithmetic of the pair")
# the claim of Watt on p. 116: 'rather more than I have computed': direction up. Bound against the printed 1800
check(1800 > float(r_b) and 1800 < float(flask[F(0)]), "(4.248) 1800 lies between the same-fraction values 1701 and 1859")

print("== D. Southern's cylinder and the divisors of p. 161 (4.241, 4.243, 4.245) ==")
V0 = math.pi / 4 * (3.16 ** 2 - 0.86 ** 2) * 18          # cylinder of 3.16 in., rod of 0.86 in., stroke of 18 in.
print("  pi/4 (3.16^2 - 0.86^2) x 18 = %.3f in3 (printed 'very nearly 130.7')" % V0)
check(close(V0, 130.71, 0.01), "(4.243) the cylinder less the rod: 130.71 in3, printed 130.7")
V1 = F("1.7")
extra = [V1 * F(1, 3), V1 * F(5, 3), V1 * 3]
print("  additions 1.7 x (1/3, 5/3, 3) = %s" % [round(float(x), 3) for x in extra])
check([round(float(x), 2) for x in extra] == [0.57, 2.83, 5.1], "(4.243) 1.7 x 1/3 = 0.57 (printed '57'), 1.7 x 5/3 = 2.83, 1.7 x 3 = 5.1")
tot = [F("130.7") + e for e in extra]
print("  sums", [round(float(t), 3) for t in tot])
check([round(float(t), 2) for t in tot] == [131.27, 133.53, 135.80], "(4.243) 130.7 + additions = 131.27, 133.53, 135.8")
div = [1728 / float(t) for t in tot]
print("  1728 / sum =", [round(d, 3) for d in div])
check(all(abs(d - p) < 0.001 for d, p in zip(div, (13.164, 12.941, 12.724))) and [int(d * 1000) / 1000 for d in div] == [13.164, 12.94, 12.724],
      "(4.243) 1728/sum = 13.1640, 12.9406, 12.7246: printed 13.164, 12.941, 12.724 (the third is cut, not rounded)")
wrong = 1728 / (150.7 + 1.7)
print("  with 150.7 + 1.7 (the OCR reading of the report): %.3f" % wrong)
check(close(wrong, 11.339, 0.001) and abs(wrong - 13.164) > 1.5, "(4.243) 150.7 + 1.7 would give 11.34, not 13.164: the report's 150.7 is a misreading of 130.7")
# elasticity: ratio of the printed boiler elasticity to the atmosphere 29.8 inHg, minus 1
el = [F(e, 1) / F("29.8") - 1 for e in (40, 80, 120)]
print("  40, 80, 120 inHg over 29.8, minus 1 =", [round(float(x), 3) for x in el])
check([round(float(x), 3) for x in el] == [0.342, 1.685, 3.027], "(4.245) elasticity over the atmosphere: 0.342, 1.685, 3.027 against the fractions 1/3, 5/3, 3")
check(all(abs(float(x) - float(y)) < 0.04 for x, y in zip(el, (F(1, 3), F(5, 3), F(3)))), "(4.245) the fractions 1/3, 5/3, 3 are within 0.04 of the ratios")

print("== E. Southern's densities and the two conventions (4.241, 4.242, 4.245) ==")
SD = [(F("20.25"), 5154, 13.164, 229, 1208), (F("20.00"), 2434, 12.941, 270, 588), (F("19.45"), 1599, 12.724, 295, 404)]
rows = []
for w_, strokes, dv, T, pr in SD:
    cf_print = {229: F("391.53"), 270: F("188.09"), 295: F("125.66")}[T]   # cubic feet of steam as printed (report 9.1; p. 163)
    cf = strokes / dv
    check(abs(cf - float(cf_print)) < 0.011, "(4.241) %d / %s = %.3f; printed %s" % (strokes, dv, cf, cf_print))
    x = w_ * F("27.65") / cf_print
    R = 1728 / float(x)
    rows.append((T, float(x), R))
    print("  Southern %d F: %d/%s = %.2f ft3; x = %.4f in3 of cold water per ft3 of steam; R = %.1f (printed %d); R_hot(NIST) %.1f -> %.3f; R_cold %.1f -> %.3f"
          % (T, strokes, dv, cf, float(x), R, pr, R_hot(T), R / R_hot(T), R_cold(T), R / R_cold(T)))
    check(abs(R - pr) < 1.0, "(4.241) 1728/x = %.1f, printed %d" % (R, pr))
check([round(r[2] / R_hot(r[0]), 2) for r in rows] == [1.03, 1.0, 1.01], "(4.242) frame: against v_g/v_f of the steam's own heat: 1.03, 1.00, 1.01")
check([round(r[2] / R_cold(r[0]), 3) for r in rows] == [0.981, 0.935, 0.931], "(4.245) like for like (cold water): 0.981, 0.935, 0.931")
check(close(1728 / 27.65, 62.4955, 0.001), "(4.245) 1728/27.65 = 62.50 lb per cubic foot: the 27.65 in3 a pound agrees with 62.5 [assumption]")
check(close(R_hot(229), 1170.4, 0.1) and close(R_hot(270), 585.6, 0.1) and close(R_hot(295), 398.9, 0.1), "(4.242) NIST v_g/v_f: 1170.4, 585.6, 398.9")
check(close(R_cold(229), 1231.7, 0.1) and close(R_cold(270), 628.4, 0.1) and close(R_cold(295), 433.7, 0.1), "(4.245) NIST v_g x 62.5: 1231.7, 628.4, 433.7")

print("== F. the dates and the joins (two dates only) ==")
d87, d89 = datetime.date(1787, 7, 1), datetime.date(1789, 11, 24)
print("  1 July 1787 to 24 Nov. 1789: %d days; 24 Nov. 1789 weekday %d (0 = Monday)" % ((d89 - d87).days, d89.weekday()))
check((d89 - d87).days == 877 and d89.weekday() == 1, "(4.249) 877 days; 24 Nov. 1789 a Tuesday")
check(1814 - 1789 == 25 and 1789 - 1744 == 45 and 1822 - 1789 == 33, "(4.249) 1789 to 1814 = 25 years; Desaguliers 1744 to 1789 = 45; 1789 to 1822 = 33")
d93 = datetime.date(1793, 6, 22)
print("  24 Nov. 1789 to 22 June 1793: %d days" % (d93 - d89).days)
check((d93 - d89).days == 1306, "(4.249) 24 Nov. 1789 to 22 June 1793 = 1306 days")
# the letter of 1784 and the postscript of 1789: 27 Aug. 1784 to 24 Nov. 1789
d84 = datetime.date(1784, 8, 27)
check((d89 - d84).days == 1915, "(4.247) 27 Aug. 1784 to 24 Nov. 1789 = 1915 days")
print("  27 Aug. 1784 to 24 Nov. 1789: %d days" % (d89 - d84).days)
print("PASS ep48_numbers.py (%d checks)" % N)
