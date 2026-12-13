"""Chapter 14, episode 14.3 (Paris, 1842 to 1847: the litre of air, the mercury and the thermometers): every number printed in ch14/ep143.md.
Run from ROOT:   python -X utf8 -I code/ch14/ep143_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data (read on the page images of Regnault 1847 pp. 138, 154, 157, 158, 160 to 162, 192, 237, 239, 272, 273, 326 to 328
and, where the text says OCR, from machine text), Fractions, math, SymPy. No modern constant is used: none is needed.
Sections: B the water weighings and the capacity of the balloon; C the weight of the air displaced (derivation and evaluation);
D the litre of air; E memoir 2 (nine weights; carbonic acid below one atmosphere); F the density of mercury, the ratio of weights and
the gravity factor; G the air thermometer, the glass, Dulong and Petit's table, the table of p. 239; H memoir 5 (hydrostatics, the
two-term formula, the table, the comparison with 1/5550)."""
import math
from fractions import Fraction as F
import sympy as sp

FAILS = []
N = 0
OUT = []


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def near(label, got, want, tol):
    truth(label + " (got %r, want %r)" % (got, want), abs(float(got) - float(want)) <= tol)


def pc(a, b):
    return float((F(a) / F(b) - 1) * 100)


def mean(xs):
    return sum(F(x) for x in xs) / len(xs)


# ---------------------------------------------------------------- B. the water weighings (p. 153 to 157, IMG; p. 154 on leaf 188)
ENV = F("1258.55")                 # weight of the envelope of the balloon, in air at 4,2 degrees and 757,89 mm (p. 154); the same at 6 degrees and 761,77 mm
# experiment: (apparent weight of balloon and water, room temperature, barometer, air displaced as printed, water at 0 as printed, water at 4 as printed)
EXP = {
    "I": (F("11126.05"), F("6.0"), F("761.77"), F("12.473"), F("9879.973"), F("9881.060")),
    "II": (F("11126.10"), F("6.5"), F("761.58"), F("12.476"), F("9880.026"), F("9881.113")),
    "III": (F("11126.20"), F("6.2"), F("766.80"), F("12.562"), F("9880.212"), F("9881.299")),
}
CTRL = {  # the control at 4 degrees (p. 156 to 157): apparent weight, room temperature, barometer, air displaced, water at 4 as printed
    "a": (F("11128.20"), F("7.0"), F("766.56"), F("12.535"), F("9882.185")),
    "b": (F("11128.07"), F("5.5"), F("766.04"), F("12.598"), F("9882.118")),
}
say("B. apparent weight of the water: ", {k: float(v[0] - ENV) for k, v in EXP.items()})
for k, (w, t, H, air, w0, w4) in EXP.items():
    truth("water at 0 degrees, experiment " + k + ": apparent - envelope + air displaced", w - ENV + air == w0)
    # the divisor that reproduces the printed water at 4 degrees
    truth("experiment " + k + ": 0,99989 reproduces the printed water at 4 degrees", round(float(w0 / F("0.99989")), 3) == float(w4))
    say("   ", k, "w0", float(w0), "/0,99989 =", round(float(w0 / F("0.99989")), 3), "/0,999881 =", round(float(w0 / F("0.999881")), 3), "printed", float(w4))
    truth("experiment " + k + ": 0,999881 does not reproduce it", round(float(w0 / F("0.999881")), 3) != float(w4))
    truth("experiment " + k + ": the gap between the two divisors is 0,089 g", abs(float(w0 / F("0.999881") - w4) - 0.089) < 0.0015)
for k, (w, t, H, air, w4) in CTRL.items():
    truth("control " + k + ": apparent - envelope + air displaced", w - ENV + air == w4)
M4_ctrl = (CTRL["a"][4] + CTRL["b"][4]) / 2
truth("mean of the two controls 9882,1515 (print 9882,152)", M4_ctrl == F("9882.1515"))
# the adopted capacity: the mean of experiments I and II, the third rejected (the balloon stayed only 6 h in ice)
cap_w = (EXP["I"][5] + EXP["II"][5]) / 2
truth("mean of I and II = 9881,0865 (print 9881,086)", cap_w == F("9881.0865"))
spread3 = max(e[5] for e in EXP.values()) - min(e[5] for e in EXP.values())
truth("the three values span 0,239 g", spread3 == F("0.239"))
say("   mean of I and II", float(cap_w), "span of three", float(spread3), "ppm of 9881:", float(spread3 / F(9881) * 10**6))
V_L = F("9.881086")                # capacity in litres, as printed
# the control: 9881,086 (1 + 0,0000235 x 4)
k_small = F("0.0000235")
calc = F("9881.086") * (1 + 4 * k_small)
say("   control at 4 degrees: 9881,086 x (1 + 4 x 0,0000235) =", float(calc), "(print 9882,000); direct", float(M4_ctrl), "difference direct - printed", float(M4_ctrl - F("9882.000")),
    "direct - computed", float(M4_ctrl - calc), "ppm", float((M4_ctrl - calc) / F(9882) * 10**6))
near("computed control 9882,0148", calc, "9882.0148", 5e-4)
near("direct minus computed 0,1367", M4_ctrl - calc, "0.1367", 5e-4)
near("direct minus printed 0,1515", M4_ctrl - F("9882.000"), "0.1515", 5e-4)
near("0,1515 / 9882 = 1.53e-5", (M4_ctrl - F("9882.000")) / 9882, 1.53e-5, 5e-8)
# if the divisor 0,999881 had been used the capacity would be:
cap_alt = (EXP["I"][4] / F("0.999881") + EXP["II"][4] / F("0.999881")) / 2
say("   capacity with the divisor 0,999881:", float(cap_alt) / 1000, "litres; with the printed 9,881086:", float(V_L))
near("capacity with 0,999881 is 9,881175", cap_alt / 1000, "9.881175", 2e-6)
calc_alt = cap_alt * (1 + 4 * k_small)
say("   control with the divisor 0,999881: computed", round(float(calc_alt), 4), "; direct minus computed", round(float(M4_ctrl - calc_alt), 4), "g;", round(float((M4_ctrl - calc_alt) / F(9882) * 10**6), 2), "ppm")
near("with 0,999881 the direct weighing exceeds the product by 0,0473 g (the printed divisor: 0,1367 g)", M4_ctrl - calc_alt, 0.0473, 2e-4)
truth("so the control agrees better with 0,999881 than with 0,99989", abs(M4_ctrl - calc_alt) < abs(M4_ctrl - calc))

