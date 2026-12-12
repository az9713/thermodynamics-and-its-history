# code/ch02/units.py -- every number that ch02/CH02-FRAME.md fixes, checked by
# assertion. Exact arithmetic with fractions.Fraction where the sources print
# fractions; SymPy where the frame fixes a derivation; float only for pi,
# logarithms and square roots (marked).
# Data are typed inline from EVIDENCE.md Part 7: REPORT 7.1 (Papin, Huygens),
# REPORT 7.2 (engines), REPORT 7.3 (tests), REPORT 7.4 (lives), and from the
# main-agent checks at the top of CH02-PLAN.md (Desaguliers p. 534 prints 1/15).
# Run from ROOT:  python -X utf8 code/ch02/units.py      (prints PASS at the end)
from fractions import Fraction as F
from math import pi, log, sqrt
import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


PI7 = F(22, 7)  # the value of pi that Amontons (p. 125) and Belidor (art. 1318) use (shown below)

# ===========================================================================
print("== 0. Conversions the book adopts [assumption], with modern references ==")
# Loi du 19 frimaire an VIII (10 Dec 1799): 1 m = 443.296 lignes; 1 pied = 144 lignes.
PIED_M = F(144) / F("443.296")            # = 4500/13853 m
check(PIED_M == F(4500, 13853), "pied du roi = 4500/13853 m")
# Lefevre-Gineau: 1 livre poids de marc = 489.506 g (9216 grains).
LIVRE_KG = F("0.489506")
INCH_M = F("0.0254")                       # 1959 international inch
LB_KG = F("0.45359237")                    # 1959 avoirdupois pound
RHO_W = F("999.972")                       # kg/m3, water at 4 C
RHO_HG = F("13595.1")                      # kg/m3, mercury at 0 C
WINCH_BUSHEL_IN3 = F("2150.42")            # Winchester bushel, cubic inches
print("pied =", float(PIED_M), "m; livre =", float(LIVRE_KG), "kg")
# Water per cubic pied, in livres, against Amontons (p. 125: 70) and Huygens (OC XXII: 72)
w_pied3 = RHO_W * PIED_M ** 3 / LIVRE_KG
check(close(w_pied3, 70.02, 0.01), "1 cubic pied of water = 70.02 livres")
print("1 cubic pied of water =", round(float(w_pied3), 2), "livres (Amontons 70; Huygens 72)")
# Water per cubic inch, in ounces avoirdupois, against Smeaton p. 111 (,579)
w_in3_oz = RHO_W * INCH_M ** 3 / LB_KG * 16
check(close(w_in3_oz, 0.5780, 0.0002), "1 cubic inch of water = 0.578 oz")
print("1 cubic inch of water =", round(float(w_in3_oz), 4), "oz av. (Smeaton ,579)")
# Mercury to water: modern 13.596 against Amontons's 14 (margin p. 114)
check(close(RHO_HG / RHO_W, 13.5955, 0.001), "Hg/water = 13.596")
# One atmosphere (101325 Pa) as water height in English feet: 33.90 ft
ATM_FT = F(101325) / (RHO_W * F("9.80665")) / F("0.3048")
check(close(ATM_FT, 33.90, 0.01), "1 atm = 33.90 ft of water")
psi_30 = 30 * INCH_M * RHO_HG * INCH_M ** 2 / LB_KG   # mass of 30 in of Hg on 1 sq in, in lb
print("1 atm =", round(float(ATM_FT), 2), "ft of water; 30 in Hg =", round(float(psi_30), 3), "lb on a square inch")
check(close(psi_30, 14.735, 0.002), "30 in Hg = 14.735 lb per sq in")

# ===========================================================================
print("\n== 1. Episode 2.1: Huygens 1673 and 1693 ==")
# OC XXII, 10 Feb 1673: about 1/6 of the air stays, so the force at first is 5/6.
check(1 - F(1, 6) == F(5, 6), "1 - 1/6 = 5/6")
# Load on a 1-pied circle with Huygens's own data: 27 1/2 pouces of mercury (OC XXII),
# 72 livres per cubic pied of water (OC XXII, April 1673); mercury/water = 14
# (Amontons 1699, margin p. 114: data of another person) or 13.596 (modern).
H = F(55, 2) / 12
L14 = float(pi / 4) * float(H) * 72 * 14          # float: pi
L136 = float(pi / 4) * float(H) * 72 * 13.5955
check(close(L14, 1814.3, 0.1), "Huygens data, ratio 14: 1814.3 livres")
check(close(L136, 1761.9, 0.1), "Huygens data, ratio 13.596: 1761.9 livres")
print("1-pied circle, 27 1/2 pouces, 72 livres/pied3: ratio 14 ->", round(L14, 1),
      "; ratio 13.596 ->", round(L136, 1), "livres (printed 'environ 1800', 1693 p. 321)")
# The same with the modern conversion of section 0
def load_livres(pouces_hg):
    h = F(pouces_hg) / 12 * PIED_M
    return float(pi / 4) * float(PIED_M ** 2 * h * RHO_HG / LIVRE_KG)
L275, L28 = load_livres(F(55, 2)), load_livres(28)
check(close(L275, 1713.45, 0.01) and close(L28, 1744.60, 0.01), "modern: 1713 and 1744 livres")
print("modern conversion: 27 1/2 pouces ->", round(L275, 1), "; 28 pouces ->", round(L28, 1), "livres")
# Papin 1690 '2000 libras' on 1 pes against Huygens '1800 livres' on 1 pied
check(F(2000, 1800) == F(10, 9), "2000/1800 = 10/9")
print("2000/1800 =", F(2000, 1800), "(units differ and are not defined: no conversion)")

