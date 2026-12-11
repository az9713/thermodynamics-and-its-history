# code/ch02/ep24_steam.py -- every number and derivation of episode 2.4 (ch02/ep24.md):
# Papin, Acta Eruditorum, August 1690, pp. 410 to 414, and the Fasciculus of 1695.
# Exact arithmetic with fractions.Fraction; SymPy for (2.63), (2.67), (2.68), (2.69);
# float only for pi, logarithms, square roots and the IAPWS-IF97 saturation equation (marked).
# Data typed inline from EVIDENCE.md REPORT 7.1 (page maps P1690, P1695) and from the page
# images read for this episode (s1id13206560 leaves 436, 439, 440, 442).
# Modern data [assumption]: IAPWS-IF97 saturation-pressure equation (region 4, eq. 30);
# densities and conversions as in code/ch02/units.py section 0 (typed again here, not imported).
# Run from ROOT:  python -X utf8 code/ch02/ep24_steam.py      (prints PASS at the end)
from fractions import Fraction as F
from math import pi, sqrt
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


# ---------------------------------------------------------------------------
print("== A. Printed numbers of 1690 p. 412 and 1695 pp. 57 to 63 ==")
L_1PES = 2000          # "aequiponderare ferme bis mille libras" on a tube of 1 pes
L_2PES = 8000          # "fere pondus fore octies mille librarum" on 2 pedes
TUBE_WT = 40           # "pondus vix 40 libras"
LIFT = 4               # "ad altitudinem 4 pedum"
TRIAL_D = F(5, 2)      # "diameter 2 1/2 digitos non excedit"
TRIAL_LOAD = 60        # "sexaginta tamen libras in altum evehit"
FULL_1688 = 300        # 1690 p. 410: "300 librae debuissent attolli" (the 1688 tube AA)
D_1688 = 5             # 1688 p. 498: AA "diameter 5 digitorum"
T1690, T1695 = 60, 15  # one minute (1690 p. 412); "quindecim secunda" (1695 p. 63)

# (2.63) the square law against the printed word "triplicata"
d, k, sig, w, H = sp.symbols("d k sigma varpi_w H", positive=True)
Lam = sp.pi / 4 * d ** 2 * sig * w * H                     # (Lambda), proved as (2.3) in 2.1
check(sp.simplify(Lam.subs(d, k * d) / Lam - k ** 2) == 0, "(2.63) Lambda(k d)/Lambda(d) = k^2")
check(L_1PES * 2 ** 2 == L_2PES, "(2.63) 2000 x 4 = 8000: the printed numbers follow the square")
check(L_1PES * 2 ** 3 == 16000, "(2.63) a cube law would give 16000")
print("(2.63) square: 2000 x 2^2 =", L_1PES * 4, "(printed 8000); cube: 2000 x 2^3 =", L_1PES * 8)
# the duplicate (square) ratio of the diameters is the ratio of the areas
check(sp.simplify((sp.pi / 4 * (2 * d) ** 2) / (sp.pi / 4 * d ** 2)) == 4, "area ratio 4")

# (2.64) load to weight of tube
check(F(L_1PES, TUBE_WT) == 50, "(2.64) 2000/40 = 50")
# (2.65) the minute and the fifteen seconds
check(F(T1690, T1695) == 4, "(2.65) 60/15 = 4")
# design output of p. 412
check(L_2PES * LIFT == 32000, "8000 x 4 = 32000 libra-pes a minute")
print("(2.64) 2000/40 =", F(L_1PES, TUBE_WT), "; (2.65) 60 s/15 s =", F(T1690, T1695),
      "; 8000 x 4 =", L_2PES * LIFT, "libra-pes a minute")

