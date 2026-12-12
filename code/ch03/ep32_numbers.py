# code/ch03/ep32_numbers.py -- every printed number of episode 3.2 (Taylor, Fahrenheit, Boerhaave, Reaumur).
# Run from ROOT:  python -X utf8 code/ch03/ep32_numbers.py      (prints PASS at the end)
# Printed data are typed from EVIDENCE.md REPORT 8.2 and were checked on the page images (Fahrenheit pp. 1-2, 78-82,
# 114-115, 179; Boerhaave pp. 269-270; Reaumur p. 489). Modern values are [assumption] with a reference in the comment.
import datetime
import math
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


# ------------------------------------------------------------------------------------------------
section("A. Taylor's rule (3.20) and the vessel term (3.28) -- SymPy")
th, tc, k, n, G = sp.symbols("t_h t_c k n G", positive=True)
tx = sp.symbols("t_x")
# conservation of degree x mass for k parts at t_h and n-k parts at t_c, vessels that take nothing
sol = sp.solve(sp.Eq(k * (tx - th) + (n - k) * (tx - tc), 0), tx)[0]
check(sp.simplify(sol - (k * th + (n - k) * tc) / n) == 0, "(3.20) t_x = (k t_h + (n-k) t_c)/n")
check(sp.simplify(sol - (tc + k / n * (th - tc))) == 0, "(3.20) = t_c + (k/n)(t_h - t_c)")
check(sp.simplify(sp.diff(sol, k) - (th - tc) / n) == 0, "(3.20) the reading rises by the same step (t_h - t_c)/n for each added part")
# with a cold vessel of water equivalent G (in parts): the vessel takes heat (t_x - t_c) G
sol_v = sp.solve(sp.Eq(k * (tx - th) + (n - k) * (tx - tc) + G * (tx - tc), 0), tx)[0]
check(sp.simplify(sol_v - (tc + k * (th - tc) / (n + G))) == 0, "(3.28) cold vessel: t_x = t_c + k (t_h - t_c)/(n + G)")
check(sp.simplify(sp.diff(sol_v, k) - (th - tc) / (n + G)) == 0, "(3.28) still proportional to k; the step is smaller by n/(n+G)")
check(sp.simplify(sol_v.subs(k, n) - (tc + n * (th - tc) / (n + G))) == 0, "(3.28) all water hot (k = n) in a cold vessel: t_c + (n/(n+G))(t_h - t_c)")
check(sp.simplify(sol_v.subs(G, 0) - sol) == 0, "(3.28) G = 0 gives (3.20)")
# test of equal fractions of a rise: the ratio (t_x - t_c)/(t_x(k=n) - t_c) = k/n with or without G
check(sp.simplify((sol_v - tc) / (sol_v.subs(k, n) - tc) - k / n) == 0, "(3.28) the fraction of the full rise is k/n for every G")

# ------------------------------------------------------------------------------------------------
section("B. Water density (Kell 1975) for Taylor's 'parts' by volume -- [assumption]")
# Kell (1975) formula for the density of air-free water, kg/m3, t in Celsius (ITS-68), 0 to 150 C
def rho_w(t):
    return (999.83952 + 16.945176 * t - 7.9870401e-3 * t ** 2 - 46.170461e-6 * t ** 3 + 105.56302e-9 * t ** 4
            - 280.54253e-12 * t ** 5) / (1 + 16.879850e-3 * t)


check(close(rho_w(4.0), 999.97, 0.01) and close(rho_w(20.0), 998.20, 0.01) and close(rho_w(100.0), 958.35, 0.02), "Kell formula: 999.97 at 4 C, 998.20 at 20 C, 958.35 at 100 C")
print("water density: 10 C %.3f, 100 C %.3f kg/m3" % (rho_w(10.0), rho_w(100.0)))
# k parts by volume of boiling water, n-k parts of cold water at 10 C; mass fraction of hot water
def hot_mass_fraction(kk, nn, t_cold=10.0, t_hot=100.0):
    mh, mc = kk * rho_w(t_hot), (nn - kk) * rho_w(t_cold)
    return mh / (mh + mc)

for kk in (1, 2, 3, 4):
    print("k = %d of 8: volume fraction %.4f, mass fraction %.4f" % (kk, kk / 8, hot_mass_fraction(kk, 8)))
