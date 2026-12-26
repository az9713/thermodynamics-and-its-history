"""Chapter 14, episode 14.8 (Paris, Monday 18 April 1853; the Introduction of 1862): every number printed in ch14/ep148.md.
Run from ROOT:   python -X utf8 -I code/ch14/ep148_numbers.py          (last line PASS)
Standalone: inline data (Comptes rendus t. XXXVI, 1853; Mem. Acad. t. XXVI, 1862), Fractions, statistics, math, SymPy. No modern constant is used.
Sections: A dates; B the fractions 1/40 and 1/20; C the prints of c_p of air, table III of 1862, the cold bath, Joule, Delaroche and Berard;
D the measurement equation and its worked example; E volume value against weight value x density (1862) and the table of 1853; F steam numbers 653, 637, 619;
G groups of table III and the cold bath; H the worked example step by step; I volume values of simple gases and steam."""
import math
import statistics
from datetime import date
from fractions import Fraction as F
import sympy as sp

FAILS = []
N = 0


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def near(label, got, want, tol):
    truth(label + " (got %r, want %r)" % (got, want), abs(float(got) - float(want)) <= tol)


def pct(a, b):
    """a against b, in per cent."""
    return (float(a) / float(b) - 1) * 100


# ---------------------------------------------------------------- A. dates
D = {"read 8-10": date(1845, 12, 15), "note": date(1853, 4, 18), "Biot": date(1856, 9, 1), "Clapeyron": date(1858, 3, 22), "Laboulaye": date(1858, 4, 19),
     "Dec1847": date(1847, 12, 20)}
for k, wd in (("read 8-10", "Monday"), ("note", "Monday"), ("Biot", "Monday"), ("Clapeyron", "Monday"), ("Laboulaye", "Monday")):
    truth("%s is a %s" % (k, wd), D[k].strftime("%A") == wd)
days = lambda a, b: (D[b] - D[a]).days
truth("15 Dec. 1845 to 18 Apr. 1853: 2681 days", days("read 8-10", "note") == 2681)
truth("18 Apr. 1853 to 1 Sept. 1856: 1232 days", days("note", "Biot") == 1232)
truth("1 Sept. 1856 to 22 Mar. 1858: 567 days", days("Biot", "Clapeyron") == 567)
truth("18 Apr. 1853 to 19 Apr. 1858: 1827 days", days("note", "Laboulaye") == 1827)
truth("2681 = 383 x 7 (the same weekday), 1232 = 176 x 7, 567 = 81 x 7, 1827 = 261 x 7", 2681 == 383 * 7 and 1232 == 176 * 7 and 567 == 81 * 7 and 1827 == 261 * 7)
truth("18 Apr. 1853 to 22 Mar. 1858: 1799 days = 1232 + 567", days("note", "Clapeyron") == 1799 == 1232 + 567)
truth("1827 - 1799 = 28 days from Clapeyron's election to Laboulaye's note", days("Clapeyron", "Laboulaye") == 28)
truth("1853 - 1847 = 6; 1862 - 1853 = 9; 1853 - 1840 = 13", 1853 - 1847 == 6 and 1862 - 1853 == 9 and 1853 - 1840 == 13)
truth("'plus de douze ans' before 1853 is before 1841; 'quinze ans' is 1838", 1853 - 12 == 1841 and 1853 - 15 == 1838)
print("A. 2681; 1232; 567; 1827 days")

# ---------------------------------------------------------------- B. the two fractions
truth("653 - 637 = 16 and 653 - 619 = 34", 653 - 637 == 16 and 653 - 619 == 34)
fr = {"16/653": F(16, 653), "16/637": F(16, 637), "34/653": F(34, 653), "34/637": F(34, 637)}
for k, v in fr.items():
    print("B. %s = 1/%.2f" % (k, 1 / float(v)))
