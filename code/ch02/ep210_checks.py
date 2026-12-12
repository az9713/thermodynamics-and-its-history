# code/ch02/ep210_checks.py -- every number and derivation of ch02/ep210.md
# (episode 2.10: Blake 1751, Fitz-Gerald 1757 and 1758, Smeaton 1759).
# Exact arithmetic with fractions.Fraction where the sources print fractions or
# decimal commas; SymPy for the derivations (2.221) to (2.223a), (2.227), (2.240)
# to (2.242); float only for pi and square roots (marked).
# Data typed inline from the page images read for this episode (Blake pp. 197-201;
# Fitz-Gerald pp. 53-57, 370-374, 727; Smeaton pp. 105-106, 115, 116, 122, 123,
# 166-168) and from EVIDENCE.md REPORT 7.3 (Smeaton pp. 110-113, not re-read).
# Run from ROOT:  python -X utf8 code/ch02/ep210_checks.py      (prints PASS at the end)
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


# ===========================================================================
print("== 1. Blake 1751 ==")
x, t, h, al, lam, xi, tau = sp.symbols("x t h alpha lambda xi tau", positive=True)
# (2.221) constant accelerative force alpha from rest: x = alpha t^2/2, so t(h) = sqrt(2h/alpha)
th = sp.sqrt(2 * h / al)
check(sp.simplify(al * th ** 2 / 2 - h) == 0, "(2.221) x(t_h) = h")
# (2.222) equal content V = (pi/4) d^2 h: h2/h1 = (d1/d2)^2, so t2/t1 = d1/d2, lifts per time as d
d1, d2, h1, V = sp.symbols("d1 d2 h1 V", positive=True)
h2 = d1 ** 2 * h1 / d2 ** 2
check(sp.simplify(sp.pi / 4 * d2 ** 2 * h2 - sp.pi / 4 * d1 ** 2 * h1) == 0, "equal content")
r = sp.simplify(sp.sqrt(2 * h2 / al) / sp.sqrt(2 * h1 / al))
check(sp.simplify(r - d1 / d2) == 0, "(2.222) t2/t1 = d1/d2")
check(sp.simplify(1 / r - d2 / d1) == 0, "(2.222) lifts per time as d")
# Blake p. 200: ET^2 x EW = MA^2 x AN  =>  sqrt(EW) : sqrt(AN) = MA : ET
ET, EW, MA, AN = sp.symbols("ET EW MA AN", positive=True)
EWs = MA ** 2 * AN / ET ** 2
check(sp.simplify(sp.sqrt(EWs) / sp.sqrt(AN) - MA / ET) == 0, "Blake p. 200 algebra")

# (2.223) speed lemma: v dv/dx = alpha(x)  <=>  v^2 = 2 int_0^x alpha  (chain rule)
af = sp.Function("alpha")
Vf = sp.Function("v")
s_ = sp.symbols("s", positive=True)
v2 = 2 * sp.Integral(af(s_), (s_, 0, x))
check(sp.simplify(sp.diff(v2, x) / 2 - af(x)) == 0, "(2.223) d(v^2/2)/dx = alpha")
# (2.223a) similarity: alpha_2(lam*xi) = alpha_1(xi) gives v_2(lam*xi)^2 = lam v_1(xi)^2 and t_2 = sqrt(lam) t_1.
# Symbolic check of the substitution x = lam*xi in both integrals:
a1 = sp.Function("a1")
u = sp.symbols("u", positive=True)
lhs = sp.Integral(a1(s_ / lam), (s_, 0, lam * xi)).transform(s_, (lam * u, u))
check(sp.simplify(lhs - lam * sp.Integral(a1(u), (u, 0, xi))) == 0, "(2.223a) int_0^{lam xi} a1(s/lam) ds = lam int_0^xi a1")
# Time integral: t_2 = int_0^{lam h1} dx / v_2(x), v_2(lam u) = sqrt(lam) v_1(u)
v1 = sp.Function("v1")
T2 = sp.Integral(1 / (sp.sqrt(lam) * v1(s_ / lam)), (s_, 0, lam * h1)).transform(s_, (lam * u, u))
check(sp.simplify(T2 - sp.sqrt(lam) * sp.Integral(1 / v1(u), (u, 0, h1))) == 0, "(2.223a) t_2 = sqrt(lam) t_1")
# Numerical example of (2.223a) with a straight resistance line, as in Blake's figure (net force falls
# linearly and changes sign at O): alpha_1(x) = c0 - c1 x on 0 <= x <= 1 (c0 = 1, c1 = 1.5: O at 2/3).
import mpmath as mp
c0, c1 = mp.mpf(1), mp.mpf("1.5")
def T_of(lmb):
    al2 = lambda X: c0 - c1 * X / lmb
    v = lambda X: mp.sqrt(2 * (c0 * X - c1 * X ** 2 / (2 * lmb)))
    return mp.quad(lambda X: 1 / v(X), [0, lmb * 2 / 3, lmb])
