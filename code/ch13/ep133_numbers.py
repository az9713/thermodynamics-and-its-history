"""Episode 13.3 (Paris, 1824: the numbers; Cornwall). Every number printed in ch13/ep133.md comes from this script.
Run from the book root:  python -X utf8 -I code/ch13/ep133_numbers.py      (prints PASS at the end)
Sections: A leaves and pages; B the footnote of pp. 73 to 79 (SymPy) and the "raisonnement simple" of p. 70;
C the four heats of p. 71, in the print's model and in the first-law model; D the five numbers; E the three ratios of the print;
F Watt's table, 3920, 195, the engine of Chaillot, 10 horses, 56 and 30 million; G the modern comparison.
Modern values: NIST SP 811, Appendix B.8 (foot, kgf, kcal_IT) and B.9 (0 degC = 273.15 K); same source as code/ch13/ch13_modern_values.py.
"""
from fractions import Fraction as F
import math
import sympy as sp

FAILS = []; N_CHECKS = 0; OUT = []
def say(*a): OUT.append(" ".join(str(x) for x in a))
def truth(label, cond):
    global N_CHECKS; N_CHECKS += 1
    if not cond: FAILS.append(label)
def chk(label, got, want, tol=0.0):
    global N_CHECKS; N_CHECKS += 1
    if abs(float(got) - float(want)) > tol: FAILS.append(f"{label}: got {got}, want {want}")
def pct(a, b): return (float(a) / float(b) - 1) * 100       # a is pct(a, b) per cent above b

# ---------------- A leaves and pages (leaf = page + 11 in bub_gb_QX9iIWF3yOMC)
for p, leaf in ((70, 81), (71, 82), (72, 83), (73, 84), (74, 85), (75, 86), (76, 87), (77, 88), (78, 89), (79, 90),
                (80, 91), (81, 92), (82, 93), (83, 94), (84, 95), (85, 96), (86, 97), (87, 98), (88, 99),
                (114, 125), (115, 126), (116, 127), (117, 128)):
    truth(f"A leaf of p. {p}", leaf == p + 11)
say("A leaf = page + 11 holds for the 23 pages used")
# the Procès-verbaux and the Revue: not in this script (13.4)

# ---------------- B the footnote of pp. 73 to 79 (SymPy) and the "raisonnement simple" of p. 70
t, v, N, A, B, h, r = sp.symbols("t v N A B h r", positive=True)
p_gas = N * (267 + t) / v                                  # (13.78): p v = N (267 + t)
w = sp.integrate(p_gas, (v, 1, v))                         # (13.84): w = N (267 + t) log v ; Carnot's r. log is the natural log (integral of dv/v)
truth("B w = N(267+t) ln v", sp.simplify(w - N * (267 + t) * sp.log(v)) == 0)
truth("B dw/dt = N ln v (13.85)", sp.simplify(sp.diff(w, t) - N * sp.log(v)) == 0)
# p. 70: the two operations at t and at t - h (expansion at t, compression at t - h, volume ratio r); net power
net = (w - w.subs(t, t - h)).subs(v, r)
truth("B p. 70: net power of expansion at t and compression at t-h is N h ln r, free of t", sp.simplify(net - N * h * sp.log(r)) == 0)
truth("B the net power does not contain t", t not in sp.simplify(net).free_symbols)
say("B net power at 100 and 99 degrees, r = 2, N = 1:", sp.N(net.subs({t: 100, h: 1, r: 2, N: 1}), 6), "; at 1 and 0 degrees:", sp.N(net.subs({t: 1, h: 1, r: 2, N: 1}), 6))
chk("B same net power at 100 and at 1", net.subs({t: 100, h: 1, r: 2, N: 1}), net.subs({t: 1, h: 1, r: 2, N: 1}), 1e-12)
# (13.86): e = Y log v ; Y = N / Phi'(t) ; Phi'(t) = A/(B+t)  =>  Phi = A log(1 + t/B), Y = (N/A)(B + t)
Fp = A / (B + t)
Phi = sp.integrate(Fp, (t, 0, t))
truth("B Phi(t) = A ln(1 + t/B) (13.88)", sp.simplify(Phi - A * sp.log(1 + t / B)) == 0)
truth("B Y = (N/A)(B + t) (13.89)", sp.simplify(N / Fp - (N / A) * (B + t)) == 0)
truth("B dY/dt = N/A (13.89a)", sp.simplify(sp.diff(N / Fp, t) - N / A) == 0)
truth("B Phi'(t) = A (constant) gives Y = N/A, Y' = 0 (the case Phi = A t)", sp.simplify(sp.diff(N / A, t)) == 0)
# the print's solution (6) from (5) with T' = C constant: T = C t + C1, F't = N/(C t + C1), F t = (N/C) log(C t + C1) + C2
Cc, C1, C2 = sp.symbols("C C1 C2", positive=True)
Ft = sp.integrate(N / (Cc * t + C1), t)
truth("B F t = (N/C) ln(C t + C1) + const", sp.simplify(Ft - (N / Cc) * sp.log(Cc * t + C1)) == 0)
# with F(0) = 0: F t = (N/C) ln(1 + C t / C1); so A = N/C and B = C1/C
truth("B A = N/C, B = C1/C", sp.simplify((N / Cc) * sp.log(1 + Cc * t / C1) - (N / Cc) * sp.log(1 + t / (C1 / Cc))) == 0)