# ===========================================================================
print("\n== 2. Episode 2.2: Papin 1681, the lever valve ==")
a_ratio = F(2, 5) ** 2
check(a_ratio == F(4, 25), "(2/5)^2 = 4/25")
air_on_P = 12 * a_ratio          # Boyle: 12 lb on a hole 1 inch over
check(air_on_P == F(48, 25), "12 x 4/25 = 48/25 = 1.92 lb")
lever = F(12, 1)                 # LM = 12 in, LP = 1 in
check(1 * lever == 12, "1 lb at M = 12 lb at P")
# Papin's count: 12/2 = 6, rod 4/2 = 2, total 8 'pressures'
check(F(12, 2) + F(4, 2) == 8, "Papin: 6 + 2 = 8")
# The book's count with 1.92 lb: weight alone 12/1.92, rod 4/1.92, sum 16/1.92
w_alone = 12 / air_on_P
rod = 4 / air_on_P
excess = (12 + 4) / air_on_P
check(w_alone == F(25, 4) and rod == F(25, 12) and excess == F(25, 3), "25/4 + 25/12 = 25/3")
# Moment balance with the atmosphere on the outer face of P: (p_in - p_air) a = 12 + 4
total = 1 + excess
check(total == F(28, 3), "absolute inside pressure 28/3 = 9 1/3 airs")
print("weight alone", w_alone, "=", float(w_alone), "; rod", rod, "; excess", excess, "= 8 1/3; absolute", total, "= 9 1/3")
# Rod: '4 pounds ... against the valve' read as its moment; uniform rod, centre at 6 in
rod_weight = F(4) / 6
check(rod_weight == F(2, 3), "a uniform rod that acts as 4 lb at P weighs 2/3 lb")
# Coals: mutton 2/7 less than beef: 7 x 5/7 = 5
check(7 * F(5, 7) == 5, "7 oz x 5/7 = 5 oz")
# 1/2 lb ... Exp. XVI: 1/8 of 8 oz
check(8 - F(1, 8) * 8 == 7, "8 oz - 1/8 = 7 oz")

# ===========================================================================
print("\n== 3. Episode 2.3: Papin 1688, the fifth of air (SymPy) ==")
s, r, u = sp.symbols("s r u", positive=True)
# Net force fraction on the piston after a fraction u of the stroke (isothermal residual air):
f = 1 - r / (1 - u)
W = s + r * sp.log(1 - s)          # candidate; checked as the integral of f from 0 to s (0 < s < 1)
check(sp.simplify(sp.diff(W, s) - f.subs(u, s)) == 0 and W.subs(s, 0) == 0, "W(s) = s + r ln(1-s)")
s_opt = sp.solve(sp.diff(W, s), s)
check(s_opt == [1 - r], "dW/ds = 0 at s = 1 - r")
Wmax = sp.simplify(W.subs(s, 1 - r))
check(sp.simplify(Wmax - (1 - r + r * sp.log(r))) == 0, "Wmax = 1 - r + r ln r")
check(sp.simplify(sp.diff(W, s, 2) + r / (1 - s) ** 2) == 0, "W'' = -r/(1-s)^2 < 0")
W5 = Wmax.subs(r, sp.Rational(1, 5))
check(sp.simplify(W5 - (sp.Rational(4, 5) - sp.log(5) / 5)) == 0, "r = 1/5: 4/5 - (1/5) ln 5")
check(close(float(W5), 0.47811, 0.00001), "0.4781")
W6 = Wmax.subs(r, sp.Rational(1, 6))
check(close(float(W6), 0.53470, 0.00001), "r = 1/6: 0.5347")
print("r = 1/5: s* = 4/5, W* =", float(W5), "; r = 1/6: s* = 5/6, W* =", float(W6))
tab = {x: float(W.subs({r: sp.Rational(1, 5), s: sp.Rational(x)})) for x in ["1/2", "3/5", "7/10", "3/4"]}
check(close(tab["1/2"], 0.3614, 0.0001) and close(tab["3/5"], 0.4167, 0.0001)
      and close(tab["7/10"], 0.4592, 0.0001) and close(tab["3/4"], 0.4727, 0.0001), "W at s = .5, .6, .7, .75")
print("W(s) at r = 1/5:", {k: round(v, 4) for k, v in tab.items()})
check(F(4, 5) * 300 == 240, "initial net force 4/5 x 300 = 240 lb")
check(F(150, 300) == F(1, 2), "150/300 = 1/2")
print("0.4781 x 300 =", round(float(W5) * 300, 1), "lb x 1 ft (Papin: 150)")
check(close(float(W5) * 300, 143.4, 0.05), "143.4")
check(close(float(W5) / 0.8 * 300, 179.3, 0.05), "mean force over the best stroke 179.3 lb")
# Ten times Huygens: Papin 150 lb x 1 ft per 15 grana; Huygens 15 lb x 16 ft per semuncia (S grana)
S = sp.symbols("S", positive=True)
check(sp.solve(sp.Eq(sp.Rational(150, 15) / (15 * 16 / S), 10), S) == [240], "decuplum iff 1 semuncia = 240 grana")
print("'decuplum' holds iff 1 semuncia = 240 grana (apothecaries' half ounce = 4 drachms = 240 grains: assumption)")
# Papin's units: 300 lb on 5 digiti against 2000 lb on 1 pes
D300 = 5 * sqrt(2000 / 300)        # float: sqrt
check(close(D300, 12.91, 0.005), "12.91 digiti per pes")
print("300 lb on 5 digiti and 2000 lb on 1 pes agree only if 1 pes =", round(D300, 2), "digiti")

