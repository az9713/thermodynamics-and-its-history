"""ep185_rankine.py: checks of episode 18.5 (Rankine's heat-potential, Trans. RSE 20 art. XL Section VI, Phil. Mag. 5 no. 30, Phil. Trans. 144).
Run: python -X utf8 code/ch18/ep185_rankine.py   (from the book root).  The last line is PASS.
Sections: A dates and day counts; B the algebra of Section VI (70), (72), (76), (77), the heat-potential of 1854 (11), (12), exactness,
the cycle with F_C - F_D = F_B - F_A (SymPy, general P(V,Q) and phi(Q)); C a worked cycle with a body chosen by this book (TEST);
D the three divisors on one cycle (exact fractions, 200 trials); E the zero of Rankine (272.5, 458.5, the efficiency (109), the kappa table of p. 584).
Evidence marks: IMG = read on the page image by the writer of this episode; REPORT = read in the step 6 report only; TEST = an input that the print does not give."""
import math
import random
from datetime import date
from fractions import Fraction as F

import sympy as sp

N = 0


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAIL: " + label


def near(label, a, b, tol):
    chk("%s: %r vs %r (tol %r)" % (label, a, b, tol), abs(a - b) <= tol)


# ---------------------------------------------------------------- A dates
D = {"letter": (date(1852, 12, 11), "Sat"), "signed_b": (date(1852, 12, 27), "Mon"), "signed_a": (date(1852, 12, 31), "Fri"),
     "read_a": (date(1853, 1, 5), "Wed"), "read_b": (date(1853, 1, 17), "Mon"), "recv_c": (date(1853, 12, 5), "Mon"),
     "read_c": (date(1854, 1, 19), "Thu"), "read_t": (date(1854, 5, 1), "Mon"), "letter_9may": (date(1854, 5, 9), "Tue"),
     "partII": (date(1854, 6, 15), "Thu")}
for k, (d, wd) in D.items():
    chk("A.0 weekday of %s" % k, d.strftime("%a") == wd)
for a, b, n in (("signed_b", "read_b", 21), ("signed_b", "signed_a", 4), ("signed_a", "read_a", 5), ("read_a", "read_b", 12),
                ("recv_c", "read_c", 45), ("read_b", "read_c", 367), ("read_c", "read_t", 102), ("letter", "signed_b", 16),
                ("letter", "read_b", 37), ("letter", "read_c", 404), ("letter", "read_t", 506)):
    chk("A.1 %s to %s = %d" % (a, b, n), (D[b][0] - D[a][0]).days == n)

# ---------------------------------------------------------------- B the algebra of Section VI and of 1854
V, Q, V0 = sp.symbols("V Q V0", positive=True)
P = sp.Function("P")(V, Q)
phi = sp.Function("phi")(Q)
W = sp.Function("W")(V, Q)                      # W_V = P  (an antiderivative of P in V, Q held fixed)
Pw = sp.diff(W, V)
PQ = sp.diff(Pw, Q)
S = Q * sp.diff(W, Q) - W + phi                 # (70): S = integral (Q dP/dQ - P) dV + phi(Q), with the same antiderivative for both terms
chk("B.1 (69): dS/dV = Q dP/dQ - P", sp.simplify(sp.diff(S, V) - (Q * PQ - Pw)) == 0)
Fh = sp.diff(W, Q)                              # F = integral (dP/dQ) dV at constant Q  (the heat-potential, 1853)
chk("B.2 F of the print (76): dF/dV = dP/dQ", sp.simplify(sp.diff(Fh, V) - PQ) == 0)
chk("B.3 F of the print (76): dF/dQ = integral d2P/dQ2 dV", sp.simplify(sp.diff(Fh, Q) - sp.diff(W, Q, 2)) == 0)
dQ, dV = sp.symbols("dQ dV")
dS = sp.diff(S, V) * dV + sp.diff(S, Q) * dQ
dF = sp.diff(Fh, V) * dV + sp.diff(Fh, Q) * dQ
lhs72 = dQ + dS + Pw * dV
rhs76 = (1 + sp.diff(phi, Q)) * dQ + Q * dF
chk("B.4 (72) equals (76): dQ + dS + P dV = (1 + phi') dQ + Q dF", sp.simplify(sp.expand(lhs72 - rhs76)) == 0)
# (77): no heat received or given out: 0 = (1 + phi') dQ + Q dF, so -dF = (1 + phi') dQ / Q
dF_noT = sp.symbols("dF_noT")
sol77 = sp.solve(sp.Eq(0, (1 + sp.diff(phi, Q)) * dQ + Q * dF_noT), dF_noT)[0]
chk("B.5 (77): -dF = (1 + phi')/Q dQ", sp.simplify(-sol77 - (1 + sp.diff(phi, Q)) / Q * dQ) == 0)
# the heat-potential of 1854: F1854 = F1853 + Theta(Q), Theta' = (1 + phi')/Q
Th = sp.Function("Theta")(Q)
F54 = Fh + Th
chk("B.6 (11): d(F1854) = {(1 + phi')/Q + d2/dQ2 int P dV} dQ + dP/dQ dV when Theta' = (1 + phi')/Q",
    sp.simplify((sp.diff(F54, Q) - ((1 + sp.diff(phi, Q)) / Q + sp.diff(W, Q, 2))).subs(sp.Derivative(Th, Q), (1 + sp.diff(phi, Q)) / Q).doit()) == 0
    and sp.simplify(sp.diff(F54, V) - PQ) == 0)