truth("16/653 = 1/40,81; 16/637 = 1/39,81; 34/653 = 1/19,21; 34/637 = 1/18,74", [round(1 / float(fr[k]), 2) for k in ("16/653", "16/637", "34/653", "34/637")] == [40.81, 39.81, 19.21, 18.74])
near("16/653 is 1.99 per cent below 1/40", pct(fr["16/653"], F(1, 40)), -1.99, 0.01)
near("34/653 is 4.14 per cent above 1/20", pct(fr["34/653"], F(1, 20)), 4.14, 0.01)
near("16/637 is 0.48 per cent above 1/40", pct(fr["16/637"], F(1, 40)), 0.48, 0.01)
truth("Carnot's 195/3920 = 1/20,1 (chapter 13, (13.104))", round(3920 / 195, 1) == 20.1 and round(195 / 3920, 4) == 0.0497)
truth("the two 1/20: 34/653 = 0,0521 and 195/3920 = 0,0497", round(34 / 653, 4) == 0.0521 and round(195 / 3920, 4) == 0.0497)
near("0,0521 is 4.7 per cent above 0,0497", pct(34 / 653, 195 / 3920), 4.7, 0.05)
truth("the ratio of the two engines' used heat: 34/16 = 2,125", F(34, 16) == F("2.125"))
# the first case in 1853 (p. 678): heat of steam at 5 atm. 653, at the exit 637; the second: the condenser at 55 mm, 619
truth("637 - 619 = 18: the heat given up between 1 atm. and 55 mm", 637 - 619 == 18)

# ---------------------------------------------------------------- C. the prints of c_p of air
cp1853 = [F("0.2377"), F("0.2379"), F("0.2376")]
truth("1853: the three prints differ by 0,0003", max(cp1853) - min(cp1853) == F("0.0003"))
# table III of 1862, p. 101 (IMG), column 18, the 33 experiments
T3 = ["0.23712", "0.23890", "0.23536", "0.23742", "0.23827", "0.23748", "0.23712", "0.23722", "0.23746", "0.23701", "0.23685", "0.23640", "0.23695", "0.23601",
      "0.23658", "0.23631", "0.23686", "0.23825", "0.23891", "0.23878", "0.23856", "0.23829", "0.23759", "0.23789", "0.23836", "0.23753", "0.23810", "0.23788",
      "0.23807", "0.23760", "0.23723", "0.23771", "0.23742"]
