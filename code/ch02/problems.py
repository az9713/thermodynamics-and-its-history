"""Recompute every number of the Solutions of chapter 2 (ch02/chapter02.md, section "Solutions").
Usage (from ROOT): python -X utf8 code/ch02/problems.py      (prints PASS)
Data are the authors' printed values as the chapter quotes them: Huygens 1693 p. 321; Amontons 1699
(sigma = 14, 70 livres a cubic pied, 28 pouces); Papin 1688 (r = 1/5); Desaguliers 1744 pp. 482, 533 to 535;
Bélidor 1739 art. 1318 to 1319; Blake 1751; Smeaton 1759 pp. 110 to 113, 166 to 168.
"""
from fractions import Fraction as F
from math import pi, log, sqrt
import sympy as sp

N = 0
def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1

def near(x, y, tol):
    return abs(float(x) - float(y)) <= tol

# ---------------------------------------------------------------- Problem 2.1: the load with Amontons's own values
print("== Problem 2.1: (Lambda) with sigma = 14, 70 livres, 28 pouces, d = 1 pied ==")
col = F(14) * 70 * F(28, 12)                      # livres on one square pied
check(col == F(6860, 3) and near(col, 2286.667, 5e-4), "column on a square pied 2286 2/3")
L_pi = float(col) * pi / 4
L_22 = col * F(11, 14)
check(near(L_pi, 1795.94, 0.005) and L_22 == F(5390, 3) and near(L_22, 1796.667, 5e-4), "1795.94 and 1796 2/3")
check(near((L_pi - 1800) / 1800 * 100, -0.2253, 5e-4) and near((L_22 - 1800) / 1800 * 100, -0.185, 5e-4), "-0.23 %, -0.19 %")
bel = 2205 * F(11, 14)
check(near(2205 * pi / 4, 1731.80, 0.005) and near(bel, 1732.5, 1e-9), "Belidor 2205 on a circle of 1 pied")
check(near((1732.5 - 1800) / 1800 * 100, -3.75, 1e-9), "-3.75 %")
print(f"column {float(col):.3f}; Lambda {L_pi:.2f} (pi), {float(L_22):.3f} (22/7); Belidor {2205*pi/4:.2f}, {float(bel):.1f}")

# ---------------------------------------------------------------- Problem 2.2: Huygens's sixth against Papin's fifth
print("== Problem 2.2: kappa(r) = 1 - r + r ln r at r = 1/6 and 1/5 ==")
r = sp.symbols("r", positive=True)
kap = 1 - r + r * sp.log(r)
s = sp.symbols("s")
W = s + r * sp.log(1 - s)
check(sp.solve(sp.diff(W, s), s) == [1 - r], "best stroke s* = 1 - r")
check(sp.simplify(W.subs(s, 1 - r) - kap) == 0, "W(s*) = kappa(r)")
k6, k5 = float(kap.subs(r, sp.Rational(1, 6))), float(kap.subs(r, sp.Rational(1, 5)))
check(near(k6, 0.53471, 5e-6) and near(k5, 0.47811, 5e-6), "kappa(1/6), kappa(1/5)")
check(near(k6 / k5, 1.1184, 5e-5) and near(k6 - k5, 0.05659, 5e-6), "ratio 1.118, difference 0.0566")
# force at the start (1 - r): 5/6 and 4/5; the work is a smaller fraction than the starting force
check(near(k6 / (5 / 6), 0.64165, 5e-6) and near(k5 / (4 / 5), 0.59764, 5e-6), "work / starting force")
rstar = sp.nsolve(kap - sp.Rational(1, 2), r, 0.19)
check(near(rstar, 0.18668, 5e-6), "kappa = 1/2 at r = 0.1867 (2.53)")
print(f"kappa(1/6) = {k6:.5f}, kappa(1/5) = {k5:.5f}, ratio {k6/k5:.4f}")

# ---------------------------------------------------------------- Problem 2.3: Newcomen's rule below 8 inches
print("== Problem 2.3: N(d) for d = 1 to 8 with long hundreds of 112 and 120 lb ==")
def Nrule(d, c):
    q, rho = divmod(d * d, 10)
    return F(c * q + 10 * rho, d * d)