T1n = T_of(1)
for lmb in (mp.mpf(4), mp.mpf("0.25")):
    check(abs(T_of(lmb) / T1n - mp.sqrt(lmb)) < mp.mpf("1e-10"), "linear profile: t scales as sqrt(lambda)")
check(c0 - c1 * 1 < 0 and c0 * 1 - c1 / 2 > 0, "linear profile: force negative at the bottom, speed still positive")
print("  linear profile, time for unit stroke:", mp.nstr(T1n, 6))

# (2.240), (2.241): moving mass referred to the piston. xi'' = Lam1*f(xi)/M with M = (m_p h^2 + m_w S^2)/V-type factor.
# If xi0(tau) solves xi0'' = f(xi0), then xi(t) = xi0(t/sqrt(M)) solves xi'' = f(xi)/M: times scale as sqrt(M).
M = sp.symbols("M", positive=True)
xi0 = sp.Function("xi0")
fF = sp.Function("f")
expr = sp.diff(xi0(t / sp.sqrt(M)), t, 2)
check(sp.simplify(expr - sp.Subs(sp.diff(xi0(tau), tau, 2), tau, t / sp.sqrt(M)).doit() / M) == 0, "(2.241) time scaling sqrt(M)")
# Equation of motion of the referred system, from the kinetic energy (1/2)(m_p + k^2 m_w) xdot^2 (Lagrange, one coordinate):
mp_, mw, k, Wl, Lam, S, hh, Vc, Pi0 = sp.symbols("m_p m_w k W Lambda S h V Pi0", positive=True)
q = sp.Function("q")
Tkin = sp.Rational(1, 2) * (mp_ + k ** 2 * mw) * sp.diff(q(t), t) ** 2
lag = sp.diff(sp.diff(Tkin, sp.diff(q(t), t)), t)
check(sp.simplify(lag - (mp_ + k ** 2 * mw) * sp.diff(q(t), t, 2)) == 0, "(2.240) referred mass m_p + k^2 m_w")
# Equal water per lift: k h = S; area A = V/h; load of the pump per unit area k W / A = S W / V, independent of h
A = Vc / hh
kk = S / hh
check(sp.simplify(kk * Wl / A - S * Wl / Vc) == 0, "(2.240) pump load per unit area independent of h")
# Lambda = Pi0 * A (Pi0: load of one air on a unit area). xi'' = Lambda f / (h (m_p + k^2 m_w)) = Pi0 V f / (m_p h^2 + m_w S^2)
xi_dd = Pi0 * A * fF(xi) / (hh * (mp_ + kk ** 2 * mw))
check(sp.simplify(xi_dd - Pi0 * Vc * fF(xi) / (mp_ * hh ** 2 + mw * S ** 2)) == 0, "(2.241) xi'' = Pi0 V f/(m_p h^2 + m_w S^2)")
mu = sp.symbols("mu", positive=True)
Mcase1 = sp.simplify((mu * Vc / hh * hh ** 2) / (Pi0 * Vc))   # m_p = mu A, m_w = 0
check(sp.simplify(Mcase1 - mu * hh / Pi0) == 0, "case (i): M proportional to h, t as sqrt(h) (Blake)")
Mcase2 = (mp_ * hh ** 2) / (Pi0 * Vc)                       # m_p fixed, m_w = 0
check(sp.simplify(sp.sqrt(Mcase2.subs(hh, 4 * h1)) / sp.sqrt(Mcase2.subs(hh, h1)) - 4) == 0, "case (ii): t as h")
Mcase3 = (mw * S ** 2) / (Pi0 * Vc)                         # m_p = 0
check(sp.diff(Mcase3, hh) == 0, "case (iii): t independent of h")
# (2.242) a fixed time tau per cycle besides the descent: rate ratio (t1+tau)/(t2+tau), t1 > t2, falls from t1/t2 to 1
ta, tb = sp.symbols("t_a t_b", positive=True)
g = (ta + tau) / (tb + tau)
check(sp.simplify(sp.diff(g, tau) - (tb - ta) / (tb + tau) ** 2) == 0, "(2.242) derivative sign")
check(sp.limit(g, tau, sp.oo) == 1 and g.subs(tau, 0) == ta / tb, "(2.242) limits")
# Example: d2/d1 = 2, descent 2 s in the narrow cylinder, 1 s in the broad one, tau = 3 s: ratio 5/4 not 2
check(F(2 + 3, 1 + 3) == F(5, 4), "(2.242) example 5/4")
print("  (2.242) example: descent 2 s and 1 s, fixed part 3 s: strokes a minute in the ratio 5/4 = 1.25, not 2")