# ===========================================================================
print("\n== 4. Episode 2.4: Papin 1690 and 1695 ==")
check(2000 * 2 ** 2 == 8000 and 2000 * 2 ** 3 == 16000, "square 8000; cube 16000")
check(F(2000, 40) == 50, "2000/40 = 50")
check(F(60, 15) == 4, "1 minute -> 15 s: factor 4")
D60 = 2.5 * sqrt(2000 / 60)         # float
check(close(D60, 14.43, 0.005), "60 lb as the full load would need 14.43 digiti per pes")
print("digiti per pes: at most", round(D60, 2), "(if 60 lb were the full load); 12.91 from 1688")
# Load on a 1-pes circle as 2000 libras: per square pes
check(close(2000 / (pi / 4), 2546.48, 0.01), "2546.48 per square pes")
check(F(8000 * 4, 1) == 32000, "8000 lb x 4 ft = 32000 lb-ft a minute")
# Layer 2: vapour pressure of water at the wall temperature [assumption: IAPWS-IF97 saturation table]
psat = {20: 2.3392, 40: 7.3851, 60: 19.946, 80: 47.414, 100: 101.42}   # kPa
for T, p in psat.items():
    frac = 1 - p / 101.325
    print(f"  wall {T} C: p_sat = {p} kPa = {p/101.325:.4f} atm; load fraction 1 - p_sat/p0 = {frac:.4f}")
check(close(1 - psat[20] / 101.325, 0.9769, 0.0001), "20 C: 0.9769")
check(close(1 - psat[60] / 101.325, 0.8031, 0.0001), "60 C: 0.8031")
check(close(1 - psat[80] / 101.325, 0.5321, 0.0001), "80 C: 0.5321")
check(close(1 - psat[40] / 101.325, 0.9271, 0.0001) and close(1 - psat[100] / 101.325, -0.0009, 0.0001), "40 C: 0.9271; 100 C: -0.0009")

# ===========================================================================
print("\n== 5. Episode 2.5: Savery 1699 and 1702; Switzer 1729 ==")
check(F(10, 2) == 5 and F(12, 2) == 6, "10-12 kept / 2 working = 5-6")
check(1 - F(8, 12) == F(1, 3), "8 d against 12 d saves 1/3")
check(F(100, 3) == F(33) + F(1, 3) and F(1, 3) * 20 == F(20, 3) and F(2, 3) * 12 == 8, "1/3 of 100 l = 33 l 6 s 8 d")
check(3 * 4 * 3 * 14 == 504 and F(504, 12) == 42, "3 lifts x 4 men x 3 shifts x 14 d = 504 d = 42 s")
check(4 * 13 == 52 and 52 * 60 == 3120, "4 x 13 = 52; 52 x 60 = 3120 (printed 3110)")
check(F(3120, 60) == 52 and F(3110, 60) != 52, "52 hogsheads follow from 3120, not 3110")
check(52 * 24 == 1248 and 2 * 3120 == 6240 and F(6240, 60) == 104 and 104 * 24 == 2496, "1248; 6240; 104; 2496")
check(1715 * 24 == 41160, "1715 x 24 = 41160 (printed 45160)")
check(F(14400, 3600) == 4, "14400 hhd / 3600 tuns = 4")
# Heads in atmospheres [comparison by this book; 1 atm = 33.90 ft]
for ft in (60, 70, 500, 1000):
    print(f"  {ft} ft of water = {ft/float(ATM_FT):.2f} atm above the air; steam at {1+ft/float(ATM_FT):.2f} atm absolute")
for n in (8, 10):
    print(f"  steam {n} times the air (Desaguliers p. 466) lifts {(n-1)*float(ATM_FT):.0f} ft above the receiver")
check(close(60 / ATM_FT, 1.77, 0.005), "60 ft = 1.77 atm")
check(close(7 * ATM_FT, 237.3, 0.1) and close(9 * ATM_FT, 305.1, 0.1), "8-10 airs: 237-305 ft")
check(close(1000 / ATM_FT + 1, 30.50, 0.01), "1000 ft needs 30.5 atm absolute")
check(close(1 + 60 / ATM_FT, 2.77, 0.005) and close(70 / ATM_FT, 2.06, 0.005) and close(1 + 70 / ATM_FT, 3.06, 0.005), "60 ft: 2.77 abs; 70 ft: 2.06, 3.06")
check(close(500 / ATM_FT, 14.75, 0.005) and close(1 + 500 / ATM_FT, 15.75, 0.005) and close(1000 / ATM_FT, 29.50, 0.005), "500 ft: 14.75, 15.75; 1000 ft: 29.50")

# ===========================================================================
print("\n== 6. Episode 2.6: Amontons 1699 (chain C1) ==")
LIG = 12; POU = 12                         # 12 lignes a pouce, 12 pouces a pied (printed by Amontons's sums)
def pl(pieds, pouces, lignes=F(0)):
    return F(pieds) * 144 + F(pouces) * 12 + F(lignes)   # in lignes