# (2.66) if 60 were the full load: digiti in a pes at most
D60 = float(TRIAL_D) * sqrt(L_1PES / TRIAL_LOAD)                 # float: sqrt
check(close(D60, 14.43, 0.005), "(2.66) 2.5 sqrt(2000/60) = 14.43")
check(close(L_1PES / (pi / 4), 2546.48, 0.01), "2000/(pi/4) = 2546.48 a square pes")
print("(2.66) digiti a pes at most", round(D60, 3), "; 2000 libras on 1 pes =", round(L_1PES / (pi / 4), 2),
      "libras a square pes")

# (2.62) the square law inside one unit: 1688 tube (5 digiti, 300) -> 2 1/2 digiti
L_trial = FULL_1688 * (TRIAL_D / D_1688) ** 2
check(L_trial == 75, "(2.62) 300 x (1/2)^2 = 75 libras")
check(F(TRIAL_LOAD) / L_trial == F(4, 5), "(2.62) 60/75 = 4/5")
D300 = D_1688 * sqrt(L_1PES / FULL_1688)                         # float: sqrt
check(close((D300 / D60) ** 2, 0.8, 1e-12), "(2.62) (12.91/14.43)^2 = 4/5: the same fact")
check((1 - F(1, 5)) * L_trial == TRIAL_LOAD, "(2.62) (1 - 1/5) x 75 = 60")
print("(2.62) 300 x (2.5/5)^2 =", L_trial, "; 60/75 =", F(TRIAL_LOAD) / L_trial,
      "; (12.91/14.43)^2 =", round((D300 / D60) ** 2, 6))

# ---------------------------------------------------------------------------
print("\n== B. (2.67) The load on a 1-pes (1-pied, 1-foot) circle from a barometer height ==")
# (Lambda) = pi/4 d^2 sigma varpi_w H. Three unit systems that the chapter head defines.
# (i) Huygens's data (OC XXII): H = 27 1/2 pouces, varpi_w = 72 livres a cubic pied; sigma = 14 (Amontons)
L_huy = float(pi / 4) * float(F(55, 2) / 12) * 72 * 14          # float: pi
check(close(L_huy, 1814.3, 0.05), "(2.67)(i) 1814.3 livres")
# (ii) Amontons's data: H = 28 pouces, varpi_w = 70 livres, sigma = 14
L_amo = float(pi / 4) * float(F(28, 12)) * 70 * 14
check(close(L_amo, 1795.9, 0.05), "(2.67)(ii) 1795.9 livres")
# (iii) modern Paris units [assumption]: pied 4500/13853 m, livre 0.489506 kg, Hg 13595.1 kg/m3, 28 pouces
PIED_M = F(4500, 13853); LIVRE = F("0.489506"); RHO_HG = F("13595.1"); RHO_W = F("999.972")
INCH = F("0.0254"); LB = F("0.45359237")
L_par = float(pi / 4) * float(PIED_M ** 2 * (F(28, 12) * PIED_M) * RHO_HG / LIVRE)
check(close(L_par, 1744.6, 0.05), "(2.67)(iii) 1744.6 livres at 28 pouces")
# (iv) English units [assumption]: 30 inches of mercury, a circle of 1 foot, lb avoirdupois
L_eng = float(pi / 4) * float((12 * INCH) ** 2 * (30 * INCH) * RHO_HG / LB)
check(close(L_eng, 1666.4, 0.05), "(2.67)(iv) 1666.4 lb at 30 in")
print("(2.67) Lambda(1 unit of foot):  Huygens", round(L_huy, 1), "; Amontons", round(L_amo, 1),
      "; Paris modern 28 pouces", round(L_par, 1), "livres;  English 30 in", round(L_eng, 1), "lb")
# The barometer height that 2000 would need in each system: H2000 = H x 2000/Lambda
H_huy = 27.5 * 2000 / L_huy; H_amo = 28 * 2000 / L_amo; H_par = 28 * 2000 / L_par; H_eng = 30 * 2000 / L_eng
check(close(H_huy, 30.32, 0.005) and close(H_amo, 31.18, 0.005) and close(H_par, 32.10, 0.005)
      and close(H_eng, 36.00, 0.005), "(2.67) heights 30.32, 31.18, 32.10 pouces; 36.00 in")
