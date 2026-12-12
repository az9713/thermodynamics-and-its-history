# code/ch04/units.py -- every number that ch04/CH04-FRAME.md fixes and that is not a printed number of a source,
# checked by assertion. Exact arithmetic with fractions.Fraction where the sources print fractions; SymPy where the
# frame fixes a derivation; float for logarithms, exponentials, square roots and dates of the NIST tables (marked).
# Data are typed inline from EVIDENCE.md Part 9 (REPORT 9.1 steam, 9.2 power, 9.3 patents, 9.4 lives), from LEDGER.md
# (chapter 4 rows, from line 4030) and from the agent scripts of step 6 (code/ch04/step6-checks/), which were read and re-run here.
# Modern values are labelled [assumption] or [NIST] with the reference. Run from ROOT:  python -X utf8 code/ch04/units.py
# It prints PASS at the end.
import bisect
import datetime
import math
import statistics
from fractions import Fraction as F

import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(title):
    print("\n== " + title + " ==")


# NIST-BEGIN: saturated water, NIST Chemistry WebBook (Thermophysical Properties of Fluid Systems), accessed 2026-12-11; copied from
# code/ch04/step6-checks/steam/steam_modern_checks.py. Columns: P (psia), v liquid (ft3/lbm), v vapour (ft3/lbm), h liquid (Btu/lbm), h vapour (Btu/lbm)
NIST = {
  32: (0.088713, 0.0160218, 3299.66, 0.000263195, 1075.92),
  34: (0.0961373, 0.0160208, 3057.13, 2.01656, 1076.8),
  40: (0.12182, 0.0160197, 2441.69, 8.05581, 1079.43),
  50: (0.178255, 0.016024, 1701.73, 18.0961, 1083.8),
  52: (0.191969, 0.0160257, 1586.29, 20.1012, 1084.67),
  60: (0.256562, 0.016035, 1205.25, 28.1144, 1088.16),
  62: (0.275423, 0.0160379, 1126.98, 30.1162, 1089.03),
  70: (0.363581, 0.0160518, 866.61, 38.1189, 1092.51),
  72: (0.389143, 0.0160558, 812.69, 40.1186, 1093.38),
  80: (0.507767, 0.0160737, 632.03, 48.1149, 1096.84),
  82: (0.541936, 0.0160787, 594.331, 50.1134, 1097.71),
  90: (0.699435, 0.0161004, 467.15, 58.1064, 1101.16),
  92: (0.744521, 0.0161063, 440.419, 60.1045, 1102.02),
  100: (0.951021, 0.0161313, 349.656, 68.0965, 1105.45),
  102: (1.00979, 0.016138, 330.45, 70.0945, 1106.31),
  110: (1.27734, 0.0161663, 264.837, 78.0871, 1109.72),
  112: (1.35306, 0.0161737, 250.864, 80.0855, 1110.57),
  120: (1.69588, 0.016205, 202.85, 88.0801, 1113.96),
  122: (1.79239, 0.0162132, 192.563, 90.0792, 1114.81),
  130: (2.22701, 0.0162472, 157.021, 98.0769, 1118.18),
  132: (2.34876, 0.0162561, 149.362, 100.077, 1119.02),
  140: (2.89432, 0.0162929, 122.764, 108.079, 1122.36),
  142: (3.04644, 0.0163024, 117.002, 110.08, 1123.19),
  146: (3.37117, 0.0163219, 106.394, 114.082, 1124.85),
  150: (3.72484, 0.0163419, 96.8894, 118.086, 1126.5),
  152: (3.91317, 0.0163521, 92.5099, 120.089, 1127.32),
  160: (4.74927, 0.016394, 77.1524, 128.102, 1130.6),
  162: (4.9804, 0.0164048, 73.7921, 130.106, 1131.41),
  170: (6.00224, 0.0164493, 61.9557, 138.125, 1134.65),
  172: (6.2836, 0.0164607, 59.3539, 140.131, 1135.46),
  180: (7.52252, 0.0165077, 50.1503, 148.159, 1138.66),
  182: (7.86236, 0.0165197, 48.1183, 150.167, 1139.45),
  190: (9.35319, 0.0165691, 40.9016, 158.203, 1142.6),
  200: (11.5418, 0.0166335, 33.5976, 168.261, 1146.49),
  210: (14.1407, 0.0167009, 27.7851, 178.332, 1150.31),
  212: (14.7147, 0.0167148, 26.7702, 180.348, 1151.07),
  213: (15.0088, 0.0167217, 26.2792, 181.356, 1151.44),
  215: (15.6117, 0.0167358, 25.3289, 183.374, 1152.19),
  217: (16.2344, 0.0167499, 24.419, 185.391, 1152.94),
  219: (16.8776, 0.0167642, 23.5476, 187.41, 1153.69),
  220: (17.2069, 0.0167714, 23.1258, 188.419, 1154.06),
  222: (17.8816, 0.0167858, 22.3087, 190.439, 1154.8),
  225: (18.9344, 0.0168077, 21.1464, 193.469, 1155.91),
  228: (20.0378, 0.0168299, 20.0552, 196.502, 1157.0),
  229: (20.4171, 0.0168374, 19.7065, 197.513, 1157.37),
  230: (20.8023, 0.0168449, 19.3649, 198.524, 1157.73),
  231: (21.1935, 0.0168524, 19.0304, 199.536, 1158.09),
  235: (22.8192, 0.0168828, 17.7591, 203.584, 1159.54),
  236: (23.2412, 0.0168904, 17.4572, 204.596, 1159.89),
  240: (24.9938, 0.0169214, 16.3091, 208.649, 1161.32),
  244: (26.8533, 0.0169529, 15.2499, 212.704, 1162.73),
  245: (27.3354, 0.0169609, 14.998, 213.719, 1163.08),
  250: (29.8534, 0.0170011, 13.8106, 218.795, 1164.82),
  251: (30.379, 0.0170093, 13.5868, 219.811, 1165.16),
  252: (30.9122, 0.0170174, 13.3672, 220.827, 1165.51),
  257: (33.6937, 0.0170588, 12.3311, 225.911, 1167.21),
  260: (35.4581, 0.017084, 11.7554, 228.965, 1168.22),
  264: (37.9268, 0.017118, 11.0369, 233.04, 1169.55),
  265: (38.5653, 0.0171266, 10.8656, 234.059, 1169.89),
  270: (41.89, 0.0171701, 10.0551, 239.16, 1171.52),
  273: (43.9939, 0.0171965, 9.60348, 242.224, 1172.49),
  280: (49.2365, 0.0172595, 8.64074, 249.384, 1174.72),
  290: (57.5898, 0.0173523, 7.45806, 259.639, 1177.8),
  292: (59.3898, 0.0173713, 7.24538, 261.694, 1178.4),
  293: (60.3066, 0.0173808, 7.14177, 262.722, 1178.7),
  295: (62.1743, 0.0174, 6.93983, 264.779, 1179.29),
  343: (122.848, 0.0179061, 3.64667, 314.615, 1191.95),
  344: (124.483, 0.0179176, 3.60112, 315.664, 1192.18),
}
# NIST_P: saturation pressure (psia) at every integer degree F, 32 to 300 (same source and date)
NIST_P = {32: 0.088713, 33: 0.0923591, 34: 0.0961373, 35: 0.100052, 36: 0.104107, 37: 0.108307, 38: 0.112656, 39: 0.117159, 40: 0.12182, 41: 0.126645, 42: 0.131637, 43: 0.136803, 44: 0.142147, 45: 0.147674, 46: 0.15339, 47: 0.159301, 48: 0.165411, 49: 0.171727, 50: 0.178255, 51: 0.185, 52: 0.191969, 53: 0.199168, 54: 0.206603, 55: 0.214282, 56: 0.22221, 57: 0.230395, 58: 0.238844, 59: 0.247564, 60: 0.256562, 61: 0.265846, 62: 0.275423, 63: 0.285302, 64: 0.295489, 65: 0.305995, 66: 0.316826, 67: 0.327991, 68: 0.3395, 69: 0.35136, 70: 0.363581, 71: 0.376172, 72: 0.389143, 73: 0.402503, 74: 0.416262, 75: 0.43043, 76: 0.445017, 77: 0.460034, 78: 0.47549, 79: 0.491398, 80: 0.507767, 81: 0.524609, 82: 0.541936, 83: 0.559759, 84: 0.57809, 85: 0.596941, 86: 0.616325, 87: 0.636253, 88: 0.656739, 89: 0.677795, 90: 0.699435, 91: 0.721673, 92: 0.744521, 93: 0.767994, 94: 0.792106, 95: 0.816871, 96: 0.842305, 97: 0.868421, 98: 0.895236, 99: 0.922764, 100: 0.951021, 101: 0.980024, 102: 1.00979, 103: 1.04033, 104: 1.07167, 105: 1.10381, 106: 1.13679, 107: 1.17061, 108: 1.2053, 109: 1.24087, 110: 1.27734, 111: 1.31474, 112: 1.35306, 113: 1.39235, 114: 1.43262, 115: 1.47388, 116: 1.51616, 117: 1.55948, 118: 1.60386, 119: 1.64932, 120: 1.69588, 121: 1.74356, 122: 1.79239, 123: 1.84238, 124: 1.89357, 125: 1.94597, 126: 1.99961, 127: 2.05451, 128: 2.11069, 129: 2.16818, 130: 2.22701, 131: 2.2872, 132: 2.34876, 133: 2.41174, 134: 2.47616, 135: 2.54204, 136: 2.60941, 137: 2.67829, 138: 2.74872, 139: 2.82072, 140: 2.89432, 141: 2.96956, 142: 3.04644, 143: 3.12502, 144: 3.20531, 145: 3.28735, 146: 3.37117, 147: 3.4568, 148: 3.54426, 149: 3.6336, 150: 3.72484, 151: 3.81802, 152: 3.91317, 153: 4.01031, 154: 4.1095, 155: 4.21075, 156: 4.31411, 157: 4.4196, 158: 4.52727, 159: 4.63715, 160: 4.74927, 161: 4.86368, 162: 4.9804, 163: 5.09949, 164: 5.22096, 165: 5.34487, 166: 5.47124, 167: 5.60013, 168: 5.73157, 169: 5.86559, 170: 6.00224, 171: 6.14157, 172: 6.2836, 173: 6.42838, 174: 6.57596, 175: 6.72638, 176: 6.87967, 177: 7.03589, 178: 7.19507, 179: 7.35727, 180: 7.52252, 181: 7.69087, 182: 7.86236, 183: 8.03705, 184: 8.21498, 185: 8.39619, 186: 8.58073, 187: 8.76865, 188: 8.96, 189: 9.15483, 190: 9.35319, 191: 9.55512, 192: 9.76068, 193: 9.96991, 194: 10.1829, 195: 10.3996, 196: 10.6202, 197: 10.8446, 198: 11.073, 199: 11.3054, 200: 11.5418, 201: 11.7824, 202: 12.0271, 203: 12.2759, 204: 12.5291, 205: 12.7866, 206: 13.0484, 207: 13.3147, 208: 13.5855, 209: 13.8608, 210: 14.1407, 211: 14.4254, 212: 14.7147, 213: 15.0088, 214: 15.3078, 215: 15.6117, 216: 15.9205, 217: 16.2344, 218: 16.5534, 219: 16.8776, 220: 17.2069, 221: 17.5416, 222: 17.8816, 223: 18.227, 224: 18.5779, 225: 18.9344, 226: 19.2965, 227: 19.6642, 228: 20.0378, 229: 20.4171, 230: 20.8023, 231: 21.1935, 232: 21.5907, 233: 21.994, 234: 22.4035, 235: 22.8192, 236: 23.2412, 237: 23.6696, 238: 24.1044, 239: 24.5458, 240: 24.9938, 241: 25.4485, 242: 25.9099, 243: 26.3781, 244: 26.8533, 245: 27.3354, 246: 27.8246, 247: 28.3209, 248: 28.8244, 249: 29.3352, 250: 29.8534, 251: 30.379, 252: 30.9122, 253: 31.4529, 254: 32.0014, 255: 32.5576, 256: 33.1217, 257: 33.6937, 258: 34.2737, 259: 34.8618, 260: 35.4581, 261: 36.0627, 262: 36.6756, 263: 37.2969, 264: 37.9268, 265: 38.5653, 266: 39.2125, 267: 39.8685, 268: 40.5334, 269: 41.2072, 270: 41.89, 271: 42.5821, 272: 43.2833, 273: 43.9939, 274: 44.7138, 275: 45.4433, 276: 46.1824, 277: 46.9311, 278: 47.6897, 279: 48.4581, 280: 49.2365, 281: 50.0249, 282: 50.8236, 283: 51.6324, 284: 52.4517, 285: 53.2813, 286: 54.1215, 287: 54.9724, 288: 55.834, 289: 56.7064, 290: 57.5898, 291: 58.4842, 292: 59.3898, 293: 60.3066, 294: 61.2347, 295: 62.1743, 296: 63.1254, 297: 64.0882, 298: 65.0627, 299: 66.0491, 300: 67.0474}
# NIST-END


