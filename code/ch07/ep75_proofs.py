"""code/ch07/ep75_proofs.py -- episode 7.5, Lavoisier and Laplace, Mem. Acad. 1780 (printed 1784), pp. 357 to 366, 373, 381.
Standalone (Fractions and SymPy). Every number printed in ch07/ep75.md comes from here. Sections (named in the md comments):
  §A the mixing of two bodies: conservation of free heat, in the reading (F) and in the reading (V)
  §B the law of reversal on the 60 degrees of one livre of ice (p. 377)
  §C the sentence of p. 365: the theorem J = Q/L_f, the unit of 60, the recipe for the specific heat
  §D the counter-case c = 1 + t/100: J is proportional to Q and not to t
  §E the admission of p. 381: the specific heat as a ratio of differentials; the test at 300 to 400 degrees
Run: python -X utf8 -I code/ch07/ep75_proofs.py   (prints values, then PASS)
"""
from fractions import Fraction as F
import sympy as sp

N = 0
OUT = []


def say(s):
    OUT.append(s)
    print(s)


def ok(label, cond):
    global N
    N += 1
    assert cond, "FAIL " + label


def eq(label, got, want, tol=0):
    ok(label + f" (got {float(got):.6g}, want {float(want):.6g})", abs(F(got) - F(want)) <= F(tol))


# ---------------------------------------------------------------- §A mixing
def sec_a():
    C1, C2, t1, t2, tm = sp.symbols("C1 C2 t1 t2 t_m", positive=True)   # C_i = M_i c_i, the capacity of body i
    # reading (F): the free heat is an additive quantity Q_i = C_i t_i (constant capacity); it is conserved in simple mixing
    tmix = sp.solve(sp.Eq(C1 * t1 + C2 * t2, (C1 + C2) * tm), tm)[0]
    ok("A mixing temperature", sp.simplify(tmix - (C1 * t1 + C2 * t2) / (C1 + C2)) == 0)
    # the heat that body 1 loses equals the heat that body 2 gains
    ok("A loss of 1 = gain of 2", sp.simplify(C1 * (t1 - tmix) - C2 * (tmix - t2)) == 0)
    # reading (V): the vis viva of body i is W_i = k C_i t_i (the factor k is an assumption of this book: the print has no formula);
    # the conservation of vis viva in the contact W_1 + W_2 = const then gives the same t_m
    k = sp.symbols("k", positive=True)
    W1, W2 = k * C1 * t1, k * C2 * t2
    tmixV = sp.solve(sp.Eq(W1 + W2, k * (C1 + C2) * tm), tm)[0]
    ok("A (V) gives the same t_m", sp.simplify(tmixV - tmix) == 0)
    # the number for the livre of ice of p. 373: 1 livre of ice at 0 and 1 livre of water at 60 give 2 livres of water at 0
    # in the book's reading: the ice takes L_f = 60 degree-livres (unit of the memoir, p. 373); the water gives 1 x 1 x 60 = 60
    Lf, Q = F(60), F(1) * F(1) * F(60)
    eq("A the water at 60 gives exactly the heat that melts the ice", Q, Lf)
    eq("A the ice melted is 1 livre", Q / Lf, 1)
    # a mixture with an unequal case: 1 livre of water at 60 on 1 livre of ice at 0 leaves nothing hotter than 0 (Q = L_f);
    # 1 livre of water at 80 gives 80 degree-livres, 80/60 = 1.3333 livre of ice melted at most; the print does not mix at 80
    eq("A 80 degrees on a livre of water: 4/3 livre of ice", F(80) / Lf, F(4, 3))
    say("§A free heat conserved: t_m = (C1 t1 + C2 t2)/(C1 + C2) in (F) and in (V) with W = k C t; 1 livre water at 60 melts 60/60 = 1 livre")


# ---------------------------------------------------------------- §B reversal
def sec_b():
    d = sp.symbols("d")
    forward = -d        # the free heat falls by d in the combination or the change of state
    back = +d           # the law of p. 359: it reappears whole in the return
    ok("B cycle total", sp.simplify(forward + back) == 0)
    # the one number the memoir prints for it, p. 377: ice melting absorbs 60 degrees, water freezing develops 60 degrees
    eq("B 60 absorbed + 60 developed over the cycle", F(60) - F(60), 0)
    say("§B reversal: forward -d, return +d, cycle total 0 for any d; for the livre of ice d = 60 degrees (p. 377)")