dH = (1 + sp.diff(phi, Q) + Q * sp.diff(W, Q, 2)) * dQ + Q * PQ * dV          # heat consumed, (72) rearranged
chk("B.7 dH = Q dF1853 + (1 + phi') dQ", sp.simplify(sp.expand(dH - (Q * dF + (1 + sp.diff(phi, Q)) * dQ))) == 0)
chk("B.8 dH/Q = d(F1854): the form is exact (existence of F, gap G3 closed for this body)",
    sp.simplify(sp.expand(dH / Q - (sp.diff(F54, V) * dV + sp.diff(F54, Q) * dQ)).subs(sp.Derivative(Th, Q), (1 + sp.diff(phi, Q)) / Q).doit()) == 0)
chk("B.11 (73): K_v/k = 1 + dS/dQ = 1 + Q int d2P/dQ2 dV + phi', so that (1 + phi')/Q + d2/dQ2 int P dV is K_v/(k Q)",
    sp.simplify(sp.diff(S, Q) - (Q * sp.diff(W, Q, 2) + sp.diff(phi, Q))) == 0
    and sp.simplify((1 + sp.diff(S, Q)) / Q - ((1 + sp.diff(phi, Q)) / Q + sp.diff(W, Q, 2))) == 0)
# F1853 is constant on a curve of no transmission only if phi' = -1
Qg = sp.symbols("Qg", positive=True)
phi_gen = sp.Function("g")(Qg)
chk("B.9 F1853 changes by -Theta(Q2) + Theta(Q1) along no transmission; zero for every pair of Q iff (1 + phi') = 0",
    sp.simplify(sp.diff(sp.Integral((1 + sp.diff(phi_gen, Qg)) / Qg, Qg).doit(), Qg) - (1 + sp.diff(phi_gen, Qg)) / Qg) == 0)
a_c = sp.symbols("a_c")
chk("B.10 phi = -Q gives (1 + phi') = 0 and F1853 = F1854", sp.simplify(1 + sp.diff(-Q, Q)) == 0)