check(close(hot_mass_fraction(4, 8), 0.4894, 0.0001), "k = 4 of 8 at 10 C and 100 C: mass fraction of hot water 0.4894 against 0.5")
check(close(0.5 - hot_mass_fraction(4, 8), 0.0106, 0.0001), "the mass fraction is 0.0106 below the volume fraction")
rise_pct = 100 * (1 - hot_mass_fraction(4, 8) / 0.5)
check(close(rise_pct, 2.12, 0.02), "2.1 percent of the rise")
# the whole-oil rise in degrees F: 90 F rise from 50 F to 212 F: bound of the deviation
dev_deg = (0.5 - hot_mass_fraction(4, 8)) * (212 - 50)
check(close(dev_deg, 1.72, 0.02), "on a rise of 162 Fahrenheit degrees the deviation at k = 4 of 8 is 1.7 degrees")
# the three effects reverse: heat capacity per unit mass of water, 10 C to 100 C  [assumption: IAPWS-95: 4.1955 at 10 C, 4.2160 at 100 C]
cp10, cp100 = 4.1955, 4.2160
check(close((cp100 - cp10) / cp10 * 100, 0.49, 0.02), "cp changes by 0.49 percent between 10 C and 100 C (assumed values)")

# tin vessel: order of the vessel term G/n.  [assumption: 300 g of tin; Taylor prints no mass]
c_tin, c_w = 0.228, 4.186          # J/(g K)
m_tin, m_w = 300.0, 3785.0          # g; one US gallon of water is 3785 g (the paper's gallon is not defined)
G_over_n = c_tin * m_tin / (c_w * m_w)
print("G/n = %.5f -> factor n/(n+G) = %.5f" % (G_over_n, 1 / (1 + G_over_n)))
check(close(G_over_n, 0.0043, 0.0002), "G/n about 0.0043 for 300 g of tin in a gallon of water (assumed)")

# ------------------------------------------------------------------------------------------------
section("C. Fahrenheit's three fixed terms and the measured 212 (3.21)")
check(32 - 0 == 32 and 96 - 32 == 64 and 212 - 32 == 180, "0, 32, 96; 96 - 32 = 64; 212 - 32 = 180")
check(F(212 - 32, 96 - 32) == F(45, 16) and close(F(45, 16), 2.8125, 1e-9), "180/64 = 45/16 = 2.8125")
check(F(96, 2) == 48 and F(0 + 96, 2) == 48, "the 48th degree is half of 96 (p. 2: 'medium tenet locum')")
# modern reading of the same degrees (the book's assumption that his degree is the modern Fahrenheit degree)
def F2C(f):
    return (f - 32) * 5 / 9

print("0 F = %.2f C; 32 F = %.2f C; 96 F = %.2f C; 212 F = %.2f C; 48 F = %.2f C" % tuple(F2C(x) for x in (0, 32, 96, 212, 48)))
check(close(F2C(0), -17.78, 0.005) and F2C(32) == 0 and close(F2C(96), 35.56, 0.005) and F2C(212) == 100 and close(F2C(48), 8.89, 0.005), "-17.78, 0, 35.56, 100, 8.89 Celsius degrees")
check(close(F2C(98.6), 37.0, 0.01), "98.6 F = 37.0 C")
check(close(F2C(98.6) - F2C(96), 1.444, 0.001), "96 F is 1.44 Celsius degrees below 98.6 F")
# the table of p. 2: five liquids, gravity base 10000, boiling degree
liq = [("spirit of wine", 8260, 176), ("rain water", 10000, 212), ("spirit of nitre", 12935, 242), ("lye", 15634, 240), ("oil of vitriol", 18775, 546)]
for nme, g, b in liq:
    print("%-16s gravity %5d boiling %3d F = %6.2f C" % (nme, g, b, F2C(b)))
check([g for _, g, _ in liq] == sorted(g for _, g, _ in liq), "the rows are in increasing gravity")
check([b for _, _, b in liq] != sorted(b for _, _, b in liq) and 242 > 240, "the boiling degree is not increasing with gravity: 242 then 240")
check(546 - 212 == 334 and F(546, 212) > 2.5, "oil of vitriol 546 is 334 degrees above water 212")
check(close(F2C(600), 315.56, 0.005), "mercury boils 'circiter' 600 F = 315.6 C (modern 356.7 C)")
check(close(356.7 * 9 / 5 + 32, 674.06, 0.02) and 674.06 - 600 > 70, "modern 356.7 C = 674.1 F, 74 degrees above Fahrenheit's circiter 600 [assumption: CRC 356.73 C]")
# Reaumur 1730 p. 489 (printed): spirit 1000 at freezing, 1080 at boiling; 32 measures on 400
check(F(1080 - 1000, 1000) == F(2, 25) and F(32, 400) == F(8, 100) == F(2, 25), "Reaumur: 80/1000 = 32/400 = 8/100")
# Fahrenheit p. 179: boiling degree depends on the atmosphere; printed example barometer 28 and 31 inches (no table)
check(F(31, 28) > 1 and close(F(31, 28), 1.1071, 0.0001), "31 inches over 28 inches: 1.107")