print("       height for 2000:", round(H_huy, 2), round(H_amo, 2), round(H_par, 2), "pouces;", round(H_eng, 2), "in")
for nm, v in (("Huygens", L_huy), ("Amontons", L_amo), ("Paris", L_par), ("English", L_eng)):
    print(f"       2000/{nm} = {2000 / v:.4f}")
check(close(2000 / L_huy, 1.1024, 0.00005) and close(2000 / L_amo, 1.1136, 0.00005)
      and close(2000 / L_par, 1.1464, 0.00005) and close(2000 / L_eng, 1.2002, 0.00005), "(2.67) ratios")
# SymPy: H = Lambda/(pi/4 d^2 sigma varpi_w) is the inverse of (Lambda)
Lsym = sp.symbols("Lambda_0", positive=True)
check(sp.simplify(sp.solve(sp.Eq(Lam, Lsym), H)[0] - 4 * Lsym / (sp.pi * d ** 2 * sig * w)) == 0, "(2.67) inverse")

# ---------------------------------------------------------------------------
print("\n== C. Layer 2: (2.68), (2.69) the gas left under the piston ==")
u, s, h, A, P0, pv, pa0 = sp.symbols("u s h A p_0 p_v p_a0", positive=True)
LamP = P0 * A
p_air = pa0 / (1 - u)                    # air: fixed quantity, (H) at the wall temperature
p_in = pv + p_air                        # sum of partial pressures; vapour saturated at T
Fnet = (P0 - p_in) * A
check(sp.simplify(Fnet.subs(u, 0) - LamP * (1 - (pv + pa0) / P0)) == 0, "(2.69) load at u = 0")
check(sp.simplify(Fnet - LamP * (1 - pv / P0 - (pa0 / P0) / (1 - u))) == 0, "(2.69) force along the stroke")
ustar = sp.solve(sp.Eq(Fnet, 0), u)
check(len(ustar) == 1 and sp.simplify(ustar[0] - (1 - pa0 / (P0 - pv))) == 0, "(2.68) u* = 1 - p_a0/(p0 - p_v)")
Wg = LamP * h * ((1 - pv / P0) * s + (pa0 / P0) * sp.log(1 - s))
check(Wg.subs(s, 0) == 0 and sp.simplify(sp.diff(Wg, s) - h * Fnet.subs(u, s)) == 0, "(2.68) W(s)")
# reduces to (2.45) for p_v = 0, p_a0 = r p0
r = sp.symbols("r", positive=True)
check(sp.simplify(Wg.subs({pv: 0, pa0: r * P0}) - LamP * h * (s + r * sp.log(1 - s))) == 0, "(2.68) -> (2.45)")
# with p_a0 = 0 the force is the same at every u: Papin's "aequali vi usque ad fundum" (p. 410)
check(sp.diff(Fnet.subs(pa0, 0), u) == 0, "(2.68) p_a0 = 0: force independent of u")
# the bottom test: u* >= 1 - delta  <=>  p_a0 <= delta (p0 - p_v)
dl = sp.symbols("delta", positive=True)
check(sp.simplify((1 - ustar[0]) - pa0 / (P0 - pv)) == 0, "(2.68) 1 - u* = p_a0/(p0 - p_v)")
# Wmax with both: s* = u*, Wmax = Lambda h [(1 - pv/p0) s* + (pa0/p0) ln(1 - s*)]
print("(2.69) F(u) = Lambda [1 - p_v/p0 - (p_a0/p0)/(1-u)];  (2.68) u* = 1 - p_a0/(p0 - p_v)")