# ---------------------------------------------------------------- §C the sentence of p. 365
def sec_c():
    Q1, Q2, Lf, J = sp.symbols("Q1 Q2 L_f J", positive=True)
    # (i) heat is additive, (ii) the heat to melt a livre of ice is the constant L_f: J = Q/L_f
    Jf = sp.Function("J")
    lam = sp.symbols("lambda", positive=True)
    J_of = lambda Q: Q / Lf
    ok("C double heat, double ice", sp.simplify(J_of(2 * Q1) - 2 * J_of(Q1)) == 0)
    ok("C additivity J(Q1 + Q2) = J(Q1) + J(Q2)", sp.simplify(J_of(Q1 + Q2) - J_of(Q1) - J_of(Q2)) == 0)
    # with (ii) dropped (L_f depends on the ice already melted, L(j)), the two melts do not add; example L(j) = 60 (1 + j/10):
    j = sp.symbols("j", positive=True)
    heat_for = sp.integrate(60 * (1 + j / 10), (j, 0, j))   # heat to melt j livres: 60 j + 3 j^2
    ok("C if L_f grows with the ice melted, double heat does not give double ice",
       sp.simplify(heat_for.subs(j, 2) - 2 * heat_for.subs(j, 1)) != 0)
    eq("C that example: heat for 1 livre", heat_for.subs(j, 1), 63)
    eq("C that example: heat for 2 livres", heat_for.subs(j, 2), 132)
    eq("C that example: 132/63 against 2 (ratio of heats for double ice)", F(132, 63), F(44, 21))
    # the recipe of p. 365 for the specific heat of a solid: c_rec = J / (M t) in the unit where water gives 1.
    # With L_f = 60 degree-livres and heat Q = M * cbar * t, J = M cbar t / 60, so the memoir's recipe gives cbar = 60 J/(M t).
    M, t, cbar = F(1), F(60), F(1)
    Jw = M * cbar * t / 60
    eq("C water cooled 60 degrees melts 1 livre (the unit)", Jw, 1)
    say("§C J = Q/L_f: double heat gives double ice; additive; with L(j) = 60(1 + j/10) the heats are 63 and 132 for 1 and 2 livres (ratio 2.0952)")


# ---------------------------------------------------------------- §D the counter-case
def heat(T, k=F(1, 100)):
    return T + k * T * T / 2     # integral from 0 to T of (1 + k t) dt, with c(0) = 1


def sec_d():
    h60, h30 = heat(F(60)), heat(F(30))
    eq("D heat for 60 degrees = 78", h60, 78)
    eq("D heat for 30 degrees = 34.5", h30, F(69, 2))
    eq("D ratio 34.5/78 = 23/52", h30 / h60, F(23, 52))
    eq("D 23/52 = 0.4423", F(23, 52), F("0.4423"), F("0.00005"))
    ok("D 30/60 = 1/2 differs from 23/52", F(30, 60) != F(23, 52))
    # the recipe J/(M t) at each t gives the mean specific heat on [0, t]: 1 + t/200
    for T in (F(30), F(60), F(80)):
        eq(f"D recipe value at t = {T} equals 1 + t/200", heat(T) / T, 1 + T / 200)
    eq("D recipe at 60 = 1.3", heat(F(60)) / 60, F(13, 10))
    eq("D recipe at 30 = 1.15", heat(F(30)) / 30, F(23, 20))
    # J is proportional to Q (J = Q/60) and not to t
    eq("D J at 60 = 78/60 = 1.3", h60 / 60, F(13, 10))
    eq("D J at 30 = 34.5/60 = 0.575", h30 / 60, F(23, 40))
    # additivity of the ice over a split of the cooling: 60 -> 30 then 30 -> 0
    eq("D heat from 60 to 30 = 43.5", h60 - h30, F(87, 2))
    eq("D ice melted in the two parts adds: 0.725 + 0.575 = 1.3", (h60 - h30) / 60 + h30 / 60, F(13, 10))
    say("§D c = 1 + t/100: heats 78 and 34.5 (ratio 0.4423 against 1/2); recipe values 1.3 and 1.15; J is proportional to Q")


# ---------------------------------------------------------------- §E the admission of p. 381
def sec_e():
    # the test proposed on p. 381: the ice melted in a cooling of 300 to 400 degrees against one of 60 to 80 degrees
    # if the specific heat is constant the ratio is t2/t1; in the counter-case it is heat(t2)/heat(t1)
    r_const = F(400) / F(80)
    r_case = heat(F(400)) / heat(F(80))
    eq("E 400/80 = 5 for a constant specific heat", r_const, 5)
    eq("E heat(400) = 1200", heat(F(400)), 1200)
    eq("E heat(80) = 112", heat(F(80)), 112)
    eq("E 1200/112 = 75/7 = 10.7143", r_case, F(75, 7))
    eq("E 300/60 = 5", F(300) / 60, 5)
    eq("E heat(300)/heat(60) = 750/78 = 9.6154", heat(F(300)) / heat(F(60)), F("9.6154"), F("0.0001"))
    # the memoir's p. 381 sentence: c is the ratio of the differentials of the absolute quantities. With H_i(t) = c_i (t + x_i),
    # the ratio of the absolute heats at a common temperature t equals the ratio of the c_i only if the x_i are equal.
    ca, cb, xa, xb, t = sp.symbols("c_a c_b x_a x_b t", positive=True)
    Ha, Hb = ca * (t + xa), cb * (t + xb)
    ratio_H = sp.simplify(Ha / Hb)
    ok("E ratio of absolute heats = ratio of c when x_a = x_b", sp.simplify(ratio_H.subs(xb, xa) - ca / cb) == 0)
    ok("E and not otherwise", sp.simplify(ratio_H.subs({xa: 10, xb: 20}) - ca / cb) != 0)
    # the zero of the heat: H(t) = 0 at t = -x; the book's reading, no number from the memoir is used
    say("§E test at 400 against 80: ratio 5 if c is constant, 75/7 = 10.714 in the counter-case; 300 against 60: 5 against 9.615")


def main():
    sec_a()
    sec_b()
    sec_c()
    sec_d()
    sec_e()
    print(f"{N} checks")
    print("PASS")


if __name__ == "__main__":
    main()