# Fahrenheit 1724 p. 179: the boiling degree depends on the weight of the atmosphere; his examples are barometers of 28 and 31 inches.
# Modern end check [assumption: Clausius-Clapeyron with a constant L = 40.65 kJ/mol, R = 8.314 J/(mol K), 1 inHg = 3386.389 Pa, 1 atm = 101325 Pa]
R_gas, L_mol = 8.314462, 40650.0
def Tb_F(inHg):
    p_ = inHg * 3386.389
    T_ = 1.0 / (1.0 / 373.15 - R_gas * math.log(p_ / 101325.0) / L_mol)
    return (T_ - 273.15) * 9 / 5 + 32

print("boiling degree at 28, 29.92, 31 inches: %.2f, %.2f, %.2f F" % (Tb_F(28.0), Tb_F(29.9213), Tb_F(31.0)))
check(close(Tb_F(29.9213), 212.0, 0.01) and close(Tb_F(28.0), 208.62, 0.02) and close(Tb_F(31.0), 213.82, 0.02), "boiling degree: 208.62 F at 28 inches, 212.00 at 29.92, 213.82 at 31")
check(close(Tb_F(31.0) - Tb_F(28.0), 5.20, 0.02), "between the two barometers of p. 179 the boiling degree moves by 5.2 Fahrenheit degrees")

# ------------------------------------------------------------------------------------------------
section("D. The weight of mercury (3.22)")
SG = F(13575, 1000)
check(SG == F("13.575") and F(13575, 10000) * 10 == SG, "13575 on 1000 = 13.575; on 10000 it would be 1.3575 (the plan's reading)")
check(close(F(1, 2) / 13575, 3.68e-5, 1e-7) and close(0.5 / 1000, 0.0005, 1e-12), "method (d): half a part in 13575 is 3.7e-5 relative; on 13.575 it is 0.0005")
# modern end check [assumption]: mercury density 13595.1 kg/m3 at 0 C (Cook, Metrologia; NIST); mean expansion 1.8182e-4 /K
rho_hg_0 = 13595.1
beta = 1 / 5500.0
t_c48 = F2C(48)
rho_hg = rho_hg_0 / (1 + beta * t_c48)
sg_modern = rho_hg / rho_w(t_c48)
print("48 F = %.3f C; Hg %.2f kg/m3; water %.3f kg/m3; ratio %.4f" % (t_c48, rho_hg, rho_w(t_c48), sg_modern))
check(close(sg_modern, 13.576, 0.003), "modern ratio at 8.89 C: about 13.576 (printed 13.575)")
check(close(abs(sg_modern - 13.575), 0.001, 0.002), "difference from the printed value: about 0.001 (0.01 percent)")
sg_b = (rho_hg_0 / (1 + beta * 1.01 * t_c48)) / rho_w(t_c48)
check(close(abs(sg_b - sg_modern), 0.0002, 0.0001) and abs(sg_b - sg_modern) < 0.0003, "a 1 percent change of the expansion coefficient moves the modern ratio by 0.0002")
print("modern ratio %.4f; with beta +1 percent %.4f; printed 13.575; difference %.4f" % (sg_modern, sg_b, sg_modern - 13.575))
# the gold row on the same base for the cross-check of the base: 19081 on 1000; modern gold 19.32 (20 C)
check(close(19.081 / 19.32, 0.9876, 0.0002), "gold 19.081 against the modern 19.32: 0.988 [assumption: CRC]")
# spirit of wine on both tables: 826 on 1000 (p. 114-115, 'Alcohol vini') and 8260 on 10000 (p. 2)
check(F(1877, 1) + F(1, 2) == F(3755, 2) and F(3755, 2) / 1000 == F("1.8775") and F(18775, 10000) == F("1.8775"), "oil of vitriol: 1877 1/2 on 1000 = 18775 on 10000 = 1.8775")
check(F(1293, 1) + F(1, 2) == F(2587, 2) and F(2587, 2) / 1000 == F("1.2935") and F(12935, 10000) == F("1.2935"), "spirit of nitre: 1293 1/2 on 1000 = 12935 on 10000 = 1.2935")
check(F(8260, 10000) == F("0.826"), "spirit of wine 826 on 1000 and 8260 on 10000 are one number, 0.826")