check(10 * 14 == 140 and pl(11, 8) == 140 * 12, "10 pouces Hg x 14 = 140 pouces = 11 p 8 po")
check(F(3 * 41, 31) == 3 + F(30, 31), "3 x 41/31 = 3 30/31")
check(F(3 * 38, 28) == 3 + F(15, 14), "3 x 38/28 = 4 1/14 (> 4)")
check(F(41 * 7, 8) == 35 + F(7, 8) and F(41, 8) == 5 + F(1, 8), "35 7/8 and 5 1/8")
check(F(41, 8) * 14 * 12 == pl(5, F(47, 4)), "5 1/8 pouces Hg = 5 p 11 3/4 po of water")
check(F(38, 8) * 14 * 12 == pl(5, 6, 6), "38 case: 5 p 6 po 6 li")
sum_comp = pl(0, F(21, 2)) + pl(5, 6, 6)
check(sum_comp == pl(6, 5) and sum_comp == 924, "10 1/2 po + 5 p 6 1/2 po = 6 p 5 po = 924 lignes")
check(pl(6, 4, 10) == 922, "printed 6 p 4 po 10 li = 922 lignes")
check(pl(11, 8) - pl(6, 4, 10) == pl(5, 3, 2), "11 p 8 po - printed = 5 p 3 po 2 li")
check(pl(11, 8) - sum_comp == pl(5, 3), "with the computed sum: 5 p 3 po")
check(12000 * F(11, 14) == 9428 + F(4, 7), "12000 x 11/14 = 9428 4/7")
ann = PI7 * (6 ** 2 - 4 ** 2) * 12
check(ann == 754 + F(2, 7) and ann / 4 == 188 + F(4, 7) and ann / 4 * 70 == 13200, "754 2/7; 188 4/7; 13200")
check(13200 - 1200 == 12000, "1200 l kept for friction")
hp = (9428 + F(4, 7)) / 60
check(hp == 157 + F(1, 7), "157 1/7 horses at 400 turns an hour")
check(F(3600, 400) == 9, "400 turns an hour = 9 s a turn")
h39 = hp * F(9, 36)
check(h39 == F(275, 7) and close(h39, 39.29, 0.005), "157 1/7 x 9/36 = 39 2/7")
check(39 * 6 == 234, "39 x 6 = 234 men")
check(39 * 40 == 1560 and F(1560, 20) == 78, "39 x 40 s = 1560 s = 78 livres (20 sols a livre)")
# 11/14 against the mean sine (SymPy): pi/4 at pi = 22/7 is exactly 11/14
y, th = sp.symbols("y theta")
m_height = sp.integrate(sp.sqrt(1 - y ** 2), (y, -1, 1)) / 2
m_arc = sp.integrate(sp.sin(th), (th, 0, sp.pi)) / sp.pi
check(sp.simplify(m_height - sp.pi / 4) == 0 and sp.simplify(m_arc - 2 / sp.pi) == 0, "mean sine pi/4 and 2/pi")
check(PI7 / 4 == F(11, 14) and 2 / PI7 == F(7, 11), "pi/4 -> 11/14 and 2/pi -> 7/11 at pi = 22/7")
alt = 12000 * F(7, 11) / 60 * F(9, 36)
check(close(alt, 31.82, 0.005), "with 7/11: 31.82 horses")
check(12000 * F(7, 11) == 7636 + F(4, 11), "12000 x 7/11 = 7636 4/11")
print("11/14 = (22/7)/4: mean sine for weights equally spaced in height; equally spaced on the arc: 2/pi = 7/11 ->",
      round(float(alt), 2), "horses")
# Horse and man
check(F(4 * 24, 6) == 16, "4 x 24/6 = 16 horses")
check(F(51, 2) * F(5, 4) == F(255, 8), "25 s 6 d x 5/4 = 31 s 10 1/2 d")
check(F(255, 8) + 5 == F(295, 8), "+ 5 s = 36 s 10 1/2 d")
check(close(F(365, 365 - 86), 1.308, 0.0005), "365/279 = 1.308 against 'le quart'")
check(F(24, 10) == F(12, 5), "24/10 = 2.4 men (printed 'deux')")
check(F(3, 2) / F(1, 2) == 3 and 3 * 3600 == 10800, "1 1/2 pied in 1/2 s = 3 pieds/s = 10800 pieds an hour")
# p. 121 prints "3/4 de lieue" (page image, leaf 293; ch02 repair)
check(F(60 * 1, 1) / (F(25, 2) * F(3, 4)) == F(32, 5), "60 x 1 : 12 1/2 x 3/4 = 6.4")
# The lieue implied by each statement (pieds); the book adopts none
lieue_turn_mid = PI7 * 10 * 400
lieue_turn_out = PI7 * 12 * 400
lieue_three_q = F(4, 3) * 10800
lieue_sixth = F(6) * F(25, 2) * 10800 / 60
check(lieue_turn_mid == 12571 + F(3, 7) and close(lieue_turn_out, 15085.7, 0.1), "400 turns: 12571 (10 pieds), 15086 (12 pieds)")
check(lieue_three_q == 14400 and lieue_sixth == 13500, "'3/4 lieue': 14400; '1/6 of a horse': 13500")
check(close(F(lieue_three_q) / lieue_turn_mid, 1.1455, 0.0001), "14400 is 1.1455 times 12571 3/7")
print("lieue implied: 400 turns at diameter 10 pieds ->", float(lieue_turn_mid), "; at 12 ->", round(float(lieue_turn_out), 1),
      "; man '3/4 lieue' ->", lieue_three_q, "; '1/6' ->", lieue_sixth, "(lieue de Paris 1674: 12000)")
check(close(F(60 * 12000) / (F(25, 2) * 10800), 5.33, 0.005), "with 12000 pieds: horse/man = 5.33")
# 1702: about a third
check(F(30, 3) == 10 and close(F(28, 3), 9.33, 0.005), "1/3 of 30 = 10; of 28 = 9.33")

# ===========================================================================
print("\n== 7. Episode 2.7: Papin 1707 ==")
DD = float(pi) * 10 ** 2 * 16
NN1 = float(pi) * 11.5 ** 2 * 12
dens = 200 / NN1
check(close(DD, 5026.5, 0.1) and close(NN1, 4985.7, 0.05), "DD 5026.5, NN 1 pied 4985.7 cubic pouces")
check(close(dens * 1728, 69.32, 0.01) and close(dens * DD, 201.6, 0.05), "69.32 livres/pied3; DD 201.6 livres")
check(close(DD / 1728 * 72, 209.4, 0.05) and close(DD / 1728 * float(w_pied3), 203.7, 0.05), "209.4 (72); 203.7 (modern)")
print("DD =", round(DD, 1), "cubic pouces; NN data give", round(dens * 1728, 2), "livres/pied3; DD =", round(dens * DD, 1), "livres")
check(32 * (3 - 1) == 64 and 32 * (F(3, 2) - 1) == 16 and 64 - 16 == 48, "64 / 16 / 48")
check(F(16 + 64, 2) == 40 and F(16 + 54, 2) == 35, "(16+64)/2 = 40; (16+54)/2 = 35")
V, V0 = sp.symbols("V V0", positive=True)
head = 32 * (V0 / V - 1)
mean = sp.simplify(sp.integrate(head, (V, V0 / 3, 2 * V0 / 3)) / (V0 / 3))
check(sp.simplify(mean - (96 * sp.log(2) - 32)) == 0, "isothermal mean = 96 ln 2 - 32")
check(close(float(mean), 34.542, 0.001), "34.54 pieds")
check(close((40 / float(mean) - 1) * 100, 15.8, 0.05), "40 is 15.8 % above 34.54")
print("isothermal mean head over the volume expelled = 96 ln 2 - 32 =", round(float(mean), 3), "pieds")
check(F(125, 2) / 40 == F(25, 16) and 50 * F(3, 2) == 75, "62 1/2 / 40 = 25/16; 50 x 3/2 = 75")
check(F(125, 2) / 40 > F(4, 3), "'plus d'un tiers' holds")
check(F(64, 32) == 2, "64 pieds = 2 airs")
# [comparison by this book] Papin's stroke in Amontons's horses, Paris units and lieue de Paris assumed
papin = F(200 * 40, 2)
horse = F(60 * 12000, 3600)
check(papin == 4000 and horse == 200 and papin / horse == 20, "4000 / 200 = 20 horses")
check(close(200 * float(mean) / 2 / 200, 17.27, 0.005), "isothermal mean: 17.27 horses")
print("Papin 200 livres x 40 pieds / 2 s =", papin, "livre-pied/s = 20 Amontons horses (17.27 at 34.54)")