below11_112 = [d for d in range(1, 9) if Nrule(d, 112) < 11]
eq11_112 = [d for d in range(1, 9) if Nrule(d, 112) == 11]
above11_120 = [d for d in range(1, 9) if Nrule(d, 120) > 11]
check(below11_112 == [1, 2, 3, 4, 5, 7] and eq11_112 == [6], "112: below 11 at 1-5, 7; = 11 at 6")
check(above11_120 == [4, 5, 6, 7, 8], "120: above 11 from d = 4")
check(Nrule(5, 112) == F(274, 25) and Nrule(4, 112) == F(43, 4) and Nrule(7, 112) == F(538, 49), "N(5), N(4), N(7)")
check(Nrule(3, 120) == 10 and Nrule(4, 120) == F(45, 4), "120: N(3) = 10, N(4) = 11.25")
for d in range(1, 200):              # the closed forms of (2.181) for both hundreds
    q, rho = divmod(d * d, 10)
    check(Nrule(d, 112) == F(56, 5) - F(6, 5) * F(rho, d * d), "closed form 112")
    check(Nrule(d, 120) == 12 - 2 * F(rho, d * d), "closed form 120")
# cylinders of the chapter, 9.5 to 40 inches: d^2 >= 90.25, so rho <= 9 and both N lie in [11, 12]
for d in [x / 2 for x in range(19, 81)]:
    q, rho = divmod(d * d, 10)
    for c in (112, 120):
        Nd = (c * q + 10 * rho) / (d * d)
        check(11 <= Nd <= 12, f"N({d}) with {c} in [11, 12]")
print("112: N < 11 at", below11_112, "; N = 11 at", eq11_112, "; 120: N > 11 at", above11_120)

# ---------------------------------------------------------------- Problem 2.4: Beighton's ratio, the pint and the fill
print("== Problem 2.4: Beighton's beta with two pints; the feed and the fill that give 1671.8 ==")
num = 16 * 113 * 282
check(num == 509856, "16 x 113 x 282")
b382, b3525 = num / (5 * 38.2), num / (5 * 35.25)
check(near(b382, 2669.4, 0.05) and near(b3525, 2892.8, 0.05), "beta 2669.4, 2892.8")
vg = 1.6718 * 999.972
check(near(vg, 1671.75, 0.005), "bound 1671.8")
m382, m3525 = num / (38.2 * vg), num / (35.25 * vg)
check(near(m382, 7.98, 0.005) and near(m3525, 8.65, 0.005), "feed 7.98, 8.65 pints")
phi382, phi3525 = vg / b382, vg / b3525
check(near(phi382, 0.6263, 5e-5) and near(phi3525, 0.5779, 5e-5), "fill 0.626, 0.578")
check(near(113 * phi382, 70.77, 0.005), "70.8 gallons a stroke")
print(f"beta {b382:.1f} / {b3525:.1f}; feed {m382:.2f} / {m3525:.2f}; fill {phi382:.4f} / {phi3525:.4f}")

# ---------------------------------------------------------------- Problem 2.5: Blake's gain with a fixed part of the cycle
print("== Problem 2.5: d2 = 2 d1, equal content; descents 2 s; tau = 3 s; the three mass cases ==")
td1, tau = 2.0, 3.0
td2 = {"i": td1 / 2, "ii": td1 / 4, "iii": td1}     # t_d as 1/d, 1/d^2, constant
gain = {k: (td1 + tau) / (v + tau) for k, v in td2.items()}
check(near(gain["i"], 1.25, 1e-12) and near(gain["ii"], 10 / 7, 1e-12) and gain["iii"] == 1, "1.25, 1.4286, 1")
check(near(td1 / td2["i"], 2, 1e-12) and near(td1 / td2["ii"], 4, 1e-12), "tau = 0: 2 and 4")
# tau at which case (i) keeps half of its gain over 1: (2 + tau)/(1 + tau) = 1.5
t = sp.symbols("t", positive=True)
check(sp.solve(sp.Eq((2 + t) / (1 + t), sp.Rational(3, 2)), t) == [1], "tau = 1 s halves the gain")
print("gains:", {k: round(v, 4) for k, v in gain.items()})