# ------------------------------------------------------------------------------------------------
section("E. Boerhaave's half difference (3.23) and the mixture of mercury and water (3.24), (3.25)")
check(F(212 - 32, 2) == 90 and F(212 + 32, 2) == 122 and 122 - 32 == 90 and 212 - 122 == 90, "half difference 90; mean 122; 122 - 32 = 90 = 212 - 122")
# general rule with masses M1 at t1, M2 at t2: rise of the cold part above t1
M1, M2, t1, t2 = sp.symbols("M1 M2 t1 t2", positive=True)
tm = (M1 * t1 + M2 * t2) / (M1 + M2)
check(sp.simplify((tm - t1) - M2 * (t2 - t1) / (M1 + M2)) == 0, "rise above the cold part: M2 (t2 - t1)/(M1 + M2)")
check(sp.simplify((t2 - tm) - M1 * (t2 - t1) / (M1 + M2)) == 0, "fall below the hot part: M1 (t2 - t1)/(M1 + M2)")
check(sp.simplify((tm - t1).subs(M2, M1) - (t2 - t1) / 2) == 0, "equal masses: the rise is (t2 - t1)/2")
check(sp.simplify(tm.subs(M2, M1) - (t1 + t2) / 2) == 0, "equal masses: the mean is (t1 + t2)/2")
check(sp.simplify(((t2 - t1) / 2) - (tm.subs(M2, M1) - t1)) == 0, "Boerhaave's (n - m)/2 is the rise above m")
# for the degree to be (n - m)/2 one would need t1 = 0 ... (n - m)/2 = (n + m)/2 iff m = 0
nn_, mm_ = sp.symbols("n m", real=True)
check(sp.solve(sp.Eq((nn_ - mm_) / 2, (nn_ + mm_) / 2), mm_) == [0], "(n - m)/2 equals the mean only if m = 0")
check(F(212 - 0, 2) == 106 and F(212 + 0, 2) == 106, "with the cold part at 0: both are 106")
# mercury and water at equal volumes
kc = sp.symbols("kappa_c", positive=True)
tH, tW, tX = sp.symbols("t_H t_W t_X")
solx = sp.solve(sp.Eq(kc * (tX - tH) + (tX - tW), 0), tX)[0]    # conservation, capacity of mercury volume = kappa_c, water volume = 1
check(sp.simplify(solx - (kc * tH + tW) / (kc + 1)) == 0, "t_X = (kappa_c t_H + t_W)/(kappa_c + 1)")
check(sp.simplify((solx - tW) / (tH - tW) - kc / (kc + 1)) == 0, "fraction of the way from water to mercury = kappa_c/(kappa_c + 1)")
def toward_hg(kappa):
    return kappa / (kappa + 1)

check(toward_hg(F(1)) == F(1, 2) and toward_hg(SG) == F(13575, 14575) and close(toward_hg(SG), 0.9314, 0.00005), "by volume 1/2; by mass 13575/14575 = 0.9314")
check(toward_hg(F(2, 3)) == F(2, 5) and toward_hg(F(20)) == F(20, 21) and close(F(20, 21), 0.9524, 0.00005), "3:2 gives 2/5; '20 ad 1' gives 20/21 = 0.9524")
# 3 volumes of mercury + 2 of water give the half difference iff 3 kappa_c = 2 (per unit volume each)
check(sp.solve(sp.Eq(3 * kc, 2), kc) == [sp.Rational(2, 3)], "3 bulks of mercury and 2 of water mix to the half difference iff kappa_c = 2/3")
# the qualitative statement of p. 269: water hotter -> mixture above the half difference
for kap in (F(2, 3), F(1, 2), F("0.452")):
    check(1 - toward_hg(kap) > F(1, 2), "kappa_c = %s < 1: the mixture lies nearer the water than the mean" % kap)