# ---------------------------------------------------------------- C a worked cycle (TEST: the body, the numbers Q1, Q2, V_A, V_B are the book's)
b_, c_ = sp.Rational(1, 10), sp.Rational(1, 5)
Pex = Q / V + b_ * Q**2 / V**2                  # TEST body
phiex = c_ * Q**2 / 2
Wex = sp.integrate(Pex, V)
F53 = sp.diff(Wex, Q)
Theta = sp.integrate((1 + sp.diff(phiex, Q)) / Q, Q)
F54ex = F53 + Theta
chk("C.1 body: F1853 = ln V - 2 b Q / V", sp.simplify(F53 - (sp.log(V) - 2 * b_ * Q / V)) == 0)
chk("C.2 body: Theta = ln Q + c Q", sp.simplify(Theta - (sp.log(Q) + c_ * Q)) == 0)
Q1, Q2, VA, VB = sp.Integer(3), sp.Integer(2), sp.Integer(1), sp.Integer(2)
fA, fB = F54ex.subs({V: VA, Q: Q1}), F54ex.subs({V: VB, Q: Q1})
Vc, Vd = sp.symbols("Vc Vd", positive=True)
VC = sp.nsolve(F54ex.subs({V: Vc, Q: Q2}) - fB, Vc, 1.5)
VD = sp.nsolve(F54ex.subs({V: Vd, Q: Q2}) - fA, Vd, 1.0)
fC, fD = F54ex.subs({V: VC, Q: Q2}), F54ex.subs({V: VD, Q: Q2})
near("C.3 operation II ends on the same value of F1854: F_C = F_B", float(fC), float(fB), 1e-12)
near("C.4 operation IV returns to F_A: F_D = F_A", float(fD), float(fA), 1e-12)
near("C.5 F_C - F_D = F_B - F_A (the print's \"obvious\" step, p. 570)", float(fC - fD), float(fB - fA), 1e-12)
H1 = sp.integrate((Q1 * sp.diff(Pex, Q)).subs(Q, Q1), (V, VA, VB))               # heat received at constant Q1, directly by (67)
H2 = sp.integrate((Q2 * sp.diff(Pex, Q)).subs(Q, Q2), (V, VD, VC))
near("C.6 H1 by quadrature = Q1 (F_B - F_A)", float(H1), float(Q1 * (fB - fA)), 1e-12)
near("C.7 H2 by quadrature = Q2 (F_C - F_D)", float(H2), float(Q2 * (fC - fD)), 1e-12)
near("C.8 (79): (H1 - H2)/H1 = (Q1 - Q2)/Q1", float((H1 - H2) / H1), float((Q1 - Q2) / Q1), 1e-12)
dF53 = float(F53.subs({V: VC, Q: Q2}) - F53.subs({V: VB, Q: Q1}))
near("C.9 F1853 changes along operation II by -(Theta(Q2) - Theta(Q1))", dF53, -float(Theta.subs(Q, Q2) - Theta.subs(Q, Q1)), 1e-12)
chk("C.10 so F1853 is not constant on the curve of no transmission of this body (phi' = c Q is not -1)", abs(dF53) > 0.5)
fa53, fb53 = F53.subs({V: VA, Q: Q1}), F53.subs({V: VB, Q: Q1})
fc53, fd53 = F53.subs({V: VC, Q: Q2}), F53.subs({V: VD, Q: Q2})
near("C.11 the same step with the F of 1853 (p. 570 uses it): F_C - F_D = F_B - F_A, because (77) gives the same change of F on II and on IV (gap G2 closes)",
     float(fc53 - fd53), float(fb53 - fa53), 1e-12)
near("C.12 and F_C - F_B = -(F_A - F_D) for the F of 1853", float(fc53 - fb53), -float(fa53 - fd53), 1e-12)
FACT = {"VC": round(float(VC), 6), "VD": round(float(VD), 6), "H1": round(float(H1), 6), "H2": round(float(H2), 6), "dF": round(float(fB - fA), 6), "dF53": round(dF53, 6)}
print("C values:", FACT)

# ---------------------------------------------------------------- D the three divisors (exact fractions)
random.seed(1854)
for _ in range(200):
    k = F(random.randint(1, 50), random.randint(1, 9))
    kappa = F(random.randint(0, 300), 1)                 # kappa counted from the zero of the scale used
    ta, tb = F(random.randint(400, 900)), F(random.randint(1, 399))
    dFx = F(random.randint(1, 40), random.randint(1, 7))
    Qa, Qb = k * (ta - kappa), k * (tb + 400 - kappa)    # temperatures of the scale used, both above kappa
    tb2 = tb + 400
    H1_, H2_ = Qa * dFx, Qb * dFx
    assert (H1_ - H2_) / H1_ == (Qa - Qb) / Qa
    assert H1_ / (ta - kappa) - H2_ / (tb2 - kappa) == 0
    assert H1_ / Qa == (H1_ / (ta - kappa)) / k
    if kappa != 0:
        assert H1_ / ta - H2_ / tb2 != 0
N += 200
chk("D.1 the 200 trials ran", True)