# ---------------------------------------------------------------- C. the weight of the air displaced (p. 154)
# the model: dry air of weight W0 fills the balloon at 0 degrees and 760 mm. At t degrees and total pressure H, with vapour pressure f, the humid air is
# the dry air of the partial pressure H - f (Dalton's assumption of partial pressures) and the vapour of the pressure f, whose density against dry air at
# the same temperature and pressure is 10/16 (p. 154). The density of a gas is proportional to its pressure and to 1/(1 + alpha t).
W0, t_, H_, f_, al = sp.symbols("W0 t H f alpha", positive=True)
w_dry = W0 * (H_ - f_) / 760 / (1 + al * t_)
w_vap = W0 * sp.Rational(10, 16) * f_ / 760 / (1 + al * t_)
w_total = sp.simplify(w_dry + w_vap)
w_print = W0 / (1 + al * t_) * ((H_ - f_) + sp.Rational(10, 16) * f_) / 760
truth("SymPy: dry part + vapour part equals the printed form", sp.simplify(w_total - w_print) == 0)
truth("SymPy: the pressure factor is H - (6/16) f over 760", sp.simplify(w_total - W0 / (1 + al * t_) * (H_ - sp.Rational(6, 16) * f_) / 760) == 0)
alpha = F("0.003665")


def air_weight(t, H, f, W=F("12.778")):
    return W / (1 + alpha * t) * ((H - f) + F(10, 16) * f) / 760


f_I = F("4.90")
aI = air_weight(F(6), F("761.77"), f_I)
say("C. air displaced, experiment I, formula of p. 154:", round(float(aI), 4), "against the print 12,473; difference", round(float(aI - F("12.473")), 4))
near("the formula of p. 154 evaluates to 12,5019", aI, "12.5019", 5e-5)
truth("756,87 = 761,77 - 4,90 and 756,87 + (10/16) 4,90 = 759,9325", F("761.77") - f_I == F("756.87") and F("756.87") + F(10, 16) * f_I == F("759.9325"))
near("the weight is 0,0289 g above the print", aI - F("12.473"), "0.0289", 5e-4)
say("   ppm of the water:", float((aI - F("12.473")) / F("9879.973") * 10**6))
# effect of the slip on the capacity
w0_I_fix = F("11126.05") - ENV + aI
w4_I_fix = w0_I_fix / F("0.99989")
cap_fix = (w4_I_fix + EXP["II"][5]) / 2
say("   water at 4 degrees, experiment I, with 12,5019:", round(float(w4_I_fix), 4), "; mean with II:", round(float(cap_fix), 4), "against 9881,0865: +", round(float(cap_fix - cap_w), 4))
near("the mean moves by +0,0146 g", cap_fix - cap_w, "0.0146", 5e-4)
say("   the litre of air with this capacity:", round(float(F("12.7781") / (cap_fix / 1000)), 7), "against", round(float(F("12.7781") / V_L), 7))
# the other rows: the vapour tension implied by the printed weight (this book solves the formula for f)
rows_imp = {"I": ("6.0", "761.77", "12.473"), "II": ("6.5", "761.58", "12.476"), "III": ("6.2", "766.80", "12.562"),
            "a": ("7.0", "766.56", "12.535"), "b": ("5.5", "766.04", "12.598")}
imp = {}
for k, (t, H, air) in rows_imp.items():
    r = F(air) * 760 * (1 + alpha * F(t)) / F("12.778")          # equals H - (6/16) f
    fimp = (F(H) - r) * F(16, 6)
    imp[k] = fimp
    say("   implied vapour tension, row", k, ":", round(float(fimp), 3), "mm")
# the saturated pressure at the room temperature, by formula (D) of the memoir (constants as typed from p. 598; not re-read on the page for this episode)
def Fsat_D(t):
    a_ = 4.7384380
    alpha_ = 10 ** 0.006865036
    b_ = 10 ** (-2 + 0.1340339)
    beta_ = 10 ** (-1 + 0.9967249)
    c_ = 10 ** 0.6116485
    return 10 ** (a_ + b_ * alpha_ ** t - c_ * beta_ ** t)
near("formula (D) at 100 degrees gives 760,123 (the print has 760,00)", Fsat_D(100), 760.123, 5e-3)
near("formula (D) at 0 degrees gives 4,600", Fsat_D(0), 4.600, 5e-3)
sat6 = Fsat_D(6)
say("   saturated pressure at 6 degrees by (D):", round(sat6, 3), "; 0,7 of it:", round(0.7 * sat6, 3), "mm (the print has 4,90)")
near("0,7 of the saturated pressure at 6 degrees is 4,90 mm (to 0,01)", 0.7 * sat6, 4.90, 0.01)
fr = {k: float(imp[k]) / Fsat_D(float(rows_imp[k][0])) for k in imp}
say("   saturated pressure at the room temperature by (D):", {k: round(Fsat_D(float(rows_imp[k][0])), 3) for k in imp})
say("   implied fraction of saturation:", {k: round(v, 3) for k, v in fr.items()})
truth("row II implies a fraction between 0,65 and 0,72", 0.65 < fr["II"] < 0.72)
truth("rows a and b imply fractions between 0,63 and 0,70", 0.63 < fr["a"] < 0.70 and 0.63 < fr["b"] < 0.70)
truth("row I implies more than saturation (above 1)", fr["I"] > 1.0)
truth("row III implies saturation (between 0,98 and 1,03)", 0.98 < fr["III"] < 1.03)
for k in ("II", "a", "b"):
    t, H, air = rows_imp[k]
    air07 = air_weight(F(t), F(H), F(round(0.7 * Fsat_D(float(t)), 4)))
    say("   row", k, "with 0,7 of saturation:", round(float(air07), 4), "print", air)
    truth("row " + k + " with 0,7 of saturation agrees with the print to 0,003 g", abs(float(air07) - float(F(air))) < 0.003)