# ===========================================================================
print("\n== 2. Fitz-Gerald 1757 and 1758 ==")
check(F(1, 2) * 6 == 3, "1/2 bushel an hour x 6 h = 3 (p. 57: 'between two and three' per six hours)")
check(F(1, 2) * 24 == 12 and 12 - 8 == 4, "1/2 x 24 = 12 against 8 per 24 h (p. 373)")
check(F(8, 24) == F(1, 3), "8 bushels in 24 h = 1/3 bushel an hour")
check(F(2, 6) == F(1, 3) and F(3, 6) == F(1, 2), "2 to 3 bushels per 6 h = 1/3 to 1/2 bushel an hour")
check(1 + F(1, 6) == F(7, 6), "about 1/6 more steam: 7/6")
check(F(1, 10) == F(1, 10), "steam never above 1/10 stronger or weaker than air (p. 53)")
# (2.226) bellows: 1400 lb on a board of at least a 3-ft circle (the new bellows 'somewhat larger')
area3 = pi / 4 * 36 ** 2                      # square inches (float: pi)
pb = 1400 / area3
check(close(area3, 1017.88, 0.01) and close(pb, 1.375, 0.001), "1400 lb on a 3-ft circle: 1.375 lb per square inch")
check(1.375 < pb <= 1.376, "upper bound printed as 1.376 (1400/1017.876 = 1.37541; review A, N12)")
check(close(686 / 704, 0.97443, 0.000005) and close(38 / 39, 0.97436, 0.000005), "686/704 = 0.97443 against 38/39 = 0.97436")
pb400 = 400 / area3
check(close(pb400, 0.393, 0.001), "400 lb: 0.393 lb per square inch")
# head of water over the holes, with Smeaton's 0.579 oz a cubic inch (p. 111)
w_in = F("0.579") / 16                         # lb per cubic inch
check(close(24 * w_in, 0.868, 0.001) and close(4 * w_in, 0.145, 0.001) and close(12 * w_in, 0.434, 0.001) and close(6 * w_in, 0.217, 0.001),
      "water heads 24, 12, 6, 4 in: 0.868, 0.434, 0.217, 0.145 lb per sq in")
print("  bellows: 1400 lb / 1017.88 sq in =", round(pb, 3), "lb per sq in; 24 in of water =", round(float(24 * w_in), 3))
check(close(1400 / 1.145, 1222.7, 0.05), "1400/1.145 = 1223 sq in")
check(close(1 + float(4 * w_in), 1.145, 0.001), "1 lb + 4 in of water = 1.145 lb per sq in")
check(F(14000, 4000) == F(7, 2), "14000/4000 = 3.5 (p. 374)")
check(1757 - 1744 == 13, "thirteen years from 1744 to 1757")
dd = sp.symbols("d", positive=True)
check(sp.simplify((sp.pi * dd) / (sp.pi / 4 * dd ** 2) - 4 / dd) == 0, "periphery / area = 4/d")
# 1758: about a dozen strokes; aim 50 or 60
check(F(50, 12) > 4 and F(60, 12) == 5, "50 to 60 strokes against 12: 4 1/6 to 5 times")

