# code/ch03/units.py -- every number that ch03/CH03-FRAME.md fixes and that is not a printed number
# of a source, checked by assertion. Exact arithmetic with fractions.Fraction where the sources print
# fractions; SymPy where the frame fixes a derivation; float only for logarithms, exponentials and
# square roots (marked).
# Data are typed inline from EVIDENCE.md Part 8: REPORT 8.1 (Black), 8.2 (thermometers, mixtures),
# 8.3 (Bernoulli, Cavendish, Hales), 8.4 (lives); the agent scripts of step 6 (code/ch03/step6-checks/)
# were read and the numbers re-run here. Modern values are labelled [assumption] with a reference.
# Run from ROOT:  python -X utf8 code/ch03/units.py      (prints PASS at the end)
import datetime
import math
from fractions import Fraction as F

import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def fr(x):
    return float(x)


def section(title):
    print("\n== " + title + " ==")


# =====================================================================================
section("0. Conversions the book adopts [assumption], with modern references")
# Scales. Modern fixed points: ice point 0 C = 32 F, steam point 100 C = 212 F (ITS-90; 1 atm).
# The sources do not show that any author's freezing point or boiling point is the modern one.
FRZ_F, BOIL_F = F(32), F(212)
check(BOIL_F - FRZ_F == 180, "180 Fahrenheit degrees between the modern ice point and steam point")
# Kastner's footnote (Wilcke 1776 p. 101, printed): 72 Swedish degrees = 161.6 F = 42 de l'Isle; above the ice point
# 129.6 F and 108 de l'Isle. The conversion formulas are Kastner's own (cited by him: Anfangsgruende, 2nd ed., p. 556).
check(F(72) * F(9, 5) == F("129.6") and F(72) * F(9, 5) + 32 == F("161.6"), "Kastner: 72 x 9/5 = 129.6; + 32 = 161.6")
check(F(72) * F(3, 2) == 108 and 150 - F(72) * F(3, 2) == 42, "Kastner: 72 x 3/2 = 108; 150 - 108 = 42")
print("Kastner (printed): 72 Swedish = 129.6 F above ice = 161.6 F = 42 de l'Isle")
# Reaumur 1730 p. 489 (printed): spirit 1000 at the freezing of water, 1080 at boiling; 32/400 = 8/100 = 80/1000.
check(F(32, 400) == F(8, 100) == F(80, 1000), "Reaumur: 32 on 400 = 8 on 100 = 80 on 1000")
print("Reaumur: 80 measures between 1000 and 1080 (printed)")
# Celsius 1742 (German 1894): 0 at boiling water (barometer 25 Zoll 3 Linien), 100 at freezing water in snow.
c_modern = lambda c1742: 100 - c1742
check(c_modern(0) == 100 and c_modern(100) == 0, "Celsius 1742 inverted: modern C = 100 - c1742")

# Weights. Black 1756 prints oz, dr, scr, gr and does not define them (REPORT 8.1 head). Lectures 1803 p. 124 prints
# "half-drachms" with "half a drachm, or thirty grains" (so 1 dr = 60 gr): check that the printed sums close.
def gr(oz=0, dr=0, scr=0, g=0):
    return ((oz * 8 + dr) * 3 + scr) * 20 + g


check(gr(dr=1) == 60 and gr(scr=1) == 20 and gr(oz=1) == 480, "1 dr = 60 gr, 1 scr = 20 gr, 1 oz = 480 gr (apothecary series)")
# Lectures p. 124: ice 7 oz 3 1/2 dr = 119 half-drachms; glass and mixture 16 oz 7 dr 7 gr = 270 7/30 half-dr; glass alone 16
ice_hd = F(gr(oz=7, dr=3) + 30, 30)
mix_hd = F(gr(oz=16, dr=7, g=7), 30)
check(ice_hd == 119, "p. 124: 7 oz 3 1/2 dr = 119 half-drachms (needs 8 dr to the oz)")
check(mix_hd == F(8107, 30) and mix_hd - 16 == F(8107, 30) - 16 and abs(float(mix_hd) - 16 - 254) < 1, "p. 124: 16 oz 7 dr 7 gr - glass 16 = 254 within 30 gr")
# With 16 dr to the ounce (avoirdupois) the same sum would not close:
check(F((7 * 16 + 3) * 60 + 30, 30) != 119, "with 16 dr to the oz, 7 oz 3 1/2 dr is not 119 half-drachms")
# Black 1756 p. 177: 28 gr = 1 scr 8 gr
check(gr(scr=1, g=8) == 28, "p. 177: 1 scr 8 gr = 28 gr")
# Lectures p. 171: measure of 4 lb 5 oz 6 dr avoirdupois (16 oz to the lb, 16 dr to the oz)
measure_dr = (4 * 16 + 5) * 16 + 6
check(measure_dr == 1110 and F(measure_dr, 256) == F(555, 128), "Irvin's measure 4 lb 5 oz 6 dr avdp = 1110 dr = 4.3359 lb")
LB_KG = F("0.45359237")  # [assumption] avoirdupois pound, 1959
print("Irvin's measure =", float(F(measure_dr, 256)), "lb avdp =", float(F(measure_dr, 256) * LB_KG), "kg [assumption: 1959 pound]")
# Cavendish MS: Troy oz, dwt, gr. [assumption] 1 oz = 20 dwt, 1 dwt = 24 gr.
def troy(oz, dwt, g):
    return F(oz) + F(dwt, 20) + F(g, 480)


check(troy(1, 0, 0) == 1 and troy(0, 1, 0) == F(1, 20) and troy(0, 0, 24) == F(1, 20), "Troy: 20 dwt to the oz, 24 gr to the dwt")

# Modern end-check values [assumption], each with its reference and conditions.
# Latent heat of vaporisation of water at 100 C and 101.325 kPa: 2256.4 kJ/kg (IAPWS-IF97 saturation data).
# Mean specific heat of liquid water between 0 and 100 C: 4.1855 kJ/(kg K) (IAPWS-95; the 15 C value is 4.1855).
HFG_KJ = F("2256.4")
CW = F("4.1855")
L_s_modern_K = HFG_KJ / CW                 # kelvin of water
L_s_modern_F = L_s_modern_K * F(9, 5)      # Black's unit: Fahrenheit degrees of 1 unit mass of water
print("modern steam: %.2f K = %.1f F-degrees of one unit of water" % (fr(L_s_modern_K), fr(L_s_modern_F)))
check(close(L_s_modern_F, 970.4, 0.2), "modern latent heat of steam = 970 in Black's unit")
# Latent heat of fusion of ice at 0 C: 333.55 kJ/kg (CRC Handbook)
HF_KJ = F("333.55")
L_f_modern_K = HF_KJ / CW
L_f_modern_F = L_f_modern_K * F(9, 5)
print("modern fusion: %.2f K = %.1f F-degrees" % (fr(L_f_modern_K), fr(L_f_modern_F)))
check(close(L_f_modern_F, 143.4, 0.1), "modern latent heat of fusion of ice = 143.4 in Black's unit")
# Absolute zero -273.15 C = -459.67 F: below the ice point (32 F) by 491.67 F-degrees
ZERO_BELOW_ICE_F = F("273.15") * F(9, 5)
check(ZERO_BELOW_ICE_F == F("491.67"), "absolute zero is 491.67 F-degrees below the ice point")

# =====================================================================================
section("1. Episode 3.1: Newton 1701, Amontons 1702 and 1703")
# 1a. The table: col. 1 = 12 * 2**(col. 2 - 1)
rows = [(F(1), F(12)), (F(5, 4), 14 + F(3, 11)), (F(3, 2), F(17)), (F(7, 4), 20 + F(2, 11)), (F(2), F(24)),
        (F(9, 4), 28 + F(6, 11)), (F(5, 2), F(34)), (F(11, 4), 40 + F(4, 11)), (F(3), F(48)), (F(13, 4), F(57)),
        (F(7, 2), F(68)), (F(15, 4), F(81)), (F(4), F(96)), (F(17, 4), F(114)), (F(9, 2), F(136)), (F(19, 4), F(161)),
        (F(5), F(192))]
diffs = []
for g, a in rows:
    v = 12 * 2 ** (float(g) - 1)
    diffs.append((abs(float(a) - v), float(g), float(a), v))
exact_rows = [g for g, a in rows if g.denominator == 1]
check(all(a == 12 * 2 ** (int(g) - 1) for g, a in rows if g.denominator == 1), "rows at integer col. 2 are exact: 12, 24, 48, 96, 192")
check(len(exact_rows) == 5, "five exact rows")
ranked = sorted(diffs, reverse=True)
print("largest differences (printed - 12*2^(g-1)):", [(round(d, 4), g, a, round(v, 4)) for d, g, a, v in ranked[:4]])
check([round(d, 4) for d, g, x, v in ranked[:4]] == [0.4521, 0.2739, 0.2355, 0.1639] and [x for d, g, x, v in ranked[:4]] == [161.0, 81.0, 136.0, 114.0], "ranking of the differences: 161 (0.4521), 81 (0.2739), 136 (0.2355), 114 (0.1639)")
check(ranked[0][0] < 0.5, "every row is within 0.5 of 12*2^(g-1)")
# 1b. Newton's degrees from the oil: theta = 12 (V - 10000)/256
def newton_deg(V):
    return F(12) * (F(V) - 10000) / 256


oil = {"water begins to boil": (10705, 33), "water boils vehemently": (10725, 34), "tin begins to set": (11516, 72), "tin wholly set": (11496, 70)}
for k, (V, pr) in oil.items():
    print("oil %-24s V=%d degree=%.2f printed %d" % (k, V, fr(newton_deg(V)), pr))
