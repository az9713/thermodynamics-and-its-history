# code/ch01/ep17_numbers.py -- every number of ch01/ep17.md (episode 1.7, Mariotte 1679).
# Exact arithmetic with fractions.Fraction. Data typed inline from the first printing,
# E. Mariotte, Second essay. De la nature de l'air (Paris: Michallet, 1679), pages read on the
# e-rara images (e-rara-15393): pp. 16-33 (REPORT 6.2), pp. 37-42 and 47-54 (read again by the
# episode writer on 2026-12-11).
# Run:  python -X utf8 code/ch01/ep17_numbers.py      (prints PASS at the end)
from fractions import Fraction as F
from math import sqrt

N = 0


def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1


def mixed(x):
    x = F(x)
    s = "-" if x < 0 else ""
    x = abs(x)
    w, r = divmod(x.numerator, x.denominator)
    r = F(r, x.denominator)
    if r == 0:
        return f"{s}{w}"
    return f"{s}{w} {r.numerator}/{r.denominator}" if w else f"{s}{r.numerator}/{r.denominator}"


P0 = F(28)  # pouces, "vingt-huit poulces precisement" (pp. 22, 26): assumed, not read

print("== 1. Units ==")
check(27 * 12 + 11 == 335 and 28 * 12 == 336, "27 p 11 l = 335 l; 28 p = 336 l")
print("1 pouce = 12 lignes: 27 x 12 + 11 = 335; 28 x 12 = 336")

print("\n== 2. Prediction (pp. 21-22) and the two tests with Hubin (pp. 22-25) ==")
check(P0 / (P0 - 14) == 2, "h = 14 -> V/V0 = 2")
print("h = 14: V/V0 = 28/(28 - 14) = 2")
# test 1: tube 40, mercury poured to 27 1/2, air 12 1/2, immersed 1 -> 39 above the vessel
L1, fill1, d1 = F(40), F(55, 2), F(1)
V01 = L1 - fill1
check(V01 == F(25, 2) and L1 - d1 == 39, "test 1 geometry")
# the rule with V = 39 - h:  (39 - h)(28 - h) = 28 x 12 1/2 = 350  ->  h^2 - 67 h + 742 = 0
disc = 67 ** 2 - 4 * 742
check(disc == 1521 == 39 ** 2, "discriminant 1521 = 39^2")
roots = sorted([F(67 - 39, 2), F(67 + 39, 2)])
check(roots == [14, 53], "roots 14 and 53")
check(P0 * V01 == 350, "28 x 12 1/2 = 350")
print("test 1: (39 - h)(28 - h) = 350 -> h^2 - 67h + 742 = 0, discriminant 1521 = 39^2, roots 14 and 53 (53 > 39)")
h1, V1 = F(14), F(25)
check(V1 == 39 - h1 and V01 * P0 / (P0 - h1) == V1, "test 1: 25 = 39 - 14 = 12 1/2 x 28/14")
# test 2: air 24, mercury fell to 7 -> 32
V02, h2, V2 = F(24), F(7), F(32)
check(V02 * P0 / (P0 - h2) == V2 and F(7, 28) == F(1, 4) and F(21, 28) == F(3, 4), "test 2")
check(V2 + h2 + 1 == 40, "32 + 7 + 1 = 40 (inference: same tube)")
print("test 2: 24 x 28/21 = 32; 7/28 = 1/4, 21/28 = 3/4; 32 + 7 + 1 = 40")
# residuals r = p - phat, p = 28 - h, phat = 28 V0 / V
for lab, V0, h, V in (("test 1", V01, h1, V1), ("test 2", V02, h2, V2)):
    check((P0 - h) - P0 * V0 / V == 0, lab + " residual 0")
print("residual r = (28 - h) - 28 V0/V = 0 in both tests")

print("\n== 3. Uncertainty of the tests, method (d): +-1/4 pouce on h, V0, V (frame Part 2.5) ==")
dlt = F(1, 4)


def bound(ph, V, V0):
    return dlt + ph * (dlt / V0 + dlt / V)  # dp0 term left out: p0 = 28 is assumed, not read


b1 = bound(P0 - h1, V1, V01)
b2 = bound(P0 - h2, V2, V02)
check(b1 == F(67, 100) and abs(float(b2) - 0.6328) < 1e-4, "bounds 0.67 and 0.633")
print("bound on |r|: test 1 = %s = %.2f pouce (%.1f %% of 14); test 2 = %s = %.4f pouce (%.1f %% of 21)"
      % (b1, float(b1), float(b1 / 14 * 100), b2, float(b2), float(b2 / 21 * 100)))


def implied(h, V, V0):  # p0 that (H) and (M-) give: p0 V0 = (p0 - h) V
    return h * V / (V - V0)