# ---------------------------------------------------------------- D. the litre of air (p. 157)
W_air = F("12.7781")
litre = W_air / V_L
say("D. litre of air: 12,7781 / 9,881086 =", round(float(litre), 7), "(print 1,293187: cut, not rounded)")
near("litre 1,2931878", litre, "1.2931878", 5e-8)
truth("the print cuts the 7th decimal", F("1.293187") < litre < F("1.293188"))
litre12778 = F("12.778") / V_L
say("   with 12,778:", round(float(litre12778), 6))
mean9 = mean(["12.7744", "12.7800", "12.7809", "12.7764", "12.7795", "12.7775", "12.7808", "12.7759", "12.7790"])
say("   mean of the nine weights of p. 138:", float(mean9), "; litre with it:", round(float(mean9 / V_L), 6))
near("mean of the nine weights 12,77827", mean9, "12.77827", 5e-6)
near("litre with the mean of the nine: 1,293205", mean9 / V_L, "1.293205", 3e-6)
BA = F("1.299541")
say("   Biot and Arago 1,299541: Regnault below by", round(pc("1.293187", BA), 3), "per cent of theirs;", round(-pc(BA, "1.293187"), 3), "per cent of his")
near("14.86: -0.489 per cent of theirs", pc("1.293187", BA), -0.489, 5e-4)
near("0,491 per cent of his", pc(BA, "1.293187"), 0.491, 5e-4)
near("the difference 0,006354", BA - F("1.293187"), "0.006354", 1e-9)
# with the divisor 0,999881 (flag): capacity 9,881175; litre 1,293176
lit_alt = W_air / (cap_alt / 1000)
say("   with the divisor 0,999881:", round(float(lit_alt), 6), "; change", round(float((lit_alt - litre) / litre * 10**6), 1), "ppm")
near("litre with 0,999881: 1,293176", lit_alt, "1.293176", 1.5e-6)
# the latitude and height correction (p. 158)
Rm = F(6366198)
cos2 = math.cos(2 * math.radians(48 + 50 / 60 + 14 / 3600))
say("   cos 2 x (48 deg 50' 14'') =", round(cos2, 5))
near("cos 2 lambda = -0,13354", cos2, -0.13354, 5e-6)
L45 = 1.293187 / (1 - 0.002837 * cos2)
near("1,293187 / (1 - 0,002837 cos 2 lambda) = 1,292697", L45, 1.292697, 5e-7)
hfac = (1 + 60 / float(Rm)) ** 2
near("(1 + 60/R)^2 = 1,00001885", hfac, 1.00001885, 1e-8)
mult = 1.292697 * hfac
divd = 1.292697 / hfac
say("   1,292697 x 1,00001885 =", round(mult, 6), "; 1,292697 / 1,00001885 =", round(divd, 6), "(print 1,292673)")
near("multiplied form 1,292721", mult, 1.292721, 5e-7)
near("divided form 1,292673 (the print's 'plus simplement')", divd, 1.292673, 5e-7)
near("the two forms differ by 3,7e-5 of the value", (mult - divd) / mult, 3.7e-5, 1e-6)

# ---------------------------------------------------------------- E. memoir 2: the nine weights and the carbonic acid below one atmosphere
w9 = ["12.7744", "12.7800", "12.7809", "12.7764", "12.7795", "12.7775", "12.7808", "12.7759", "12.7790"]
sp9 = max(F(x) for x in w9) - min(F(x) for x in w9)
say("E. the nine weights: spread", float(sp9), "; 12,7781 / 0,0065 =", float(F("12.7781") / sp9), "(print: 1/2000 environ)")
truth("spread 0,0065", sp9 == F("0.0065"))
near("1/1966", F("12.7781") / sp9, 1965.9, 0.1)
near("the print's 1/2000 is 1.7 per cent from 1/1966", pc(2000, F("12.7781") / sp9), 1.7, 0.1)
# carbonic acid at 0 degrees below one atmosphere (p. 148, IMG): weight at 760 mm 19,5396 g
Wc = F("19.5396")
t1 = Wc * F("374.13") / 760
t1_print = Wc * F("375.84") / 760
t2 = Wc * F("224.17") / 760
say("   CO2 at 374,13 mm: Mariotte", round(float(t1), 4), "(print 9,6628); with 375,84 mm:", round(float(t1_print), 4), "; observed 9,5845; deficit against the computed", round(pc("9.5845", t1), 2), "per cent")
near("19,5396 x 374,13 / 760 = 9,6189", t1, "9.6189", 5e-5)
near("19,5396 x 375,84 / 760 = 9,6628", t1_print, "9.6628", 5e-5)
near("19,5396 x 224,17 / 760 = 5,7634", t2, "5.7634", 5e-5)
near("deficit 0,36 per cent against 9,6189", pc("9.5845", t1), -0.36, 0.005)
near("deficit 0,81 per cent against 9,6628", pc("9.5845", F("9.6628")), -0.81, 0.005)
near("second test: 0,50 per cent", pc("5.7345", t2), -0.50, 0.005)
near("CO2 at 100 degrees: 14,2717 x 338,39 / 760 = 6,3545", F("14.2717") * F("338.39") / 760, "6.3545", 5e-5)
near("density of CO2 at 0 degrees falls 0,50 per cent from 760 to 224,17 mm", pc("1.52145", "1.52910"), -0.50, 0.005)

# ---------------------------------------------------------------- F. mercury (pp. 158 to 162)
# sample: (mercury in vacuum, water at 4 degrees, density as printed)
HG = {"I": (F("3156.894"), F("232.193"), F("13.59599")), "II": (F("2946.642"), F("216.732"), F("13.59578")), "III": (F("2858.531"), F("210.2467"), F("13.59602"))}
say("F. mercury: quotient mercury in vacuum / water at 4 degrees")
for k, (m, w, d) in HG.items():
    q = m / w
    say("   ", k, round(float(q), 5), "print", float(d), "difference in units of 1e-5:", round(float((q - d) * 10**5), 2))