check(close(newton_deg(10705), 33.05, 0.005) and close(newton_deg(10725), 33.98, 0.005), "33.05, 33.98")
check(close(newton_deg(11516), 71.06, 0.005) and close(newton_deg(11496), 70.13, 0.005), "71.06, 70.13")
check(newton_deg(10256) == 12, "body heat 10256 gives 12")
check(newton_deg(10705) == F(2115, 64) and newton_deg(11496) == F(561, 8) and newton_deg(10725) == F(2175, 64), "exact oil degrees: 33 3/64, 33 63/64, 70 1/8")
# printed ratios: 40:39, 15:14, 15:13, 23:20
v1513 = F(10000) * F(15, 13)
check(close(newton_deg(v1513), 72.115, 0.01) and close(newton_deg(11538), 72.09, 0.01), "15:13 gives 72.1")
check(F(11516 - 11496) * 12 / 256 == F(15, 16), "the two tin readings differ by 20 parts = 0.9375 degree")
check(close(71.06 - 72, -0.94, 0.005), "tin: 71.06 against printed 72, difference 0.94")
# 1c. Cooling: SymPy. Excess form and whole form.
t, k, th0, tha = sp.symbols("t k theta0 theta_a", positive=True)
th = sp.Function("theta")
sol = sp.dsolve(sp.Eq(th(t).diff(t), -k * (th(t) - tha)), th(t), ics={th(0): th0})
check(sp.simplify(sol.rhs - (tha + (th0 - tha) * sp.exp(-k * t))) == 0, "excess form: theta = theta_a + (theta0 - theta_a) e^{-kt}")
sol0 = sp.dsolve(sp.Eq(th(t).diff(t), -k * th(t)), th(t), ics={th(0): th0})
check(sp.simplify(sol0.rhs - th0 * sp.exp(-k * t)) == 0, "whole form: theta = theta0 e^{-kt}")
check(sp.simplify((sol.rhs - sol0.rhs).subs(tha, 0)) == 0, "the two forms agree when theta_a = 0")
check(sp.simplify((sol.rhs - sol0.rhs)) != 0, "and differ otherwise (symbolic)")
# 1d. Three readings at equal steps fix r and theta_a (Aitken): theta_a = (th0*th2 - th1^2)/(th0 + th2 - 2 th1)
a0, a1, a2, rr, aa = sp.symbols("a0 a1 a2 r a", real=True)
e0 = sp.symbols("e0", real=True)
r_val = sp.Rational(1, 2)
x0 = aa + e0
x1 = aa + e0 * r_val
x2 = aa + e0 * r_val ** 2
est_a = sp.simplify((x0 * x2 - x1 ** 2) / (x0 + x2 - 2 * x1))
check(sp.simplify(est_a - aa) == 0, "Aitken: three readings at equal steps give theta_a exactly")
check(sp.simplify((x2 - x1) / (x1 - x0) - r_val) == 0, "ratio (x2 - x1)/(x1 - x0) = r")
# 1e. Amontons 1703
check(F(103, 2) / 73 == F(103, 146), "51 1/2 : 73 = 103 : 146")
diff_lignes = 73 * 12 - (51 * 12 + 6)
check(diff_lignes == 258, "21 pouces 6 lignes = 258 lignes")
per_newton_deg = F(diff_lignes) / F(69, 2)
check(per_newton_deg == F(172, 23) and divmod(172, 23) == (7, 11), "258/34.5 = 7 11/23 lignes")
two_deg_lignes = 51 * 12 + 6 + 2 * per_newton_deg
check(divmod(two_deg_lignes, 12) == (52, F(8) + F(22, 23)), "2 Newton degrees above freezing = 52 pouces 8 22/23 lignes")
span = F(43, 2)  # 21 1/2 pouces
zero_in_intervals = F(103, 2) / span
check(zero_in_intervals == F(103, 43) and close(zero_in_intervals, 2.3953, 0.0001), "51.5/21.5 = 2.3953 intervals")
zero_newton = -zero_in_intervals * F(69, 2)
zero_F = -zero_in_intervals * 180
zero_C = -zero_in_intervals * 100
check(close(zero_newton, -82.64, 0.01), "zero of spring = -82.64 Newton degrees from freezing")
check(close(zero_F, -431.16, 0.01), "zero of spring = 431.16 F-degrees below freezing")
check(close(zero_C, -239.53, 0.01), "zero of spring = 239.53 C-degrees below freezing")
check(close(-zero_C / F("273.15"), 0.8769, 0.0005), "239.53/273.15 = 0.877 of the modern distance")
print("Amontons zero: %.2f N, %.2f F below freezing, %.2f C below freezing (this book's computation; no source prints it)" % (fr(zero_newton), fr(zero_F), fr(zero_C)))
# 1702: temperate 54 pouces; "environ le tiers"
check(F(54) * F(4, 3) == 72, "54 x 4/3 = 72 (temperate and about a third)")
check(73 - 19 == 54 and 73 - 21 == 52, "73 - 19 = 54; 73 - 21 = 52 (ice water of 1702, OCR)")
check(close(F(55, 73), 0.7534, 0.0001), "Amontons 55/73")
# 1f. Calendar. Paris dates are New Style.
check(datetime.date(1703, 7, 24).strftime("%A") == "Tuesday", "24 July 1703 (Gregorian) was a Tuesday: 'Mardi 24 Juillet 1703'")
check(datetime.date(1703, 8, 4).strftime("%A") == "Saturday", "4 August 1703 (Gregorian) was a Saturday")
check((datetime.date(1703, 8, 4) - datetime.date(1703, 7, 24)).days == 11, "the two dates of the memoir are 11 days apart")
check(datetime.date(1702, 6, 28).strftime("%A") == "Wednesday", "28 June 1702 was a Wednesday: 'Mercredi 28 Juin'")

# =====================================================================================
section("2. Episode 3.2: Taylor, Fahrenheit, Boerhaave")
SG = F(13575, 1000)   # Fahrenheit 1724 pp. 114-115: mercury 13575 against rain water 1000 (printed on p. 115), at the 48th degree
check(SG == F("13.575") and F(19081, 1000) > 19 and F(1877) / 1000 < 2, "mercury 13575 on water 1000 = 13.575; gold 19081 and oil of vitriol 1877 1/2 on the same base of 1000 are 19.08 and 1.88")
# 2a. Taylor: degree of the mixture proportional to k/n (equal tin vessels; one liquid; no heat to vessel)
h, c, kk, nn = sp.symbols("h c k n", positive=True)
mixture = (kk * h + (nn - kk) * c) / nn
check(sp.simplify(mixture - (c + kk / nn * (h - c))) == 0, "k parts hot + (n-k) cold: c + (k/n)(h - c)")
# 2b. Weighted mean from conservation of 'degree x mass' (Richmann 1750 p. 153; Layer 2)
M1, M2, M3, M4, th1, th2, th3, th4, thm = sp.symbols("M1 M2 M3 M4 th1 th2 th3 th4 th_m", positive=True)
sol_m = sp.solve(sp.Eq(M1 * (thm - th1) + M2 * (thm - th2), 0), thm)[0]
check(sp.simplify(sol_m - (M1 * th1 + M2 * th2) / (M1 + M2)) == 0, "mixture degree (M1 th1 + M2 th2)/(M1 + M2)")
sol_v = sp.solve(sp.Eq(M1 * (thm - th1) + M2 * (thm - th2) + M3 * (thm - th3) + M4 * (thm - th4), 0), thm)[0]
check(sp.simplify(sol_v - (M1 * th1 + M2 * th2 + M3 * th3 + M4 * th4) / (M1 + M2 + M3 + M4)) == 0, "with vessel and thermometer")
# Boerhaave: 1 lb at 212 and 1 lb at 32. Printed 90 = half the difference; the mean is 122; 122 - 32 = 90.
check(F(212 - 32, 2) == 90 and F(212 + 32, 2) == 122 and 122 - 32 == 90, "Boerhaave: half difference 90, mean 122, 122 - 32 = 90")
# Boerhaave's rule as a degree: (n - m)/2 is below the colder part's degree m when n < 3 m
nsym, msym = sp.symbols("n m", positive=True)
check(sp.simplify(sp.solve(sp.Eq((nsym - msym) / 2, msym), nsym)[0] - 3 * msym) == 0, "(n-m)/2 < m iff n < 3m")
# Richmann Exp. IV: m = 88, n = 172: (172 - 88)/2 = 42
check(F(172 - 88, 2) == 42 and 42 < 88, "Richmann Exp. IV: Boerhaave's rule gives 42, below both parts (88, 172)")
# Mercury and water, equal volumes: fraction of the way from the water degree to the mercury degree
def toward_hg(kappa):  # kappa = capacity of the mercury volume / capacity of the water volume
    return kappa / (kappa + 1)


check(toward_hg(F(1)) == F(1, 2), "by volume (kappa = 1): 1/2")
check(toward_hg(SG) == F(13575, 14575) and close(toward_hg(SG), 0.9314, 0.0001), "by mass (kappa = sigma = 13.575): 0.9314")
check(toward_hg(F(2, 3)) == F(2, 5), "Boerhaave's 3 mercury = 2 water (kappa = 2/3): 2/5")
check(toward_hg(F(20)) == F(20, 21), "'20 ad 1' by mass: 20/21")
check(close(F(20) / SG, 1.4733, 0.0001), "Boerhaave's 20 against Fahrenheit's 13.575: ratio 1.473")
print("Hg+water, equal volumes: toward Hg by mass %.4f; by volume 0.5; Boerhaave 3:2 gives 0.4" % fr(toward_hg(SG)))
# Supercooling dates: "dies secundus, tertius & quartus Martii, (Styli V.) Anni 1721" is Old Style; in 1721 Old Style is 11 days behind New Style
check(datetime.date(1721, 3, 2) + datetime.timedelta(days=11) == datetime.date(1721, 3, 13) and datetime.date(1721, 3, 4) + datetime.timedelta(days=11) == datetime.date(1721, 3, 15), "2 to 4 March 1721 OS = 13 to 15 March 1721 NS")
# Fahrenheit's fixed points
check(96 - 0 == 96 and 32 - 0 == 32 and (96 - 32) == 64, "Fahrenheit: 0, 32, 96 (printed)")
check(F(212 - 32, 96 - 32) == F(45, 16), "boiling is 180 degrees above 32; 180/64 = 45/16 of the 32-to-96 interval")
# Fahrenheit 1724 p. 2: gravity of five liquids at 48 degrees against 'gradus ebullitione acquisiti'
check(F(8260, 10000) < 1 and F(15634, 10000) > 1, "p. 2 prints the five liquids on a base of 10000 for rain water")