# ===========================================================================
print("\n== 8. Episode 2.8: Dudley Castle 1712 ==")
check(12 * 10 == 120 and 120 * 60 == 7200 and F(51, F(51, 2)) == 2, "120 gal/min; 7200/h; 2 yards per famn")
ale = 10 + F(3, 16)                       # lb per ale gallon (Beighton, ounce reading)
wine = F(231, 282) * ale
check(close(120 * ale * 153, 187042.5, 0.1) and close(120 * wine * 153, 153215.7, 0.1), "work a minute: 187043 (ale), 153216 (wine) ft-lb")
print("120 gal x 51 yd: ale", float(120 * ale * 153), "; wine", round(float(120 * wine * 153)), "ft-lb a minute")

# ===========================================================================
print("\n== 9. Episode 2.9: Newcomen's rule, Beighton, Belidor ==")
def rule(D, hundred):
    q, rr = divmod(D * D, 10)
    return F(hundred * q + 10 * rr, D * D)
check(rule(22, 112) == F(5416, 484) and close(rule(22, 112), 11.19, 0.005), "22 in, 112 lb: 5416/484 = 11.19")
check(all(rule(D, 100) == 10 for D in range(5, 80)), "100-lb hundred: exactly 10 for every D")
check(all(rule(D, 112) <= F(56, 5) for D in range(5, 80)), "112-lb hundred: never above 11.2")
check(close(rule(22, 112) * 4 / pi, 14.25, 0.005), "11.19 per round inch = 14.25 per square inch")
check(close(F(5800, 484), 11.98, 0.005), "p. 468: 5800/484 = 11.98")
check(27 + 9 == 36 and 36 - 4 == 32 and F(32, 48) == F(2, 3), "Griff 32/48 = 2/3")
check(F(150, 900) == F(1, 6), "150/900 = 1/6")
# Beighton's steam experiment (Desaguliers pp. 533-534)
check(113 * 16 == 1808, "113 x 16 = 1808")
check(close(F(1808) / F("38.2"), 47.33, 0.005), "1808/38.2 = 47.33")
check(close(F("47.3") * 282, 13338.6, 0.05), "47.3 x 282 = 13338.6")
r_pint382 = F(1808 * 282) / (5 * F("38.2"))
r_pint8 = F(1808 * 282) / (5 * F(282, 8))
check(close(r_pint382, 2669.4, 0.05) and r_pint8 == F(14464, 5), "five pints: 2669.4 (38.2) or 2892.8 (282/8)")
check(close(F(1808 * 282) / F("38.2") / r_pint382, 5, 1e-12), "the printed ratio is 5 times the one on five pints")
print("steam per water: printed 13338; five pints of 38.2 ->", round(float(r_pint382), 1), "; of 282/8 = 35.25 ->", float(r_pint8))
check(F(282, 8) == F("35.25") and F(231, 8) == F("28.875"), "282/8 = 35.25 (printed 38,2); 231/8 = 28.875 (printed 28,87)")
# Modern steam: saturated vapour at 100 C, v_g = 1.6718 m3/kg [assumption: IAPWS-IF97]
check(close(F("1.6718") * RHO_W, 1671.8, 0.1), "modern ratio about 1672")
# Uncertainty of the steam ratio, method (d): five pints read as 4 1/2 to 5 1/2 (half the last unit)
lo, hi = F(1808 * 282) / (F(11, 2) * F("38.2")), F(1808 * 282) / (F(9, 2) * F("38.2"))
check(close(lo, 2426.7, 0.05) and close(hi, 2966.0, 0.05), "five pints +- 1/2: 2426.7 to 2966.0")
print("five pints +- 1/2 pint: ratio", round(float(lo), 1), "to", round(float(hi), 1))
# The sign after 10 lb 3 and 14 lb 13: ounce against dram
w282 = 282 * F("0.579") / 16                   # Smeaton's 0.579 oz per cubic inch (p. 111)
check(close(w282, 10.205, 0.001), "282 x 0.579 oz = 10.205 lb")
check(close(10 + F(3, 16), 10.1875, 1e-9) and close(10 + F(3, 256), 10.0117, 0.0001), "10 lb 3 oz = 10.1875; 10 lb 3 dr = 10.0117")
check(close(282 * RHO_W * INCH_M ** 3 / LB_KG, 10.188, 0.001), "modern: 282 cubic inches = 10.188 lb")
a_oz, a_dr = 14 + F(13, 16), 14 + F(13, 256)
check(close(a_oz, 14.8125, 1e-9) and close(a_dr, 14.0508, 0.0001), "14 lb 13 oz / 13 dr")
check(close(1 / a_oz, 1 / 14.8125, 1e-12), "1 lb = 1/14.81 (ounce) or 1/14.05 (dram) of the atmosphere; printed 1/15")
print("ounce reading: 10 lb 3 oz = 10.1875 (water 10.188 modern, 10.205 by Smeaton's 0.579); 1/", float(a_oz), "; dram reading 1/", round(float(a_dr), 2))
check(close(a_oz / F("0.49115"), 30.16, 0.01), "14 lb 13 oz = 30.16 in Hg (0.49115 lb per in-Hg on a sq in)")
# Beighton's table (p. 535): four rows
def row(bore):
    a = float(pi / 4) * bore ** 2
    gy = a * 36 / 282
    return gy, 2 * gy, gy * float(ale), 2 * gy * 16, 2 * gy * 16 * 60 / 63