# ---------------------------------------------------------------- Problem 2.6: Smeaton's specimen with the modern g
print("== Problem 2.6: Smeaton's row 2 with g = 9.80665 m/s^2 ==")
v = 75 * 86 / 60                                  # in a second
check(near(v, 107.5, 1e-12), "107.5 in/s")
g_in = 9.80665 / 0.0254
hv = v * v / (2 * g_in)
check(near(g_in, 386.0886, 5e-4) and near(hv, 14.966, 5e-4), "h_v = 14.966 in")
water = 105.8 * 0.579 / 16 * 21 * 39.5 / 12
check(near(water, 264.65, 0.005), "264.65 lb a minute (printed 264.7)")
Pi_mod = water * hv
check(near(Pi_mod, 3960.8, 0.05) and near((Pi_mod - 3970) / 3970 * 100, -0.233, 5e-4), "Power 3960.8, -0.23 %")
E = (8 + 22 / 16) * 30 * 4.5
check(near(E, 1265.625, 1e-9), "Effect 1265.6")
check(near(E / 3970, 0.3188, 5e-5) and near(E / Pi_mod, 0.3195, 5e-5), "ratio 0.319")
print(f"h_v {hv:.3f} in; Power {Pi_mod:.1f}; Effect {E:.1f}; E/Pi {E/3970:.4f}, {E/Pi_mod:.4f}")

# ---------------------------------------------------------------- Problem 2.7: Bélidor's 6 to 5
print("== Problem 2.7: Belidor's rods and piston under his rule of 6 to 5 ==")
Lam = F(275, 56) * 2205
check(Lam == F(86625, 8), "Lambda = 10828 1/8 livres")
Rmax = Lam * 5 / 6
check(near(Rmax, 9023.44, 0.005), "R <= 9023.4")
X_full, X_print = Rmax - 5165 - 297, Rmax - 5165
check(near(X_full, 3561.44, 0.005) and near(X_print, 3858.44, 0.005), "rods 3561.4, 3858.4")
A_need = F(6, 5) * 9462 / 2205
d2 = A_need * 4 * F(7, 22)
d_pied = sqrt(d2)
check(near(A_need, 5.14939, 5e-5) and near(d_pied * 12, 30.720, 5e-4), "A 5.149 sq pied, d 30.72 pouces")
check(near(float(Lam) / 9462, 1.1444, 5e-5), "ratio 1.144")
print(f"Lambda {float(Lam):.3f}; Rmax {float(Rmax):.2f}; rods {float(X_full):.2f} / {float(X_print):.2f}; d {d_pied*12:.3f} pouces")

# ---------------------------------------------------------------- Problem 2.8: Griff in Smeaton's horses
print("== Problem 2.8: Griff rising strokes in Smeaton's horses, two hundreds, two hogsheads ==")
work112, work120 = 32 * 112 * 6 * 16, 32 * 120 * 6 * 16
check(work112 == 344064 and work120 == 368640, "344064, 368640 lb.ft a minute")
check(near(work112 / 32000, 10.752, 1e-9) and near(work120 / 32000, 11.52, 1e-9), "10.752, 11.52 horses")
check(near(work112 / 6400, 53.76, 1e-9) and near(work120 / 6400, 57.6, 1e-9), "53.76, 57.60 men")
check(640 * 120 == 76800, "76 800 lb.in")
hog = 63 * 282 * 0.579 / 16
check(near(hog, 642.9, 0.05), "hogshead 642.9 lb")
horse_h = hog * 10 * 5
check(near(horse_h, 32145, 1), "horse 32 145 lb.ft")
check(near(work112 / horse_h, 10.70, 0.005) and near(work120 / horse_h, 11.47, 0.005), "10.70, 11.47 horses")
# the load of p. 468: 5800 lb against 48 x 112 = 5376 and 48 x 120 = 5760 for the 48 hundred of the rule
check(48 * 112 + 40 == 5416, "112: 5416 lb at 22 inches")
check(48 * 112 == 5376 and 48 * 120 == 5760 and 48 * 120 + 40 == 5800, "48 hundred, and 5800 with the 40 lb")
check(near(work120 / work112, 1.0714, 5e-5) and near(642.9 / 640, 1.0045, 5e-5), "7.1 % and 0.45 %")
check(Nrule(8, 112) == F(712, 64), "N(8) = 11.125")
print(f"112: {work112/32000:.3f} horses; 120: {work120/32000:.2f}; with 642.9 lb: {work112/horse_h:.2f}, {work120/horse_h:.2f}")

print(f"{N} checks")
print("PASS")