# =====================================================================================
section("3. Episode 3.3: Bernoulli 1738")
s, m_, D_, d_, P_, mu = sp.symbols("s m D d P mu", positive=True)
r1 = s ** sp.Rational(2, 3)                 # first cause: natural : compressed = s^(2/3) : 1 (force ratio)
r2 = (D_ * s ** sp.Rational(1, 3) - d_) / (D_ - d_)  # second cause ratio
comb = sp.simplify((r1 * r2).subs(d_, D_ * mu))
target = sp.simplify(s ** sp.Rational(2, 3) * (s ** sp.Rational(1, 3) - mu) / (1 - mu))
check(sp.simplify(comb - target) == 0, "both causes: s^(2/3)(s^(1/3) - mu)/(1 - mu)")
check(sp.simplify(target - (s - mu * s ** sp.Rational(2, 3)) / (1 - mu)) == 0, "= (s - cbrt(m s^2))/(1 - cbrt m)")
pi_expr = sp.simplify(P_ / target)
print("pi =", pi_expr)
check(sp.limit(pi_expr, mu, 0) == P_ / s, "m = 0: pi = P/s")
# first order in mu: pi = (P/s)(1 + mu (s^(-1/3) - 1) + ...)
ser = sp.series(pi_expr * s / P_, mu, 0, 2).removeO()
check(sp.simplify(ser - (1 + mu * (s ** sp.Rational(-1, 3) - 1))) == 0, "pi s/P = 1 + mu (s^(-1/3) - 1) + O(mu^2)")
check(sp.simplify((s ** sp.Rational(-1, 3) - 1).subs(s, sp.Rational(1, 8)) - 1) == 0, "at s = 1/8 the first-order excess is mu")
# Layer 2: the pressure of a gas of one speed, isotropic: p = (1/3) n m v^2 (proved in chapter 20)
nn_, mm_, v_ = sp.symbols("n_p m_p v", positive=True)
th_, ph_ = sp.symbols("vartheta varphi", real=True)
# particles reaching the wall x = 0 with v_x > 0: momentum given per impact 2 m v_x, flux n v_x f; f = sin(theta)/(4 pi)
vx = v_ * sp.cos(th_)
pressure = sp.integrate(sp.integrate(nn_ * vx * 2 * mm_ * vx * sp.sin(th_) / (4 * sp.pi), (th_, 0, sp.pi / 2)), (ph_, 0, 2 * sp.pi))
check(sp.simplify(pressure - nn_ * mm_ * v_ ** 2 / 3) == 0, "p = n m v^2/3 for one speed, isotropic")
# P proportional to v^2 (Bernoulli p. 202, 'duplicata'): number of impacts ~ v, momentum per impact ~ v
check(sp.simplify((v_ * v_) / v_ ** 2) == 1, "impacts ~ v times intensity ~ v gives v^2")
# numbers of p. 203 to 206
check(F(523, 1000) * F(100, 76) == F(523, 760) and close(F(523, 760), 0.6882, 0.0001), "523/1000 x 100/76 = 523/760 = 0.6882, printed 2/3")
check(close(F(2, 3), 0.6667, 0.0001) and close(F(4, 6), 0.6667, 0.0001) and F(3, 6) == F(1, 2), "6 : 4 : 3: 4/6 = 2/3, 3/6 = 1/2")
check(F(523, 1000) > F(1, 2), "523/1000 is above 1/2; the printed 3 of 6 is round")
check(F(100, 76) == F(25, 19) and close(F(100, 76), 1.3158, 0.0001) and close(F(4, 3), 1.3333, 0.0001), "100/76 = 1.3158 against 4/3")
check(F(29 * 600, 28 * 500) == F(87, 70) and close(F(87, 70), 1.2429, 0.0001), "p. 206: 29 x 600/(28 x 500) = 87/70")
check(66 * 12 * 12 == 9504 and close(F(1, 9504), 0.0001052, 1e-7), "p. 209: 66 ped x 144 = 9504 lines")
check(close(F(11000) * F(7, 3), 25666.67, 0.01), "p. 223: 11000 x 7/3 = 25666.67")
# vis viva p. 229-232
def W_comp(a, x, p=2240):
    return p * a * math.log(a / (a - x)) - p * x


check(close(2 * 2240 * math.log(2), 3105.3, 0.05), "2 x 2240 ln 2 = 3105.3")
check(close(4 * 1120 * math.log(4), 6210.6, 0.05), "4 x 1120 ln 4 = 6210.6")
check(close(3 * 3105.3, 9315.9, 0.05), "9315.9 = 3 x 3105.3 (printed 9315)")
check(close(W_comp(2, 1), 865.30, 0.01), "a = 2, x = 1: 865.30 (printed 865)")
check(close(W_comp(3, 2), 2902.67, 0.01), "a = 3, x = 2: 2902.67 (printed 2898)")
check(close(W_comp(360, 359), 3942394, 1), "a = 360, x = 359: 3 942 394 (printed 3 938 000)")
check(close(W_comp(10000, 9999), 183913864.3, 0.5), "a = 10000, x = 9999: 183 913 864.3 (printed 183 913 864)")
check(abs(2898 - 2902.67) / 2902.67 < 0.0017 and abs(3938000 - 3942394) / 3942394 < 0.0012, "printed values are 0.16 % and 0.11 % low")
print("0.16 percent:", round((2902.67 - 2898) / 2902.67 * 100, 3), "; 0.11 percent:", round((3942394 - 3938000) / 3942394 * 100, 3))
check(4 * 3938000 == 15752000, "4 x 3 938 000 = 15 752 000 (printed)")
# Layer 2 of the work of compression: integral of p dV with p = p0 a/(a - y): W = p a ln(a/(a - x))
y_, a_, x_, p0_ = sp.symbols("y a x p0", positive=True)
Wanti = p0_ * a_ * sp.log(a_ / (a_ - x_))
check(sp.simplify(sp.diff(Wanti, x_) - p0_ * a_ / (a_ - x_)) == 0 and Wanti.subs(x_, 0) == 0, "work of compression: d/dx [p a ln(a/(a-x))] = p a/(a-x), zero at x = 0")
# Hales via Bernoulli
check(F(180) / F(1, 2) == 360, "Hales: 180 cubic inches of air from half a cubic inch of coal = 360 per cubic unit")
check(F(51, 158) == F(51, 158) and close(F(51, 158), 0.3228, 0.0001), "Hales Exp. LXVII: 51 gr of air in 158 gr of coal = 0.3228")
AIR_KGM3 = F("1.204")   # [assumption] air at 20 C, 101.325 kPa
IN3_M3 = F("0.0254") ** 3
GRAIN_KG = F("0.00006479891")
air_gr = F(180) * IN3_M3 * AIR_KGM3 / GRAIN_KG
check(close(air_gr, 54.8, 0.1), "180 cubic inches of air = 54.8 grains")
print("180 in3 of air = %.1f grains (Hales: 51) [assumption: 1.204 kg/m3]" % fr(air_gr))
# 25 Dec 1731 OS is 5 Jan 1732 NS
check(datetime.date(1731, 12, 25) + datetime.timedelta(days=11) == datetime.date(1732, 1, 5), "25 Dec 1731 OS = 5 Jan 1732 NS")

# =====================================================================================
section("4. Episode 3.4: Martine 1740")
h_ = F(1, 2)
q_ = F(1, 4)
tq = F(3, 4)
cool1_t = [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33]
cool1_w = [89, 85 + h_, 82, 79, 76, 73 + h_, 70 + h_, 68, 66, 64 + h_, 63, 62]
cool1_m = [89, 81 + h_, 76, 72, 68, 65, 61 + h_, 59 + h_, 58, 57, 56, 55 + h_]
cool2_t = list(range(0, 69, 4))
cool2_w = [92, 88, 85, 82, 79 + h_, 77, 75, 73, 71 + q_, 69 + h_, 68, 66 + tq, 65 + h_, 64 + h_, 63 + tq, 62 + tq, 61 + tq, 61]
cool2_m = [92, 85 + h_, 80 + h_, 76, 72 + h_, 69 + h_, 67, 64 + h_, 62 + h_, 61, 59 + h_, 58 + q_, 57, 56 + q_, 55 + q_, 54 + h_, 54, 53 + h_]
check(len(cool1_t) == len(cool1_w) == len(cool1_m) and len(cool2_t) == len(cool2_w) == len(cool2_m), "table lengths")
heat1_w = [46, 51, 57, 62, 66, 70, 73, 76, 77 + h_, 79, 80, 80 + h_, 81, 82, 84, 85, 87, 87 + h_, 88, 88 + h_, 89]
heat1_m = [46, 56, 66, 73, 78, 82, 84, 86, 86 + h_, 87, 87, 87, 87, 88, 90, 92, 93, 93, 93, 93, 93]
heat2_w = [48, 52, 57 + h_, 63, 68, 72 + h_, 77, 80, 83, 85, 87, 89, 91, 92 + h_, 93 + h_, 94]
heat2_m = [48, 58, 69, 78, 84 + h_, 89 + h_, 92 + h_, 95, 96 + h_, 97, 98, 99, 100, 100, 100, 99 + h_]


def k_fit(tt, y, air):
    """least squares through the origin of ln(excess_0/excess_t) on t"""
    xs = [float(a) for a in tt[1:]]
    ys = [math.log(float(y[0] - air) / float(yi - air)) for yi in y[1:]]
    return sum(a * b for a, b in zip(xs, ys)) / sum(a * a for a in xs)


def k_rows(tt, y, air):
    return [math.log(float(y[0] - air) / float(yi - air)) / float(ti) for ti, yi in zip(tt[1:], y[1:])]


kw1, km1 = k_fit(cool1_t, cool1_w, 52), k_fit(cool1_t, cool1_m, 52)
kw2, km2 = k_fit(cool2_t, cool2_w, 51), k_fit(cool2_t, cool2_m, 51)
print("k (per min): cooling 1 water %.4f mercury %.4f ratio %.3f; cooling 2 water %.4f mercury %.4f ratio %.3f" % (kw1, km1, km1 / kw1, kw2, km2, km2 / kw2))
check(close(kw1, 0.0395, 0.0001) and close(km1, 0.0735, 0.0001) and close(km1 / kw1, 1.86, 0.005), "cooling 1: 0.0395, 0.0735, 1.86")
check(close(kw2, 0.0213, 0.0001) and close(km2, 0.0403, 0.0001) and close(km2 / kw2, 1.89, 0.005), "cooling 2: 0.0213, 0.0403, 1.89")
# scatter of the row values (method b): min and max of k_i
for nm, rows_ in [("cool1 water", k_rows(cool1_t, cool1_w, 52)), ("cool1 Hg", k_rows(cool1_t, cool1_m, 52)),
                  ("cool2 water", k_rows(cool2_t, cool2_w, 51)), ("cool2 Hg", k_rows(cool2_t, cool2_m, 51))]:
    print("  %s: k_i from %.4f to %.4f" % (nm, min(rows_), max(rows_)))
# method (d): half of the last printed unit moves every reading; the ratio k_Hg/k_water at the two extremes
def unit_half(x):
    x = F(x)
    for u in (F(1), F(1, 2), F(1, 4)):
        if (x / u).denominator == 1:
            return u / 2
    return F(1, 16)


def ratio_extreme(tt, w, m_, air, sign):
    w2 = [w[0]] + [wi + sign * unit_half(wi) for wi in w[1:]]
    m2 = [m_[0]] + [mi - sign * unit_half(mi) for mi in m_[1:]]
    return k_fit(tt, m2, air) / k_fit(tt, w2, air)