truth("sample I: quotient 13,59599", round(float(HG["I"][0] / HG["I"][1]), 5) == 13.59599)
truth("sample II: quotient 13,59579 (print 13,59578)", round(float(HG["II"][0] / HG["II"][1]), 5) == 13.59579)
truth("sample III: quotient 13,59608 (print 13,59602)", round(float(HG["III"][0] / HG["III"][1]), 5) == 13.59608)
dm = mean([v[2] for v in HG.values()])
truth("mean of the three printed densities 13,59593", dm == F("13.59593"))
span_hg = max(v[2] for v in HG.values()) - min(v[2] for v in HG.values())
say("   span", float(span_hg), "; in ppm of the mean", round(float(span_hg / dm * 10**6), 2))
truth("span 0,00024", span_hg == F("0.00024"))
near("17,65 ppm (1,8e-5)", span_hg / dm * 10**6, 17.65, 0.01)
near("14.87: 0.054 per cent above Biot and Arago's 13,588597", pc(dm, "13.588597"), 0.054, 5e-4)
near("difference 0,007333", dm - F("13.588597"), "0.007333", 1e-9)
ratio_P = F("13595.93") / F("1.293187")
say("   ratio of the weights of mercury and air at Paris:", round(float(ratio_P), 3), "(print 10513,5)")
near("13595,93 / 1,293187 = 10513,507", ratio_P, 10513.507, 5e-4)
ratio_45 = F("10517.3") / F("10513.5")
say("   10517,3 / 10513,5 =", round(float(ratio_45), 6))
near("the print's two ratios differ by the factor 1,000361", ratio_45, 1.000361, 5e-7)
# the gravity factor: g(lat, h) = g45 (1 - 0,002837 cos 2 lat) (R/(R+h))^2  (the formula of p. 158); the column of 760 mm of mercury exerts a pressure proportional to g,
# so the mass of the air in a given volume at "760 mm" is proportional to g; the mass of mercury in that volume is not.
g_ratio = (1 - 0.002837 * cos2) * (float(Rm) / (float(Rm) + 60)) ** 2          # g(Paris) / g(45 degrees, sea level)
say("   g(Paris, 60 m) / g(45 degrees, sea level) =", round(g_ratio, 6))
near("the factor 1,000360", g_ratio, 1.000360, 5e-7)
near("10513,507 x g(Paris)/g(45, sea level) = 10517,29 (print 10517,3)", float(ratio_P) * g_ratio, 10517.29, 0.01)
near("1,293187 / g ratio = 1,292722 (the multiplied form again)", 1.293187 / g_ratio, 1.292722, 1e-6)
x, g_p, g_45 = sp.symbols("x g_p g_45", positive=True)
# symbolic: mass of air proportional to g, mass of mercury independent of g: ratio Hg/air at place A over place B equals g_B / g_A
mA = g_p
mB = g_45
truth("SymPy: ratio (Hg/air) at 45 degrees over that at Paris = g_Paris / g_45", sp.simplify((1 / mB) / (1 / mA) - g_p / g_45) == 0)

# ---------------------------------------------------------------- G. thermometers
# G1. the reduction of a constant-volume air thermometer with a glass bulb (this book's reconstruction): 1 + alpha T = r (1 + k_T)
r_s, kT_s, T_s = sp.symbols("r k_T T", positive=True)
al_s = sp.symbols("alpha_V", positive=True)
sol = sp.solve(sp.Eq(1 + al_s * T_s, r_s * (1 + kT_s)), T_s)[0]
truth("SymPy: T = (r (1 + k_T) - 1) / alpha", sp.simplify(sol - (r_s * (1 + kT_s) - 1) / al_s) == 0)
# the pressure ratio r is what a manometer reads; with the volume of the bulb V0 (1 + k T) the gas, brought back by Mariotte to V0, has the pressure r (1 + k T).
glass = {"crystal": {100: F("0.002284"), 200: F("0.004616"), 300: F("0.006994")},
         "glass no. 5": {100: F("0.0027609"), 200: F("0.0058171"), 300: F("0.0091686")}}
al_V = F("0.003665")
say("G. glass correction of the air thermometer (this book's reduction): reading without the glass minus T")
corr = {}
for gname, tab in glass.items():
    for Tv, kv in tab.items():
        r = (1 + al_V * Tv) / (1 + kv)                  # pressure ratio that a thermometer at the true temperature Tv would give
        T_without = (r - 1) / al_V                      # the temperature read if the glass were taken as not expanding
        corr[(gname, Tv)] = float(Tv - T_without)
        say("   ", gname, "T =", Tv, ": r =", round(float(r), 5), "; T without glass", round(float(T_without), 3), "; correction", round(float(Tv - T_without), 3))
near("crystal at 300: correction 3,97", corr[("crystal", 300)], 3.97, 0.01)
near("glass no. 5 at 300: correction 5,20", corr[("glass no. 5", 300)], 5.20, 0.01)
near("the two glasses differ by 1,23 at 300", corr[("glass no. 5", 300)] - corr[("crystal", 300)], 1.23, 0.01)
near("the ratio of the expansion of the gas to that of crystal at 100 degrees: 0,003665 / 0,0000228 = 160.7 (print: cent soixante)", float(al_V / F("0.0000228")), 160.7, 0.1)
near("0,003665 / 0,0000230 = 159.3", float(al_V / F("0.0000230")), 159.3, 0.1)
# G2. (14.90): the reading is inversely proportional to alpha at a fixed ratio
T1_, T2_, a1_, a2_ = sp.symbols("T1 T2 a1 a2", positive=True)
truth("SymPy: a1 T1 = a2 T2 gives T2 = T1 a1 / a2", sp.simplify(sp.solve(sp.Eq(a1_ * T1_, a2_ * T2_), T2_)[0] - T1_ * a1_ / a2_) == 0)
# G3. Dulong and Petit's table (p. 192, IMG): mercury t, volume of the air, air thermometer as printed
DP = [(-36, "0.8650", "-36"), (0, "1.0000", "0"), (100, "1.3750", "100.00"), (150, "1.5576", "148.70"), (200, "1.7389", "197.05"),
      (250, "1.9189", "245.05"), (300, "2.0976", "292.70"), (360, "2.3125", "350.00")]