printed = {12: (14.4, 28.8, 146, 462, 440), 7: (4.91, 9.8, 50.0, 157.1, 149.40),
           11: (12.13, 24, 123.5, 338, 369.33), 4.5: (2.02, 2.4, 20.5, 64.6, 60.60)}
for b in (12, 7, 11, 4.5):
    c = row(b)
    print(f"  bore {b}: computed gal/yd {c[0]:.3f}, gal/stroke {c[1]:.2f}, lb/yd {c[2]:.1f}, gal/min {c[3]:.1f}, hhd/h {c[4]:.2f}; printed {printed[b]}")
check(close(row(12)[0], 14.438, 0.001) and close(row(7)[0], 4.913, 0.001) and close(row(11)[0], 12.132, 0.001) and close(row(4.5)[0], 2.030, 0.001), "gal per yard of bore")
check(close(462 * 60 / 63, 440, 1e-9), "462 x 60/63 = 440")
check(close(369.33 * 63 / 60, 387.80, 0.005) and close(row(11)[3], 388.2, 0.1), "11-inch row: 369.33 hhd follows from about 388 gal/min, not 338")
check(close(338 * 60 / 63, 321.9, 0.05), "338 x 60/63 = 321.9")
check(close(157.1 * 60 / 63, 149.62, 0.005), "157.1 x 60/63 = 149.62 (printed 149.40)")
check(close(row(4.5)[1], 4.06, 0.005), "4 1/2-inch row: 4.06 gal a stroke (printed 2,4)")
r12, r7, r11, r45 = row(12), row(7), row(11), row(4.5)
check(close(r12[1], 28.88, 0.005) and close(r12[2], 147.1, 0.05) and close(r12[3], 462.0, 0.05) and close(r12[4], 440.0, 0.05), "12-inch row")
check(close(r7[1], 9.83, 0.005) and close(r7[2], 50.1, 0.05) and close(r7[3], 157.2, 0.05) and close(r7[4], 149.73, 0.005), "7-inch row")
check(close(r11[1], 24.26, 0.005) and close(r11[2], 123.6, 0.05) and close(r11[3], 388.2, 0.05) and close(r11[4], 369.73, 0.005), "11-inch row")
check(close(r45[0], 2.030, 0.0005) and close(r45[2], 20.7, 0.05) and close(r45[3], 65.0, 0.05) and close(r45[4], 61.88, 0.005), "4 1/2-inch row")
check(close(80.3 * 60 / 63, 76.48, 0.005), "5-inch row: 80.3 x 60/63 = 76.48 (printed 66.61)")
# The worked example: 7-inch bore, 90 yards, 27-inch cylinder
load = F(50) * 90
psi27 = float(load) / (pi / 4 * 27 ** 2)
d8 = sqrt(4 * float(load) / (8 * pi))
check(load == 4500 and close(psi27, 7.86, 0.005) and close(d8, 26.76, 0.005), "4500 lb on 27 in = 7.86 lb/sq in; 8 lb gives 26.76 in")
check(close(F("61.2") * 50, 3060, 1e-9), "7 3/4 row x 50 yards = 3060 lb (p. 467: 3000)")
# Belidor art. 1318 to 1322
area30 = PI7 / 4 * F(30, 12) ** 2
check(area30 == F(275, 56) and area30 == 4 + F(51, 56), "(22/7)/4 x (30/12)^2 = 4 51/56 exactly")
check(area30 * 2205 == F(86625, 8) and close(area30 * 2205, 10828.125, 1e-9), "x 2205 = 10828 1/8")
pump = PI7 / 4 * F(7, 12) ** 2 * 276 * 70
bache = PI7 / 4 * F(6, 12) ** 2 * 36 * 70
check(close(pump, 5165.4, 0.05) and bache == 495, "7 pouces x 276 pieds x 70 = 5165.4; 6 pouces x 36 x 70 = 495")
check(F(495) * F(3, 5) == 297 and 5165 + 297 == 5462, "495 x 3/5 = 297; 5165 + 297 = 5462")
check(5462 + 4000 == 9462 and 5165 + 4000 == 9165, "9462 against printed 9165")
check(10828 - 9165 == 1663 and 10828 - 9462 == 1366, "excess 1663 printed, 1366 computed")
check(close(F(10828, 9165), 1.1815, 0.0001) and close(F(10828, 9462), 1.1444, 0.0001), "ratios 1.18 and 1.14 < 6/5")
check(F(168, 48) == F(7, 2), "168/48 = 3.5 ('quatre fois')")
check(155 * 24 == 3720 and F(3720, 2) == 1860, "3720 muids a day; 1860 per muid of coal")
check(46 * 6 == 276, "46 toises = 276 pieds")
check(close(F(2205) / (70 * F(28, 12)), 13.5, 1e-9), "2205 = 28 pouces at mercury/water 13.5 and 70 livres")
check(close(70 * 14 * F(28, 12), 2286.7, 0.05), "28 pouces at 14 and 70: 2286.7")
# Output figures of art. 1320 under the muid = 8 cubic pieds = 288 pintes [assumption]
col = PI7 / 4 * F(7, 12) ** 2 * 90 * 60 / 8
check(close(col, 180.47, 0.01), "15 toises of 7 pouces a minute = 180.5 muids an hour")
check(close(F(25 * 15 * 60, 288), 78.1, 0.05), "25 pintes x 15 x 60 / 288 = 78.1 muids an hour")
print("art. 1320: printed 155 muids/h; column figure ->", round(float(col), 1), "; 25 pintes a stroke ->", round(25 * 15 * 60 / 288, 1))
# [comparison by this book] duty in English units from Belidor's printed 155 muids/h and 2 muids of coal
work_day = 3720 * 8 * 70 * 276                       # livre-pied
check(work_day == 574963200, "574 963 200 livre-pied a day")
k = (LIVRE_KG / LB_KG) * (PIED_M / F("0.3048"))
muid_coal_bu = 14 * PIED_M ** 3 / (WINCH_BUSHEL_IN3 * INCH_M ** 3)
duty = float(work_day / 2 * k / muid_coal_bu)
check(close(k, 1.15012, 0.0001) and close(muid_coal_bu, 13.618, 0.002), "1 livre-pied = 1.150 ft-lb; 1 muid of coal = 13.62 bushels")
check(close(duty / 1e6, 24.28, 0.01), "24.28 million ft-lb a bushel")
print("Belidor's figures in English units: ", round(duty / 1e6, 2), "million ft-lb per Winchester bushel")