# ---------------------------------------------------------------------------
print("\n== D. (2.70) The vapour alone: IAPWS-IF97 saturation pressure [assumption: modern data] ==")
n = [None, 0.11670521452767e4, -0.72421316703206e6, -0.17073846940092e2, 0.12020824702470e5,
     -0.32325550322333e7, 0.14915108613530e2, -0.48232657361591e4, 0.40511340542057e6,
     -0.23855557567849, 0.65017534844798e3]


def psat_kpa(t_c):                                               # float: IAPWS-IF97 eq. 30
    T = t_c + 273.15
    th = T + n[9] / (T - n[10])
    a = th ** 2 + n[1] * th + n[2]
    b = n[3] * th ** 2 + n[4] * th + n[5]
    c = n[6] * th ** 2 + n[7] * th + n[8]
    return (2 * c / (-b + sqrt(b * b - 4 * a * c))) ** 4 * 1000.0


P_ATM = 101.325
frame = {20: 0.9769, 40: 0.9271, 60: 0.8031, 80: 0.5321, 100: -0.0009}
for t, fr in frame.items():
    p = psat_kpa(t)
    v = 1 - p / P_ATM
    print(f"  wall {t:3d} C: p_v = {p:8.4f} kPa = {p / P_ATM:.4f} atm; 1 - p_v/p0 = {v:.4f}")
    check(close(v, fr, 0.00006), f"(2.70) {t} C: {fr}")
# check the equation against the IAPWS-IF97 verification values: T = 300 K -> 3.53658941e-3 MPa
check(close(psat_kpa(300 - 273.15), 3.53658941, 1e-6), "IAPWS-IF97 verification value at 300 K")
p_tp = psat_kpa(0.01)
check(close(p_tp, 0.61166, 0.00005), "triple point 0.611657 kPa")
check(close(1 - p_tp / P_ATM, 0.99396, 0.000005), "(2.70) 0.01 C: 0.99396")
print(f"  wall 0.01 C: p_v = {p_tp:.5f} kPa; 1 - p_v/p0 = {1 - p_tp / P_ATM:.5f}")
# the wall temperature at which p_v = p0/5 (the fifth of (2.62)), by bisection
lo, hi = 50.0, 70.0
for _ in range(80):
    mid = (lo + hi) / 2
    if psat_kpa(mid) < P_ATM / 5:
        lo = mid
    else:
        hi = mid
check(close(lo, 60.34, 0.01), "(2.70) p_v = p0/5 at 60.34 C")
print(f"  p_v = p0/5 = {P_ATM / 5:.3f} kPa at a wall of {lo:.2f} C")
# the boiling point at p0: 1 - p_v/p0 = 0 at about 99.97 C
lo, hi = 99.0, 101.0
for _ in range(80):
    mid = (lo + hi) / 2
    if psat_kpa(mid) < P_ATM:
        lo = mid
    else:
        hi = mid
check(close(lo, 99.97, 0.01), "p_v = p0 at 99.97 C")
print(f"  p_v = p0 at {lo:.2f} C (no load)")

print("\n== E. Numbers stated in the text of ep24.md ==")
check(F(75) - 60 == 15, "(2.62) 75 - 60 = 15 libras")
check(close((2000 / L_huy - 1) * 100, 10.24, 0.005) and close((2000 / L_eng - 1) * 100, 20.02, 0.005),
      "(2.67) 2000 above the load by 10.24 % to 20.02 %")
check(close((1 - 0.99396) * 100, 0.604, 0.0005), "(2.70) vapour at 0.01 C takes 0.604 % of the load")
check(F(2000, 1800) == F(10, 9) and close(2000 / 1800, 1.111, 0.0005), "(2.6) 2000/1800 = 10/9 = 1.111")
print("(2.62) 75 - 60 = 15 ; (2.67) excess", round((2000 / L_huy - 1) * 100, 2), "% to",
      round((2000 / L_eng - 1) * 100, 2), "% ; (2.70) 0.604 % ; 2000/1800 = 1.111")

print("\n", N, "checks.  PASS")