lo1, hi1 = ratio_extreme(cool1_t, cool1_w, cool1_m, 52, +1), ratio_extreme(cool1_t, cool1_w, cool1_m, 52, -1)
lo2, hi2 = ratio_extreme(cool2_t, cool2_w, cool2_m, 51, +1), ratio_extreme(cool2_t, cool2_w, cool2_m, 51, -1)
print("ratio bounds, method (d): cooling 1 %.3f to %.3f; cooling 2 %.3f to %.3f" % (min(lo1, hi1), max(lo1, hi1), min(lo2, hi2), max(lo2, hi2)))
check(min(lo1, hi1) < 1.86 < max(lo1, hi1) and min(lo2, hi2) < 1.89 < max(lo2, hi2), "printed ratios lie inside the (d) bounds")
check([round(x, 3) for x in (min(lo1, hi1), max(lo1, hi1), min(lo2, hi2), max(lo2, hi2))] == [1.730, 2.003, 1.802, 1.989], "ratio bounds (d): 1.730 to 2.003 and 1.802 to 1.989")
_kr = [k_rows(cool1_t, cool1_w, 52), k_rows(cool1_t, cool1_m, 52), k_rows(cool2_t, cool2_w, 51), k_rows(cool2_t, cool2_m, 51)]
check([(round(min(r), 4), round(max(r), 4)) for r in _kr] == [(0.0331, 0.0405), (0.0684, 0.0760), (0.0207, 0.0257), (0.0392, 0.0432)], "row constants: 0.0331 to 0.0405; 0.0684 to 0.0760; 0.0207 to 0.0257; 0.0392 to 0.0432")
# first heating interval: rise in the first 3 and 4 minutes
rate_w1, rate_m1 = F(heat1_w[1] - heat1_w[0], 3), F(heat1_m[1] - heat1_m[0], 3)
rate_w2, rate_m2 = F(heat2_w[1] - heat2_w[0], 4), F(heat2_m[1] - heat2_m[0], 4)
check((heat1_w[1] - 46, heat1_m[1] - 46) == (5, 10) and (heat2_w[1] - 48, heat2_m[1] - 48) == (4, 10), "first intervals: 5 and 10; 4 and 10")
check(rate_w1 / rate_m1 == F(1, 2) and rate_w2 / rate_m2 == F(2, 5), "capacity of the mercury glass / water glass = 1/2 and 2/5 on equal heat received")
check(F(48) / F(7, 2) == F(96, 7) and close(F(96, 7), 13.714, 0.001), "48 oz / 3 1/2 oz = 13 5/7 (printed 13 1/2)")
check(F(1, 14) == F(1, 14) and close(F(15) / 14, 1.0714, 0.0001), "15 oz of mercury, 1/14 of the weight of water: 1.071 oz of water")
# modern comparison [assumption]: mercury 0.1395 kJ/(kg K) at 20 C; density 13.5951 g/cm3 (0 C; 13.546 at 20 C)
C_HG = F("0.1395")
RHO_HG20 = F("13.546")
kappa_modern = RHO_HG20 * C_HG / CW
print("modern capacity of a volume of mercury / of water: %.4f [assumption: 0.1395 kJ/(kg K); 13.546 g/cm3 at 20 C; 4.1855]" % fr(kappa_modern))
check(close(kappa_modern, 0.4515, 0.001), "modern kappa = 0.4515")
check(close(F(2, 3) / kappa_modern, 1.4767, 0.002), "Black's 2/3 is 1.48 times the modern 0.4515")
check(close(SG / F("30.1"), 0.4510, 0.0005), "Cavendish: 13.575/30.1 = 0.451")

# =====================================================================================
section("5. Episode 3.5: Krafft and Richmann")
# Krafft: x = (gamma a m + delta b n)/(gamma a + delta b), fitted on two pairs: gamma = 11 delta/8
g_, de_, m1, n1, x1 = sp.symbols("gamma delta m1 n1 x1")
eq1 = sp.Eq((g_ * 44 + de_ * 120) / (g_ + de_), 76)
solg = sp.solve(eq1, g_)[0]
check(sp.simplify(solg - sp.Rational(11, 8) * de_) == 0, "Krafft: gamma = 11 delta/8")
check(F(11 * 44 + 8 * 120, 19) == 76 and F(11 * 64 + 8 * F(223, 2), 19) == 84, "Krafft's formula fits both pairs exactly")
check(F(44 + 120, 2) == 82 and F(64) / 2 + F(223, 4) == F(351, 4) and F(351, 4) == F("87.75"), "plain means 82 and 87 3/4")
mean_ = lambda pairs: sum(F(w) * F(th) for w, th in pairs) / sum(F(w) for w, th in pairs)
# Krafft: method (d) on the weight ratio gamma/delta = (n - x)/(x - m), each reading moved by half of its last printed unit
def kr_bounds(n, x, m, dn, dx, dm):
    num, den = n - x, x - m
    return (num - dn - dx) / (den + dx + dm), (num + dn + dx) / (den - dx - dm), num / den


k1 = kr_bounds(F(120), F(76), F(44), F(1, 2), F(1, 2), F(1, 2))
k2 = kr_bounds(F(223, 2), F(84), F(64), F(1, 4), F(1, 2), F(1, 2))
check([round(fr(v), 3) for v in k1] == [1.303, 1.452, 1.375] and [round(fr(v), 3) for v in k2] == [1.274, 1.487, 1.375], "Krafft, method (d): 11/8 lies in 1.303 to 1.452 (pair 1) and 1.274 to 1.487 (pair 2)")
# Richmann Exp. III to VI
exps = [("III", 24, 64, 12, 178, 100, 102, F(94) + F(2, 5)), ("IV", 1, 88, 1, 172, 126, 130, F(123) + F(7, 19)),
        ("V", 1, 77, 2, 156, 126, F(129) + F(2, 3), F(123) + F(22, 27)), ("VI", 2, 70, 1, 148, 94, 96, F(90) + F(4, 5))]
for nm, a, m, b, n, obs, pr_r, pr_k in exps:
    R = mean_([(a, m), (b, n)])
    K = F(11 * a * m + 8 * b * n, 11 * a + 8 * b)
    check(R == pr_r, "Richmann Exp. %s: his formula gives %s" % (nm, pr_r))
    check(K == pr_k, "Richmann Exp. %s: Krafft gives %s" % (nm, pr_k))
    print("Exp %s observed %s; Richmann %s (obs - R = %s); Krafft %s" % (nm, obs, float(R), float(obs - R), float(K)))
check([obs - mean_([(a, m), (b, n)]) for nm, a, m, b, n, obs, p1, p2 in exps] == [-2, -4, F(-11, 3), -2], "observed minus mean: -2, -4, -3 2/3, -2")
check(F(2724, 30) == F(454, 5) and F(2724, 30) == F("90.8"), "Exp. VI Krafft: 2724/30 = 90 4/5 (the print is read 90 4/25)")
check(F(4, 25) != F(4, 5) and abs(F(4, 25) - F(4, 5)) == F(16, 25), "4/25 and 4/5 differ by 16/25")
# Richmann Tab. I and II
T1 = [(5, "68.12", "0.12", 68, "8.00", "76.00", "68.15"), (6, "86.28", "1.28", 85, "7.00", "92.00", "87.20"), (7, "98.73", "0.73", 98, "5.14", "103.14", "99.88"),
      (8, "108.73", "1.73", 107, "5.25", "112.25", "110.00"), (9, "115.75", "2.75", 113, "5.66", "118.66", "115.62"), (10, "120.42", "2.42", 118, "4.90", "122.90", "121.48"),
      (11, "124.37", "1.37", 123, "3.54", "126.54", "125.46"), (12, "128.52", "0.52", 128, "2.42", "130.42", "129.59"), (13, "132.80", "2.80", 130, "4.46", "134.46", "133.80"),
      (14, "134.34", "0.34", 134, "1.85", "135.85", "135.61")]
T2 = [(22, "49.80", "2.20", 52, "1.82", "53.82", "52.00"), (24, "61.92", "0.08", 62, "3.33", "65.33", "63.85"), (26, "70.58", "1.42", 72, "1.54", "73.54", "72.34"),
      (28, "79.42", "0.58", 80, "2.00", "82.00", "81.03"), (30, "86.52", "-1.52", 85, "3.80", "88.80", "88.00"), (32, "90.87", "0.13", 91, "1.94", "92.94", "92.25"),
      (34, "96.26", "0.74", 97, "1.12", "98.12", "97.54"), (36, "101.72", "1.28", 103, "0.39", "103.39", "102.90"), (38, "107.24", "0.76", 108, "0.74", "108.74", "108.32"),
      (40, "111.83", "-0.83", 111, "2.20", "113.20", "112.86"), (42, "114.55", "0.45", 115, "0.81", "115.81", "115.49"), (44, "118.25", "-1.25", 117, "2.41", "119.41", "119.13"),
      (46, "120.04", "-1.04", 119, "2.13", "121.13", "120.88"), (48, "121.85", "0.15", 122, "0.87", "122.87", "122.64"), (50, "124.65", "-0.65", 124, "1.60", "125.60", "125.39"),
      (52, "126.49", "-1.49", 125, "2.38", "127.38", "127.20"), (54, "127.37", "-1.37", 126, "2.22", "128.22", "128.05"), (56, "128.25", "-0.25", 128, "1.07", "129.07", "128.92"),
      (58, "130.13", "-1.63", F(257, 2), "2.37", "130.87", "130.26"), (60, "130.54", "-1.54", 129, "2.27", "131.27", "131.00")]
BOIL = 212


def run_table(T, n0, t0, add):
    prev_n, prev_t = n0, F(t0)
    res = []
    for n, c2, c3, c4, c5, c6, c7 in T:
        assert n == prev_n + add
        c6r = (prev_n * prev_t + add * BOIL) / n
        c7r = (prev_n * prev_t + add * BOIL + F(3, 2) * prev_t) / (n + F(3, 2))
        res.append((n, float(c6r), float(c6), float(c7r), float(c7), float(c6r - c4), float(c5)))
        prev_n, prev_t = n, F(c4)
    return res


R1 = run_table(T1, 4, 42, 1)
R2 = run_table(T2, 20, 38, 2)
allR = R1 + R2
max_c6 = max(abs(r[1] - r[2]) for r in allR)
max_c5 = max(abs(r[5] - r[6]) for r in allR)
print("C. VI: largest |recomputed - printed| = %.3f; C. V: %.3f" % (max_c6, max_c5))
check(max_c6 <= 0.03 + 1e-9 and max_c5 <= 0.03 + 1e-9, "C. VI and C. V agree to 0.03")
for tol in (0.02, 0.05, 0.10):
    cnt = sum(1 for r in allR if abs(r[3] - r[4]) > tol)
    print("C. VII differs from the vessel-and-thermometer assumption by more than %.2f in %d of 30 rows" % (tol, cnt))
cnt05 = sum(1 for r in allR if abs(r[3] - r[4]) > 0.05)
cnt02 = sum(1 for r in allR if abs(r[3] - r[4]) > 0.02)
cnt10 = sum(1 for r in allR if abs(r[3] - r[4]) > 0.10)
check((cnt02, cnt05, cnt10) == (25, 25, 20), "C. VII differs by more than 0.02 in 25, more than 0.05 in 25, more than 0.10 in 20 of 30 rows")
check((sum(1 for r in R1 if abs(r[3] - r[4]) > 0.05), sum(1 for r in R2 if abs(r[3] - r[4]) > 0.05)) == (5, 20), "at 0.05: 5 of 10 rows in Tab. I and 20 of 20 in Tab. II")
check(round(max_c6, 3) == 0.027, "C. VI: largest difference 0.027")
_r58 = [r for r in R2 if r[0] == 58][0]
check(close(_r58[1], 130.90, 0.005) and close(_r58[2], 130.87, 0.005), "row 58: 130.90 recomputed, 130.87 printed")
C7_COUNT_005 = cnt05
# Krafft weight 8/11 on the hot part in C. II
def krafft_f(T, n0, t0, add):
    prev_n, prev_t = n0, F(t0)
    fs = []
    for n, c2, c3, c4, c5, c6, c7 in T:
        c2v = F(c2)
        fs.append(float(prev_n * (c2v - prev_t) / (add * (BOIL - c2v))))
        prev_n, prev_t = n, F(c4)
    return fs