# ===========================================================================
print("\n== 10. Episode 2.10: Blake, Fitz-Gerald, Smeaton ==")
# Blake (SymPy): equal accelerating force a; t = sqrt(2L/a); D^2 L = const
D1, D2, L1, a_ = sp.symbols("D1 D2 L1 a", positive=True)
L2 = D1 ** 2 * L1 / D2 ** 2
t1, t2 = sp.sqrt(2 * L1 / a_), sp.sqrt(2 * L2 / a_)
check(sp.simplify(t2 / t1 - D1 / D2) == 0, "Blake: t2/t1 = D1/D2")
check(sp.simplify((1 / t2) / (1 / t1) - D2 / D1) == 0, "lifts per time proportional to D")
# Fitz-Gerald
check(F(1, 2) * 6 == 3 and F(1, 2) * 24 == 12, "1/2 bushel an hour: 3 per 6 h, 12 per 24 h (Nov 1757: 8)")
check(1 + F(1, 6) == F(7, 6), "7/6")
# Smeaton specimen (pp. 110-113)
check(75 * 86 == 6450 and F(6450, 60) == F(215, 2), "75 x 86 = 6450; 107.5 in/s")
check(close(F("105.8") * F("0.579"), 61.26, 0.005), "105.8 x 0.579 = 61.26 oz")
check(close(F("3.83") * 21, 80.43, 1e-9) and close(F("80.43") * F(79, 2) / 12, 264.7, 0.05), "80.43; 264.7 lb a minute")
check(close(F("264.7") * 15, 3970.5, 1e-9), "3970")
check(8 + F(10, 16) + F(12, 16) == F(75, 8) and F(30 * 9, 2) == 135 and close(F(75, 8) * 135, 1265.6, 0.05), "9.375 x 135 = 1266")
# Specimen: velocity of the water from the head; 15 in for g = 32 to 32.2 ft/s^2 (g not printed)
v = 107.5 / 12
check(close(v ** 2 / (2 * 32) * 12, 15.05, 0.01) and close(v ** 2 / (2 * 32.2) * 12, 14.96, 0.01), "virtual head 14.96-15.05 in")
# Table I (p. 115): N, head, turns unloaded, virtual head, turns max, Leq (lb, oz), Lmax (lb, oz), water, P, E, P:E, v, L
T1 = [
 (1, 33, 88, "15.85", "30", (13, 10), (10, 9), "275", "4358", "1411", "3.24", "3.4", "7.75"),
 (2, 30, 86, "15.0", "30", (12, 10), (9, 6), "264.7", "3970", "1266", "3.2", "3.5", "7.4"),
 (3, 27, 82, "13.7", "28", (11, 2), (8, 6), "243", "3329", "1044", "3.15", "3.4", "7.5"),
 (4, 24, 78, "12.3", "27.7", (9, 10), (7, 5), "235", "2890", "901.4", "3.12", "3.55", "7.53"),
 (5, 21, 75, "11.4", "25.9", (8, 10), (6, 5), "214", "2439", "735.7", "3.02", "3.45", "7.32"),
 (6, 18, 70, "9.95", "23.5", (6, 10), (5, 5), "199", "1970", "561.8", "2.85", "3.36", "8.02"),
 (7, 15, 65, "8.54", "23.4", (5, 2), (4, 4), "178.5", "1524", "442.5", "2.9", "3.6", "8.3"),
 (8, 12, 60, "7.29", "22", (3, 10), (3, 5), "161", "1173", "328", "2.8", "3.77", "9.1"),
 (9, 9, 52, "5.47", "19", (2, 12), (2, 8), "134", "733", "213.7", "2.9", "3.65", "9.1"),
 (10, 6, 42, "3.55", "16", (1, 12), (1, 10), "114", "404.7", "117", "2.82", "3.8", "9.3"),
 (11, 24, 84, "14.2", "30.75", (13, 10), (10, 14), "342", "4890", "1505", "3.075", "3.66", "7.9"),
 (12, 21, 81, "13.5", "29", (11, 10), (9, 6), "297", "4009", "1223", "3.01", "3.62", "8.05"),
 (13, 18, 72, "10.5", "26", (9, 10), (8, 7), "285", "2993", "975", "3.25", "3.6", "8.75"),
 (14, 15, 69, "9.6", "25", (7, 10), (6, 14), "277", "2659", "774", "2.92", "3.62", "9"),
 (15, 12, 63, "8.0", "25", (5, 10), (4, 14), "234", "1872", "549", "2.94", "3.97", "8.7"),
 (16, 9, 56, "6.37", "23", (4, 0), (3, 13), "201", "1280", "390", "3.05", "4.1", "9.5"),
 (17, 6, 46, "4.25", "21", (2, 8), (2, 4), "167.5", "712", "212", "2.98", "4.55", "9"),
 (18, 15, 72, "10.5", "29", (11, 10), (9, 6), "357", "3748", "1210", "3.23", "4.02", "8.05"),
 (19, 12, 66, "8.75", "26.75", (8, 10), (7, 6), "330", "2887", "878", "3.05", "4.05", "8.1"),
 (20, 9, 58, "6.8", "24.5", (5, 8), (5, 0), "255", "1734", "541", "3.01", "4.22", "9.1"),
 (21, 6, 48, "4.7", "23.5", (3, 2), (3, 0), "228", "1064", "317", "2.99", "4.9", "9.6"),
 (22, 12, 68, "9.3", "27", (9, 2), (8, 6), "359", "3338", "1006", "3.02", "3.97", "9.17"),
 (23, 9, 58, "6.8", "26.25", (6, 2), (5, 13), "332", "2257", "686", "3.04", "4.52", "9.5"),
 (24, 6, 48, "4.7", "24.5", (3, 12), (3, 8), "262", "1231", "385", "3.13", "5.1", "9.35"),
 (25, 9, 60, "7.29", "27.3", (6, 12), (6, 6), "355", "2588", "783", "3.03", "4.55", "9.45"),
 (26, 6, 50, "5.03", "24.6", (4, 6), (4, 1), "307", "1544", "450", "2.92", "4.9", "9.3"),
 (27, 6, 50, "5.03", "26", (4, 15), (4, 9), "360", "1811", "534", "2.95", "5.2", "9.25"),
]
check(len(T1) == 27, "27 rows")
TOL = 0.005   # criterion of the frame: a printed Power or Effect that differs from the product of its own row by more than 0.5 %
rows_PE, rows_any = [], []
def lbs(t):
    return F(t[0]) + F(t[1], 16)