check(not (1 - toward_hg(F(1)) > F(1, 2)) and not (1 - toward_hg(SG) > F(1, 2)), "kappa_c = 1 gives exactly the mean; kappa_c = 13.575 puts the mixture nearer the mercury")
# worked cases, equal volumes, kappa_c = 2/3 (Boerhaave's 3 mercury = 2 water): the mixture reads t_W + f (t_Hg - t_W), f = 2/5
f23 = toward_hg(F(2, 3))
t_case_a = 212 + f23 * (32 - 212)      # water hot (212), mercury cold (32)
t_case_b = 32 + f23 * (212 - 32)       # water cold (32), mercury hot (212)
check(t_case_a == 140 and t_case_b == 104, "water 212 and mercury 32: 140; water 32 and mercury 212: 104 (kappa_c = 2/3)")
check(t_case_a - 122 == 18 and 122 - t_case_b == 18, "140 is 18 above the mean 122 (hotter than the half difference); 104 is 18 below it")
check(t_case_a - 32 == 108 and t_case_b - 32 == 72 and F(212 - 32, 2) == 90, "as rises above the cold part: 108 and 72, against the printed 90 for water on water")
# kappa_c = 1 would give exactly the mean in both cases
check(212 + toward_hg(F(1)) * (32 - 212) == 122 and 32 + toward_hg(F(1)) * (212 - 32) == 122, "kappa_c = 1: 122 in both cases")
# modern capacity per volume of mercury [assumption: CRC: c_p(Hg, 20 C) = 27.98 J/(mol K), M = 200.59 g/mol; density 13.546 g/cm3; water 4.18 J/(g K) at 1 g/cm3]
cp_hg_g = 27.98 / 200.59
kap_mod = 13.546 * cp_hg_g / (1.0 * 4.182)
print("modern kappa_c = %.4f (c_Hg = %.4f J/gK)" % (kap_mod, cp_hg_g))
check(close(cp_hg_g, 0.1395, 0.0002) and close(kap_mod, 0.452, 0.002), "modern kappa_c = 0.452")
check(close(toward_hg(kap_mod), 0.311, 0.002), "modern fraction toward mercury 0.311")
check(close(F(2, 3) / kap_mod, 1.475, 0.01), "Boerhaave's 2/3 is 1.47 times the modern 0.452")
# 20 against 13.575
check(close(F(20) / SG, 1.4733, 0.0001), "20/13.575 = 1.473")
check(close((F(20) - SG) / SG * 100, 47.33, 0.01), "20 is 47.3 percent above 13.575")
check(close((1 - SG / F(20)) * 100, 32.125, 0.001) and round(float((1 - SG / F(20)) * 100), 1) == 32.1, "13.575 is 32.1 percent below 20 (repair B-B1 of review B)")
# kappa_c as the ratio of heat capacity per mass: if Boerhaave's 'distribution as bulk' held, kappa_c = 1
check(close(kap_mod / SG, 0.0333, 0.0002), "modern capacity per mass: mercury/water = 0.0333 (Black's later idea: heat per mass)")

# ------------------------------------------------------------------------------------------------
section("F. Dates (3.26) and the supercooled water (3.27)")
for d in (2, 3, 4):
    os_ = datetime.date(1721, 3, d)
    ns = os_ + datetime.timedelta(days=11)
    print("%s OS is %s NS" % (os_, ns))
check(datetime.date(1721, 3, 2) + datetime.timedelta(days=11) == datetime.date(1721, 3, 13), "2 March 1721 OS = 13 March NS")
check(datetime.date(1721, 3, 4) + datetime.timedelta(days=11) == datetime.date(1721, 3, 15), "4 March 1721 OS = 15 March NS")
check((datetime.date(1724, 1, 1).year - 1721) == 3 and 1724 - 10 == 1714, "the paper is 3 years after the experiment (print year 1724); 'about ten years' before 1724 is about 1714")
# the air degrees, 15, 20, 26 F
for f_ in (15, 20, 26, 28, 32):
    print("%d F = %.2f C; %d degrees below 32" % (f_, F2C(f_), 32 - f_))
check(close(F2C(15), -9.44, 0.005) and close(F2C(20), -6.67, 0.005) and close(F2C(26), -3.33, 0.005), "15, 20, 26 F = -9.44, -6.67, -3.33 C")
check(32 - 15 == 17 and 32 - 20 == 12 and 32 - 26 == 6, "below 32: 17, 12, 6")
# the water cannot go below the air degree: bound on the depth.  Newton's law with a ball of 1 inch.  [reconstruction by this book]
# ball diameter 1 pouce ~ 1 inch = 2.54 cm, half full of water: 0.5 * (4/3) pi r^3
r = 2.54 / 2
Vball = 4 / 3 * math.pi * r ** 3        # cm3
Vw = 0.5 * Vball
Aball = 4 * math.pi * r ** 2            # cm2 (outer area of the ball)
m_w2 = Vw * 1.0                         # g
C_w2 = m_w2 * 4.18                      # J/K
print("ball: volume %.3f cm3, water %.3f g, area %.3f cm2, C = %.3f J/K" % (Vball, m_w2, Aball, C_w2))
check(close(Vball, 8.579, 0.005) and close(Vw, 4.29, 0.005) and close(Aball, 20.27, 0.01), "ball 8.58 cm3, water 4.29 cm3, area 20.27 cm2")
res = {}
for h_ in (5.0, 10.0, 25.0):                # W/(m2 K), still air to light draught  [assumption]
    res[h_] = C_w2 / (h_ * Aball * 1e-4)    # time constant in s
    print("h = %4.1f W/m2K: tau = %6.0f s = %5.1f min" % (h_, res[h_], res[h_] / 60))