fs = krafft_f(T1, 4, 42, 1) + krafft_f(T2, 20, 38, 2)
print("weight of the hot part in C. II: from %.4f to %.4f (8/11 = %.4f)" % (min(fs), max(fs), 8 / 11))
check(min(fs) > 0.72 and max(fs) < 0.73, "C. II is Krafft's rule with weight 8/11 on the hot part")
check(round(min(fs), 4) == 0.7254 and round(max(fs), 4) == 0.7292, "weight of the hot part from 0.7254 to 0.7292")
check(sum(1 for r in R2 if r[0] and True) == 20 and sum(1 for r in R1 if True) == 10, "30 rows: 10 + 20")
# the number of rows where the thermometer is above C. II in Tab. II: 10 plus, 10 minus (Richmann s. 9)
plus = sum(1 for r in T2 if float(r[2]) > 0)
check(plus == 10 and len(T2) - plus == 10, "Tab. II: 10 plus and 10 minus signs")
# Richmann's cooling law
a_, b_ = F(162), F(9)
def exc(n):
    return (a_ - b_) ** n / a_ ** (n - 1)


for n, prn in [(10, 111), (20, F("71.64")), (30, F("49.15")), (42, F("34.41"))]:
    print("n = %d: excess %.4f; +20 = %.2f; +19 = %.2f; printed %s" % (n, fr(exc(n)), fr(exc(n)) + 20, fr(exc(n)) + 19, prn))
check(close(fr(exc(10)) + 20, 111.47, 0.005) and close(fr(exc(20)) + 20, 71.65, 0.005) and close(fr(exc(30)) + 20, 49.16, 0.005), "111.47, 71.65, 49.16")
check(close(fr(exc(42)) + 20, 34.69, 0.005) and close(fr(exc(42)) + 19, 33.69, 0.005), "n = 42: 34.69 (air 20) or 33.69 (air 19) against the printed 34.41")
check(abs(fr(exc(42)) + 20 - 34.41) > 0.2 and abs(fr(exc(42)) + 19 - 34.41) > 0.7, "n = 42 is not reproduced by either air value")
check(close(fr(exc(10)) + 20 - 111, 0.47, 0.005) and close(fr(exc(20)) + 20 - 71.64, 0.01, 0.005) and close(fr(exc(30)) + 20 - 49.15, 0.01, 0.005), "Exp. IX differences from the print: 0.47 (n = 10), 0.01 (n = 20), 0.01 (n = 30)")
n_, a2, b2 = sp.symbols("n a b", positive=True)
Dn = sp.Function("D")
# D_{n+1} = D_n (1 - b/a) with D_0 = a gives D_n = a (1 - b/a)^n = (a - b)^n / a^(n-1)
check(sp.simplify(a2 * (1 - b2 / a2) ** n_ - (a2 - b2) ** n_ / a2 ** (n_ - 1)) == 0, "a (1 - b/a)^n = (a-b)^n/a^(n-1)")
# Newton's law over equal moments: r = exp(-k dt) so b/a = 1 - r
check(close(1 - F(9, 162), 0.9444, 0.0001), "ratio per moment 153/162 = 17/18")
check(F(153, 162) == F(17, 18), "153/162 = 17/18")
# Richmann's two Prins thermometers etc.: no number. Krafft p. 230: 80 in the text and 85 in the table (flag)
check(85 - 80 == 5, "Krafft's second reading: text 80, table 85")
check(datetime.date(1753, 7, 26) + datetime.timedelta(days=11) == datetime.date(1753, 8, 6), "26 July 1753 OS = 6 Aug 1753 NS")
check(datetime.date(1744, 10, 19) + datetime.timedelta(days=11) == datetime.date(1744, 10, 30), "19 Oct 1744 OS (if Julian) = 30 Oct 1744 NS")

# =====================================================================================
section("6. Episode 3.6: Black 1756 and Cullen 1756")
check(F(gr(oz=1) - gr(dr=3, scr=1), gr(oz=1)) == F(7, 12) and gr(dr=3, scr=1) == 200, "1 oz -> 3 dr 1 scr = 200 gr; lost 7/12")
check(F(gr(dr=2) - gr(scr=2, g=12), gr(dr=2)) == F(17, 30) and gr(scr=2, g=12) == 52, "2 dr -> 2 scr 12 gr = 52 gr; lost 17/30")
check(F(gr(oz=3) - gr(oz=1, dr=3, g=30), gr(oz=3)) == F(25, 48) and gr(oz=1, dr=3, g=30) == 690, "3 oz -> 1 oz 3 dr 30 gr = 690 gr; lost 25/48")
check(gr(oz=3) - gr(oz=1, dr=3, g=30) == 750 and gr(dr=5) == 300 and F(300, 1440) == F(5, 24), "p. 173-174: 750 gr lost; water 5 dr = 300 gr = 5/24 of 3 oz")
check(F(750 - 300, 1440) == F(5, 16), "loss that is not water: 450 gr = 5/16 of the 3 oz")
check(gr(dr=1, g=50) == 110 and 120 - 110 == 10, "p. 176: 1 dr 50 gr = 110 gr; 10 gr short of 120")
check(1080 + 163 - 1215 == 28 and gr(oz=2, dr=2) == 1080 and gr(dr=2, scr=2, g=3) == 163 and gr(oz=2, dr=4, g=15) == 1215, "p. 177: flask 1080 + 163 - 1215 = 28 gr")
check(F(gr(scr=1, g=16), 120) == F(3, 10), "p. 178: 2 dr in acid lose 1 scr 16 gr = 36 gr = 3/10")
check(F(gr(scr=2, g=8), 120) == F(2, 5), "p. 194: chalk in acid loses 2 scr 8 gr = 48 gr = 2/5")
check(F(gr(scr=2, g=12), 120) == F(13, 30) and 120 - 52 == 68 == gr(dr=1, g=8), "p. 195: chalk in the fire loses 52 gr = 13/30; the lime weighs 1 dr 8 gr = 68 gr")
check(F(36, 120) < F(68, 120), "loss in the acid (3/10) is less than the loss in the fire (17/30)")
check(F(68 - 36, 120) == F(4, 15), "difference of the two losses of magnesia: 32 gr = 4/15")
# Modern composition [assumption]: atomic weights (IUPAC): Mg 24.305, C 12.011, O 15.999, H 1.008, Ca 40.078
MG, CC, OO, HH, CA = F("24.305"), F("12.011"), F("15.999"), F("1.008"), F("40.078")
CO2 = CC + 2 * OO
MGCO3 = MG + CC + 3 * OO
MGO = MG + OO
H2O = 2 * HH + OO
check(close(MGCO3, 84.314, 0.001) and close(CO2, 44.009, 0.001), "M(MgCO3) = 84.314, M(CO2) = 44.009")
print("MgCO3 -> MgO + CO2: loss %.2f percent" % (fr(CO2 / MGCO3) * 100))
check(close(CO2 / MGCO3, 0.5220, 0.0002), "pure MgCO3: loss 52.2 percent")
# hydromagnesite 4 MgCO3 . Mg(OH)2 . 4 H2O: 5 MgO + 4 CO2 + 5 H2O
for nH2O in (4, 5):
    Mhm = 4 * MGCO3 + (MG + 2 * (OO + HH)) + nH2O * H2O
    loss = 1 - 5 * MGO / Mhm
    print("4MgCO3.Mg(OH)2.%dH2O: M = %.2f; loss on calcination %.2f percent (CO2 %.2f percent, water %.2f percent)" % (nH2O, fr(Mhm), fr(loss) * 100, fr(4 * CO2 / Mhm) * 100, fr((nH2O + 1) * H2O / Mhm) * 100))
Mhm4 = 4 * MGCO3 + (MG + 2 * (OO + HH)) + 4 * H2O
Mhm5 = Mhm4 + H2O
loss4, loss5 = 1 - 5 * MGO / Mhm4, 1 - 5 * MGO / Mhm5
check(close(loss4, 0.5688, 0.0005) and close(loss5, 0.5848, 0.0005), "tetrahydrate 56.9 percent; pentahydrate 58.5 percent")
pts = lambda x: fr(x) * 100
check(close(pts(F(7, 12)), 58.33, 0.005) and close(pts(F(17, 30)), 56.67, 0.005) and close(pts(F(25, 48)), 52.08, 0.005), "Black's losses in the fire: 58.33, 56.67, 52.08 percent")
check(close(pts(F(25, 48) - CO2 / MGCO3), -0.11, 0.006), "25/48 minus anhydrous MgCO3: -0.11 point")
check(close(pts(F(17, 30) - loss4), -0.24, 0.006) and close(pts(F(17, 30) - loss5), -1.84, 0.006), "17/30 minus tetrahydrate: -0.24; minus pentahydrate: -1.84 points")
check(close(pts(F(7, 12) - loss5), -0.17, 0.006) and close(pts(F(7, 12) - loss4), 1.43, 0.006), "7/12 minus pentahydrate: -0.17; minus tetrahydrate: +1.43 points")
check(close(pts(F(25, 48) - loss4), -4.82, 0.006), "25/48 minus tetrahydrate: -4.82 points")
check(close(pts(loss4 - 4 * CO2 / Mhm4), 19.26, 0.006) and close(pts(4 * CO2 / Mhm4) - 30, 7.64, 0.006), "CO2 of the tetrahydrate 37.64 percent is 7.64 points above Black's 30 percent in the acid")
check(close(5 * H2O / Mhm4, 0.1926, 0.0005), "water in the tetrahydrate: 19.3 percent of the mass; Black's distillate 20.8 percent")
check(close(4 * CO2 / Mhm5, 0.3625, 0.0001) and close(6 * H2O / Mhm5, 0.2226, 0.0001), "pentahydrate: CO2 36.25 percent, water 22.26 percent")
check(close(5 * H2O / Mhm4, 0.1926, 0.0001) and close(6 * H2O / Mhm5 - 5 * H2O / Mhm4, 0.03, 0.0001), "water: 19.26 percent (tetra) and 22.26 percent (penta)")
check(close(F(300, 1440), 0.2083, 0.0001), "Black's distilled water: 300/1440 = 20.8 percent")
check(close(4 * CO2 / Mhm4, 0.3764, 0.0005), "CO2 in the tetrahydrate: 37.6 percent; Black's loss in acid 30 percent")
# chalk
CACO3 = CA + CC + 3 * OO
check(close(CO2 / CACO3, 0.4397, 0.0002), "CaCO3: CO2 is 43.97 percent")
print("CaCO3: CO2 %.2f percent; Black: 13/30 = %.2f percent in the fire, 2/5 = 40 percent in the acid" % (fr(CO2 / CACO3) * 100, fr(F(13, 30)) * 100))
check(close(F(13, 30), 0.4333, 0.0001) and close(F(13, 30) - CO2 / CACO3, -0.0064, 0.0002), "chalk in the fire: 43.3 against 43.97 percent")
# Cullen: bounds from the printed readings
check(44 - 32 >= 12 and 50 - 20 >= 30, "Cullen: 44 to below 32 is a fall of at least 12; 50 to below 20 at least 30")
check(F(87, 2) - 32 == F(23, 2) and F(99, 2) - 20 == F(59, 2), "Cullen, method (d): with each whole reading moved by 1/2 the falls are at least 11.5 and 29.5")
check(datetime.date(1755, 6, 5).strftime("%A") == "Thursday", "5 June 1755 (the footnote date) was a Thursday")