INHG_PER_PSI = F(6894757, 1000) / F(338638, 100)   # NIST SP 811 App. B.8: 1 psi = 6894.757 Pa; 1 inHg (32 F) = 3386.38 Pa


def p_inhg_sat(T):
    """Saturation pressure at T (F), in inches of mercury; NIST_P at integers, log-linear between them; the sparse table above 300 F."""
    if T <= 300:
        a = int(T // 1)
        f = T - a
        if f == 0:
            return NIST_P[a] * float(INHG_PER_PSI)
        return math.exp(math.log(NIST_P[a]) * (1 - f) + math.log(NIST_P[a + 1]) * f) * float(INHG_PER_PSI)
    ks = sorted(NIST)
    i = bisect.bisect_left(ks, T)
    a, b = ks[i - 1], ks[i]
    return (NIST[a][0] + (NIST[b][0] - NIST[a][0]) * (T - a) / (b - a)) * float(INHG_PER_PSI)


def hfg(T):
    """Modern latent heat of steam in Btu/lb = Fahrenheit degrees of one pound of water [NIST]."""
    return NIST[T][4] - NIST[T][3]


def ratio_v(T):
    """Modern ratio of the volume of saturated steam to that of saturated water at T [NIST]."""
    return NIST[T][2] / NIST[T][1]


def ymd(a, b):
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


# =====================================================================================
section("0. Conversions and constants the book adopts [assumption], with references")
check(F(5, 2) * 7000 == 17500, "p. 7 prints '2 1/2 pounds avoirdupois, or 17,500 grains': 7000 grains to the pound is implied, not printed")
GR_LB = 7000
GR_OZ_AV = F(GR_LB, 16)
check(GR_OZ_AV == F(875, 2), "ounce avoirdupois = 437.5 grains (7000/16)")
check(130 * 480 + 6 * 60 + 40 == 62800, "troy ounce 480 grains, dram 60 grains [assumption]: 130 oz 6 dr 40 gr = 62,800 grains (p. 9)")
MILE = 5280                      # [assumption] statute mile in feet
BUSHEL_LB = 84                   # [assumption] Farey 1827: legal coal bushel of 84 lb (Watt 1787 implies 82.5, section 7)
CHALDRON_BU = 36                 # Farey's note, not Smeaton's
RHO_W = F(125, 2)                # [assumption] water 62.5 lb per cubic foot
CWT = 112
check(close(30 * INHG_PER_PSI ** -1, 14.7344, 0.001), "30 inches of mercury = 14.73 lb on the square inch (NIST SP 811: 3386.38 Pa per inHg, 6894.757 Pa per psi)")
PSI30 = 30 / float(INHG_PER_PSI)
print("30 inHg = %.3f lb/in2" % PSI30)
check(close(ratio_v(212), 1601.6, 0.05), "NIST v_g/v_f at 212 F = 1601.6")
check(close(hfg(212), 970.7, 0.05), "NIST h_fg at 212 F = 970.7 Btu/lb")
for T, v in ((229, 959.9), (270, 932.4), (295, 914.5), (146, 1010.8), (70, 1054.4)):
    check(close(hfg(T), v, 0.06), "NIST h_fg at %d F = %.1f" % (T, v))
check(close(970.4, 970.7, 0.4), "chapter 3 modern end check 970.4 (2256.4 kJ/kg / 4.1855 x 9/5) and NIST 970.7 agree within 0.3")
print("modern slope dh_fg/dT, 212 to 295 F: %.4f per F" % ((hfg(295) - hfg(212)) / 83))
check(close((hfg(295) - hfg(212)) / 83, -0.677, 0.001), "modern dL/dT between 212 and 295 F is -0.68 per F")

# =====================================================================================
section("1. Episode 4.1: the steam of one stroke on Roebuck's engine, 2 Oct. 1765")
d_in, stroke_ft = F(32), F(26, 5)          # cylinder 32 in, stroke 5 1/5 ft (Muirhead 1854, vol. 1, p. 7)
V_cyl = math.pi * (float(d_in) / 12 / 2) ** 2 * float(stroke_ft)
V_steam = F(629, 5)                         # 125 4/5 solid feet = 125.8
check(V_steam == F("125.8"), "125 4/5 = 125.8")
n_s = float(V_steam) / V_cyl
print("cylinder %.4f ft3; steam per stroke %.3f cylinders" % (V_cyl, n_s))
check(close(V_cyl, 29.04, 0.005), "(4.1) cylinder volume 29.04 cubic feet")
check(close(n_s, 4.33, 0.005), "(4.2) steam per stroke = 4.33 cylinder volumes")
boiler_area = math.pi * 8 ** 2
check(close(boiler_area, 201.06, 0.005) and abs(boiler_area - 202) < 1.5, "(4.3) boiler area pi 8^2 = 201.06, printed 202")
strokes_min = 1454 / float(V_steam)
check(close(strokes_min, 11.56, 0.005), "(4.4) 1454 / 125.8 = 11.56 strokes a minute, printed 11 1/2")
check(3 < n_s and 4 < n_s, "(4.5) Robison's 'at least three times' and Watt's 'several times' lie below 4.33")
# mass of steam per stroke, by the volume ratio R of 4.8
for lab, R in (("Watt 1800", 1800), ("NIST 1601.6", ratio_v(212))):
    wv = float(V_steam) / R
    wm = wv * float(RHO_W)
    print("R = %s: water per stroke %.5f ft3 = %.3f lb" % (lab, wv, wm))
Mw_1800 = float(V_steam) / 1800 * float(RHO_W)
Mw_nist = float(V_steam) / ratio_v(212) * float(RHO_W)
check(close(Mw_1800, 4.368, 0.0005) and close(Mw_nist, 4.909, 0.0005), "(4.6) water evaporated per stroke: 4.368 lb with R = 1800, 4.909 lb with R = 1601.6 [assumption 62.5 lb/ft3]")
# heat of the steam of one stroke Q = L * mass (3.181): lb times Fahrenheit degrees of one lb of water
for L in (810, 825):
    Qs = Mw_1800 * L
    Qf = Qs / n_s
    print("L = %d: heat of the steam of one stroke %.1f; of one cylinder-full %.1f" % (L, Qs, Qf))
Q_825 = Mw_1800 * 825
check(close(Q_825, 3603.6, 0.1) and close(Q_825 / n_s, 831.9, 0.1), "(4.7) heat of the steam of one stroke with R = 1800, L = 825: 3603.6; of one cylinder-full 831.9 (lb of water by degrees)")
Q_810 = Mw_1800 * 810
check(close(Q_810, 3538.1, 0.1) and close(Q_810 / n_s, 816.8, 0.1), "(4.7) the same with L = 810: 3538.1 and 816.8")
phi = 1 - 1 / n_s
check(close(phi, 0.769, 0.0005), "(4.8) share of the steam of a stroke beyond one cylinder-full = 1 - 1/4.33 = 0.769")
check(close(1 / n_s, 0.231, 0.0005), "(4.8) the cylinder-full is 0.231 of the steam of the stroke")
# Lind 29 Apr 1765 (OCR): 44 feet against 32 feet with the same steam
check(F(44, 32) == F(11, 8) and close(32 / 44, 0.7273, 0.0001), "(4.9) 44/32 = 11/8 = 1.375; steam per unit of water raised 32/44 = 0.727 (OCR)")
# 23 Aug. 1765: 18 lb is 7 lb on the inch: piston area
A_pis = F(18, 7)
d_pis = math.sqrt(4 * float(A_pis) / math.pi)
check(close(A_pis, 2.5714, 0.0001) and close(d_pis, 1.809, 0.0005), "(4.10) a load of 18 lb at 7 lb on the square inch implies a piston of 2.571 square inches, diameter 1.81 inches [this book's arithmetic; the letter gives no diameter]")
# dates and ages
check(ymd(datetime.date(1736, 1, 19), datetime.date(1755, 6, 7))[0] == 19, "Watt at his departure for London, 7 June 1755: 19 years")
check(ymd(datetime.date(1736, 1, 19), datetime.date(1819, 8, 19)) == (83, 7, 0), "(4.11) Watt at his death, 19 Aug. 1819: 83 years 7 months 0 days; Smiles 'in the eighty-third year' is not completed years")
suns = [d for d in (datetime.date(1765, 1, 1) + datetime.timedelta(n) for n in range(0, 119))
        if d.weekday() == 6 and d <= datetime.date(1765, 4, 29)]
check(len(suns) == 17 and datetime.date(1765, 4, 29).strftime("%A") == "Monday", "(4.12) 17 Sundays from 1 Jan. to 29 Apr. 1765; 29 Apr. 1765 was a Monday")
check(1796 - 31 == 1765, "Robison's narrative of 1796, 'thirty-one years afterwards': 1765")
print("23 Aug. 1765:", datetime.date(1765, 8, 23).strftime("%A"), "; 2 Oct. 1765:", datetime.date(1765, 10, 2).strftime("%A"))

# =====================================================================================
section("2. Episode 4.2: the pressure of steam: Robison's table, Watt's tables, Southern's formula")
ROB = {40: 0.1, 50: 0.2, 60: 0.35, 70: 0.55, 80: 0.82, 90: 1.18, 100: 1.6, 110: 2.25, 120: 3.0, 130: 3.95, 140: 5.15, 150: 6.72,
       160: 8.65, 170: 11.05, 180: 14.05, 190: 17.85, 200: 22.62, 210: 28.65, 220: 35.8, 230: 44.5, 240: 54.9, 250: 66.8, 260: 80.3,
       270: 94.1, 280: 105.9}
rob_r = {T: e / p_inhg_sat(T) for T, e in ROB.items()}
print("Robison table / NIST: min %.3f at %d, max %.3f at %d" % (min(rob_r.values()), min(rob_r, key=rob_r.get), max(rob_r.values()), max(rob_r, key=rob_r.get)))
check(min(rob_r, key=rob_r.get) == 40 and close(rob_r[40], 0.40, 0.005), "(4.30) Robison's table at 40 F is 0.40 of NIST")
check(close(max(rob_r.values()), 1.12, 0.01), "(4.30) the largest ratio of Robison's table to NIST is about 1.11 to 1.12 (printed/NIST)")
print("  ratios 150 to 280 F:", [round(rob_r[T], 3) for T in range(150, 281, 10)])
IVALL = {213: 30, 215: 31, 217: 32, 219: 33, 220.5: 34, 222: 35, 223.5: 36, 225: 37, 226.5: 38, 228: 39, 229.5: 40, 231: 41, 232.5: 42,
         234: 43, 235: 44, 236.5: 45, 237.5: 46, 238.5: 47, 240: 49, 242.5: 50, 244.5: 52, 247: 54, 248.5: 56, 250.5: 58, 252.5: 60,
         255: 62, 257: 64, 259: 66, 261: 68, 262.5: 70, 264.5: 72, 266.5: 74, 268: 76, 269.5: 78, 271: 80, 272.5: 82}
iv_r = [e / p_inhg_sat(T) for T, e in IVALL.items()]
print("Table IV / NIST (%d rows): min %.3f max %.3f mean %.3f" % (len(iv_r), min(iv_r), max(iv_r), sum(iv_r) / len(iv_r)))
check(len(IVALL) == 36, "Table IV: 36 printed rows (30 to 82 inches)")
check(0.90 < min(iv_r) and max(iv_r) < 1.02, "(4.31) every printed elasticity of Table IV is within 10 per cent of NIST")
IV_MIN, IV_MAX, IV_MEAN = min(iv_r), max(iv_r), sum(iv_r) / len(iv_r)
TI = ((55, 0.15), (74, 0.65), (95, 1.30), (118, 2.68), (135, 4.53), (153, 7.325), (172, 11.95), (189, 18.45), (196.5, 21.26))
print("Table I: T | e | (e+0.2)/NIST | e/NIST")
for T, e in TI:
    print("  %5s %6.3f  %.3f  %.3f" % (T, e, (e + 0.2) / p_inhg_sat(T), e / p_inhg_sat(T)))
ti_r0 = [e / p_inhg_sat(T) for T, e in TI]
ti_r1 = [(e + 0.2) / p_inhg_sat(T) for T, e in TI]
check(max(ti_r0) < 1 and close(min(ti_r0), 0.344, 0.0005) and close(max(ti_r1), 1.003, 0.0005) and close(min(ti_r1), 0.802, 0.0005), "(4.33) nine rows of Table I: printed / NIST 0.344 to 0.990; with the 0.2 inch added 0.802 to 1.003")
print("  Table I / NIST: min %.3f max %.3f; with +0.2: min %.3f max %.3f" % (min(ti_r0), max(ti_r0), min(ti_r1), max(ti_r1)))
DIG = ((236, 15), (252, 30), (252, 29.5), (264, 75.5), (292, 110.5))
print("digester points: T | printed | NIST | total | above atmosphere (+29.9)")
for T, e in DIG:
    print("  %d %5.1f %6.2f %.3f %.3f" % (T, e, p_inhg_sat(T), e / p_inhg_sat(T), (e + 29.9) / p_inhg_sat(T)))
check(all(0.9 < (e + 29.9) / p_inhg_sat(T) < 1.0 for T, e in DIG[:2]) and all(e / p_inhg_sat(T) < 0.5 for T, e in DIG[:2]),
      "(4.34) 15 in. at 236 F and 30 in. at 252 F fit the reading 'above the atmosphere' (0.93 to 0.99) and not 'total' (0.31 to 0.49)")
check(close(DIG[3][1] / p_inhg_sat(264), 0.978, 0.0005) and close(DIG[4][1] / p_inhg_sat(292), 0.914, 0.0005)
      and close((DIG[3][1] + 29.9) / p_inhg_sat(264), 1.365, 0.0005) and close((DIG[4][1] + 29.9) / p_inhg_sat(292), 1.161, 0.0005)
      and close((DIG[2][1] + 29.9) / p_inhg_sat(252), 0.944, 0.0005),
      "(4.34) the sealed-tube points at 264 and 292 F fit 'total' (0.978, 0.914) and not 'above the atmosphere' (1.365, 1.161); the point at 252 F (29.5) fits 'above' (0.944): no single reading fits the five points")
# the ratio of the NIST pressures over a step of 10 F: not constant, so a rule of equal ratios per step has a range
step = {T: NIST_P[T + 10] / NIST_P[T] for T in (40, 100, 200, 250)}
print("NIST p(T + 10)/p(T):", {T: round(v, 3) for T, v in step.items()})
check(close(step[40], 1.463, 0.0005) and close(step[100], 1.343, 0.0005) and close(step[200], 1.225, 0.0005) and close(step[250], 1.188, 0.0005) and step[40] > step[100] > step[200] > step[250],
      "(4.32) the NIST ratio p(T + 10)/p(T) falls from 1.463 (40 to 50 F) to 1.343 (100 to 110), 1.225 (200 to 210) and 1.188 (250 to 260): a rule of one ratio per step has a range [comparison by this book]")
# Southern's formula
CS = F(94250) * 10 ** 6
check(close(math.log10(float(CS)), 10.97428, 1e-5) and abs(math.log10(float(CS)) - 10.97427) < 2e-5, "(4.35) log10 of Southern's constant is 10.97428; he prints 10.97427")


def south_e(t):
    return (t + 52) ** 5.14 / float(CS) + 0.1


print("formula at 212 F: %.3f in." % south_e(212))
SL = {52: (None, 0.42, 0.40, 0.41), 62: (0.53, 0.52, 0.52, 0.52), 72: (0.73, 0.73, 0.73, 0.73), 82: (1.03, 1.02, 1.02, 1.02),
      92: (1.42, 1.41, 1.42, 1.42), 102: (1.98, 1.92, 1.95, 1.95), 112: (2.67, 2.63, 2.66, 2.55), 122: (3.58, 3.54, 3.58, 3.57),
      132: (4.68, 4.65, 4.72, 4.68), 142: (6.05, 6.00, 6.14, 6.06), 152: (7.86, 7.80, 7.89, 7.85), 162: (9.98, 9.96, 10.04, 9.99),
      172: (12.54, 12.72, 12.67, 12.64), 182: (16.01, 15.84, 15.88, 15.91)}
bad = []
for T, (a, b, c, mp) in SL.items():
    v = [x for x in (a, b, c) if x is not None]
    mm = sum(v) / len(v)
    if abs(mm - mp) > 0.006:
        bad.append((T, round(mm, 3), mp))
check([x[0] for x in bad] == [112] and abs(bad[0][1] - 2.653) < 0.001, "(4.36) in the 14 rows of Southern's low-pressure table the printed mean differs from the mean of the sets only at 112 F (2.55 against 2.653)")
sl_r = [mp / p_inhg_sat(T) for T, (a, b, c, mp) in SL.items()]
print("Southern low-pressure table / NIST: min %.3f max %.3f" % (min(sl_r), max(sl_r)))
# fit of log E on log Theta over the 13 rows with consistent means (112 F left out)
xs, ys = [], []
for T, (a, b, c, mp) in SL.items():
    if T == 112:
        continue
    xs.append(math.log10(T + 52))
    ys.append(math.log10(mp - 0.1))
n = len(xs)
mx, my = sum(xs) / n, sum(ys) / n
slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
icpt = my - slope * mx
print("least-squares fit of log10 E on log10 Theta, 13 rows: slope %.3f, log10 of 1/C = %.3f (C = 10^%.3f)" % (slope, icpt, -icpt))
SLOPE_FIT, LOGC_FIT = slope, -icpt
check(close(slope, 5.14, 0.5), "(4.36) the fitted exponent is within 0.5 of Southern's 5.14")
fr = [(south_e(T) - mp) for T, (a, b, c, mp) in SL.items() if T != 112]
frr = [south_e(T) / mp for T, (a, b, c, mp) in SL.items() if T != 112]
print("Southern's formula minus the printed means (13 rows): max |diff| %.3f in., ratio %.3f to %.3f" % (max(abs(v) for v in fr), min(frr), max(frr)))
SOUTH = {212: 29.8, 250.3: 59.6, 293.4: 119.2, 343.6: 238.4}
print("Southern 1797-98 points (1, 2, 4, 8 atmospheres of 29.8): T | printed | NIST | ratio")
so_r = []
for T, e in SOUTH.items():
    so_r.append(e / p_inhg_sat(T))
    print("  %.1f %.1f %.2f %.3f" % (T, e, p_inhg_sat(T), e / p_inhg_sat(T)))
check(close(29.8 * 2, 59.6, 1e-9) and close(29.8 * 4, 119.2, 1e-9) and close(29.8 * 8, 238.4, 1e-9), "(4.37) the four pressures are 1, 2, 4 and 8 atmospheres of 29.8 inches")
ROB22 = {35: 219, 40: 226, 45: 232, 50: 237, 55: 242, 60: 247, 65: 251, 70: 255, 75: 259, 80: 263}
ks = sorted(NIST)
ps = [p_inhg_sat(T) for T in ks]


def T_of_p(p):
    i = bisect.bisect_left(ps, p)
    a, b = ks[i - 1], ks[i]
    return a + (b - a) * (p - ps[i - 1]) / (ps[i] - ps[i - 1])


rob22_d = {e: T - T_of_p(e) for e, T in ROB22.items()}
print("Robison par. 22 (35 to 80 in., image) printed T minus NIST saturation T:", {e: round(d, 1) for e, d in rob22_d.items()})
check(all(abs(d) < 5 for d in rob22_d.values()), "(4.38) Robison's high series (35 to 80 inches) lies within 5 F of NIST")

# =====================================================================================
section("3. Episode 4.3: the patent of 1769: dates, and the heat account of the Steam-Vessel")
g69, s69, e69 = datetime.date(1769, 1, 5), datetime.date(1769, 4, 25), datetime.date(1769, 4, 29)


def plus_months(d, k):
    m = d.month + k
    return datetime.date(d.year + (m - 1) // 12, (m - 1) % 12 + 1, d.day)


check(plus_months(g69, 4) == datetime.date(1769, 5, 5) and e69 <= plus_months(g69, 4), "(4.60) enrolment of 29 Apr. 1769 falls within the four months from 5 Jan. (limit 5 May)")
check((e69 - s69).days == 4, "(4.60) signed 25 Apr. and enrolled 29 Apr. 1769: 4 days")
check(datetime.date(1769 + 14, 1, 5) == datetime.date(1783, 1, 5), "(4.61) 14 years from 5 Jan. 1769 end on 5 Jan. 1783")
# the heat account with the Steam-Vessel kept hot (reconstruction): the heat taken by one stroke is the heat of one cylinder-full
n_new = 1.0
check(close(n_new / n_s, 0.231, 0.0005), "(4.62) with the cylinder at the temperature of the steam, a stroke takes one cylinder-full against 4.33: ratio 0.231 [reconstruction by this book; the steam of the cylinder-full is the least the stroke can use]")
check(close(Q_825 / n_s, 831.9, 0.1), "(4.63) the heat of one cylinder-full, R = 1800, L = 825: 831.9")
print("fuel ratio 1/4.33 =", round(1 / n_s, 4), "; Lind's expectation 32/44 =", round(32 / 44, 4))

# =====================================================================================
section("4. Episode 4.4: the Act, the partnership, and the measure of a saving (duty)")
check(F(11 * CHALDRON_BU, 24) == F(33, 2), "(4.90) 11 chaldrons in 24 hours = 16 1/2 bushels an hour (a chaldron of 36 bushels is Farey's note)")
r_ch = F(33, 2) / F(19, 2)
check(close(r_ch, 1.7368, 0.0001) and abs(float(r_ch) - 1.75) < 0.02, "(4.91) 16 1/2 : 9 1/2 = 1.737, Smeaton's 'nearly as seven to four' (1.75)")
sav = 1 - F(19, 2) / F(33, 2)
check(close(sav, 0.4242, 0.0001), "(4.92) Smeaton's estimate saves 1 - 9.5/16.5 = 0.424 of the fuel [comparison by this book]")
check(close(F(128, 24), 5.3333, 0.0001), "(4.93) Watt to Black 12 Dec. 1778: 128 bushels in 24 hours = 5.333 an hour")
duty_w = F(500000) * RHO_W * F(BUSHEL_LB, CWT)
check(close(float(duty_w) / 1e6, 23.4375, 1e-6) and abs(float(duty_w) / 1e6 - 23.44) < 0.005, "(4.94) Watt's proposal of 1778: 500,000 cu ft per 112 lb of coal = 23.44 million lb of water one foot high per 84 lb bushel [assumption 62.5 lb/ft3]")
work = F(232937)
check(close(work / 33000, 7.0587, 0.0001), "(4.95) Smeaton 1778: 232,937 lb ft a minute = 7.06 horse power")
d_sm = work * 60 / 65 * BUSHEL_LB
check(close(float(d_sm) / 1e6, 18.0616, 0.0001), "(4.95) Smeaton 1778: 65 lb of coal an hour gives 18.06 million per bushel")
d_hull = F(10) * 33000 * 60 / 90 * BUSHEL_LB
check(close(float(d_hull) / 1e6, 18.48, 0.005), "(4.96) Smeaton 1779 Hull: 10 hp, 90 lb an hour: 18.48 million (printed 18 1/2; '10 hp' is 'nearly')")
d_haw = F(406000) * RHO_W * F(BUSHEL_LB, CWT)
check(close(float(d_haw) / 1e6, 19.03125, 1e-4), "(4.97) Hawkesbury 1778: 406,000 cu ft per cwt: 19.03 million")
d_lb = F(40) * 33000 * 60 / F(756, 100)
check(close(float(d_lb) / 1e6, 10.476, 0.001) and close(756 * BUSHEL_LB / 100, 635.04, 0.01) and close(635.04 / 40, 15.876, 0.001), "(4.98) Long Benton: 7.56 bushels = 635 lb an hour; 15.88 lb per horse-hour (printed 15.87); 10.48 million")
check(F(36 * CWT, 12) / BUSHEL_LB == 4, "(4.99) Walker 1782: 36 cwt in 12 hours = 4 bushels an hour")
check(datetime.date(1775 + 25, 6, 1) == datetime.date(1800, 6, 1), "(4.100) articles of 1 June 1775 for 25 years end on 1 June 1800")
check(ymd(datetime.date(1728, 9, 3), datetime.date(1809, 8, 17)) == (80, 11, 14), "(4.101) Boulton at his death: 80 years 11 months 14 days (Smiles: 'eighty-one')")
check(ymd(datetime.date(1724, 6, 8), datetime.date(1792, 10, 28))[0] == 68 and datetime.date(1724, 5, 28) + datetime.timedelta(days=11) == datetime.date(1724, 6, 8),
      "(4.102) Smeaton, 28 May 1724 Old Style = 8 June New Style, died 28 Oct. 1792: 68 years")
check(datetime.date(1776, 3, 22).strftime("%A") == "Friday", "(4.103) Boswell at Soho, 22 Mar. 1776, was a Friday (Smiles p. 479)")

# =====================================================================================
section("5. Episode 4.5: expansive working (the patent of 1782)")
x, c, p0 = sp.symbols("x c p0", positive=True)
W1 = sp.integrate(p0, (x, 0, c)) + sp.integrate(p0 * c / x, (x, c, 1))
f_c = sp.simplify(W1 / p0)
check(sp.simplify(f_c - c * (1 + sp.log(1 / c))) == 0, "(4.120) SymPy: the mean pressure over the stroke is p0 f(c), f(c) = c(1 + ln(1/c))")
g_c = sp.simplify(f_c / c)
check(sp.simplify(g_c - (1 + sp.log(1 / c))) == 0, "(4.121) SymPy: the work per unit of steam is p0 A l g(c), g(c) = 1 + ln(1/c)")
vals = {}
for cc in (F(1, 4), F(1, 3), F(1, 2)):
    fv = float(f_c.subs(c, sp.Rational(cc.numerator, cc.denominator)))
    gv = float(g_c.subs(c, sp.Rational(cc.numerator, cc.denominator)))
    vals[cc] = (fv, gv)
    print("c = %s: f = %.4f  g = %.4f" % (cc, fv, gv))
check(close(vals[F(1, 4)][0], 0.5966, 5e-5) and close(vals[F(1, 3)][0], 0.6995, 5e-5) and close(vals[F(1, 2)][0], 0.8466, 5e-5), "(4.122) f(1/4) = 0.5966, f(1/3) = 0.6995, f(1/2) = 0.8466")
check(close(vals[F(1, 4)][1], 2.3863, 5e-5) and close(vals[F(1, 3)][1], 2.0986, 5e-5) and close(vals[F(1, 2)][1], 1.6931, 5e-5), "(4.123) g(1/4) = 2.386, g(1/3) = 2.099, g(1/2) = 1.693")
check(vals[F(1, 4)][0] > 0.5, "(4.124) with one fourth of the steam the work is 0.5966 of the full-pressure work: 'more than one-half' (p. 63)")
check([14 * F(1, 4) / xx for xx in (F(1, 2), F(3, 4), F(1))] == [7, F(14, 3), F(7, 2)], "(4.125) at 1/2, 3/4 and 1 of the stroke the pressure is 7, 4 2/3 and 3 1/2 lb")
check([14 * F(1, 2), 14 * F(1, 3), 14 * F(1, 4)] == [7, F(14, 3), F(7, 2)], "(4.125) the same numbers as 14 lb times 1/2, 1/3, 1/4 of the density")
ords = [F(1)] * 5 + [F(5, n) for n in range(6, 21)]
mean20 = sum(ords) / 20
printed = {6: .833, 7: .714, 8: .625, 9: .555, 10: .500, 11: .454, 12: .417, 13: .385, 14: .357, 15: .333, 16: .312, 17: .294, 18: .277, 19: .262, 20: .250}
mean_printed = (5 + sum(printed.values())) / 20
print("Watt's 20 ordinates: exact mean %.5f; mean of the printed decimals %.5f" % (float(mean20), mean_printed))
check(close(mean20, 0.5786, 5e-5) and mean20 > F(57, 100), "(4.126) Watt's sum of 20 ordinates: mean 0.5786 > 0.57 (his 'fifty-seven hundred parts')")
check(float(mean20) < vals[F(1, 4)][0], "(4.127) the sum of the 20 ordinates is below the integral 0.5966: right-end sum of a falling function")
# the right-end sum bound, by SymPy-free proof check: S_n <= integral for the falling function, for n = 20
S20 = sum(min(1, F(1, 4) / F(i, 20)) for i in range(1, 21)) / 20
check(S20 == mean20, "(4.127) the 20 ordinates are p(i/20)/p0, i = 1..20: the right-end sum with n = 20")
check(10 * F(1, 2) == 5 and close(14 * vals[F(1, 4)][0], 8.3520, 0.001) and close(14 * vals[F(1, 4)][0] - 5, 3.352, 0.001), "(4.128) net load 10 lb x 1/2 = 5 lb; mean steam pressure 14 x 0.5966 = 8.352 lb; the remainder 3.352 lb")
back = ((14 * vals[F(1, 4)][0] - 1) / 0.25) / (14 - 1)
check(close(back, 2.2617, 0.0005), "(4.129) with 1 lb of back pressure the work per unit of steam is 2.262 times that of full admission (2.386 without)")
check(close(PSI30, 14.73, 0.01), "(4.130) 30 in. of mercury = 14.73 lb on the square inch; the specification says 'nearly fourteen'; 14 is used")
check((datetime.date(1782, 3, 12) - datetime.date(1781, 7, 13)).days == 242, "(4.131) Hornblower's patent of 13 July 1781 to Watt's of 12 Mar. 1782: 242 days")
check(ymd(datetime.date(1753, 7, 5), datetime.date(1781, 7, 13)) == (28, 0, 8), "(4.132) Jonathan Carter Hornblower at his patent: 28 years 0 months 8 days")
check((datetime.date(1775, 5, 8) - datetime.date(1775, 2, 22)).days == 75, "(4.133) 22 Feb. to 8 May 1775: 75 days of the Bill in Parliament")
check(datetime.date(1782, 7, 4) - datetime.date(1782, 7, 3) == datetime.timedelta(days=1) and plus_months(datetime.date(1782, 3, 12), 4) == datetime.date(1782, 7, 12),
      "(4.134) 1782: acknowledged 3 July, enrolled 4 July, within four months of 12 Mar. (limit 12 July)")
# the 14-pound steam at 1/4 cut-off: the share of the steam used (1/4) and of the work (0.5966)
check(close(0.25 / vals[F(1, 4)][0], 0.419, 0.001), "(4.135) steam used per unit of work: (1/4)/0.5966 = 0.419 of the steam of full admission")

# =====================================================================================
section("6. Episode 4.6: the heat of steam: eleven experiments (1781) and the vacuum experiment (1783)")
Lm, Qm, wm, dm, tm, tc = sp.symbols("L Q w delta t_m t_c")
sol = sp.solve(sp.Eq(wm * (Lm + 212 - tm), Qm * dm), Lm)[0]
check(sp.simplify(sol + 212 - (Qm * dm / wm + tm)) == 0, "(4.160) SymPy: w (L + 212 - t_m) = Q delta gives L + 212 = Q delta / w + t_m")
check(sp.simplify(sp.diff(Qm * dm / wm + tm - 212, wm) + (Qm * dm / wm) / wm) == 0, "(4.161) SymPy: dL/dw = - Q delta / w^2 = -(L + 212 - t_m)/w")
T1781 = [(1, F(435, 10), F(760), F("89.5"), F("46.5"), F("1159.5"), F("947.5")), (2, F("44.5"), F(708), F("86.5"), F("42.5"), F("1136.9"), F("924.9")),
         (3, F("44.5"), F(899), F(98), F(54), F("1149.1"), F("937.1")), (4, F("44.5"), F("467.5"), F("73.5"), F("29.5"), F("1175.6"), F("963.6")),
         (5, F("44.5"), F(369), F("67.25"), F(23), F(1158), F(946)), (6, F("47.5"), F(642), F(87), F(40), F("1177.3"), F("965.3")),
         (7, F(49), F("588.5"), F("84.5"), F(36), F(1155), F(943)), (8, F(47), F(675), F("87.5"), F(41), F("1150.5"), F("938.5")),
         (9, F(45), F("680.5"), F("86.5"), F(42), F("1166.5"), F("954.5")), (10, F(45), F("664.25"), F("85.5"), F(41), F("1165.66"), F("953.66")),
         (11, F(45), F(975), F(102), F("57.5"), F(1134), F(922))]
Qc = 17500
flags = []
tot_diffs = {}
for no, tcold, wgt, th, inc, tot, lat in T1781:
    check(tot - 212 == lat, "(4.162) row %d: column VIII = column VII - 212" % no)
    tot_calc = Qc * inc / wgt + th
    tot_diffs[no] = float(tot_calc - tot)
    if abs(tot_calc - tot) >= 1:
        flags.append(no)
    if no == 5:
        check(inc == 23 and th - tcold + F(1, 2) == F("23.25"), "(4.162) row 5: column VI prints 23; (V - III) + 1/2 is 23.25")
    else:
        check(inc == th - tcold + F(1, 2), "(4.162) row %d: column VI = (V - III) + 1/2" % no)
print("rows whose printed total differs from Q x VI/IV + V by 1 degree or more:", flags, {k: round(v, 2) for k, v in tot_diffs.items() if abs(v) >= 0.5})
check(flags == [4] and close(tot_diffs[4], 2.18, 0.01), "(4.163) only row 4 differs by one degree or more: computed total 1177.78 against 1175.6 printed")
tot4 = Qc * F("29.5") / F("467.5") + F("73.5")
print("row 4: computed total %.4f, latent %.4f" % (float(tot4), float(tot4 - 212)))
check(F(Qc) * F("46.5") == F(813750) and F(8137500) == 10 * F(813750), "(4.164) experiment I: 17,500 x 46.5 = 813,750; p. 7 prints 8,137,500, ten times too large")
check(int(F(813750, 760)) == 1070 and close(F(813750, 760), 1070.724, 0.001), "(4.164) 813,750 / 760 = 1070.72; printed 1070")
check(F(1070) + F("89.5") == F("1159.5") and F("1159.5") - 212 == F("947.5"), "(4.164) 1070 + 89.5 = 1159.5; minus 212 = 947.5")
lats = [r[6] for r in T1781]
mean_all = sum(lats) / 11
mean_9 = sum(r[6] for r in T1781 if r[0] not in (2, 11)) / 9
check(close(mean_all, 945.0964, 1e-4), "(4.165) mean of the eleven printed values of column VIII: 945.10 (printed 945.3)")
check(close(mean_9, 949.9067, 1e-3), "(4.165) mean without experiments 2 and 11: 949.907 (printed 949.9)")
sd = statistics.stdev([float(v) for v in lats])
sem = sd / math.sqrt(11)
print("eleven values: min %s max %s range %s sd %.2f sem %.2f" % (float(min(lats)), float(max(lats)), float(max(lats) - min(lats)), sd, sem))
check(min(lats) == 922 and max(lats) == F("965.3") and close(sd, 14.04, 0.01) and close(sem, 4.23, 0.01), "(4.166) the eleven values lie between 922 and 965.3; sample standard deviation 14.04, of the mean 4.23 [method (b)]")
check(close(960 - float(mean_all), 14.90, 0.01) and close((960 - float(mean_all)) / sem, 3.52, 0.01), "(4.167) Watt's '960' lies 14.90 above the mean of the eleven, 3.5 standard errors of the mean")
sens = F(Qc) * F("46.5") / 759 - F(Qc) * F("46.5") / 760
print("one grain:", float(sens))
check(close(sens, 1.4106, 0.001), "(4.168) experiment I: one grain less steam changes the quotient by 1.41 degrees")
dL_dw = -(F(Qc) * F("46.5") / 760) / 760
check(close(dL_dw, -1.4086, 0.001), "(4.168) dL/dw = -1.409 per grain for experiment I")
# 1783 experiment
w_ref = 62800
wc = w_ref - 101 + 980
check(wc == 63679, "(4.169) 62,800 - 101 + 980 = 63,679 grains of water equivalent")
chain = F(wc) * F("9.25") / 540
check(close(chain, 1090.7977, 5e-5), "(4.170) 63,679 x 9.25 / 540 = 1090.7977 (printed 1090.79, truncated)")
check(F("1090.79") + 62 - 146 == F("1006.79"), "(4.171) 1090.79 + 62 - 146 = 1006.79")
check(F(134 + 158, 2) == 146 and 534 + 6 == 540 and 480 + 54 == 534, "(4.172) mean sensible heat 146; 534 + 6 = 540 grains")
s1 = F(wc) * F("9.25") / 539 - chain
check(close(abs(s1), 2.0231, 0.001), "(4.173) one grain of the 540 changes the result by 2.02 degrees")
s6 = F(wc) * F("9.25") / 534 - chain
check(close(s6, 12.2, 0.2) or close(s6, 12.25, 0.1), "(4.173) without the 6 grains 'by estimation': +12.2 degrees")
s6b = chain - F(wc) * F("9.25") / 546
print("6 grains: without them %.2f, with 6 more %.2f" % (float(s6), float(s6b)))
check(close(1000 / 134.6, 7.43, 0.005) and close(1000 / 7.5, 133.33, 0.005), "(4.174) cone of 1000 grains counted as 134.6 grains of water: density 7.43 against the printed '7 1/2' (1000/7.5 = 133.3)")
check(close(0.75 * 134.6, 100.95, 0.005) and round(0.75 * 134.6) == 101, "(4.174) 3/4 x 134.6 = 100.95, printed 101")
# the two rules
CW_ = sum(r[5] for r in T1781) / 11
check(close(CW_, 1157.0964, 1e-4), "(4.176) Watt's rule L + T = C: C = 1157.10 (mean of column VII)")
LW = lambda T: float(CW_) - T
KS = F("945.3")
S2 = {229: 942, 270: 942, 295: 950}
print("Watt's rule L = C - T at 70, 146, 229, 270, 295:", [round(LW(T), 1) for T in (70, 146, 229, 270, 295)])
check(close(LW(146), 1011.10, 0.005) and close(LW(229), 928.10, 0.005) and close(LW(270), 887.10, 0.005) and close(LW(295), 862.10, 0.005), "(4.177) Watt's rule gives 1011.1 at 146 F and 928.1, 887.1, 862.1 at 229, 270, 295 F")
res_w = {T: round(LW(T) - v, 1) for T, v in S2.items()}
res_s = {T: round(float(KS) - v, 1) for T, v in S2.items()}
check(res_w == {229: -13.9, 270: -54.9, 295: -87.9} and res_s == {229: 3.3, 270: 3.3, 295: -4.7}, "(4.178) residuals against Southern's corrected values 942, 942, 950: Watt's rule -13.9, -54.9, -87.9; Southern's rule +3.3, +3.3, -4.7")
rw = {T: round(LW(T) / hfg(T), 3) for T in (229, 270, 295)}
rs = {T: round(float(KS) / hfg(T), 3) for T in (229, 270, 295)}
check(rw == {229: 0.967, 270: 0.951, 295: 0.943} and rs == {229: 0.985, 270: 1.014, 295: 1.034}, "(4.179) against NIST: Watt's rule 0.967, 0.951, 0.943; Southern's 0.985, 1.014, 1.034")
check(close(LW(146) / hfg(146), 1.0003, 0.0005) and close(1006.79 / hfg(146), 0.996, 0.0005), "(4.180) at 146 F Watt's rule is within 0.03 per cent of NIST (1011.1 against 1010.8); the measured 1006.79 is 0.996 of it")
check(close(945.3 / hfg(212), 0.974, 0.0005) and close(960 / hfg(212), 0.989, 0.0005) and close(float(mean_all) / hfg(212), 0.9736, 0.0005), "(4.181) against NIST at 212 F: 945.3 is 0.974; 960 is 0.989; the computed mean 945.10 is 0.974")
check(close(WATT1000 := 1000 / hfg(70), 0.948, 0.001), "(4.182) 'about 1000' in vacuo at 70 F is 0.948 of NIST (1054.4)")
check(datetime.date(1783, 2, 13).strftime("%A") == "Thursday" and datetime.date(1780, 3, 15).strftime("%A") == "Wednesday", "Black to Watt 13 Feb. 1783 was a Thursday; 15 Mar. 1780 a Wednesday")
check(ymd(datetime.date(1780, 3, 9), datetime.date(1783, 2, 13)) == (2, 11, 4), "(4.183) 9 Mar. 1780 to 13 Feb. 1783: 2 years 11 months 4 days")

# =====================================================================================
section("7. Episode 4.7: the horse")
v_h = F(5, 2) * MILE / 60
check(v_h == 220 and v_h * 150 == 33000, "(4.200) 2 1/2 miles an hour = 220 ft/min; x 150 lb = 33,000 (mile 5,280 ft [assumption])")
mile_tab = {m: F(5, 2) * m / 60 * 150 for m in (5000, 5280, 5300)}
check(mile_tab == {5000: F(31250), 5280: F(33000), 5300: F(33125)}, "(4.201) a mile of 5,000 ft gives 31,250; 5,300 ft gives 33,125")
check(F(200) * F(3, 2) * MILE / 60 == 26400 and F(26400, 33000) == F(4, 5) and F(33000, 26400) == F(5, 4), "(4.202) Watt 1784: 200 lb x 1 1/2 mi/h = 26,400 ft lb/min = 0.8 of 33,000; 33,000 is 1.25 of it")


def hp(d, L, N, p=7, factor=1):
    A = math.pi * d ** 2 / 4
    return A, p * A * L * N * factor / 33000


HP = {}
for name, d, L, N, pr in (("40", 31.5, 7, 17.5, 40), ("20", 23.75, 5, 21.5, 20), ("10", 17.5, 4, 25, 10)):
    A, h1 = hp(d, L, N)
    _, h2 = hp(d, L, N, factor=2)
    HP[name] = (A, h1, h2)
    print("engine of %s horses: area %.2f in2, every stroke %.2f hp, double strokes %.2f hp" % (name, A, h1, h2))
    check(abs(h2 - pr) / pr < 0.03 and abs(h1 / pr - 0.5) < 0.03, "(4.203) engine of %s horses: double-stroke reading %.2f hp is within 3 per cent of the printed %s; every-stroke reading is half" % (name, h2, name))
check(close(HP["40"][1], 20.25, 0.005) and close(HP["40"][2], 40.50, 0.005) and close(HP["20"][1], 10.10, 0.005) and close(HP["20"][2], 20.20, 0.005)
      and close(HP["10"][1], 5.10, 0.005) and close(HP["10"][2], 10.20, 0.005), "(4.204) 20.25 or 40.50; 10.10 or 20.20; 5.10 or 10.20 horse power at 7 lb on the square inch")
_, h10 = hp(31.5, 7, 17.5, p=10, factor=2)
check(close(h10, 57.86, 0.005), "(4.205) the 40-horse engine at 10 lb on the square inch: 57.86 hp (double strokes)")
check(F(10, 7) > F("1.428") and close(F(10, 7), 1.4286, 0.0001), "(4.205) 10 lb against 7 lb: 1.43")
check(F(66) / F(8, 10) == F(165, 2) and F(66, 30) == F(11, 5), "(4.206) Whitbread 1787: 66 lb for 0.8 bushel = 82.5 lb a bushel; 66/30 = 2.2 lb of coal per horse kept, an hour")
check(F(10) / F(11, 5) == F(50, 11) and close(F(50, 11), 4.545, 0.001), "(4.207) 1786: 10 lb of coal per horse's power an hour; 1787: 2.2 lb per horse kept: ratio 4.55 [comparison by this book; two different statements]")
check(F(4 * BUSHEL_LB, 40) == F(42, 5), "(4.208) the 40-horse engine at 4 bushels an hour: 8.4 lb of coal per horse's power an hour [assumption 84 lb bushel; the 4 bushels come from p. 145]")
dut40 = F(40 * 33000 * 60, 4)
check(close(float(dut40) / 1e6, 19.8, 1e-9), "(4.209) the same engine: 40 hp x 33,000 x 60 / 4 bushels = 19.8 million per bushel, below the 24 to 32 million of the same page")
check(3 * 40 == 120, "(4.210) 3 relays of 40 horses = 120 horses (p. 145)")
check(ymd(datetime.date(1728, 9, 3), datetime.date(1809, 8, 17)) == (80, 11, 14) and (datetime.date(1809, 8, 22) - datetime.date(1809, 8, 17)).days == 5, "(4.211) Boulton died 17 Aug. 1809; Watt's letter is of 22 Aug. 1809: 5 days later")

# =====================================================================================
section("8. Episode 4.8: the volume of steam: 1800 against 14,000")
check(113 * 16 == 1808 and close(F(1808) / F("38.2"), 47.3298, 0.001), "(4.230) Beighton: 113 gallons x 16 strokes = 1808; 1808 / 38.2 = 47.33 (printed 47 gallons three tenths)")
check(int(F("47.3") * 282) == 13338, "(4.231) 47.3 gallons x 282 cubic inches = 13,338.6; printed 13,338")
r5 = F(1808) * 282 / (5 * F("38.2"))
check(close(r5, 2669.4, 0.05), "(4.232) the data as printed (five pints, 191 cubic inches in the minute) give 2669.4")
check(close(F(13338) / r5, 4.9969, 0.0005), "(4.233) 13,338 / 2669.4 = 4.997: a factor 5, one pint taken for five")
check(F(14000, 1800) == F(70, 9) and close(F(14000, 1800), 7.7778, 0.0001), "(4.234) 14,000 / 1800 = 70/9 = 7.78")
check(close(F(13338, 1800), 7.41, 0.005) and close(r5 / 1800, 1.483, 0.0005) and close(F(14000, 2000), 7.0, 1e-9), "(4.235) 13,338 / 1800 = 7.41; 2669.4 / 1800 = 1.48; 14,000 / 2000 = 7.0")
RN = ratio_v(212)
check(close(1800 / RN, 1.124, 0.0005) and close(13338 / RN, 8.328, 0.0005) and close(2669 / RN, 1.6665, 0.0006) and close(14000 / RN, 8.74, 0.005), "(4.236) against NIST (1601.6): Watt's 1800 is 1.124; 13,338 is 8.33; 2669 is 1.67; 14,000 is 8.74")
flask = {f: (17 + f) * F(875, 2) / (4 + f) for f in (F(0), F(1, 8), F(1, 4), F(3, 8), F(1, 2))}
print("flask ratio for f:", {str(k): round(float(v), 1) for k, v in flask.items()})
check([round(float(flask[f])) for f in (F(0), F(1, 8), F(1, 4), F(1, 2))] == [1859, 1816, 1776, 1701], "(4.237) R = (17 + f) x 437.5 / (4 + f): f = 0, 1/8, 1/4, 1/2 give 1859, 1816, 1776, 1701")
r175 = F("17.5") * F(875, 2) / F("4.25")
check(close(r175, 1801.47, 0.005), "(4.238) 17 1/2 oz and 4 1/4 gr give 1801.5")
check(close(0.25 / 4.25, 0.0588, 0.0005), "(4.239) a quarter of a grain in 4 1/4 is 5.9 per cent")
check(close(float(r175) * 17 / 17.5, 1750.0, 0.5), "(4.240) a flask 17/17.5 full of steam (the water sucked back 'to within half an ounce measure') would give 1750 [reconstruction by this book; Watt makes no correction]")
SD = [(F("20.25"), F("391.53"), 229, 1208), (F("20.00"), F("188.09"), 270, 588), (F("19.45"), F("125.66"), 295, 404)]
for (w_, cf, T, pr), (num, den) in zip(SD, ((5154, 13.164), (2434, 12.941), (1599, 12.724))):
    check(abs(num / den - float(cf)) < 0.011, "(4.241) %d / %s = %.4f (printed %s)" % (num, den, num / den, cf))
    xx = w_ * F("27.65") / cf
    ratio = 1728 / xx
    print("  Southern %d F: water per cubic foot of steam %.4f in3; ratio %.1f; NIST %.1f; ratio/NIST %.3f" % (T, float(xx), float(ratio), ratio_v(T), float(ratio) / ratio_v(T)))
    check(abs(float(ratio) - pr) < 1.0, "(4.241) Southern %d F: 1728 / %.4f = %.1f, printed %d" % (T, float(xx), float(ratio), pr))
rr = [float(1728 / (w_ * F("27.65") / cf)) / ratio_v(T) for w_, cf, T, pr in SD]
check([round(v, 2) for v in rr] == [1.03, 1.0, 1.01], "(4.242) Southern's densities against NIST: 1.03, 1.00, 1.01")
check(close(ratio_v(229), 1170.4, 0.1) and close(ratio_v(270), 585.6, 0.1) and close(ratio_v(295), 398.9, 0.1), "(4.242) NIST ratios at 229, 270, 295 F: 1170, 586, 399")

# =====================================================================================
section("9. Episode 4.9: the suits")
for d, wd in ((datetime.date(1793, 6, 22), "Saturday"), (datetime.date(1795, 5, 16), "Saturday"), (datetime.date(1796, 12, 16), "Friday"), (datetime.date(1799, 1, 25), "Friday")):
    check(d.strftime("%A") == wd, "(4.260) %s was a %s" % (d, wd))
check(ymd(datetime.date(1793, 6, 22), datetime.date(1795, 5, 16)) == (1, 10, 24), "(4.261) Bull: trial to the division of the judges: 1 year 10 months 24 days")
check(ymd(datetime.date(1796, 12, 16), datetime.date(1799, 1, 25)) == (2, 1, 9), "(4.262) Hornblower and Maberly: trial to the judgment of the King's Bench: 2 years 1 month 9 days")


def regnal_year_g3(d):
    """Year of the reign of George III (accession 25 Oct. 1760); the 1st year runs 25 Oct. 1760 to 24 Oct. 1761."""
    y = d.year - 1759
    return y if d >= datetime.date(d.year, 10, 25) else y - 1


check(regnal_year_g3(datetime.date(1799, 1, 25)) == 39 and regnal_year_g3(datetime.date(1775, 5, 8)) == 15, "(4.263) 25 Jan. 1799 is in the 39th year of George III (Muirhead's '59 Geo. III' is a misprint); 8 May 1775 in the 15th (15 Geo. III c. 61)")
check(regnal_year_g3(datetime.date(1774, 11, 1)) == 15 and regnal_year_g3(datetime.date(1775, 10, 24)) == 15 and regnal_year_g3(datetime.date(1775, 10, 25)) == 16, "(4.263) the 15th regnal year runs 25 Oct. 1774 to 24 Oct. 1775")
check(1775 + 25 == 1800 and ymd(datetime.date(1795, 5, 16), datetime.date(1800, 6, 1)) == (5, 0, 16), "(4.265) the Act of 1775 and the partnership end in 1800; 16 May 1795 is 5 years 16 days before 1 June 1800")
check(ymd(datetime.date(1767, 3, 6), datetime.date(1793, 6, 22))[0] == 26, "(4.266) Davies Giddy was 26 at the trial of Bull, 22 June 1793 (DNB, SEC; no tie found)")
check((datetime.date(1799, 1, 25) - datetime.date(1796, 12, 16)).days == 770, "(4.267) 16 Dec. 1796 to 25 Jan. 1799: 770 days")

# =====================================================================================
section("10. Episode 4.10: Southern")
Wc = F(57, 2)
wlb = [F("0.878"), F("0.857"), F("0.826")]
rows = [(F(80), F(48)), (F(81) + F(1, 3), F(48)), (F(81), F(47) + F(3, 4))]
Wsym, wsym, tsym, Tsym = sp.symbols("W w t T")
xsym = ((Wsym + wsym) * tsym - Wsym * Tsym) / wsym
check(sp.simplify(wsym * (xsym - tsym) - Wsym * (tsym - Tsym)) == 0, "(4.290) SymPy: x = ((W + w) t - W T) / w is the balance w (x - t) = W (t - T)")
raw = [(Wc + wi) * t / wi - Wc * T / wi for wi, (t, T) in zip(wlb, rows)]
print("raw sums from the table:", [round(float(v), 1) for v in raw])
check(all(abs(float(r) - p) < 1 for r, p in zip(raw, (1119, 1190, 1228))), "(4.291) the raw sums from the table agree with the printed 1119, 1190, 1228 within one degree (fractions of the table read as 28 1/2, 80, 81 1/3, 81, 48, 47 3/4)")
imp = [float((pc - pr) * wi / (Wc + wi)) for pc, pr, wi in zip((1171, 1212, 1245), (1119, 1190, 1228), wlb)]
print("additions a implied by the printed corrected sums:", [round(v, 3) for v in imp])
check(close(imp[0], 1.55, 0.01) and close(imp[1], 0.64, 0.01) and close(imp[2], 0.48, 0.01), "(4.292) the corrections implied by the printed sums: 1.55, 0.64, 0.48 degrees (printed 1 5/8, 2/3 or 3/4, 1/2: glyphs not all legible)")
for s, T, l in zip((1171, 1212, 1245), (229, 270, 295), (942, 942, 950)):
    check(s - T == l, "(4.293) corrected sum %d - steam temperature %d = %d" % (s, T, l))
for s, T, l in zip((1157, 1244, 1256), (229, 270, 295), (928, 974, 961)):
    check(s - T == l, "(4.293) first set: %d - %d = %d" % (s, T, l))
for s, T, l in zip((1119, 1190, 1228), (229, 270, 295), (890, 920, 933)):
    check(s - T == l, "(4.293) second set before correction: %d - %d = %d" % (s, T, l))
check(1245 - 1171 == 74 and 295 - 229 == 66 and 74 - 66 == 8, "(4.294) the range of the corrected sums is 74, of the steam temperatures 66: L rises by 8 over 66 F")
check(950 - 942 == 8 and 974 - 928 == 46, "(4.294) range of Southern's second set 8; of the first set 46")
d_south = math.sqrt(4 * (150.7 / 18) / math.pi)
check(close(d_south, 3.264, 0.001), "(4.295) 150.7 cubic inches in an 18-inch stroke imply a bore of 3.26 inches (the OCR 'about 9*16 inches' is not resolved) [this book's arithmetic]")
check(ymd(datetime.date(1758, 1, 1), datetime.date(1796, 3, 14))[0] == 38 and 1796 - 1758 == 38, "(4.297) Southern was about 38 at the letter of 14 Mar. 1796 (born about 1758; letter not opened)")
check(datetime.date(1814, 3, 26).strftime("%A") == "Saturday", "(4.298) Southern's letter of 26 Mar. 1814 was written on a Saturday")

# =====================================================================================
section("11. Episode 4.11: the volume of 1822")
check(ymd(datetime.date(1736, 1, 19), datetime.date(1819, 8, 19)) == (83, 7, 0), "(4.320) Watt: 83 years 7 months 0 days at his death")
check((datetime.date(1819, 8, 19) - datetime.date(1814, 5, 31)).days > 1900, "(4.321) May 1814 to 19 Aug. 1819: more than 1900 days")
Ks, a_p, patm, xv = sp.symbols("k a p_atm x_v", positive=True)
pr_, x_ = sp.symbols("p x", positive=True)
# spring balance: k x = (p_atm - p) a ; at a vacuum p = 0, x_v = p_atm a / k
sol_x = sp.solve(sp.Eq(Ks * x_, (patm - pr_) * a_p), x_)[0]
check(sp.simplify(sol_x.subs(pr_, 0) - patm * a_p / Ks) == 0 and sp.simplify(sol_x / sol_x.subs(pr_, 0) - (patm - pr_) / patm) == 0,
      "(4.323) SymPy: the reading is proportional to the pressure deficit, x / x_vac = (p_atm - p) / p_atm")
scale = 29.9 / 5
check(close(scale, 5.98, 0.005), "(4.324) with 5 inches for a full vacuum and one atmosphere of 29.9 inches of mercury, one inch of the scale is 5.98 inches of mercury [this book's arithmetic; Watt's scale 'divided accordingly']")
A24 = math.pi * 24 ** 2 / 4
check(close(33000 * 4 / math.pi, 42017.0, 1.0), "(4.325) the divisor 42,000 of Farey's example (OCR) is 33,000 x 4 / pi = 42,017: horse power = d^2 p v / 42,000 with d in inches, p in lb on the square inch, v in feet a minute")
p_m = 20.57 * 33000 / (A24 * 200)
check(close(p_m, 7.50, 0.005), "(4.325) 20.57 hp at 24 in. and 200 ft a minute needs a mean pressure of 7.50 lb on the square inch [OCR only; image to be opened]")
check(close(24 ** 2 * 7.5 * 200 / 42000, 20.571, 0.001), "(4.326) 24^2 x 7.5 x 200 / 42,000 = 20.57 hp")
check(5 * 2 * 20 == 200, "(4.326) 5 ft stroke x 2 x 20 double strokes a minute = 200 ft a minute")
check(1822 - 1797 == 25 and 1822 - 1792 == 30, "(4.327) 'taken 25 and 30 years ago' (Farey 1827): 1797 to 1802 by subtraction from 1822 or 1827 [this book's arithmetic, hearsay]")
check(1827 - 25 == 1802 and 1827 - 30 == 1797, "(4.327) 1827 - 25 = 1802; 1827 - 30 = 1797")
check(ymd(datetime.date(1817, 1, 1), datetime.date(1819, 8, 19))[0] == 2, "(4.328) Watt told Hart of the walk in 1817: about 2 years before his death")
check((datetime.date(1813, 12, 5)).strftime("%A") == "Sunday", "Brewster's request of 5 Dec. 1813 was written on a Sunday")
check(1822 - 1818 == 4 and 1822 - 1814 == 8, "(4.329) the notes: written about 1814, printed 1818 (not found), reprinted 1822: 8 and 4 years")
check(1814 - 1764 == 50 and 1814 - 1781 == 33 and 1814 - 1783 == 31 and 1814 - 1789 == 25, "(4.330) years between the work and the note: 50 (1764), 33 (1781), 31 (1783), 25 (1789)")

print("\nPASS (%d checks)" % N_CHECKS)