# ===========================================================================
print("\n== 3. Smeaton 1759 ==")
# (2.230) equal powers (p. 106)
Q, z = sp.symbols("Q z", positive=True)
check(sp.simplify((2 * Q) * z - Q * (2 * z)) == 0 and sp.simplify((Q / 2) * (2 * z) - Q * z) == 0, "(2.230) equal products")
# (2.227) the 'vis inertiae' caveat: lifting weight Q by z while its speed goes from 0 to v costs Q z + Q v^2/(2 g)
gq, vq = sp.symbols("g v", positive=True)
check(sp.simplify((Q * z + Q / gq * vq ** 2 / 2) - Q * (z + vq ** 2 / (2 * gq))) == 0, "(2.227) work = Q (z + v^2/2g)")
# specimen pp. 110-113 (REPORT 7.3, IMG)
check(75 * 86 == 6450 and F(6450, 60) == F(215, 2), "75 x 86 = 6450 in a minute; 107.5 in a second")
check(close(F("105.8") * F("0.579"), 61.26, 0.005), "105.8 x 0.579 = 61.26 oz")
check(close(F("61.26") / 16, 3.83, 0.005), "61.26 oz = 3.83 lb")
check(F("3.83") * 21 == F("80.43") and close(F("80.43") * F(79, 2) / 12, 264.7, 0.05), "80.43; x 39.5/12 = 264.7 lb a minute")
check(F("264.7") * 15 == F("3970.5"), "264.7 x 15 = 3970.5, printed 3970")
check(8 + F(10, 16) + F(12, 16) == F(75, 8) and F(30 * 9, 2) == 135 and F(75, 8) * 135 == F(10125, 8), "9 lb 6 oz x 135 in = 1265.6, printed 1266")
v_s = 107.5 / 12                               # ft per second (float)
hv32, hv322 = v_s ** 2 / 64 * 12, v_s ** 2 / 64.4 * 12
check(close(hv32, 15.05, 0.005) and close(hv322, 14.954, 0.001), "(2.232) virtual head 14.95 to 15.05 in (frame: 14.96)")
print("  virtual head: g = 32 ft/s^2:", round(hv32, 2), "in; g = 32.2:", round(hv322, 2), "in; printed 15")

# Table I, p. 115 (read again on the page image for this episode; agrees with REPORT 7.3 cell by cell)
# N, head, turns unloaded, virtual head, turns max, Leq (lb, oz), Lmax (lb, oz), water, P, E, P:E, v, L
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
TOL = F(5, 1000)


def lbs(p):
    return F(p[0]) + F(p[1], 16)


def half_unit(s):
    # half of the last printed unit of a number printed as the string s
    if "." in s:
        return F(1, 2) / 10 ** len(s.split(".")[1])
    return F(1, 2)


rows_PE, rows_any, beyond_digits = [], [], []
E_low, E_low_pc = [], []
dE_all = {}
max_print_round = F(0)
EP_comp, EP_pr = [], []
print("  row | P printed / computed (diff %) | E printed / computed (diff %) | digit bound P, E (%)")
for (n, hd, tu, vh, tm, leq, lmax, wat, Pp, Ep, PE, vr, Lr) in T1:
    Pc = F(wat) * F(vh)
    Ec = lbs(lmax) * F(tm) * F(9, 2)
    dP = (F(Pp) - Pc) / Pc
    dE = (F(Ep) - Ec) / Ec
    # bound from the printed digits (method (d)): inputs and the printed product
    bP = half_unit(wat) / F(wat) + half_unit(vh) / F(vh) + half_unit(Pp) / F(Pp)
    bE = F(1, 32) / lbs(lmax) + half_unit(tm) / F(tm) + half_unit(Ep) / F(Ep)
    max_print_round = max(max_print_round, half_unit(Pp) / F(Pp), half_unit(Ep) / F(Ep))
    vc = F(tm) / tu * 10
    Lc = lbs(lmax) / lbs(leq) * 10
    PEc = F(Ep) / F(Pp) * 10
    flagPE = abs(dP) > TOL or abs(dE) > TOL
    flag_ratio = abs(vc - F(vr)) > F(5, 100) or abs(Lc - F(Lr)) > F(5, 100) or abs(PEc - F(PE)) > F(5, 100)
    EP_comp.append(float(Ec / Pc) * 10)
    EP_pr.append(float(F(PE)))
    dE_all[n] = float(dE) * 100
    if dE < -F(1, 100):
        E_low.append(n)
        E_low_pc.append(float(dE) * 100)
    if flagPE:
        rows_PE.append(n)
        if abs(dP) > bP or abs(dE) > bE:
            beyond_digits.append(n)
        print(f"  {n:>3} | {Pp} / {float(Pc):.1f} ({float(dP)*100:+.2f}) | {Ep} / {float(Ec):.1f} ({float(dE)*100:+.2f}) | {float(bP)*100:.2f}, {float(bE)*100:.2f}")
    elif flag_ratio:
        print(f"  {n:>3} | ratios printed 10:{PE}, 10:{vr}, 10:{Lr}; computed 10:{float(PEc):.3f} (printed P, E), 10:{float(vc):.2f}, 10:{float(Lc):.2f}")
    if flagPE or flag_ratio:
        rows_any.append(n)
    if n == 25:
        check(close(Ec, 783.2, 0.05), "row 25: 783.2")