# ---------------- C the four heats of p. 71
a_, b_, a1, b1 = sp.symbols("a b a1 b1")
truth("C (13.81) a + b = a' + b' gives a' - a = b - b'", sp.simplify(((a1 - a_) - (b_ - b1)) + ((a_ + b_) - (a1 + b1))) == 0)
# a numeric example with the print's relation: a' = a + 1 gives b = b' + 1
a_v, b1_v = F(10), F(20); a1_v = a_v + 1; b_v = a1_v + b1_v - a_v
chk("C example b - b' = a' - a", b_v - b1_v, a1_v - a_v)
# first-law model, ideal gas with internal energy a function of temperature only (premise; proved in chapter 17), heats in units of heat (kg water, 1 degree)
J = F(4186800, 1000) / F("9.80665")                       # kg m per unit of heat, kcal_IT (NIST SP 811 B.8): 426.93
chk("C J = 426.93", float(J), 426.93, 0.005)
Pwater = F("10.40") * 1000; V0 = F("0.77")                # Carnot p. 80: 10,40 m of water = 10 400 kg m-2; 0,77 m3 per kg of air at 0 degC
Nair = Pwater * V0 / 267                                   # (13.78): N = P V0 / 267, kg m per degree for 1 kg of air
say("C N = 10 400 x 0,77 / 267 =", round(float(Nair), 3), "kg m per degree per kg of air; modern R of air 287.05 J/(kg K) / 9.80665 =", round(287.05 / 9.80665, 3))
chk("C N = 29.99", float(Nair), 29.99, 0.005)
def heat_expansion(T_c, ratio):   # first-law model: heat of an isothermal expansion = its work / J, with T = 267 + t
    return float(Nair * (267 + T_c) * F(str(math.log(ratio))) / J)