# =====================================================================================
section("7. Episode 3.7: Black on ice and capacity")
# 7a. First experiment
check(7 * 21 == 147 and 147 - 8 == 139 and 40 - 33 == 7 and 40 - 32 == 8, "7 x 21 = 147; 147 - 8 = 139; 8 degrees show")
L_ice_1 = F(139 + 140, 2)
print("Black's first experiment: 139 or 140; midpoint %.1f" % fr(L_ice_1))
# bounds by method (d): each printed whole number +/- 1/2
lo = F(13, 2) * F(41, 2) - F(17, 2)
hi = F(15, 2) * F(43, 2) - F(15, 2)
print("method (d) bounds for 7 x 21 - 8: %.2f to %.2f" % (fr(lo), fr(hi)))
check(lo == F("124.75") and hi == F("153.75"), "method (d): 124.75 to 153.75")
# 7b. Second experiment
ice_, hot_, glass_ = 119, 135, 16
check(ice_ + hot_ == 254 and hot_ + 8 == 143 and 254 + 8 == 262, "119 + 135 = 254; 135 + 8 = 143; 254 + 8 = 262")
expected = F(158 * 143, 262)
check(expected == F(11297, 131) and close(expected, 86.24, 0.005), "158 x 143/262 = 86.24 (printed 86)")
check(190 - 32 == 158 and 53 - 32 == 21, "190 - 32 = 158; 53 - 32 = 21")
lost = 86 - 21
check(lost == 65 and close(F(65 * 262, 119), 143.11, 0.005), "65 x 262/119 = 143.11 (printed 143)")
check(close(F(86) - 21, 65, 1e-9) and close(expected - 21, 65.24, 0.005), "lost 65 (with 86.24: 65.24)")
check(F((expected - 21) * 262, 119) > F(143) and close(F((expected - 21) * 262, 119), 143.63, 0.01), "with 86.24 unrounded the ice gives 143.63")
check(176 - 32 == 144, "p. 125 check: water at 176 gives 176 - 32 = 144")
# Heat conservation (Layer 2): ice m_i at 32 melts in hot water m_w at theta_w, glass equivalent g
Mi, Mw, Gw, thw, thf, Lf = sp.symbols("M_i M_w G theta_w theta_f L_f", positive=True)
eqm = sp.Eq(Mi * Lf + Mi * (thf - 32), (Mw + Gw) * (thw - thf))
Lsol = sp.solve(eqm, Lf)[0]
check(sp.simplify(Lsol - ((Mw + Gw) * (thw - thf) / Mi - (thf - 32))) == 0, "L = (M_w + G)(theta_w - theta_f)/M_i - (theta_f - 32)")
Lnum = Lsol.subs({Mi: 119, Mw: 135, Gw: 8, thw: 190, thf: 53})
check(close(float(Lnum), 143.63, 0.005) and close(float(Lnum), float((expected - 21) * 262 / 119), 1e-9), "heat balance gives 143.63 = the unrounded form of Black's 143.11 (86 rounded gives 143.11)")
print("Layer 2 balance: L = %.3f" % float(Lnum))
# 7c. Cooling-law variant. Room 47 F; water glass 33 -> 40 in the first half-hour.
kcl = 2 * math.log(2)
check(close(47 - 40, (47 - 33) / 2, 1e-12), "47 - 40 = 7 = 14/2: the excess halves in the first half-hour")
check(close(kcl, 1.3863, 0.0001), "k = 2 ln 2 = 1.386 per hour")
excess_ice = 47 - 32
t_warm = math.log(excess_ice / (47 - 40)) / kcl       # time to warm from 32 to 40 in air at 47
t_melt = 10.5 - t_warm
L_cool = kcl * excess_ice * t_melt
print("cooling-law variant: warm-up time %.4f h; melting time %.4f h; L = %.1f; product k x 15 x 10.5 = %.1f" % (t_warm, t_melt, L_cool, kcl * 15 * 10.5))
check(close(t_warm, 0.5497, 0.0005) and close(L_cool, 206.9, 0.2) and close(kcl * 15 * 10.5, 218.3, 0.2), "206.9 and 218.3")
check(close(t_warm, 0.5498, 0.00005) and close(t_melt, 9.9502, 0.00005), "warm-up 0.5498 h; melting 9.9502 h")
check(close(L_cool / 139.5, 1.483, 0.003) and close(L_cool / float(L_f_modern_F), 1.443, 0.003), "206.9/139.5 = 1.48; 206.9/143.4 = 1.44")
# time that the cooling-law model needs for L = 143: 143/(k 15) + warm-up
t_total_143 = 143 / (kcl * excess_ice) + t_warm
check(close(t_total_143 * 2, 14.8, 0.1), "with L = 143 the cooling-law model needs 14.8 half-hours, not 21")
check(close(139.5 / float(L_f_modern_F), 0.9728, 0.0005) and close(143 / float(L_f_modern_F), 0.9972, 0.0005), "Black's 139.5 and 143 against the modern 143.4: 0.973 and 0.997")
# 7d. Capacity
check(F(150 - 120, 1) == 30 and F(120 - 100) == 20 and F(120 - 100, 150 - 120) == F(2, 3), "mercury loses 30, water gains 20: ratio 2/3")
check(3 * F(2, 3) == 2, "3 measures of mercury = 2 of water")
# water 150, mercury 100, equal volumes, kappa = 2/3: mixture 130
thm_ = sp.symbols("theta_m")
kap = sp.Rational(2, 3)
solw = sp.solve(sp.Eq(1 * (150 - thm_), kap * (thm_ - 100)), thm_)[0]
check(solw == 130, "water at 150, mercury at 100: mixture 130 (printed)")
solw2 = sp.solve(sp.Eq(1 * (thm_ - 100), kap * (150 - thm_)), thm_)[0]
check(solw2 == 120, "water at 100, mercury at 150: mixture 120 (printed)")
solw3 = sp.solve(sp.Eq(2 * (thm_ - 100), 3 * kap * (150 - thm_)), thm_)[0]
check(solw3 == 125, "2 water at 100, 3 mercury at 150: mixture 125 (printed)")
# with the modern kappa
mix_modern = (100 + float(kappa_modern) * 150) / (1 + float(kappa_modern))
print("equal volumes, water 100 and mercury 150: kappa = 2/3 gives 120; modern kappa %.4f gives %.2f" % (fr(kappa_modern), mix_modern))
check(close(mix_modern, 115.55, 0.01), "with the modern capacity per volume the mixture would be 115.55, not 120")
# capacity ratio from a mixture (Robison p. 506): c_B = W (m - w)/(B (b - m))
W_, B_, w_, b_, m2_, cB = sp.symbols("W B w b m cB", positive=True)
cB_sol = sp.solve(sp.Eq(W_ * (m2_ - w_), B_ * cB * (b_ - m2_)), cB)[0]
check(sp.simplify(cB_sol - W_ * (m2_ - w_) / (B_ * (b_ - m2_))) == 0, "c_B = W(m - w)/(B(b - m))")
check(cB_sol.subs({W_: 1, B_: 1, w_: 50, b_: 150, m2_: 55}) == sp.Rational(1, 19), "gold: 5/95 = 1/19")
check(F(5, 95) == F(1, 19) and close(F(1, 19), 0.0526, 0.0001), "1/19 = 0.0526")
C_AU = F("0.129")
check(close(C_AU / CW, 0.0308, 0.0002) and close(F(1, 19) / (C_AU / CW), 1.707, 0.01), "modern gold: 0.0308; Robison's 1/19 is 1.71 times it [assumption: 0.129 kJ/(kg K)]")
# dates
check(datetime.date(1762, 4, 23).strftime("%A") == "Friday" and datetime.date(1760, 3, 28).strftime("%A") == "Friday", "23 April 1762 and 28 March 1760 were Fridays")
check(datetime.date(1799, 11, 26).strftime("%A") == "Tuesday", "26 Nov 1799 was a Tuesday")

# =====================================================================================
section("8. Episode 3.8: latent heat of steam (Black, Irvine, Watt, Cavendish)")
def L_time(T0, t1, t2):
    return F(212 - T0) * F(t2) / F(t1)


check(L_time(50, 4, 20) == 810, "Exp. 1: 162 x 20/4 = 810")
check(close(L_time(50, F(7, 2), 18), 833.14, 0.01), "Exp. 2: 162 x 18/3.5 = 833.14 (printed about 830)")
check(close(L_time(50, F(25, 4), 28), 725.76, 0.01) and close(L_time(50, F(25, 4), 29), 751.68, 0.01), "Exp. 3: 725.76 and 751.68 (printed about 750)")
mean3 = (810 + float(L_time(50, F(7, 2), 18)) + float(L_time(50, F(25, 4), 29))) / 3
mean3b = (810 + float(L_time(50, F(7, 2), 18)) + (float(L_time(50, F(25, 4), 28)) + float(L_time(50, F(25, 4), 29))) / 2 ) / 3
mean3c = (810 + 830 + 750) / 3
print("mean of Black's three results: %.2f (751.68), %.2f (mean of the two vessels), %.2f (810, 830, 750); printed 'about 810'" % (mean3, mean3b, mean3c))
check(close(mean3, 798.3, 0.1) and close(mean3c, 796.67, 0.01), "the mean of the three is 798 or 797, not 810")
check(close(mean3, 798.27, 0.005) and close(mean3b, 793.95, 0.005), "means 798.27 and 793.95")
# method (d) bounds, each printed time +/- 1/2 minute (Exp. 1)
lo1_ = F(162) * F(39, 2) / F(9, 2)
hi1_ = F(162) * F(41, 2) / F(7, 2)
print("Exp. 1 method (d): %.1f to %.1f" % (fr(lo1_), fr(hi1_)))
check(close(lo1_, 702.0, 0.01) and close(hi1_, 948.9, 0.1), "Exp. 1: 702 to 948.9")
# Layer 2: heat balance with steady rate
Rt, t1s, t2s, T0s, Tb, Ls = sp.symbols("R t1 t2 T0 T_b L_s", positive=True)
solL = sp.solve(sp.Eq(Ls * 1, Rt * t2s), Ls)[0]
rate = (Tb - T0s) / t1s
check(sp.simplify(solL.subs(Rt, rate) - (Tb - T0s) * t2s / t1s) == 0, "L = R t2 with R = (T_b - T_0)/t1")
check(sp.simplify(sp.diff(sp.log((Tb - T0s) * t2s / t1s), t2s) - 1 / t2s) == 0, "dL/L = dt2/t2 - dt1/t1 ...")
# Distillation p. 171-173
check(F(71 * 38, 3) == F(2698, 3) and close(F(71 * 38, 3), 899.33, 0.01), "71 x 38/3 = 899 1/3")
check(899 - 160 == 739, "899 - 160 = 739")
check(close(F(71 * 38, 3) - 125, 774.33, 0.01) and 212 - 87 == 125, "899 1/3 - 125 = 774 1/3; 212 - 87 = 125")
check(F(160 * 225, 80) == 450 and F(450 * 5, 3) == 750, "160 x 225/80 = 450; 450 x 5/3 = 750")
check(20 * 40 == 800 and 162 * 5 == 810, "preface: 20 x 40 = 800; 162 x 5 = 810")
check(5 * 158 == 790 and 54 + 158 == 212, "Enquiry: 54 + 158 = 212; 5 x 158 = 790")
check(F(790, 810) == F(79, 81) and close(F(790, 810), 0.9753, 0.0001), "790/810 = 0.975")
# comparison with the modern value
for nm, val in [("Black 810", 810), ("Black 726", 726), ("Black 833", 833), ("Irvin 739", 739), ("774", 774), ("750", 750), ("Watt 825", 825), ("Enquiry 790", 790), ("Cavendish 960", 960), ("Cavendish 982", 982)]:
    print("  %-14s / modern %.1f = %.3f" % (nm, fr(L_s_modern_F), val / fr(L_s_modern_F)))