check(rows_PE == [1, 3, 4, 6, 7, 11, 13, 16, 18, 19, 20, 21, 22], "13 rows by the criterion of the frame (2.233)")
check(rows_any == [1, 3, 4, 6, 7, 8, 10, 11, 13, 16, 18, 19, 20, 21, 22], "15 rows with a ratio column added")
check(max_print_round < TOL, "the printed digits of P and E alone give at most 0.43 % (E = 117): below 0.5 %")
check(close(max_print_round * 100, 0.427, 0.001), "largest rounding of a printed P or E: 0.5/117 = 0.427 %")
print("  rows beyond 0.5 %:", rows_PE, len(rows_PE), "; of these, beyond the bound of all printed digits:", beyond_digits, len(beyond_digits))
check(beyond_digits == [4, 6, 7, 11, 19, 20], "6 of the 13 rows are beyond the bound of all printed digits of their own row")
check(E_low == [1, 3, 4, 7, 13, 16, 18, 19, 20, 22], "10 rows: printed Effect more than 1 % below its own product")
check(close(min(E_low_pc), -1.86, 0.005) and close(max(E_low_pc), -1.05, 0.005), "those 10: 1.05 % to 1.86 % below")
mx = max(dE_all, key=lambda r: dE_all[r])
check(mx == 15 and close(dE_all[15], 0.103, 0.001), "largest excess of a printed Effect over its product: row 15, +0.10 %")
check(max(dE_all[r] for r in rows_PE) < 0.02, "in the 13 rows no printed Effect is 0.02 % or more above its product")
print("  largest excess of a printed Effect over its product: row", mx, round(dE_all[mx], 2), "%")
print("  printed Effect more than 1 % below its product in rows", E_low, "by", [round(v, 2) for v in E_low_pc], "%")
# Smeaton p. 122: column 11 'most general ... 10 to 3; the extremes 10 to 3,2 and 10 to 2,8'
check(min(EP_pr) == 2.8 and max(EP_pr) == 3.25, "printed column 11 from 10:2,8 to 10:3,25")
check(close(min(EP_comp), 2.794, 0.001) and close(max(EP_comp), 3.299, 0.001), "own products: 10:2.80 to 10:3.30")
print("  column 11 printed: 10:%.2f to 10:%.2f; from each row's own products: 10:%.3f to 10:%.3f"
      % (min(EP_pr), max(EP_pr), min(EP_comp), max(EP_comp)))
imax = EP_comp.index(max(EP_comp)) + 1
imin = EP_comp.index(min(EP_comp)) + 1
check(imax == 13 and imin == 8, "max at row 13, min at row 8")
mean_EP = sum(EP_comp) / 27

check(close(mean_EP, 3.041, 0.001), "mean of own products 10:3.04")
print("  mean of the 27 own-product ratios: 10:%.3f (rows %d and %d are the extremes)" % (mean_EP, imin, imax))

# p. 116, Maxim I table: a : b :: c : d with d = b c / a
ex = [((161, 355, 328), 723, 785, (14, 13)),
      ((285, 357, 975), 1221, 1210, (121, 122)),
      ((255, 332, 541), 704, 686, (38, 39)),
      ((228, 262, 317), 364, 385, (18, 17)),
      ((307, 360, 450), 531, 534, (178, 177))]