bq = heat_expansion(100, 2); b1q = heat_expansion(1, 2)    # p. 72: "dont on double le volume", 100 degrees and 1 degree
say("C doubling the volume: b (100 degrees) =", round(bq, 2), "units; b' (1 degree) =", round(b1q, 2), "units; b/b' =", round(bq / b1q, 4), "; b - b' =", round(bq - b1q, 3))
chk("C b = 17.87", bq, 17.87, 0.005); chk("C b' = 13.05", b1q, 13.05, 0.005)
chk("C b/b' = 367/268", bq / b1q, 367 / 268, 1e-9)
# a and a': heat to take the gas from 1 to 100 degrees at constant volume; with U(T) only, the same at every volume: a' = a, a' - a = 0
cv = 0.19                                                  # a stand-in value; the result does not depend on it
a_modern, a1_modern = cv * 99, cv * 99
truth("C ideal gas: a' - a = 0 (the print says a' > a, p. 72)", a1_modern - a_modern == 0)
# the first-law accounting: (a + b) - (a' + b') = (W1 - W2) / J
W1 = float(Nair * 367 * F(str(math.log(2)))); W2 = float(Nair * 268 * F(str(math.log(2))))
lhs = (a_modern + bq) - (a1_modern + b1q); rhs = (W1 - W2) / float(J)
say("C (a + b) - (a' + b') =", round(lhs, 3), "; (W1 - W2)/J =", round(rhs, 3), "with W1 =", round(W1, 1), "kg m, W2 =", round(W2, 1), "kg m")
chk("C first law: a + b - a' - b' = (W1 - W2)/J", lhs, rhs, 1e-9)
chk("C W1 - W2 = N x 99 x ln 2", W1 - W2, float(Nair) * 99 * math.log(2), 1e-6)
truth("C a + b is not equal to a' + b' (13.83a): the print's equality fails by 4.82 units", abs(lhs - 4.82) < 0.005)
# the p. 73 words "la différence doit être fort petite": the power per fall at 100 degrees against 0 degrees, F'(t) proportional to 1/(267 + t)
chk("C power per degree at 100 degrees / at 0 degrees = 267/367", F(267, 367), 0.7275, 5e-5)
say("C power of one degree of fall at 100 degrees is", round(float(F(267, 367)), 4), "of that at 0 degrees:", round((1 - float(F(267, 367))) * 100, 1), "per cent less")
# T' of Layer 2: Y' = N/J (with A = J), in units of heat per degree per kg of air
Tp = Nair / J
say("C Y' = N/J =", round(float(Tp), 4), "unit of heat per degree per kg of air; against c_p = 0,267 of the print:", round(float(Tp) / 0.267, 3))
chk("C N/J = 0.0703", float(Tp), 0.0703, 5e-5)
chk("C N/J over c_p = 0,267 is 0.263", float(Tp) / 0.267, 0.263, 5e-4)
# the print's own c_p - c_v = 0,300 c_p (13.2, p. 47) with c_p = 0,267 (p. 81): 0.0801; the J that N/J = 0.0801 would need
cpcv_print = F("0.300") * F("0.267")
chk("C print's c_p - c_v = 0,300 x 0,267 = 0.0801", cpcv_print, 0.0801, 5e-5)
J_implied = Nair / cpcv_print
say("C J implied by the print's c_p - c_v:", round(float(J_implied), 1), "kg m per unit; against the NIST J:", round(pct(J_implied, J), 1), "per cent")
chk("C implied J = 374.4", float(J_implied), 374.4, 0.05); chk("C implied J against 426.93", pct(J_implied, J), -12.3, 0.05)
# Y' ln v for the doubling: the term by which ds/dt departs from c_v in the first-law model
chk("C (N/J) ln 2 = 0.0487", float(Tp) * math.log(2), 0.0487, 5e-5)