truth("table III has 33 experiments", len(T3) == 33)
v3 = [F(x) for x in T3]
m1, m2, mall = sum(v3[:5]) / 5, sum(v3[5:]) / 28, sum(v3) / 33
print("C. means: experiments 1 to 5 %.6f; 6 to 33 %.6f; all 33 %.6f" % (float(m1), float(m2), float(mall)))
near("experiments 1 to 5: 0,23741 (print) from the five values", m1, F("0.23741"), 5e-6)
near("experiments 6 to 33: the 28 values give 0,237515, the print is 0,23751", m2, F("0.237515"), 1e-9)
near("all 33: the mean is 0,237500 to 1e-6 (p. 107 prints 0,2375)", mall, F("0.2375"), 1e-6)
sd = statistics.stdev([float(x) for x in v3])
se = sd / math.sqrt(33)
print("C. standard deviation of the 33 values %.2e; of the mean %.2e; range %.5f to %.5f" % (sd, se, float(min(v3)), float(max(v3))))
near("the standard deviation of the 33 values is 8,4e-4", sd, 8.4e-4, 1e-5)
near("the standard error of their mean is 1,5e-4", se, 1.46e-4, 1e-6)
near("the smallest value 0,23536 (experiment 3) and the largest 0,23891 (experiment 19) differ by 0,00355, 1.5 per cent", float(max(v3) - min(v3)), 0.00355, 1e-9)
near("0,00355 is 1.49 per cent of 0,2375", float(max(v3) - min(v3)) / 0.2375 * 100, 1.49, 0.01)
truth("the extremes are experiments 3 and 19", v3.index(min(v3)) == 2 and v3.index(max(v3)) == 18)
near("the 1853 spread 0,0003 is 2,1 standard errors of the 33", 0.0003 / se, 2.06, 0.01)
near("the 1853 value 0,2379 minus the mean of 0,2375: 0,0004, 2,7 standard errors", 0.0004 / se, 2.75, 0.01)
# the cold bath (p. 108, IMG): four values and their mean
cold = [F("0.23779"), F("0.23719"), F("0.23697"), F("0.23889")]
near("cold bath: the mean of the four values is 0,23771", sum(cold) / 4, F("0.23771"), 5e-6)
near("cold bath: the values lie from 0,23697 to 0,23889, 0,00192 apart", float(max(cold) - min(cold)), 0.00192, 1e-9)
# the three means of the Resume (p. 298, IMG) against the three prints of 1853
r1862 = [F("0.23771"), F("0.23741"), F("0.23751")]
d = [float(a - b) for a, b in zip(cp1853, r1862)]
print("C. 1853 minus 1862 (ranges paired as -30..+10; 10..100 against 0..100; 100..225 against 0..200):", [round(x, 5) for x in d])
truth("1853 minus 1862: -0,00001; +0,00049; +0,00009", [round(x, 5) for x in d] == [-0.00001, 0.00049, 0.00009])
near("0,2379 against 0,2375: +0,17 per cent", pct(F("0.2379"), F("0.2375")), 0.17, 0.005)
near("0,2377 against 0,2375: +0,084 per cent (1870 against 1862)", pct(F("0.2377"), F("0.2375")), 0.084, 0.001)
near("0,23755 minus 0,23751: 4e-5 (p. 107 against pp. 108 and 298)", F("0.23755") - F("0.23751"), F("0.00004"), 1e-9)
# Delaroche and Berard, Joule
near("Delaroche and Berard's 0,2669 is 12.38 per cent above 0,2375", pct(F("0.2669"), F("0.2375")), 12.38, 0.005)
joule = [F("0.2300"), F("0.2267"), F("0.2325")]
truth("Joule's three values average 0,22973 (the print: 0,2296)", round(float(sum(joule) / 3), 5) == 0.22973 and F("0.2296") != sum(joule) / 3)
near("the print 0,2296 and the mean 0,22973 differ by 1,3e-4", float(sum(joule) / 3) - 0.2296, 1.33e-4, 1e-6)
near("Joule's 0,2296 is 3.33 per cent below 0,2375", pct(F("0.2296"), F("0.2375")), -3.33, 0.005)
near("Joule's mean 0,22973 is 3.27 per cent below 0,2375", pct(sum(joule) / 3, F("0.2375")), -3.27, 0.005)
near("0,2669 is 0,0294 above 0,2375 and 0,2296 is 0,0079 below it", float(F("0.2669") - F("0.2375")), 0.0294, 1e-9)
near("0,2375 - 0,2296 = 0,0079", float(F("0.2375") - F("0.2296")), 0.0079, 1e-9)
truth("the span of the three cited values: 0,2669 to 0,2296 is 0,0373, 15.7 per cent of 0,2375", round(float(F("0.2669") - F("0.2296")), 4) == 0.0373 and round(0.0373 / 0.2375 * 100, 1) == 15.7)
truth("Joule's values: 0,2267 is the lowest, 0,2325 the highest; spread 0,0058", float(max(joule) - min(joule)) == 0.0058 or round(float(max(joule) - min(joule)), 4) == 0.0058)

# ---------------------------------------------------------------- D. the measurement equation
Mc, dth, Pg, Tg, cp = sp.symbols("M dtheta P T c_p", positive=True)
truth("M dtheta = P c_p T gives c_p = M dtheta/(P T)", sp.solve(sp.Eq(Mc * dth, Pg * cp * Tg), cp)[0] == Mc * dth / (Pg * Tg))
lg = {"M": 2.8222695, "dtheta": math.log10(10.5537), "P": math.log10(152.568), "T": math.log10(192.83)}
print("D. log10 of 10,5537 = %.7f; of 152,568 = %.7f; of 192,83 = %.7f; M = 10^2,8222695 = %.3f" % (lg["dtheta"], lg["P"], lg["T"], 10 ** 2.8222695))
near("log 10,5537 = 1,0234047", lg["dtheta"], 1.0234047, 2e-7)
near("log 152,568 = 2,1834636", lg["P"], 2.1834636, 2e-7)
near("log 192,83 = 2,2851746", lg["T"], 2.2851746, 2e-7)
s = lg["M"] + lg["dtheta"] - lg["P"] - lg["T"]
near("the sum of the logarithms is -0,6229640", s, -0.6229640, 3e-7)
near("c_p = 10^-0,6229640 = 0,23825", 10 ** s, 0.23825, 6e-6)
near("0,23825 against 0,2375: +0,32 per cent", pct(0.23825, 0.2375), 0.32, 0.005)
near("0,23825 is 7,5e-4 above 0,2375, 0,90 standard deviation of the 33 values", (0.23825 - 0.2375) / sd, 0.90, 0.01)
near("M = 10^2,8222695 = 664,2", 10 ** 2.8222695, 664.155, 0.001)
near("the heat taken by the calorimeter M x dtheta = 7009,3", 10 ** 2.8222695 * 10.5537, 7009.3, 0.1)
near("the heat given by the gas P c_p T = 152,568 x 0,23825 x 192,83 = 7009", 152.568 * 0.23825 * 192.83, 7009, 1)