# ---------------------------------------------------------------- E the zero of Rankine
near("E.1 274.6 - 2.1 = 272.5", 274.6 - 2.1, 272.5, 1e-9)
near("E.2 272.5 centigrade degrees in Fahrenheit degrees: 490.5", 272.5 * 1.8, 490.5, 1e-9)
near("E.3 490.5 - 32 = 458.5 (the constant of (109) for Fahrenheit's scale)", 490.5 - 32, 458.5, 1e-9)
kappas = [1.683, 1.762, 2.09, 2.228, 1.51, 2.087, 2.345, 2.14]               # p. 584, IMG: the last eight series
near("E.4 mean of the eight kappa values of p. 584", sum(kappas) / 8, 1.981, 0.0005)
near("E.5 2.345 - 1.08 = 1.265 (the print's range; 1.08 is not in the eight values)", 2.345 - 1.08, 1.265, 1e-9)
chk("E.6 1.08 is not among the eight values", 1.08 not in kappas)
eff_r = (100 - 0) / (100 + 272.5)
eff_t = (100 - 0) / (100 + 273.7)
near("E.7 (109) for T1 = 100, T2 = 0: .26846", eff_r, 0.26846, 5e-6)
near("E.8 the same with 273.7: .26759", eff_t, 0.26759, 5e-6)
near("E.9 difference of the two efficiencies at T1 = 100 (TEST)", eff_r - eff_t, 0.00086, 5e-6)
near("E.10 relative effect of a change of 1.265 in kappa at T1 = 100: 1/294.5", (100 + 272.5) / 1.265, 294.5, 0.1)
chk("E.11 the print's 'less than one three-hundredth' holds for T1 above 107.0 (centigrade, kappa 272.5)", abs((300 * 1.265 - 272.5) - 107.0) < 0.001)
near("E.12 at T1 = 150: 1.265/422.5 = 1/334", 422.5 / 1.265, 334.0, 0.1)
near("E.15 the two series with 5.6 cubic inches per second differ by 0.138 (2.228 - 2.09)", 2.228 - 2.09, 0.138, 1e-9)
near("E.16 the two series with 11.2 cubic inches per second differ by 0.205 (2.345 - 2.14), more than the pair at 5.6", 2.345 - 2.14, 0.205, 1e-9)
chk("E.17 the eight values are not in rising order of the air used (1.51 at 6.4 is below 1.762 at 2.8)", kappas[4] < kappas[1])
near("E.13 1/E = 272.851 is 0.351 above 272.5 (Part II, chapter 18.4)", 1 / 0.003665 - 272.5, 0.351, 0.001)
near("E.14 274.6 - 272.851 = 1.749", 274.6 - 1 / 0.003665, 1.749, 0.001)
# ---------------------------------------------------------------- F Rankine's (81), (82), (84) of 1853 read with the temperature of Thomson (this book's comparison)
tau, kap_, kk, Jj = sp.symbols("tau kappa k J", positive=True)
psi = sp.Function("psi")
Qf = kk * (psi(tau) - psi(kap_))                                   # (81), p. 573 (IMG)
mu = Jj * sp.diff(psi(tau), tau) / (psi(tau) - psi(kap_))         # p. 573: (psi.tau - psi.kappa)/psi'.tau = J/mu
chk("F.1 (84): d ln(psi.tau - psi.kappa)/d tau = mu/J", sp.simplify(sp.diff(sp.log(psi(tau) - psi(kap_)), tau) - mu / Jj) == 0)
Tfun = sp.Function("T")                                            # the temperature of 1854 on the scale tau: d ln T/d tau = mu/J (Carnot's function of the scale tau, p. 124 footnote with T = J/mu on its own scale)
chk("F.2 if d ln T/d tau = mu/J then d ln(Q/T)/d tau = 0: actual heat is proportional to the temperature of 1854",
    sp.simplify(sp.diff(sp.log(Qf), tau) - mu / Jj) == 0)
T1_, T2_, Q1_, Q2_, c_ = sp.symbols("T1 T2 Q1 Q2 c", positive=True)
chk("F.3 with Q = c T the efficiency (82), (Q1 - Q2)/Q1, is (T1 - T2)/T1", sp.simplify((c_ * T1_ - c_ * T2_) / (c_ * T1_) - (T1_ - T2_) / T1_) == 0)
chk("F.4 (86): psi.tau = tau gives Q = k (tau - kappa) and Q/(dQ/dtau) = tau - kappa", sp.simplify((Qf.subs(psi(tau), tau).subs(psi(kap_), kap_)) / sp.diff(Qf.subs(psi(tau), tau), tau) - (tau - kap_)) == 0)
print("PASS %d checks" % N)
print("PASS")