# ---------------- D the five numbers
prod_air = (F(1, 116) + F(1, 267)) * F("0.77") * F("10.40") / 267000      # p. 80
say("D air: (1/116 + 1/267) 0,77 10,40 / 267000 =", float(prod_air), "(print 0,000000372)")
chk("D air product 3.709e-7", float(prod_air) * 1e7, 3.709, 0.0005)
chk("D 3.72e-7 above 3.709e-7 by 0.3 per cent", pct(F("3.72e-7"), prod_air), 0.3, 0.05)
chk("D air 372/267", F(372, 267), 1.3933, 5e-5); chk("D 1,395 above 372/267 by 0.12 per cent", pct(1.395, F(372, 267)), 0.12, 0.005)
chk("D air from the product", prod_air * 1000 * 1000 / F("0.267"), 1.3891, 5e-5)
truth("D 1000 x 0,000000372 = 0,000372", F("0.000000372") * 1000 == F("0.000372"))
truth("D 0,267 : 0,000372 :: 1000 : x gives 372/267", F("0.000372") * 1000 / F("0.267") == F(372, 267))
chk("D air Q: 0,267 unit of heat per 0,001 degree (c_p of air, 0,267, times 1 kg and 1 degree)", F("0.267"), 0.267)
m26 = F(26, 1000) * F("13.6")
chk("D 26 mm Hg x 13.6 = 0.3536 m water", m26, 0.3536, 5e-5)
truth("D 1,700 x 0,36 = 0,612 (print 0,611)", F("1.7") * F("0.36") == F("0.612"))
chk("D steam 0,611 x 1000/550", F("0.611") * 1000 / 550, 1.1109, 5e-5); chk("D steam 0,612 x 1000/550", F("0.612") * 1000 / 550, 1.1127, 5e-5)
chk("D steam from 26 mm exact", F("1.7") * m26 * 1000 / 550, 1.0929, 5e-5)
chk("D print 611/550 = 1,111 (not 1,112)", F(611, 550), 1.1109, 5e-5)
truth("D 550 + 100 = 650 (p. 85)", 550 + 100 == 650)
chk("D alcohol 0,254 x 1000/207", F("0.254") * 1000 / 207, 1.2271, 5e-5); chk("D alcohol 0,251 x 1000/207", F("0.251") * 1000 / 207, 1.2126, 5e-5)
chk("D 1,230 needs 0,25461", F("1.230") * 207 / 1000, 0.25461, 5e-6)
say("D air 1,3933 (print 1,395); steam 1,1109 / 1,1127 / 1,0929 (print 1,112); 1,290 (no inputs); alcohol 1,2271 / 1,2126 (print 1,230); 1,212 (no inputs)")

# ---------------- E the three ratios of the print
chk("E (1,395 - 1,112)/1,112 = 0.2545 (print 1/4)", F(1395 - 1112, 1112), 0.2545, 5e-5)
chk("E 1,112 is 1/3.93 below... : 1/(0.2545)", 1 / F(1395 - 1112, 1112), 3.93, 0.005)
chk("E (1,395 - 1,112)/1,395 = 0.2029 (1/4.93)", F(1395 - 1112, 1395), 0.2029, 5e-5)
chk("E (1,395 - 1,290)/1,395 = 1/13.29", 1 / F(1395 - 1290, 1395), 13.29, 0.005)
chk("E (1,230 - 1,212)/1,230 = 1/68.3", 1 / F(1230 - 1212, 1230), 68.33, 0.005)
chk("E (1,230 - 1,212)/1,212 = 1/67.3", 1 / F(1230 - 1212, 1212), 67.33, 0.005)
chk("E 1,230 against 1,212: 1.485 per cent", pct(1.230, 1.212), 1.485, 0.005)
chk("E 1/50 would be 2 per cent", F(1, 50), 0.02)
chk("E 1,395 against 1,290: 8.14 per cent", pct(1.395, 1.290), 8.14, 0.005)
chk("E 1,395 against 1,112: 25.45 per cent", pct(1.395, 1.112), 25.45, 0.005)