for (a_, b_, c_), dpr, act, (pn, pd) in ex:
    dc = F(b_ * c_, a_)
    print(f"  p. 116: {a_}:{b_}::{c_}:{dpr} printed, computed {float(dc):.1f}; effect {act}; ratio {act}/{dpr} = {act/dpr:.4f}, printed {pn}:{pd} = {pn/pd:.4f}")
check(close(F(355 * 328, 161), 723.2, 0.05) and 785 - 723 == 62 and 783 - 723 == 60, "723.2; 785 - 723 = 62; 783 - 723 = 60")
check(close(F(360 * 450, 307), 527.7, 0.05), "fifth example: 527.7 computed against 531 printed")
check(abs(F(355 * 328, 161) - 723) < 1 and abs(F(357 * 975, 285) - 1221) < 1 and abs(F(332 * 541, 255) - 704) < 1 and abs(F(262 * 317, 228) - 364) < 1,
      "four of five fourth terms agree to the unit")
check(close(785 / 723, 1.0858, 0.0001) and close(14 / 13, 1.0769, 0.0001) and close(783 / 723, 1.0830, 0.0001) and close(13 / 12, 1.0833, 0.0001),
      "785/723 = 1.0858; 14/13 = 1.0769; 783/723 = 1.0830; 13/12 = 1.0833")
check(close(686 / 704, 38 / 39, 0.0001) and close(385 / 364, 18 / 17, 0.002) and close(534 / 531, 178 / 177, 0.0001) and close(1210 / 1221, 121 / 122.1, 0.0001),
      "the other four printed proportions")

# pp. 166-168
check(F(130) * F("11.3") / 20 == F("73.45"), "130 x 11.3/20 = 73.45")
check(close(F("73.45") * F("17.52"), 1286.8, 0.05) and close(F("73.45") * F("17.25"), 1267.0, 0.05), "x 17.52 = 1286.8; x 17.25 = 1267.0")
check(1287 * 3 == 3861, "1287 x 3 = 3861")
check(close((F(38, 3) / F(35, 4)) ** 3, 3.03, 0.005), "(12 2/3 / 8 3/4)^3 = 3.03, 'three times'")
check(640 * 120 == 76800, "76800 = 640 lb x 120 in")
check(close(F(76800, 3861), 19.89, 0.005), "76800/3861 = 19.89, printed '19 times'")
check(close(sqrt(76800 / 3861), 4.460, 0.001) and close(sqrt(19), 4.359, 0.001), "sqrt 19.89 = 4.460; sqrt 19 = 4.359")
check(close(F("4.46") * 21, 93.66, 1e-9), "4.46 x 21 = 93.66 (p. 167)")
check(close(sqrt(19) * 21, 91.54, 0.01), "with sqrt 19: 91.54 in")
check(close(63 * 282 * F("0.579") / 16, 642.9, 0.05), "63 x 282 x 0.579/16 = 642.9 lb")
check(close(F(76800, 3861) * 3861, 76800, 1e-9) and close(642.9 * 120, 77148, 1), "642.9 x 120 = 77 148")
man = 640 * 10
check(man == 6400 and 5 * man == 32000, "(2.238) man 6400 lb-ft a minute; horse 32 000")
griff = 32 * 112 * 6 * 16
check(griff == 344064 and close(F(griff, 32000), 10.75, 0.005) and close(F(griff, 6400), 53.76, 0.005), "(2.239) Griff 344 064 = 10.75 horses = 53.76 men")
check(close(F(30, 7), 4.286, 0.0005), "30/7 = 4.286 (Smeaton p. 167 prints 4,28)")
check(close((F(30, 7)) ** 2, 18.37, 0.005) and close(F("18.3") / 5, 3.66, 1e-9), "(30/7)^2 = 18.37, printed 18,3; /5 = 3.66 = 3 2/3")

# ===========================================================================
print("\n== 4. The closing question ==")
# delta = Q z per bushel: what each document of the chapter supplies (no number is formed from Fitz-Gerald)
# Belidor per Winchester bushel, from (2.201) [units.py section 9]: 24.28 million lb-ft
check(close(574963200 * 1.15012 / (2 * 13.62) / 1e6, 24.28, 0.01), "(2.201) 24.28 million lb-ft per bushel (units.py)")

print(f"\nPASS ({N} checks)")