a_old = F("0.00375")
say("   Dulong and Petit: t, V, printed T, (V - 1)/0,00375, T x 0,00375, T with 0,003665")
for t, V, Tp in DP:
    V = F(V)
    Tp = F(Tp)
    t_old_from_V = (V - 1) / a_old
    ar = a_old * Tp                                   # V - 1 before the rounding of the volume to four decimals
    T_new = ar / al_V
    say("   ", t, float(V), float(Tp), round(float(t_old_from_V), 3), round(float(ar), 6), round(float(T_new), 3))
    truth("row %d: the printed T is (V - 1)/0,00375 to 0,01" % t, abs(float(t_old_from_V - Tp)) <= 0.0101)
    truth("row %d: the printed V is 1 + 0,00375 T to 0,00005" % t, abs(float(V - 1 - ar)) <= 0.00005)
R_dp = a_old * F("292.70")
truth("0,00375 x 292,70 = 1,097625 (the volume minus 1; the volume is 2,097625)", R_dp == F("1.097625"))
T_c = R_dp / al_V
near("14.91: 299,488", T_c, 299.488, 5e-4)
near("from the printed 2,0976: 299,482", F("1.0976") / al_V, 299.482, 5e-4)
near("the factor 1,02319", a_old / al_V, 1.02319, 5e-6)
near("0,00375 is 2.32 per cent above 0,003665", pc(a_old, al_V), 2.32, 0.005)
near("the volume at 100 degrees with the real coefficient would be 1,3665 (not 1,3750)", 1 + 100 * al_V, 1.3665, 1e-12)
near("row 100 recomputed: 102,32", a_old * 100 / al_V, 102.319, 5e-4)
for nom, want in ((100, 102.32), (200, 204.64), (300, 306.96)):
    near("rescaling of p. 272 to 273: %d" % nom, nom * float(a_old / al_V), want, 6e-3)
say("   rescaling of memoir 5: 100, 200, 300 become", [round(n * float(a_old / al_V), 3) for n in (100, 200, 300)], "(print 102,3; 204,6; 306,9)")
near("print 306,9 against 306,96: 0,06 degree", 306.96 - 306.9, 0.06, 1e-9)
# G4. the mercury thermometers at 300 degrees (p. 239, IMG): rows T -> t for crystal and glass no. 5
CR = {280: "284.48", 290: "295.10", 300: "305.72", 310: "316.45", 320: "327.25", 330: "338.22"}
G5 = {280: "280.52", 290: "290.80", 300: "301.08", 310: "311.45", 320: "321.80", 330: "332.40"}


def inv_interp(tab, t):
    ks = sorted(tab)
    for a, b in zip(ks, ks[1:]):
        ta, tb = F(tab[a]), F(tab[b])
        if ta <= t <= tb:
            return a + (b - a) * (t - ta) / (tb - ta)
    raise ValueError


Tcr = inv_interp(CR, F(300))
Tg5 = inv_interp(G5, F(300))
say("   mercury at 300: air degrees, crystal", round(float(Tcr), 3), "glass no. 5", round(float(Tg5), 3))
near("14.92: crystal 294,61", Tcr, 294.614, 5e-4)
near("glass no. 5: 298,95", Tg5, 298.949, 5e-4)
near("300 - 294,61 = 5,39", 300 - 294.61, 5.39, 1e-9)
near("300 - 298,95 = 1,05", 300 - 298.95, 1.05, 1e-9)
near("300 - 292,70 = 7,30", 300 - 292.70, 7.30, 1e-9)
near("corrected D and P 0,51 below 300", 300 - float(T_c), 0.512, 5e-4)
near("corrected D and P is 0,54 above glass no. 5", float(T_c) - 298.95, 0.54, 0.002)
# sensitivity of the interpolation: three-point (quadratic) through 280, 290, 300 of the crystal table, solved by bisection
def lag3(tab, T):
    xs = [280, 290, 300]
    ys = [float(F(tab[x])) for x in xs]
    s = 0.0
    for i in range(3):
        li = 1.0
        for j in range(3):
            if i != j:
                li *= (T - xs[j]) / (xs[i] - xs[j])
        s += ys[i] * li
    return s