check(implied(h1, V1, V01) == 28 and implied(h2, V2, V02) == 28, "implied p0 = 28")
# p0 increases with h and V0, decreases with V: extremes at the corners
lo1, hi1 = implied(h1 - dlt, V1 + dlt, V01 - dlt), implied(h1 + dlt, V1 - dlt, V01 + dlt)
lo2, hi2 = implied(h2 - dlt, V2 + dlt, V02 - dlt), implied(h2 + dlt, V2 - dlt, V02 + dlt)
for lab, h, V, V0, lo, hi in (("1", h1, V1, V01, lo1, hi1), ("2", h2, V2, V02, lo2, hi2)):
    corners = [implied(h + a, V + b, V0 + c) for a in (-dlt, dlt) for b in (-dlt, dlt) for c in (-dlt, dlt)]
    check(min(corners) == lo and max(corners) == hi, "corner extremes test " + lab)
check(abs(float(lo1) - 26.71) < 0.005 and abs(float(hi1) - 29.39) < 0.005, "test 1 range")
check(abs(float(lo2) - 25.61) < 0.005 and abs(float(hi2) - 30.69) < 0.005, "test 2 range")
print("barometer implied by (H): 28 in both tests; with +-1/4 pouce: test 1 %.2f to %.2f; test 2 %.2f to %.2f pouces"
      % (float(lo1), float(hi1), float(lo2), float(hi2)))
# sensitivity of h to the barometer in the geometry of test 1: dh/dp0 = (39 - h - V0)/(p0 + 39 - 2h)
sens = (39 - h1 - V01) / (P0 + 39 - 2 * h1)
check(sens == F(25, 78) and abs(float(sens) - 0.3205) < 1e-4, "dh/dp0 = 12 1/2 / 39")
print("test 1 geometry: dh/dp0 = 12 1/2 / 39 = %s = %.3f pouce per pouce of barometer" % (sens, float(sens)))

print("\n== 4. Bent tube (pp. 27-33): (28 + h)/28 = 12/V ==")
for h, V, top in ((14, 8, 18), (28, 6, 34), (56, 4, 64), (84, 3, 93)):
    check(F(28 + h, 28) == F(12, V) and F(28 * (12 - V), V) == h and F(336, 28 + h) == V, f"h={h}")
    check((12 - V) + h == top, f"level above the tube of communication {top}")
check(14 + 28 == 42 and 28 + 28 == 56 and 28 + 56 == 84 and 28 + 84 == 112, "loads 42, 56, 84, 112")
check(F(42, 28) == F(3, 2) and F(112, 28) == 4, "3/2 and 4")
print("(h, V) = (14, 8), (28, 6), (56, 4), (84, 3); loads 42, 56, 84, 112; long-branch level above the"
      " tube of communication 18, 34, 64, 93 pouces")

print("\n== 5. Problem I (pp. 34-37): V0 = (L - d - h)(28 - h)/28 ==")
for L, d, h, V0 in ((37, 1, 4, 27 + F(3, 7)), (24, 1, 7, F(12))):
    check(F(L - d - h) * (28 - h) / 28 == V0, f"Problem I L={L}")
check(37 - 1 - 4 == 32 and 24 - 1 - 7 == 16, "32 and 16")
print("L = 37, d = 1, h = 4: V = 32, V0 = 32 x 24/28 = %s; L = 24, d = 1, h = 7: V = 16, V0 = 16 x 21/28 = 12"
      % mixed(F(32 * 24, 28)))

print("\n== 6. Problem II (pp. 37-41): tube 25, immersed 1, air 9 ==")
x = F(5)
check((9 + x) * (15 - x) == 28 * x == 140, "(9+5)(15-5) = 140 = 28 x 5")
check(135 + 6 * x - x * x == 28 * x and x * x + 22 * x == 135, "135 + 6x - x^2 = 28x; x^2 + 22x = 135")
check(11 ** 2 + 135 == 256 == 16 ** 2 and 16 - 11 == 5 and -16 - 11 == -27, "completing the square")
check(15 - 5 == 10 and 9 + 5 == 14 and 24 - 14 == 10, "mercury 10 pouces, air 14")
check(F(28, 28 - 10) == F(14, 9), "28/18 = 14/9")
check(15 - (-27) == 42 and 42 > 24, "root -27 gives h = 42 > 24")
print("x^2 + 22x = 135; 11^2 + 135 = 256 = 16^2; x = 16 - 11 = 5; h = 15 - 5 = 10; air 14; 14/9 = 28/18;"
      " other root -27 (h = 42 > 24)")
# general form y = V: y^2 + (28 - Lam) y - 28 a = 0 with Lam = 24, a = 9 -> y^2 + 4y - 252 = 0
check(14 ** 2 + 4 * 14 - 252 == 0 and (-4 + sqrt(16 + 1008)) / 2 == 14, "y = 14")
print("general form with Lam = 24, a = 9: y^2 + 4y - 252 = 0, y = (-4 + 32)/2 = 14")