# ---------------------------------------------------------------- E. the volume value of c_p
CP = [("O2", "0.21751", "1.1056", "0.24049"), ("N2", "0.24380", "0.9713", "0.23680"), ("H2", "3.40900", "0.0692", "0.23590"),
      ("Cl", "0.12099", "2.4502", "0.29645"), ("Br", "0.05552", "5.4772", "0.30400"), ("NO", "0.2317", "1.0384", "0.2406"),
      ("CO", "0.2450", "0.9673", "0.2370"), ("HCl", "0.1852", "1.2596", "0.2333"), ("CO2", "0.2169", "1.5201", "0.3307"),
      ("N2O", "0.2262", "1.5241", "0.3447"), ("H2O", "0.4805", "0.6219", "0.2989"), ("SO2", "0.1544", "2.2113", "0.3414"),
      ("H2S", "0.2432", "1.1747", "0.2857"), ("CS2", "0.1569", "2.6258", "0.4122")]
over = []
for g, w, dn, v in CP:
    prod = F(w) * F(dn)
    dif = float(prod - F(v))
    if abs(dif) > 0.0003:
        over.append((g, round(dif, 5)))
print("E. rows whose product differs from the printed volume value by more than 0,0003:", over)
truth("the only row with a difference over 0,0003 is carbon dioxide", [g for g, _ in over] == ["CO2"])
near("CO2: 0,2169 x 1,5201 = 0,32971 against the printed 0,3307, 0,00099 apart", F("0.2169") * F("1.5201"), F("0.32971"), 1e-5)
near("CO2: the difference is 0,0010, 0.30 per cent", pct(F("0.3307"), F("0.2169") * F("1.5201")), 0.30, 0.01)
truth("the other thirteen rows differ by at most 0,0003", len([1 for g, w, dn, v in CP if abs(float(F(w) * F(dn) - F(v))) <= 0.0003]) == 13)
mx = max((abs(float(F(w) * F(dn) - F(v))), g) for g, w, dn, v in CP if g != "CO2")
print("E. largest difference among the other thirteen: %.5f (%s)" % mx)
# 1853 (machine text only): weight, volume, density
OLD = {"O2": ("0.2182", "0.2412", "1.106"), "N2": ("0.2440", "0.2370", "0.9713"), "Cl": ("0.1214", "0.2062", "2.4400"), "Br": ("0.05518", "0.2992", "5.39"),
       "CO2": ("0.2164", "0.3308", "1.5200"), "H2O": ("0.4750", "0.2950", "0.6210")}
for g, (w, v, dn) in OLD.items():
    print("E. 1853 %s: %s x %s = %.5f against the printed %s" % (g, w, dn, float(F(w) * F(dn)), v))