check(close(810 / fr(L_s_modern_F), 0.8347, 0.0005) and close(960 / fr(L_s_modern_F), 0.9893, 0.0005), "810/970.4 = 0.835; 960/970.4 = 0.989")
check(close(F(833 - 726, 726), 0.1474, 0.0005), "range of Black's trials 726 to 833: 14.7 percent of 726")
# Cavendish p. 345-347
def sec(h, mnt, sc):
    return h * 3600 + mnt * 60 + sc


t95, t165, t195 = sec(0, 55, 2), sec(1, 9, 57), sec(1, 16, 41)
tb_, toff_ = sec(1, 20, 22), sec(1, 40, 15)
check(toff_ - tb_ == 1193 and divmod(toff_ - tb_, 60) == (19, 53), "boiling lasted 19 min 53 s = 1193 s (printed 19m53s)")
W0, Wl = F("15.696"), F("1.469")
def L_cav(rate_s_per_deg):
    return F(toff_ - tb_) / rate_s_per_deg * W0 / Wl


r_a = F(t195 - t95) / (F("196.1") - 95)
r_b = F(t195 - t165) / (F("196.1") - F("165.7"))
r_u = F(t195 - t95, 100)
print("seconds per degree: %.3f (95-195 corrected), %.3f (165-195 corrected), %.3f (95-195 uncorrected)" % (fr(r_a), fr(r_b), fr(r_u)))
check(close(r_a, 12.848, 0.001) and close(r_b, 13.289, 0.001), "12.85 and 13.29 s per degree")
check(close(L_cav(r_a), 992.1, 0.1) and close(L_cav(r_b), 959.2, 0.1) and close(L_cav(r_u), 981.3, 0.1), "992.1, 959.2, 981.3")
check(close(F(r_b - r_a) / r_a, 0.0344, 0.0005), "the two rates differ by 3.4 percent")
check(close(F(L_cav(r_a) - L_cav(r_b)) / L_cav(r_b), 0.0343, 0.0005), "L: 992.1 against 959.2: 3.4 percent")
check(abs(fr(L_cav(r_u)) - 982) < 1, "982 is reproduced (981.3) only with the uncorrected 195 reading")
times = [sec(0, 55, 2), sec(0, 56, 5), sec(0, 57, 10), sec(0, 58, 15), sec(0, 59, 18), sec(1, 0, 20), sec(1, 1, 26), sec(1, 2, 27), sec(1, 3, 30), sec(1, 4, 34), sec(1, 5, 38), sec(1, 6, 43), sec(1, 7, 48), sec(1, 8, 52), sec(1, 9, 57), sec(1, 11, 0), sec(1, 12, 8), sec(1, 13, 18), sec(1, 14, 23), sec(1, 15, 33), sec(1, 16, 41), sec(1, 17, 49), sec(1, 18, 55), sec(1, 20, 0)]
dts = [b - a for a, b in zip(times, times[1:])]
print("seconds per 5 degrees:", dts)
check(len(times) == 24 and times[0] == t95 and times[14] == t165 and times[20] == t195, "table rows for 95, 165, 195")
check(close(sum(dts[:20]) / 20 / 5, 12.99, 0.01), "mean rate 95 to 195 uncorrected: 12.99 s per degree")
check(F(1600 - 645, 1600) == F(191, 320) and close(F(191, 320), 0.5969, 0.0001), "(1600 - 645)/1600 = 0.597, the air fraction of C-F5 (the print has 955/1000)")
# modern dates and Black's days
check(datetime.date(1762, 10, 4).strftime("%A") == "Monday" and datetime.date(1764, 10, 9).strftime("%A") == "Tuesday", "4 Oct 1762 Monday; 9 Oct 1764 Tuesday")
check((datetime.date(1762, 10, 4) - datetime.date(1762, 4, 23)).days == 164, "23 April 1762 to 4 October 1762: 164 days")

# =====================================================================================
section("9. Episode 3.9: the Enquiry 1770, Wilcke, Cavendish")
check(23 * 7 == 161 and 23 * 7 - 8 == 153, "Enquiry: 23 half-hours x 7 = 161 (not printed); 161 - 8 = 153")
check(F(23, 2) == F("11.5"), "11 1/2 hours = 23 half-hours")
# Wilcke: the rule and the unit
Mw_, Ms_, cw_, U_ = sp.symbols("M_w M_s theta_w U", positive=True)
thm_w = sp.symbols("theta_mix")
sol_w = sp.solve(sp.Eq(Mw_ * (cw_ - thm_w), Ms_ * thm_w + Ms_ * U_), thm_w)[0]
check(sp.simplify(sol_w - (Mw_ * cw_ - U_ * Ms_) / (Mw_ + Ms_)) == 0, "Wilcke: (M c - U n)/(M + n) from M(c - x) = n(x + U)")
check(F(98 - 72, 2) == 13 and F(3 * 40 - 72, 4) == 12, "p. 102: (98 - 72)/2 = 13; (3 x 40 - 72)/4 = 12")
rule = lambda m, n, c: F(m * c - 72 * n, m + n)
for (mm, nn2, cc, printed) in [(3, 2, 67, F(57, 5)), (3, 2, 86, F(114, 5)), (4, 3, F(359, 4), F(143, 7)), (7, 4, 72, F(216, 11)), (F(83, 2), 32, 88, F(2696, 147))]:
    check(rule(mm, nn2, cc) == printed, "rule m=%s n=%s c=%s gives %s" % (mm, nn2, cc, printed))
print("p. 102 rows, rule:", [str(rule(3, 2, 67)), str(rule(3, 2, 86)), str(rule(4, 3, F(359, 4))), str(rule(7, 4, 72)), "%.3f" % fr(rule(F(83, 2), 32, 88))])
check(close(rule(F(83, 2), 32, 88), 18.340, 0.001) and (F(18) + F(1, 3)) != rule(F(83, 2), 32, 88), "41 1/2 : 32 at 88: 18.340 against the printed 18 1/3 = 18.333")
check(rule(1, 1, 98) == 13 and 98 * 1 - 72 * 1 == 26, "unit 72")
# Series 72/m
check([F(72, mm) for mm in range(1, 10)] == [72, 36, 24, 18, F(72, 5), 12, F(72, 7), 9, 8], "72, 36, 24, 18, 72/5, 12, 72/7, 9, 8")
check(F(100, 72) == F(25, 18) and F(25, 18) == 1 + F(7, 18), "100/72 = 1 7/18")
# p. 100 table: D = B (k + 1)
Bk = {1: F(36) + F(3, 28), 2: F(24) + F(1, 40), 3: F(18), 4: F(14) + F(3, 10), 5: F(12) + F(1, 8), 6: F(10) + F(3, 8)}
Dk = {k_: Bk[k_] * (k_ + 1) for k_ in Bk}
check(Dk[1] == F(1011, 14) and Dk[2] == F(2883, 40) and Dk[3] == 72 and Dk[4] == F(143, 2) and Dk[5] == F(291, 4) and Dk[6] == F(581, 8), "units D: 72 3/14, 72 3/40, 72, 71 1/2, 72 3/4, 72 5/8")
meanD = sum(Dk.values()) / 6
check(close(meanD, 72.194, 0.001), "mean of the six units 72.194 (printed 72 1/6 +)")
check(meanD > F(217, 3) / 1 * 0 + F(72) + F(1, 6), "the mean exceeds 72 1/6 = 72.167")
# the means of the D column per table (p. 95-98): which agree with the printed Mittel
tables = {
    1: ([F(71, 2), 37, F(141, 4), 36, 36, F(73, 2), F(73, 2)], F(36) + F(3, 28)),
    2: ([F(73, 3), F(24) + F(7, 12), F(73, 3), 24, 24, F(25) + F(1, 6), 24, F(47, 2), 23, F(47, 2)], F(24) + F(1, 40)),
    3: ([F(35, 2), F(73, 4), F(69, 4), 18, 18, F(75, 4), F(71, 4), 18, 18, F(71, 4)], F(18)),
    4: ([F(15) + F(1, 10), F(14) + F(1, 5), F(14) + F(2, 5), F(15) + F(2, 5), 14, F(13) + F(2, 5), 15, 14, F(14) + F(2, 5), F(13) + F(4, 5), F(14) + F(1, 10), F(14) + F(3, 5), F(27, 2)], F(14) + F(3, 10)),
    5: ([F(13) + F(2, 3), F(12) + F(2, 3), F(12) + F(1, 6), F(12) + F(1, 6), F(11) + F(2, 3), 12, F(11) + F(2, 3), F(11) + F(1, 6)], F(12) + F(1, 8)),
    6: ([F(13) + F(1, 14), F(11) + F(3, 14), 11, F(10) + F(2, 7), F(10) + F(2, 7), F(9) + F(4, 7), F(10) + F(2, 7), F(10) + F(5, 14), F(10) + F(1, 14)], F(10) + F(3, 8)),
}
agree = []
for k_, (vals, printed_mean) in tables.items():
    mean_val = sum(vals) / len(vals)
    print("  table %d:1: %d rows; mean of the D column %.4f; printed Mittel %.4f; difference %.4f" % (k_, len(vals), fr(mean_val), fr(printed_mean), fr(mean_val - printed_mean)))
    if abs(fr(mean_val - printed_mean)) < 0.0005:
        agree.append(k_)
check(agree == [1, 4], "the printed Mittel equals the mean of the D column only for the 1:1 and 4:1 tables")
print("tables whose printed Mittel equals the mean of the D column (to 0.0005):", agree)
TABLES_AGREE = list(agree)
# p. 98 table, as printed: k:1, A, B, C, D (rows 15:1 and 16:1 are not legible in the scan)
p98 = {8: (78, 61, F(208, 3), F(25, 3)), 9: (61, 47, F(549, 10), F(79, 10)), 10: (47, 36, F(470, 11), F(74, 11)), 11: (36, F(53, 2), 33, F(13, 2)),
       12: (F(53, 2), F(37, 2), F(24) + F(6, 13), F(5) + F(25, 26)), 13: (F(37, 2), 12, F(17) + F(1, 7), F(5) + F(1, 7)), 14: (12, F(20, 3), F(56, 5), F(68, 15))}