# ---------------- F Watt's table, 3920, 195, Chaillot, 10 horses, 56 and 30 million
FT = F("0.3048")
printed = ["0.830", "0.714", "0.625", "0.655", "0.500", "0.454", "0.417", "0.385", "0.375", "0.333", "0.312", "0.294", "0.277", "0.262", "0.025"]
s_print = 5 + sum(F(x) for x in printed)
say("F Watt's table: the sum of the printed digits (5 ones and 15 cells) =", float(s_print))
fixed = list(printed); fixed[3], fixed[14] = "0.555", "0.250"
truth("F with 0,555 and 0,250 the sum is 11,583", 5 + sum(F(x) for x in fixed) == F("11.583"))
chk("F 11,583/20 = 0.57915 (print 0,579)", F("11.583") / 20, 0.57915, 5e-6)
chk("F exact 5 + sum 5/n, n = 6 to 20", 5 + sum(F(5, n) for n in range(6, 21)), 11.572, 5e-4)
chk("F the exact mean 11.572/20", (5 + sum(F(5, n) for n in range(6, 21))) / 20, 0.5786, 5e-5)
truth("F 1,12 x 1000 = 1120; half is 560; 7 x 560 = 3920", F("1.12") * 1000 == 1120 and 1120 // 2 == 560 and 7 * 560 == 3920)
chk("F 1,112 x 1000 = 1112 (not 1120)", F("1.112") * 1000, 1112)
chk("F 1,12 against 1,112: 0.72 per cent", pct(1.12, 1.112), 0.72, 0.005)
duty56 = F(56_000_000) * FT / 88; duty30 = F(30_000_000) * FT / 88
chk("F 56 million lb ft per 88 lb = 193 964 kg m", duty56, 193964, 0.5); chk("F as units of 1000 kg m", duty56 / 1000, 193.96, 0.005)
chk("F 195 above 193.96 by 0.53 per cent", pct(195, duty56 / 1000), 0.53, 0.005)
chk("F 30 million = 103 909 kg m", duty30, 103909, 0.5); chk("F 104 000 above 103 909 by 0.087 per cent", pct(104000, duty30), 0.087, 0.0005)
chk("F 195 000 kg m = 56.30 million lb ft per 88 lb", F(195000) * 88 / FT / 10**6, 56.30, 0.005)
chk("F 56/30 = 1.867", F(56, 30), 1.867, 0.0005)
chk("F 195/3920 = 0.0497 (1/20.10)", F(195, 3920), 0.0497, 5e-5); chk("F 3920/195 = 20.10", F(3920, 195), 20.10, 0.005)
chk("F 193.96/3920 = 1/20.21", 1 / (duty56 / 1000 / 3920), 20.21, 0.005)
chk("F 193 964 / 3920 = 49.48 kg m per unit of heat", duty56 / 3920, 49.48, 0.005)
chk("F 20 x 33 / 30 = 22", F(20 * 33, 30), 22)
chk("F 195/22 = 8.86 (print neuf fois)", F(195, 22), 8.86, 0.005); chk("F 3920/22 = 178.2 (print 180 fois)", F(3920, 22), 178.2, 0.05)
chk("F 750 x 3600 = 2 700 000", 750 * 3600, 2_700_000)
chk("F 2 700 000 / 104 000 = 25.96 (print 26)", F(2_700_000, 104_000), 25.96, 0.005)
chk("F 2700/104 = 25.96", F(2700, 104), 25.96, 0.005)

# ---------------- G the modern comparison
Jv = F(4186800, 1000) / F("9.80665"); T0 = F("273.15")
def modern(t_mid): return float(Jv / (T0 + F(str(t_mid))))          # kg m per unit of heat per degree = units of 1000 kg m per 1000 units
rows = (("air, 1 to 0 degrees", 0.5, 1.395), ("steam, 100 to 99 degrees", 99.5, 1.112), ("steam, 1 to 0 degrees", 0.5, 1.290),
        ("alcohol, 78,7 to 77,7 degrees", 78.2, 1.230), ("steam, 78 to 77 degrees", 77.5, 1.212))
chk("G modern at 0.5 degC", modern(0.5), 1.5601, 5e-5)
chk("G modern at 99.5 degC", modern(99.5), 1.1457, 5e-5)
chk("G modern at 78.2 degC", modern(78.2), 1.2151, 5e-5)
chk("G modern at 77.5 degC", modern(77.5), 1.2176, 5e-5)
for name, tm, pr in rows:
    say("G", name, "print", pr, "modern J/T", round(modern(tm), 4), "print against modern", round(pct(pr, modern(tm)), 2), "per cent")
chk("G air 1,395 against 1.5601", pct(1.395, modern(0.5)), -10.59, 0.01)
chk("G steam 1,112 against 1.1456", pct(1.112, modern(99.5)), -2.94, 0.01)
chk("G steam 1,290 against 1.5601", pct(1.290, modern(0.5)), -17.32, 0.01)
chk("G alcohol 1,230 against 1.2151", pct(1.230, modern(78.2)), 1.23, 0.01)
chk("G steam 1,212 against 1.2176", pct(1.212, modern(77.5)), -0.46, 0.01)
chk("G modern, same height: the two numbers at 78 degrees differ by 0.20 per cent", pct(modern(77.5), modern(78.2)), 0.20, 0.005)
chk("G modern, ratio air at 0.5 to steam at 99.5", modern(0.5) / modern(99.5), 1.3618, 5e-5)
chk("G print, ratio 1,395 to 1,112", 1.395 / 1.112, 1.2545, 5e-5)
chk("G Carnot's 1,395 is 10.7 per cent below J/(273.15) at 0 degC", pct(1.395, float(Jv / T0)), -10.75, 0.01)
say("G J/273.15 =", round(float(Jv / T0), 4), "; 1,395 against it:", round(pct(1.395, float(Jv / T0)), 2), "per cent")
say("G the print's air number with the law F'(t) ~ 1/(267 + t) carried to 99.5 degrees: 1,395 x 267.5/366.5 =", round(1.395 * 267.5 / 366.5, 4), "; the print has 1,112")
chk("G 1,395 x 267.5/366.5", 1.395 * 267.5 / 366.5, 1.0182, 5e-5)

# G2 the air number with the first-law heat of the isothermal expansion (the print's own inputs 0,77, 10,40, 1/116, 1/267; modern J from NIST)
xv = F(1, 116) + F(1, 267)
PV0 = F("10.40") * 1000 * F("0.77")                         # = N x 267 = 8008 kg m
W_iso = PV0 * F(str(math.log(1 + float(xv))))               # work of an isothermal expansion by xv of the volume at 0 degC, kg m
Q_first = float(W_iso / Jv)                                 # heat of that expansion in units of heat, first law with U(T) only
say("G2 P V0 = 10 400 x 0,77 =", float(PV0), "kg m; x = 1/116 + 1/267 =", round(float(xv), 6), "; isothermal work =", round(float(W_iso), 2), "kg m; first-law heat =", round(Q_first, 4), "units against the print's c_p = 0,267")
chk("G2 first-law heat of the expansion", Q_first, 0.2305, 5e-5)
chk("G2 print's 0,267 over the first-law heat", 0.267 / Q_first, 1.158, 5e-4)
air_first = float(prod_air) * 1000 * 1000 / Q_first
say("G2 the print's work with the first-law heat gives", round(air_first, 4), "against 1,3933 and J/267 =", round(float(Jv / 267), 4))
chk("G2 air with first-law heat", air_first, 1.609, 5e-4); chk("G2 J/267", Jv / 267, 1.5990, 5e-5)
chk("G2 print's work: N x 0.001 x x against the product 3.7089e-7 (0.62 per cent: x against ln(1+x))", pct(float(xv), math.log(1 + float(xv))), 0.62, 0.01)

# H the coal: the print's 7000 units and 1000 degrees against the first law and the Carnot efficiency (Layer 2; P1 and (13.33) to (13.36), proved in chapter 17)
coal_units = 7000
energy = float(coal_units * F("426.93") / 1000)                      # units of 1000 kg m: 7000 units of heat x J
eff = 1 - float(T0 / (T0 + 1000))                           # 1 - T_cold/T_hot with the print's 1000 degrees and 0 degrees
maxw = energy * eff
calor = float(coal_units * Jv * F(str(math.log(float((T0 + 1000) / T0)))) / 1000)   # the caloric-model integral J ln(T1/T0) per unit of heat, x 7000
say("H energy of 7000 units of heat =", round(energy, 1), "units of 1000 kg m; efficiency 1 - 273.15/1273.15 =", round(eff, 4), "; first-law maximum =", round(maxw, 1), "; caloric-model integral =", round(calor, 1))
chk("H 7000 units x 426.93 = 2988.5 units of 1000 kg m", energy, 2988.5, 0.05)
chk("H Carnot efficiency 0.7855", eff, 0.7855, 5e-5); chk("H first-law maximum 2347.3", maxw, 2347.3, 0.05)
chk("H full conversion maximum", float(coal_units * Jv / 1000) * eff, 2347.4, 0.05)
chk("H 3920 over the energy of the coal 1.312", 3920 / energy, 1.312, 5e-4)
chk("H 3920 over the first-law maximum 1.670", 3920 / maxw, 1.670, 5e-4)
chk("H 195 over the energy: 6.5 per cent", 195 / energy * 100, 6.52, 0.005); chk("H 195 over the first-law maximum: 8.3 per cent", 195 / maxw * 100, 8.31, 0.005)
chk("H 2347.3/195 = 12.04", maxw / 195, 12.04, 0.005)
chk("H caloric integral per kg of coal 4600", calor, 4600, 1)
chk("H 3920 under 4600 by 14.8 per cent", pct(3920, calor), -14.8, 0.05)
chk("H the print's 560 against J ln(T1/T0) = 657.2", 560 / (float(Jv) * math.log(float((T0 + 1000) / T0))), 0.852, 5e-4)
chk("H neglected heat 0,001 x 0,267 = 0,000267 against 0,267: 0.1 per cent", F("0.001") * F("0.267") / F("0.267") * 100, 0.1, 1e-9)
# I the figures quoted in the text that the sections above did not check
chk("I W1 = N x 367 x ln 2 = 7629.6 kg m", W1, 7629.6, 0.1); chk("I W2 = N x 268 x ln 2 = 5571.5 kg m", W2, 5571.5, 0.1)
chk("I b - b' over b' = 36.9 per cent", (bq - b1q) / b1q * 100, 36.9, 0.05)
chk("I (W1 - W2)/J = 4.82 units", (W1 - W2) / float(J), 4.82, 0.005)
chk("I 1/273.15 = 0.37 per cent", 100 / 273.15, 0.37, 0.005); chk("I 1/373.15 = 0.27 per cent", 100 / 373.15, 0.27, 0.005); chk("I 267/268 = 0.37 per cent below 1", (1 - 267 / 268) * 100, 0.37, 0.005)
chk("I 1,112/1,395 = 0.797", 1.112 / 1.395, 0.797, 5e-4); chk("I 267.5/366.5 = 0.730", 267.5 / 366.5, 0.730, 5e-4)
chk("I 7 x 556 = 3892 (with 1,112)", 7 * 556, 3892)
chk("I 3920/103.909 = 37.7", 3920 / (float(duty30) / 1000), 37.7, 0.05)
chk("I J ln(1273.15/273.15) = 657.2", float(Jv) * math.log(float((T0 + 1000) / T0)), 657.2, 0.05)
chk("I 3920 against 4600 = -14.8 per cent", pct(3920, calor), -14.8, 0.05)
# the four cells of Watt's table that differ from 5/n by more than one unit of the last digit
cells = {n: 5 / n for n in range(6, 21)}
big = [(p, round(cells[6 + i], 3)) for i, p in enumerate(printed) if abs(float(p) - cells[6 + i]) > 0.002]
say("I cells of the table that differ from 5/n by more than 0.002:", big)
truth("I four cells differ: 0,830; 0,655; 0,375; 0,025", [p for p, _ in big] == ["0.830", "0.655", "0.375", "0.025"])
chk("I 5/9 = 0.5556 (the table's 0,555 truncates it)", 5 / 9, 0.5556, 5e-5)

print("\n".join(OUT)); print("checks:", N_CHECKS)
if FAILS:
    print("FAIL:"); [print("  ", f) for f in FAILS]; raise SystemExit(1)
print("PASS")