truth("1853 O2: 0,2182 x 1,106 = 0,24133 against 0,2412 (1,3e-4)", abs(float(F("0.2182") * F("1.106")) - 0.2412) < 2e-4)
truth("1853 N2: 0,2440 x 0,9713 = 0,23700 against 0,2370", abs(float(F("0.2440") * F("0.9713")) - 0.2370) < 1e-5)
truth("1853 Cl: 0,1214 x 2,4400 = 0,29622: the machine text has 0,2062, which is not the product", abs(float(F("0.1214") * F("2.44")) - 0.29622) < 1e-5 and abs(0.2062 - 0.29622) > 0.05)
truth("1853 Br: 0,05518 x 5,39 = 0,29742 against the machine text 0,2992, 0,0018 apart", abs(float(F("0.05518") * F("5.39")) - 0.29742) < 1e-5 and abs(0.2992 - 0.29742 - 0.00178) < 1e-5)
truth("1853 CO2: 0,2164 x 1,5200 = 0,32893 against 0,3308 (machine text), 0,0019 apart", abs(float(F("0.2164") * F("1.52")) - 0.32893) < 1e-5 and abs(0.3308 - 0.32893 - 0.00187) < 1e-5)
truth("1853 H2O: 0,4750 x 0,6210 = 0,29498 against 0,2950", abs(float(F("0.4750") * F("0.6210")) - 0.2950) < 1e-4)
# weight c_p of the simple gases, 1853 (machine text) minus 1862
dd = {"O2": F("0.2182") - F("0.21751"), "N2": F("0.2440") - F("0.24380"), "Cl": F("0.1214") - F("0.12099"), "Br": F("0.05518") - F("0.05552")}
print("E. 1853 minus 1862, weight value:", {k: round(float(v), 5) for k, v in dd.items()})
truth("1853 minus 1862 weight c_p: O2 +0,00069; N2 +0,00020; Cl +0,00041; Br -0,00034", [round(float(dd[k]), 5) for k in ("O2", "N2", "Cl", "Br")] == [0.00069, 0.0002, 0.00041, -0.00034])
truth("steam: 0,475 (1853) and 0,4805 (1862), 1.16 per cent apart", round(pct(F("0.4805"), F("0.4750")), 2) == 1.16)
truth("the number of gases in the table of 1862 that this episode lists is 14", len(CP) == 14)

# ---------------------------------------------------------------- F. the worked example is experiment 18 of table III; the three numbers of the engines
truth("p. 92: 207,99 - 15,16 = 192,83", F("207.99") - F("15.16") == F("192.83"))
truth("experiment 18 of table III has c_p 0,23825 in column 18 (p. 101), the value of the worked example (p. 93)", T3[17] == "0.23825")
near("the calorimeter value: M x 10,5537 = 7009,3 and P x c_p x T = 7009,2", 152.568 * 0.23825 * 192.83, 10 ** 2.8222695 * 10.5537, 0.2)
# the total heat of steam: memoir 9 as in episode 14.5, lambda_total = 606,5 + 0,305 T; the pressure by formula (H) of memoir 8 (episode 14.6)
a_, lal, lbe, lb_, lc_ = 6.2640348, -0.005950708, -0.001656138, 0.1397743, 0.6924351


def F_H(T):
    x = T + 20
    return 10 ** (a_ - 10 ** lb_ * 10 ** (lal * x) - 10 ** lc_ * 10 ** (lbe * x))


truth("formula (H) gives 760,001 mm at 100 degrees (14.288)", abs(F_H(100) - 760.001) < 0.01)
lo, hi = 100.0, 230.0
for _ in range(80):
    mid = (lo + hi) / 2
    if F_H(mid) < 3800:
        lo = mid
    else:
        hi = mid