for (n, hd, tu, vh, tm, leq, lmax, wat, Pp, Ep, PE, vr, Lr) in T1:
    Pc = F(wat) * F(vh)
    Ec = lbs(lmax) * F(tm) * F(9, 2)
    dP = abs(Pc - F(Pp)) / Pc
    dE = abs(Ec - F(Ep)) / Ec
    vc = F(tm) / tu * 10
    Lc = lbs(lmax) / lbs(leq) * 10
    PEc = F(Ep) / F(Pp) * 10   # the printed P:E against the printed P and E
    flagPE = dP > TOL or dE > TOL
    flag_ratio = abs(vc - F(vr)) > F(5, 100) or abs(Lc - F(Lr)) > F(5, 100) or abs(PEc - F(PE)) > F(5, 100)
    if flagPE:
        rows_PE.append(n)
        print(f"  row {n}: P printed {Pp} computed {float(Pc):.1f} ({float(dP)*100:.2f} %); E printed {Ep} computed {float(Ec):.1f} ({float(dE)*100:.2f} %)")
    elif flag_ratio:
        print(f"  row {n}: ratios printed v {vr}, L {Lr}, P:E {PE}; computed v {float(vc):.2f}, L {float(Lc):.2f}, E/P of printed {float(PEc):.3f}")
    if flagPE or flag_ratio:
        rows_any.append(n)
    if n == 25:
        check(close(Ec, 783.2, 0.05), "row 25: 783.2 (p. 116 quotes 785)")
    if n in (4, 7, 16):
        check(close(dE * 100, {4: 1.11, 7: 1.12, 16: 1.16}[n], 0.005), f"row {n}: E {float(dE)*100:.2f} % below its product")
print("Table I: rows whose Power or Effect differs from its own product by more than 0.5 %:", rows_PE, len(rows_PE))
print("Table I: rows with any column (P, E beyond 0.5 %, or a ratio beyond 0.05) off:", rows_any, len(rows_any))
check(rows_PE == [1, 3, 4, 6, 7, 11, 13, 16, 18, 19, 20, 21, 22], "13 rows by the P/E criterion")
check(rows_any == [1, 3, 4, 6, 7, 8, 10, 11, 13, 16, 18, 19, 20, 21, 22], "15 rows with any column off")
# Smeaton pp. 166-168
check(close(F(130) * F("11.3") / 20, 73.45, 1e-9), "130 x 11.3/20 = 73.45")
check(close(F("73.45") * F("17.52"), 1286.8, 0.05) and close(F("73.45") * F("17.25"), 1267.0, 0.05), "x 17.52 = 1286.8; x 17.25 = 1267.0")
check(1287 * 3 == 3861 and 640 * 120 == 76800, "3861; 76800 = 640 x 120")
check(close(F(76800, 3861), 19.89, 0.005) and close(sqrt(76800 / 3861), 4.46, 0.005) and close(sqrt(19), 4.36, 0.005), "19.89; sqrt 4.46; sqrt 19 = 4.36")
check(close(63 * 282 * F("0.579") / 16, 642.9, 0.05), "63 ale gallons x 282 x 0.579/16 = 642.9 lb (Smeaton 640)")
man = 640 * 10
check(man == 6400 and 5 * man == 32000, "man 6400 ft-lb a minute; horse 32000")
griff = 32 * 112 * 6 * 16
check(griff == 344064 and close(F(griff, 32000), 10.75, 0.005), "Griff rising strokes: 344064 ft-lb a minute = 10.75 Smeaton horses")
check(close(F(griff, 6400), 53.76, 1e-9), "= 53.76 Smeaton men")
print("Smeaton: man = 640 lb x 10 ft a minute = 6400 ft-lb; horse = 5 men = 32000; Griff =", griff, "=", float(F(griff, 32000)), "horses")

# ===========================================================================
print("\n== 11. Calendar ==")
# 1699: Julian is 10 days behind; Britain went Gregorian in Sept 1752.
check(14 + 10 == 24, "14 Jun 1699 OS = 24 Jun 1699 NS; Amontons 20 Jun NS is 4 days earlier")
# 18th century: 11 days. 28 Feb 1737/8 OS + 11 days = 11 Mar 1738 NS (February 1738 has 28 days)
check(28 + 11 - 28 == 11, "28 Feb 1737/8 OS = 11 Mar 1738 NS")

print(f"\nPASS ({N_CHECKS} checks)")