check(close(res[5.0] / 60, 29.5, 0.1) and close(res[10.0] / 60, 14.7, 0.1) and close(res[25.0] / 60, 5.9, 0.1), "time constants 29.5, 14.7, 5.9 minutes for h = 5, 10, 25")
# excess of the water over the air after a time, water starting at 50 F (room; assumed): (50 - t_air) exp(-t/tau)
def excess_after(t_air, minutes, h_, start=50.0):
    return (start - t_air) * math.exp(-minutes / (res[h_] / 60))

cases = [("1st ball, air 15, after 1 h", 15, 60), ("2nd balls, air 20, after 1 h", 20, 60), ("3 balls, air 26, after 5 h (11 to 4)", 26, 300), ("1st ball, air 15, after 6 h (night; assumed)", 15, 360)]
for lab, ta_, mi in cases:
    row = []
    for h_ in (5.0, 10.0, 25.0):
        ex = excess_after(ta_, mi, h_)
        row.append("%.4f" % ex)
    print("%-45s excess over the air for h = 5, 10, 25: %s" % (lab, ", ".join(row)))
check(close(excess_after(15, 60, 5.0), 4.576, 0.002) and close(excess_after(15, 60, 10.0), 0.598, 0.002) and excess_after(15, 60, 25.0) < 0.002, "air 15, 1 h: excess 4.58, 0.60, under 0.002")
check(close(excess_after(20, 60, 5.0), 3.923, 0.003) and close(excess_after(20, 60, 10.0), 0.513, 0.003), "air 20, 1 h: excess 3.92 and 0.51 (h = 5, 10)")
check(excess_after(26, 300, 5.0) < 0.001 and excess_after(15, 360, 5.0) < 0.001, "after 5 h at air 26 and after 6 h at air 15 the excess is under 0.001 even for h = 5")
check(32 - (15 + excess_after(15, 60, 5.0)) > 12 and 32 - (20 + excess_after(20, 60, 5.0)) > 8, "after 1 h the water is more than 12 (air 15) or 8 (air 20) degrees below 32 even for h = 5")
# time from 50 F to 32 F
for h_ in (5.0, 10.0, 25.0):
    tt = res[h_] / 60 * math.log(35 / 17)
    print("h = %4.1f: 50 F -> 32 F in %.1f min (air 15)" % (h_, tt))
check(close(res[5.0] / 60 * math.log(35 / 17), 21.3, 0.1), "50 F to 32 F in 21.3 minutes at h = 5")

# ------------------------------------------------------------------------------------------------
section("G. The 'frozen' fraction of the supercooled water at the moment of freezing (modern end check, not in Fahrenheit)")
# if water at t0 below 32 freezes adiabatically: fraction frozen x = c (32 - t0)/L  [assumption: c = 4.18 J/gK -> 2.32 J/g per F-degree... ; L = 333.55 J/g]
L_f = 333.55
c_w3 = 4.186
for depth_F in (6, 12, 17):
    dT = depth_F * 5 / 9
    x = c_w3 * dT / L_f
    print("supercooled %2d F-degrees (%.2f C) below 32: fraction frozen adiabatically %.4f" % (depth_F, dT, x))
check(close(4.186 * (17 * 5 / 9) / 333.55, 0.1185, 0.0005), "17 degrees below 32: 11.9 percent freezes at once")
check(close(4.186 * (6 * 5 / 9) / 333.55, 0.0418, 0.0005), "6 degrees below 32: 4.2 percent freezes at once")
check(close(4.186 * (12 * 5 / 9) / 333.55, 0.0836, 0.0005), "12 degrees below 32: 8.4 percent freezes at once")

print("\nep32_numbers: %d checks" % N)
print("PASS")