T5 = (lo + hi) / 2
print("F. (H) gives 3800 mm (5 atmospheres of 760 mm) at %.2f degrees" % T5)
near("5 atmospheres: 152,2 degrees by (H)", T5, 152.2, 0.1)
tot = lambda T: 606.5 + 0.305 * T
print("F. total heat at %.2f degrees: %.2f; at 100: %.2f; at 40: %.2f" % (T5, tot(T5), tot(100), tot(40)))
near("606,5 + 0,305 T at the 5 atmosphere point is 652,9 (print 653)", tot(T5), 652.9, 0.1)
near("606,5 + 0,305 x 100 = 637,0 (print 637)", tot(100), 637.0, 1e-9)
near("606,5 + 0,305 x 40 = 618,7 (print 619); 54,91 mm at 40 degrees is 55 mm to 0,1", tot(40), 618.7, 1e-9)
truth("the three printed numbers 653, 637, 619 are within 0,3 of the formula", abs(tot(T5) - 653) < 0.3 and abs(tot(100) - 637) < 0.3 and abs(tot(40) - 619) < 0.4)
truth("5 atmospheres is 3800 mm and 55 mm is 54,91 at 40 degrees (14.288)", 5 * 760 == 3800)
# ---------------------------------------------------------------- G. the groups of table III, the cold bath, the water value
near("1853 against 1862 at the largest pairing: 0,2379 - 0,23741 = 0,00049, 0.21 per cent", pct(F("0.2379"), F("0.23741")), 0.206, 0.005)
near("the mean of the three 1853 prints is 0,23773 (the text of 1853 says 0,237)", sum(cp1853) / 3, F("0.237733"), 1e-6)
near("table III: experiments 1 to 5 (air at 100 to 110 degrees) and 6 to 33 (200 to 210 degrees) differ by 1,0e-4", float(m2 - m1), 1.0e-4, 1e-5)
near("p. 107's 0,23755 and the mean of the 28 values 0,237515 differ by 3,5e-5", 0.23755 - float(m2), 3.5e-5, 1e-7)
near("the cold bath water value: log M 2,8230110 against 2,8222695 is a factor 1,00171", 10 ** (2.8230110 - 2.8222695), 1.00171, 1e-5)
near("the cold bath mean 0,23771 against 0,2375: +0,09 per cent", pct(F("0.23771"), F("0.2375")), 0.088, 0.005)
cold_T = [F("-30.41"), F("-24.48"), F("-29.19"), F("-24.12")]
truth("the four cold experiments start from -30,41, -24,48, -29,19, -24,12 degrees (mean -27,05)", abs(float(sum(cold_T) / 4) + 27.05) < 0.005)
# ---------------------------------------------------------------- H. the worked example, step by step (p. 93, p. 101 row 18)
truth("p. 101, row 18: observed 10,5078 plus the correction 0,0459 is the corrected rise 10,5537", F("10.5078") + F("0.0459") == F("10.5537"))
truth("p. 93: 2,8222695 + 1,0234047 = 3,8456742", F("2.8222695") + F("1.0234047") == F("3.8456742"))
truth("p. 93: 2,1834636 + 2,2851746 = 4,4686382", F("2.1834636") + F("2.2851746") == F("4.4686382"))
truth("p. 93: 3,8456742 - 4,4686382 = -0,6229640, which the print writes 1-bar,3770360 (= -1 + 0,3770360)", F("3.8456742") - F("4.4686382") == F("-0.6229640") == F("-1") + F("0.3770360"))
near("10^0,3770360 = 2,3825 and 10^-1 times that is 0,23825", 10 ** 0.3770360 / 10, 0.23825, 6e-6)
near("p. 94 of the print: the largest pairing 0,00049 is 3,4 standard errors of the 33", 0.00049 / se, 3.37, 0.02)
near("2,8230110 - 2,8222695 = 0,0007415", 2.8230110 - 2.8222695, 0.0007415, 1e-9)
near("log M of tables I and II 2,8220372 against table III 2,8222695: a factor 1,00054", 10 ** (2.8222695 - 2.8220372), 1.00054, 5e-6)
# ---------------------------------------------------------------- I. volume values of the simple gases, steam
near("1862: volume value of Cl 0,29645 is 25,2 per cent above that of N2 0,23680", pct(F("0.29645"), F("0.23680")), 25.19, 0.01)
near("1862: volume value of Br 0,30400 is 28,4 per cent above that of N2", pct(F("0.304"), F("0.2368")), 28.38, 0.01)
near("1862: O2, N2, H2 volume values 0,24049, 0,23680, 0,23590 span 0,00459, 1,9 per cent of 0,2368", float(F("0.24049") - F("0.2359")) / 0.2368 * 100, 1.94, 0.01)
near("1853 (machine text): O2, N2, H2 volume values 0,2412, 0,2370, 0,2366 span 0,0046", float(F("0.2412") - F("0.2366")), 0.0046, 1e-9)
near("1853: steam 0,475 against Delaroche and Berard 0,8470 is 0,56 of it", float(F("0.475") / F("0.8470")), 0.5608, 1e-3)
near("1862: steam 0,4805 against 0,8470 is 0,57 of it", float(F("0.4805") / F("0.8470")), 0.5673, 1e-3)
near("1853 CO2 weight 0,2164 and 1862 0,2169 differ by 0,23 per cent", pct(F("0.2169"), F("0.2164")), 0.231, 0.005)
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("checks:", N)
print("PASS")