p98_open = []
for k_, (A, B, Cp, Dp) in p98.items():
    Ck = F(A) * k_ / (k_ + 1)
    if Ck == Cp:
        check(True, "p. 98: %d:1 C = A k/(k+1) = %s" % (k_, Cp))
    else:
        p98_open.append((k_, Cp, Ck))
    check(Cp - B == Dp, "p. 98: %d:1 D = C - B = %s as printed" % (k_, Dp))
print("p. 98 rows whose printed C is not A k/(k+1):", [(k_, str(Cp), str(Ck), round(float(Ck - Cp), 4)) for k_, Cp, Ck in p98_open])
check([k_ for k_, _, _ in p98_open] == [13] and F(37, 2) * 13 / 14 == F(481, 28), "p. 98: only the 13:1 row fails: 18 1/2 x 13/14 = 17 5/28 against the printed 17 1/7")
check(F(32 * 78 - 4 * 72, 36) == F(61) + F(1, 3), "p. 98: (32 x 78 - 4 x 72)/36 = 61 1/3 (found 61)")
check(F(56, 5) - F(20, 3) == F(68, 15), "p. 98, 14:1: 11 1/5 - 6 2/3 = 4 8/15")
check(F(78 * 8, 9) == F(208, 3) and F(208, 3) - 61 == F(25, 3), "p. 98, 8:1: 78 x 8/9 = 69 1/3; minus 61 = 8 1/3")
# Kastner: Swedish 72 against Black's values
print("Wilcke / Black: 129.6/143 = %.4f; 129.6/139.5 = %.4f; 129.6/modern 143.4 = %.4f" % (129.6 / 143, 129.6 / 139.5, 129.6 / fr(L_f_modern_F)))
check(close(F("129.6") / 143, 0.9063, 0.0001) and close(F("129.6") / F("139.5"), 0.9290, 0.0001) and close(F("129.6") / L_f_modern_F, 0.9038, 0.0005), "ratios 0.906, 0.929, 0.904")
check(close(F(130) / 143, 0.909, 0.001) and close(F(130) / 140, 0.9286, 0.001), "Wilke 130 (hearsay) against Black 140: 0.929")
# Cavendish MS: the mixing rule
def mix(mh, Th, mc, Tc):
    return (mh * Th + mc * Tc) / (mh + mc)


check(F("383.8") - F("249.8") == 134, "Exp. 1: hot water 383.8 - 249.8 = 134 oz")
check(close(mix(F(134), F("194.6"), F("249.8") + F("4.5"), F(49)), 99.25, 0.005), "Exp. 1: 99.25 (printed 99.2)")
check(close(mix(F(134), F("194.6"), F("249.8"), F(49)), 99.84, 0.01), "Exp. 1 without the pan: 99.84")
mh2 = F("387.2") - F("196.7")
check(close(mix(mh2, F("190.8"), F("196.7") + F("4.5"), F("48.3")), 117.60, 0.005), "Exp. 2: 117.60")
mh3 = F("392.9") - F("131.5")
check(close(mix(mh3, F("201.8"), F("131.5") + F("4.5"), F("47.9")), 149.13, 0.005), "Exp. 3: 149.13")
mh4 = F("394.5") - 195
check(close(mix(mh4 + F("4.5"), F("198.5"), F(195), F("45.5")), 123.73, 0.005), "Exp. 4: 123.73 (pan of 4.5 oz on the hot side)")
check(close(mix(mh4, F("198.5"), F(195) + F("4.5"), F("45.5")), 122.0, 0.005), "Exp. 4: pan on the cold side gives 122.0, not the printed 123.7")
r_c1 = troy(171, 12, 0) / troy(5, 15, 21)
r_c2 = F("120.212") / F("3.871")
r_c3 = F("125.18") / F("4.115")
check(close(r_c1, 29.618, 0.001) and close(r_c2, 31.05, 0.005) and close(r_c3, 30.42, 0.005), "29.618 (printed 29.61), 31.05, 30.42")
mean_c = (F("29.61") + F("31.05") + F("30.42")) / 3
check(close(mean_c, 30.36, 0.005) and mean_c != F("30.1"), "mean 30.36; printed 30.1")
check(close(F("171.6") / F("5.7"), 30.11, 0.005), "heating ratio 30.11")
check(close((F("23.43") + F("21.65") + F("22.82") + F("22.77")) / 4, 22.6675, 0.0001), "mean of four spirits ratios 22.667 (printed 22.7)")
check(close(F("30.1") / F("22.7"), 1.326, 0.0005), "30.1/22.7 = 1.326")
_sp = [F("23.43"), F("21.65"), F("22.82"), F("22.77")]
check(min(_sp) == F("21.65") and max(_sp) == F("23.43") and close((max(_sp) - min(_sp)) / (sum(_sp) / 4), 0.0785, 0.0005), "spirits ratios: 21.65 to 23.43, a range of 7.9 percent of the mean")
# Enquiry steam: method (d) on the whole minutes (4 and 20): L = 158 x tau2/tau1
check(close(F(158) * F(39, 2) / F(9, 2), 684.67, 0.01) and close(F(158) * F(41, 2) / F(7, 2), 925.43, 0.01), "Enquiry steam, method (d): 684.7 to 925.4 (printed 790)")
check(close(1 / F("30.1"), 0.03322, 0.00001) and close(C_HG / CW, 0.03333, 0.00002), "mercury per weight: 1/30.1 = 0.03322; modern 0.1395/4.1855 = 0.03333")
check(close(F(1) / F("30.1") / (C_HG / CW), 0.9967, 0.0005), "Cavendish 1/30.1 is 0.997 of the modern value")
check(close(F(170) / F("143.4"), 1.1855, 0.01) and close(F(150) / F("143.4"), 1.046, 0.01), "Cavendish 170 and 150 against the modern 143.4: 1.19 and 1.05")
check(close(F(170) / F(140), 1.2143, 0.001) and close(F(150) / F(130), 1.1538, 0.001), "170/140 = 1.21; 150/130 = 1.15")
check(170 - 150 == 20, "Cavendish's two values differ by 20 degrees")
print("Cavendish snow 170 and 150: ratio to modern %.3f and %.3f" % (170 / fr(L_f_modern_F), 150 / fr(L_f_modern_F)))
check(datetime.date(1783, 5, 1).strftime("%A") == "Thursday", "1 May 1783 (Cavendish 'Read May 1, 1783') was a Thursday")

# =====================================================================================
section("10. Episode 3.10: Irvine's zero, Robison's note, the letters")
# Irvine 1805 p. 106-107 (printed): capacities of ice and water 9:10; L = 140; 1400 ice-degrees = 1260 water-degrees.
k_, L_, x_i = sp.symbols("k L x", positive=True)
# Layer 2 (this book's model of Irvine's argument; constant capacities, assumption named by Robison p. 507): water has capacity 1,
# ice capacity k. Let Z be the distance in degrees from the zero to 32. Heat of water at 32 above the zero: Z; of ice at 32: k Z.
# Melting at 32 takes L (water-capacity units). So L = Z - k Z.
Zs = sp.symbols("Z", positive=True)
zsol = sp.solve(sp.Eq(L_, Zs - k_ * Zs), Zs)[0]
check(sp.simplify(zsol - L_ / (1 - k_)) == 0, "Z = L/(1 - k) degrees; the ice heat k Z = L k/(1 - k) in water-capacity units")
check(zsol.subs({L_: 140, k_: sp.Rational(9, 10)}) == 1400, "L = 140, k = 9/10 give Z = 1400 degrees below 32 (Irvine: 1400 by the capacity of ice)")
zero_water = lambda L, k: L * k / (1 - k)     # the page 107 form: 1260 in water-capacity units for Z = 1400 degrees
check([zero_water(140, F(9, 10)), zero_water(140, F(8, 9)), zero_water(140, F(7, 8)), zero_water(140, F(6, 7))] == [1260, 1120, 980, 840], "p. 122: 1260, 1120, 980, 840")
check(F(140) / (1 - F(9, 10)) == 1400 and F(1400) * F(9, 10) == 1260 and 1400 - 1260 == 140, "p. 106-107: 1400 ice-degrees x 9/10 = 1260 water-degrees; 1400 - 1260 = 140")
check(close(F(1400, 9), 155.556, 0.001) and F(1400, 9) * F(9, 10) == 140, "p. 107: 155.555 ice-degrees = 140 water-degrees (155.556 x 9/10)")
check(F(1260) / ZERO_BELOW_ICE_F == F(126000, 49167) and close(F(1260) / ZERO_BELOW_ICE_F, 2.5626, 0.0005), "1260 is 2.56 times the modern 491.67")
check(close(fr(ZERO_BELOW_ICE_F / 140), 3.5119, 0.0005), "491.67/140 = 3.512")
k_for_modern = F(ZERO_BELOW_ICE_F / 140) / (1 + F(ZERO_BELOW_ICE_F / 140))
check(close(k_for_modern, 0.7783, 0.0005), "ice/water capacity ratio that gives the modern zero with L = 140 in this model: 0.778")
check(zero_water(140, F(1, 2)) == 140, "with k = 1/2 the model gives 140 below 32")
C_ICE = F("2.09")   # [assumption] ice at -10 C, kJ/(kg K) (CRC Handbook)
check(close(C_ICE / CW, 0.4993, 0.001), "modern capacity of ice / water about 0.50 [assumption: 2.09 kJ/(kg K)]")
check(F(9, 10) > F("0.4993"), "Irvine's 9/10 is 1.80 times the modern 0.4993 [assumption]")
check(datetime.date(1780, 3, 15).strftime("%A") == "Wednesday", "15 March 1780 was a Wednesday")
check(datetime.date(1780, 3, 9).strftime("%A") == "Thursday" and datetime.date(1780, 3, 1).strftime("%A") == "Wednesday", "9 March 1780 was a Thursday; 1 March 1780 a Wednesday")
# ages from the life sheets (REPORT 8.4)
def age(born, died):
    return died.year - born.year - ((died.month, died.day) < (born.month, born.day))


check(age(datetime.date(1728, 12, 31), datetime.date(1799, 11, 26)) == 70 and age(datetime.date(1728, 1, 1), datetime.date(1799, 11, 26)) == 71,
      "'seventy-first year' (age 70) needs a birth after 26 Nov 1728; a birth before it gives age 71")
cul_b_ns = datetime.date(1710, 4, 15) + datetime.timedelta(days=11)   # OS to NS in 1710
check(cul_b_ns == datetime.date(1710, 4, 26), "Cullen born 15 April 1710 OS = 26 April 1710 NS")
cul_d = datetime.date(1790, 2, 5)
months = (cul_d.year - cul_b_ns.year) * 12 + cul_d.month - cul_b_ns.month - (cul_d.day < cul_b_ns.day)
check(divmod(months, 12) == (79, 9), "Cullen, 26 Apr 1710 NS to 5 Feb 1790: 79 years 9 months (printed 'seventy-nine years and eleven months')")
print("7 April 1803:", datetime.date(1803, 4, 7).strftime("%A"))

print("\nPASS (%d checks)" % N_CHECKS)