print("\n== 7. Problem III (pp. 43-45): tube 10 full of air, rise 1 ==")
L, u = F(10), F(1)
p = 28 * L / (L - u)
hh = p - 28
check(p == 31 + F(1, 9) and hh == 3 + F(1, 9) and u + hh == 4 + F(1, 9), "31 1/9, 3 1/9, 4 1/9")
check(28 * u / (L - u) == hh and u * (L + 28 - u) / (L - u) == u + hh, "general formulas")
print("p = 28 x 10/9 = %s; h = %s; d = 1 + h = %s = 1 x 37/9" % (mixed(p), mixed(hh), mixed(u + hh)))

print("\n== 8. Diving bell (pp. 45-47): 30 pieds of salt water for the atmosphere ==")
check(F(30, 30 + 30) == F(1, 2), "1/2")
print("inner water surface at 30 pieds: V/V0 = 30/(30 + 30) = 1/2")
# rim at 30 pieds, bell of uniform section and height b: V^2 + (60 - b) V - 30 b = 0; root > b/2
for b in (F(4), F(6), F(10)):
    r = (-(60 - b) + sqrt(float((60 - b) ** 2 + 120 * b))) / 2
    check(float(b) / 2 < r < float(b), f"bell b={b}")
    print("  b = %s pieds (example value of this book): V = %.4f pieds, V/b = %.4f" % (b, r, r / float(b)))

print("\n== 9. The bottle under the pump (pp. 47-54) ==")
beta, a, p0l = F(1005), F(335, 3), F(336)  # base in circles of 1 ligne; air 111 2/3 lignes; 28 pouces
check(F(371, 3) - 12 == a and a == 111 + F(2, 3), "123 2/3 - 12 = 111 2/3")
y = F(1, 3)
check(beta * y == 335 and a + y == 112 and F(112) / a == F(336, 335), "1005/3 = 335; 112 : 111 2/3 = 336 : 335")
check(p0l * a / (a + y) == 335, "air supports 336 x 111 2/3 / 112 = 335 lignes")
check(divmod(335, 12) == (27, 11), "335 l = 27 p 11 l")
# quadratic: 1005 y (a + y) = 336 a  ->  9 y^2 + 1005 y - 336 = 0
check(3 * beta / 335 == 9 and 9 * y * y + 1005 * y - 336 == 0, "9y^2 + 1005y - 336 = 0 at y = 1/3")
check(F(-336, 9) / y == -112, "other root -112")
print("9y^2 + 1005y - 336 = 0: roots 1/3 and -112; column 1005 x 1/3 = 335 lignes = 27 pouces 11 lignes")


def solve(kappa, q):  # kappa y (a + y) + q (a + y) = 336 a  ->  kappa y^2 + (kappa a + q) y + q a - 336 a = 0
    A, B, C = float(kappa), float(kappa * a + q), float(q * a - p0l * a)
    return (-B + sqrt(B * B - 4 * A * C)) / (2 * A)


# Mariotte's caveat (pp. 53-54): air left in the receiver; column 27 p 6 l = 330 l or 27 p 8 l = 332 l
check(27 * 12 + 6 == 330 and 27 * 12 + 8 == 332, "330 and 332 lignes")
for c in (330, 332):
    yc = F(c) / beta
    q = p0l * a / (a + yc) - c
    check(yc < F(1, 3) and q > 0, f"c={c}: y < 1/3, q > 0")
    check(abs(solve(beta, q) - float(yc)) < 1e-12, f"c={c}: consistent")
    print("  column %d lignes: fall y = %d/1005 = %.5f ligne (< 1/3); air left in the receiver q = %.3f lignes"
          % (c, c, float(yc), float(q)))
qa, qb = p0l * a / (a + F(330) / beta) - 330, p0l * a / (a + F(332) / beta) - 332
check(abs(float(qa) - 5.015) < 0.001 and abs(float(qb) - 3.009) < 0.001, "q = 5.015 and 3.009")
# volume balance (gap): column above NO = kappa y; Mariotte kappa = 1005; 1006 if 1005 is net of the tube
y1006 = solve(F(1006), F(0))
c1006 = float(p0l * a) / (float(a) + y1006)
check(abs(y1006 - 1 / 3) < 4e-4 and abs(c1006 - 335) < 2e-3, "kappa = 1006")
print("  volume balance with kappa = 1006: y = %.6f ligne, column %.4f lignes (Mariotte: 1/3 and 335)"
      % (y1006, c1006))
print("  difference in the column: %.4f ligne" % (c1006 - 335))
# kappa below 1005 (1005 counted with the outer section of the tube; glass thickness not printed): 1003, 1004
for k in (1003, 1004):
    yk = solve(F(k), F(0)); ck = float(p0l * a) / (float(a) + yk)
    check(abs(ck - 335) < 3e-3, f"kappa={k}")
    print("  kappa = %d: y = %.6f ligne, column %.4f lignes, difference %+.4f" % (k, yk, ck, ck - 335))

print("\n%d checks" % N)
print("PASS")