def solve_q(tab, target):
    lo, hi = 285.0, 300.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if lag3(tab, mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


qcr = solve_q(CR, 300.0)
say("   quadratic interpolation (280, 290, 300) for crystal:", round(qcr, 3), "; difference from the linear", round(qcr - float(Tcr), 3))
truth("the quadratic and the linear interpolation differ by less than 0,05 degree", abs(qcr - float(Tcr)) < 0.05)
# G5. the four glasses (p. 239)
FOUR = {200: ("201.25", "199.70", "200.80", "200.50"), 250: ("253.00", "250.05", "251.85", "251.44")}
sp200 = F("201.25") - F("199.70")
sp250 = max(F(x) for x in FOUR[250]) - min(F(x) for x in FOUR[250])
sp350 = F("360.50") - F("354.00")
say("   spread of the mercury thermometers at air 200, 250, 350:", float(sp200), float(sp250), float(sp350))
truth("1,55 and 2,95 and 6,50", sp200 == F("1.55") and sp250 == F("2.95") and sp350 == F("6.50"))
# the same crystal against the gas scale in memoir 4 p. 208 (series 2, last row): t - T = +8,23 at T = 325,30 (air and hydrogen mean)
t_208 = F("333.53")
Tc_ = F("325.30")
truth("p. 208: 325,30 + 8,23 = 333,53", Tc_ + F("8.23") == t_208)
tab_325 = F("327.25") + (F("325.30") - 320) / 10 * (F("338.22") - F("327.25"))
say("   crystal at air 325,3 by the table of p. 239 (linear):", round(float(tab_325), 3), "; p. 208:", float(t_208), "; difference", round(float(t_208 - tab_325), 3))
near("difference 0,47", t_208 - tab_325, 0.47, 0.01)
# air and hydrogen thermometers (p. 208, series 2): printed pairs
AH = [("141.75", "141.79"), ("185.66", "185.63"), ("209.45", "209.51"), ("228.87", "228.88"), ("277.42", "277.40"), ("325.40", "325.21")]
dAH = [abs(float(F(a) - F(b))) for a, b in AH]
say("   air and hydrogen:", [round(d, 2) for d in dAH], "; largest in per cent of 325,3:", round(0.19 / 325.30 * 100, 3))
truth("air against hydrogen: 0,04, 0,03, 0,06, 0,01, 0,02, 0,19", [round(d, 2) for d in dAH] == [0.04, 0.03, 0.06, 0.01, 0.02, 0.19])
near("0,19 is 0,058 per cent of 325,3", 0.19 / 325.30 * 100, 0.058, 0.001)
near("p. 239: Rudberg-reading 14.93: 0,00375 x 292,70 / 0,003646 = 301,049", R_dp / F("0.003646"), 301.049, 5e-4)
near("that is 1,05 above 300", float(R_dp / F("0.003646")) - 300, 1.05, 0.005)

# ---------------------------------------------------------------- H. memoir 5
# H1. hydrostatics of two communicating columns
rho0, rhoT, h0, hT, gg = sp.symbols("rho0 rho_T h0 h_T g", positive=True)
delta_s = sp.symbols("delta", positive=True)
eq = sp.Eq(rho0 * gg * h0, rhoT * gg * hT)
truth("SymPy: rho0 h0 = rho_T h_T gives h_T/h0 = rho0/rho_T", sp.simplify(sp.solve(eq, hT)[0] / h0 - rho0 / rhoT) == 0)
truth("SymPy: with rho_T = rho0 / (1 + delta), h_T/h0 = 1 + delta", sp.simplify((rho0 / (rho0 / (1 + delta_s))) - (1 + delta_s)) == 0)
lam = sp.symbols("lambda")
truth("SymPy: (1 + lam)^3 - 1 = 3 lam + 3 lam^2 + lam^3", sp.expand((1 + lam) ** 3 - 1 - (3 * lam + 3 * lam ** 2 + lam ** 3)) == 0)
# H2. the two-term formula from two points
d150, d300 = F("0.027419"), F("0.055973")
c_fit = (d300 - 2 * d150) / 45000
b_fit = (d150 - 22500 * c_fit) / 150
bb, cc, d1, d3 = sp.symbols("b c d150 d300")
sol2 = sp.solve([sp.Eq(150 * bb + 22500 * cc, d1), sp.Eq(300 * bb + 90000 * cc, d3)], [bb, cc])
truth("SymPy: c = (d300 - 2 d150)/45000", sp.simplify(sol2[cc] - (d3 - 2 * d1) / 45000) == 0)
truth("SymPy: b = (d150 - 22500 c)/150 with the c above", sp.simplify(sol2[bb] - (d1 - 22500 * (d3 - 2 * d1) / 45000) / 150) == 0)
say("H. b, c from the two points:", float(b_fit), float(c_fit))
near("c from the two points 2,52222e-8", c_fit, 2.52222e-8, 5e-13)
near("b from the two points 1,79010e-4", b_fit, 1.79010e-4, 5e-9)
b_p = 10 ** (-4 + 0.2528690)
c_p = 10 ** (-8 + 0.4019441)
say("   from the printed logarithms:", b_p, c_p)
near("b from the logarithms 1,790066e-4", b_p, 1.790066e-4, 5e-10)
near("c from the logarithms 2,523156e-8", c_p, 2.523156e-8, 5e-14)
near("relative difference in b 1,9e-5", abs(b_p - float(b_fit)) / float(b_fit), 1.9e-5, 1e-6)
near("relative difference in c 3,7e-4", abs(c_p - float(c_fit)) / float(c_fit), 3.7e-4, 1e-5)
near("the logarithms reproduce delta(150) = 0,027419", b_p * 150 + c_p * 150 ** 2, 0.027419, 5e-7)
near("and delta(300) = 0,055973", b_p * 300 + c_p * 300 ** 2, 0.055973, 5e-7)
# H3. the printed table (p. 328): T, delta, mean coefficient, real coefficient, theta, theta - T
TAB = [(10, "0.001792", "0.00017925", "0.00017950", "9.872"), (50, "0.009013", "0.00018027", "0.00018152", "49.650"),
       (100, "0.018153", "0.00018153", "0.00018305", "100"), (150, "0.027419", "0.00018279", "0.00018657", "151.044"),
       (200, "0.036811", "0.00018405", "0.00018909", "202.782"), (250, "0.046329", "0.00018531", "0.00019161", "255.214"),
       (300, "0.055973", "0.00018658", "0.00019413", "308.340"), (350, "0.065743", "0.00018784", "0.00019666", "362.160")]
d100 = F("0.018153")
say("   table of p. 328: T, delta by the logarithms, printed; theta by 100 delta / delta100; real coefficient b + 2 c T")
for T, dl, mc, rc, th in TAB:
    dcalc = b_p * T + c_p * T * T
    thcalc = float(100 * F(dl) / d100)
    rcalc = b_p + 2 * c_p * T
    say("   ", T, round(dcalc, 6), dl, "| theta", round(thcalc, 3), th, "| real", round(rcalc, 8), rc)
    truth("delta at %d degrees to 1e-6" % T, abs(dcalc - float(dl)) <= 1.01e-6)
    truth("theta at %d degrees to 0,002" % T, abs(thcalc - float(th)) <= 0.002)
    truth("mean coefficient at %d degrees" % T, abs(dcalc / T - float(mc)) <= 1.2e-8)
    if T != 100:
        truth("real coefficient at %d degrees to 1e-8" % T, abs(rcalc - float(rc)) <= 2.5e-8)
near("at 100 degrees the formula gives 0,00018405; the print has 0,00018305", b_p + 200 * c_p, 0.00018405, 5e-9)
near("1/5509: 100/0,018153", 100 / 0.018153, 5508.7, 0.1)
near("14.89: 5550 against 5509 is 0.74 per cent", pc(5550, 5509), 0.74, 0.005)
near("mean coefficient rises 4,8 per cent from 10 to 350 degrees", pc("0.00018784", "0.00017925"), 4.79, 0.01)
near("real coefficient rises 9,8 per cent", pc("0.00019666", "0.00017905"), 9.84, 0.01)
near("a thermometer by the dilatation of mercury would read 362,16 at 350", float(100 * F("0.065743") / d100), 362.16, 0.005)
# H4. the rescaled Dulong and Petit coefficients (p. 272 to 273) and the comparison with the formula
fac = float(a_old / al_V)
say("   Dulong and Petit's mean coefficients 1/5550, 1/5425, 1/5300 divided by", round(fac, 5), "give 1/", [round(5550 * fac, 1), round(5425 * fac, 1), round(5300 * fac, 1)], "(print 1/5677, 1/5550, 1/5423)")
near("1/5550 becomes 1/5679", 5550 * fac, 5679, 0.8)
near("1/5425 becomes 1/5551", 5425 * fac, 5551, 0.8)
near("1/5300 becomes 1/5423", 5300 * fac, 5423, 0.8)
for T_, pr in ((102.3, 1 / 5677), (204.6, 1 / 5550), (306.9, 1 / 5423)):
    fm = (b_p * T_ + c_p * T_ * T_) / T_
    say("   at", T_, ": formula mean coefficient", round(fm, 8), "; Dulong and Petit rescaled", round(pr, 8), "; per cent", round((pr / fm - 1) * 100, 2))
near("at 102,3 the rescaled value is 2,99 per cent below the formula", ((1 / 5677) / ((b_p * 102.3 + c_p * 102.3 ** 2) / 102.3) - 1) * 100, -2.99, 0.02)
near("at 204,6: 2,17 per cent below", ((1 / 5550) / ((b_p * 204.6 + c_p * 204.6 ** 2) / 204.6) - 1) * 100, -2.17, 0.02)
near("at 306,9: 1,26 per cent below", ((1 / 5423) / ((b_p * 306.9 + c_p * 306.9 ** 2) / 306.9) - 1) * 100, -1.26, 0.02)
near("Lavoisier and Laplace 0,018110 against 0,018153: 0,24 per cent below", pc("0.018110", d100), -0.24, 0.005)
# H5. the sensitivity of delta(100) to a displacement of the origin of the columns by 1,25 mm on a column of about 1 m (p. 323 to 325, OCR; the fraction is not legible)
near("1,25 mm on 1000 mm is 1/800", 1000 / 1.25, 800, 1e-9)
near("1/800 of 0,018153 is 2,27e-5, 0,125 per cent", 0.018153 / 800, 2.27e-5, 5e-8)

# ---------------------------------------------------------------- I. added checks used in the text
say("I. added checks")
near("1847 - 1806 = 41 years", 1847 - 1806, 41, 0)
r_div = F("13595.93") / F("1.292673")
r_mul = F("13595.93") / F("1.292721")
say("   13595,93 / 1,292721 =", round(float(r_mul), 3), "; 13595,93 / 1,292673 =", round(float(r_div), 3), "; print 10517,3")
near("the multiplied form gives 10517,29 (print 10517,3)", r_mul, 10517.29, 0.01)
near("the divided form gives 10517,68, 0,38 above the print", r_div, 10517.68, 0.01)
say("   weight of mercury in vacuum minus apparent, samples I, II, III:", [float(a - b) for a, b in ((F("3156.894"), F("3156.613")), (F("2946.642"), F("2946.380")), (F("2858.531"), F("2858.273")))])
truth("reductions to vacuum 0,281, 0,262, 0,258 g", [F("3156.894") - F("3156.613"), F("2946.642") - F("2946.380"), F("2858.531") - F("2858.273")] == [F("0.281"), F("0.262"), F("0.258")])
near("0,281 / 3156,613 = 8,9e-5", F("0.281") / F("3156.613"), 8.9e-5, 1e-6)
# series 1 of the hydrogen table, row 5 (p. 208): p/(P - p)
P1 = F("327.940")
d_rows = [("5.125", "0.015876"), ("6.439", "0.020031"), ("7.313", "0.022799"), ("9.229", "0.028961"), ("11.519", "0.039407"), ("14.744", "0.047062")]
say("   p/(P - p), series 1 of p. 208:", [round(float(F(pp) / (P1 - F(pp))), 6) for pp, _ in d_rows])
near("row 5: 0,036404 against the printed 0,039407 (a slip of one digit: 3 for 6)", F("11.519") / (P1 - F("11.519")), 0.036404, 5e-7)
truth("the other rows agree with the print to 1,5e-5 (rows 3 and 6: 9e-6 and 1,4e-5)", all(abs(float(F(pp) / (P1 - F(pp))) - float(F(dd))) < 1.5e-5 for i, (pp, dd) in enumerate(d_rows) if i != 4))
P2 = F("327.920")
near("series 2, last row: 16,585 / (327,920 - 16,585) = 0,053271 (print 0,053276)", F("16.585") / (P2 - F("16.585")), 0.053271, 5e-7)
# memoir 5: the printed group means of p. 301
GM = {"75.18": ("0.013673", "0.013700", "0.013700", "0.013674", "0.013687"), "90.22": ("0.016270", "0.016396", "0.016396", "0.016383", "0.016361"),
      "100.52": ("0.018293", "0.018259", "0.018272", "0.018244", "0.018267"), "132.15": ("0.024159", "0.024108", "0.024210", "0.024136", "0.024119", "0.024146"),
      "68.31": ("0.012496", "0.012363", "0.012316", "0.012297", "0.012368")}
say("   p. 301, series I and II: group, mean of the printed values, printed mean, formula, printed minus formula (units of 1e-6), per cent")
for Tg, vals in GM.items():
    vs = [F(v) for v in vals[:-1]]
    mv = sum(vs) / len(vs)
    pm = F(vals[-1])
    fm = b_p * float(Tg) + c_p * float(Tg) ** 2
    say("   ", Tg, round(float(mv), 6), float(pm), round(fm, 6), round((float(pm) - fm) * 1e6, 1), round((float(pm) / fm - 1) * 100, 2))
    truth("group " + Tg + ": the printed mean is the mean of the printed values to 1e-6", abs(float(mv - pm)) <= 1.01e-6)
    truth("group " + Tg + ": printed mean above the formula", float(pm) > fm)
near("75,18: +87e-6 and +0,64 per cent", (0.013687 - (b_p * 75.18 + c_p * 75.18 ** 2)) * 1e6, 87, 1.5)
near("90,22: +0,03 per cent", (0.016361 / (b_p * 90.22 + c_p * 90.22 ** 2) - 1) * 100, 0.03, 0.01)
near("100,52: +0,10 per cent", (0.018267 / (b_p * 100.52 + c_p * 100.52 ** 2) - 1) * 100, 0.10, 0.01)
near("132,15: +0,21 per cent", (0.024146 / (b_p * 132.15 + c_p * 132.15 ** 2) - 1) * 100, 0.21, 0.01)
near("68,31: +0,18 per cent", (0.012368 / (b_p * 68.31 + c_p * 68.31 ** 2) - 1) * 100, 0.18, 0.01)
# the curvature test (p. 322, OCR): the three 100-degree steps of the table of p. 328
XB, BD, DF = F("0.018153"), F("0.036811") - F("0.018153"), F("0.055973") - F("0.036811")
say("   curvature: steps of 100 degrees", float(XB), float(BD), float(DF), "; differences", float(BD - XB), float(DF - BD))
truth("XB, BD, DF = 0,018153; 0,018658; 0,019162; differences 0,000505 and 0,000504", (BD, DF) == (F("0.018658"), F("0.019162")) and (BD - XB, DF - BD) == (F("0.000505"), F("0.000504")))
near("second difference by the formula: 2 c 100^2 = 0,000505", 2 * c_p * 100 ** 2, 0.000505, 2e-6)
# the origin of the columns (p. 301 gives H = 1557,26 mm in the first row; the channel has the radius 1,25 mm)
near("1557,26 / 1,25 = 1246 (print: 1/1200 environ, OCR)", 1557.26 / 1.25, 1245.8, 0.1)
near("1/1246 of 0,018153 is 1,46e-5, 0,080 per cent", 0.018153 / 1245.8, 1.457e-5, 1e-7)
near("the crystal coefficient of p. 237 at 100 degrees is 3,1 per cent below the 0,0000235 of memoir 3", pc("0.0000228", "0.0000235"), -2.98, 0.02)
near("0,0000235 is 3,07 per cent above 0,0000228", pc("0.0000235", "0.0000228"), 3.07, 0.01)
near("glass no. 5, mean coefficient 0,00002761 against crystal 0,0000228 at 100: ratio 1,21", 2.761 / 2.28, 1.211, 0.001)

# the water of the mercury table (p. 160 to 161, IMG): water in vacuum at 0 degrees, and the same water at 4 degrees as printed
WW = [("232.168", "232.193"), ("216.7096", "216.732"), ("210.2236", "210.2467")]
say("   water of the mercury table: /0,99989, /0,999881, printed")
for w0_, w4_ in WW:
    d1 = F(w0_) / F("0.99989")
    d2 = F(w0_) / F("0.999881")
    say("   ", w0_, round(float(d1), 4), round(float(d2), 4), w4_)
    truth("water " + w0_ + ": the printed water at 4 degrees follows 0,99989 (to 0,0015) and not 0,999881", abs(float(d1 - F(w4_))) < 0.0015 and abs(float(d2 - F(w4_))) > 0.0015)
near("the weight of the nine weighings: 0,0065 / 12,7781 = 509 parts per million", F("0.0065") / F("12.7781") * 10**6, 508.7, 0.1)
near("litre with the mean of nine rounded to 12,77827: 1,293205, +13,3 ppm above 1,2931878", (F("12.77827") / V_L - litre) / litre * 10**6, 13.3, 0.1)
near("with the unrounded mean 12,778267: +13,0 ppm", (mean9 / V_L - litre) / litre * 10**6, 13.0, 0.1)
near("0,00024 / 13,59593 = 17,7 parts per million (1,8e-5)", span_hg / dm * 10**6, 17.65, 0.01)
near("the capacity span of three weighings: 0,239 / 9881 = 24,2 ppm", spread3 / F(9881) * 10**6, 24.19, 0.01)

near("0,003665 / 0,0000233 = 157,3", float(al_V / F("0.0000233")), 157.3, 0.05)
near("0,003665 / 0,0000227 = 161,5", float(al_V / F("0.0000227")), 161.5, 0.05)
near("glass term at 300: 3,979 / 300 = 1,33 per cent; 5,205 / 300 = 1,73 per cent", 3.979 / 300 * 100, 1.33, 0.005)
near("5,205 / 300 = 1,73 per cent", 5.205 / 300 * 100, 1.73, 0.006)
near("every degree of 0,00375 is 1,02319; 100 degrees: 2,32; 300 degrees: 6,96", 300 * (float(a_old / al_V) - 1), 6.96, 0.005)
near("100 degrees: 2,32", 100 * (float(a_old / al_V) - 1), 2.32, 0.005)
near("299,488 - 294,614 = 4,87", float(T_c) - 294.614, 4.87, 0.005)
near("301,049 - 299,488 = 1,56", float(R_dp / F("0.003646") - T_c), 1.56, 0.005)
near("1,55 / 0,19 = 8,2", 1.55 / 0.19, 8.16, 0.01)
near("1,0976 / 0,00375 = 292,69", F("1.0976") / a_old, 292.69, 0.005)

near("0,027419 / 0,02740 - 1 = 0,069 per cent", pc("0.027419", "0.02740"), 0.069, 0.001)
near("0,055973 / 0,05590 - 1 = 0,131 per cent", pc("0.055973", "0.05590"), 0.131, 0.001)
for Tn in (0, 90, 100, 110, 350):
    say("   real coefficient b + 2 c T by the logarithms at", Tn, ":", round(b_p + 2 * c_p * Tn, 8))
near("b + 2 c T at 90 degrees: 0,00018355", b_p + 180 * c_p, 0.00018355, 5e-9)
near("at 110 degrees: 0,00018456", b_p + 220 * c_p, 0.00018456, 5e-9)
near("at 0 degrees: 0,00017901", b_p, 0.00017901, 5e-9)
near("the print at 100 (0,00018305) is 1,0e-6 below the formula", (b_p + 200 * c_p) - 0.00018305, 1.0e-6, 1e-8)
near("1,0e-6 is 0,55 per cent of 0,00018405 (0,5)", 1.0e-6 / 0.00018405 * 100, 0.54, 0.02)
near("the printed 0,00018305 on the same curve would be 0,0000010 below: 1/5509 and 1/5550 denominators checks 100/0,018153 = 5508,7", 100 / 0.018153, 5508.7, 0.1)

for line in OUT:
    print(line)
print("checks:", N)
assert not FAILS, FAILS
print("PASS")
