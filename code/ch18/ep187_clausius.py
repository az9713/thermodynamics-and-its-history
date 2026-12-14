"""Episode 18.7: Clausius 1854, Annalen der Physik und Chemie 93 No. 12, pp. 481 to 506.

Run: python -X utf8 code/ch18/ep187_clausius.py (from the book root). The last line is PASS.

Sections
A  dates and day counts
B  the chain (4) to (9) of the print: the functional equations for the value of a transformation
C  the passage of heat as a double transformation (p. 498)
D  N = 0 for two reservoirs; the efficiency; N for conduction (book's computation)
E  the reduction of a cycle with n reservoirs to one reference reservoir (Layer 2 proof)
F  the complete differential, equations (3), (12), (13), (13a), (14)
G  the gas assumption, equations (15) to (18), and the numbers a = 1/alpha
H  the gas assumption in terms of the energy U
"""
import random
from datetime import date
from fractions import Fraction

import sympy as sp

N = 0


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAILED: " + label


def near(label, a, b, tol):
    chk(label + " (" + str(a) + " vs " + str(b) + ")", abs(a - b) <= tol)


random.seed(1854)

# ---------------------------------------------------------------- A dates
d_rankine = date(1854, 1, 19)
d_thomson = date(1854, 5, 1)
d_insert = date(1854, 9, 15)
chk("A Thursday 19 Jan 1854", d_rankine.strftime("%A") == "Thursday")
chk("A Monday 1 May 1854", d_thomson.strftime("%A") == "Monday")
chk("A Friday 15 Sep 1854", d_insert.strftime("%A") == "Friday")
chk("A 102 days", (d_thomson - d_rankine).days == 102)
chk("A 137 days", (d_insert - d_thomson).days == 137)

# ---------------------------------------------------------------- B chain (4)-(9)
f, fp, Q, Qp, Q1, F12, F21, Ftt = sp.symbols("f fp Q Qp Q1 F12 F21 Ftt")
# (4) F21 = -F12 ; (5) -Q f + Q1 F12 = 0 ; (6) Qp fp + Q1 F21 = 0
sol = sp.solve([F21 + F12, -Q * f + Q1 * F12, Qp * fp + Q1 * F21], [F21, F12, Qp], dict=True)[0]
chk("B (7) from (4),(5),(6)", sp.simplify(-Q * f + sol[Qp] * fp) == 0)
# the combined cycle: (Qp - Q) fp + Q Ftt = 0, with Qp from (7)
Qp7 = Q * f / fp
Ftt_sol = sp.solve((Qp7 - Q) * fp + Q * Ftt, Ftt)[0]
chk("B (8) F(t,t') = f(t') - f(t)", sp.simplify(Ftt_sol - (fp - f)) == 0)

for _ in range(200):
    T = [Fraction(random.randint(200, 900), random.randint(1, 5)) for _ in range(4)]
    T1, T2, Tk, Tkp = T
    fv = lambda x: 1 / x
    Fv = lambda a, b: fv(b) - fv(a)
    q = Fraction(random.randint(1, 50))
    q1 = q * fv(Tk) / Fv(T1, T2) if Fv(T1, T2) != 0 else None
    if q1 is None:
        continue
    chk("B (5) holds", -q * fv(Tk) + q1 * Fv(T1, T2) == 0)
    qp = -q1 * Fv(T2, T1) / fv(Tkp)
    chk("B (6) holds", qp * fv(Tkp) + q1 * Fv(T2, T1) == 0)
    chk("B (7) holds", -q * fv(Tk) + qp * fv(Tkp) == 0)
    chk("B combined cycle", (qp - q) * fv(Tkp) + q * Fv(Tk, Tkp) == 0)

# ---------------------------------------------------------------- C passage = double transformation
T1s, T2s, Qs = sp.symbols("T1 T2 Q", positive=True)
chk("C identity", sp.simplify(Qs * (1 / T2s - 1 / T1s) - (Qs / T2s + (-Qs) / T1s)) == 0)

# ---------------------------------------------------------------- D two reservoirs
Th, Tc, Qh, Qc = sp.symbols("Th Tc Qh Qc", positive=True)
Nsum = -Qh / Th + Qc / Tc  # reservoir at Th gives Qh, reservoir at Tc receives Qc
Qc_sol = sp.solve(Nsum, Qc)[0]
chk("D Qc/Qh = Tc/Th", sp.simplify(Qc_sol / Qh - Tc / Th) == 0)
chk("D efficiency", sp.simplify((Qh - Qc_sol) / Qh - (1 - Tc / Th)) == 0)
# (5) with t = t1: K and K1 are one reservoir at T1; Q1 passes to K2 at T2
Q_, Q1_, f1, f2 = sp.symbols("Q_ Q1_ f1 f2")
chk("D (5) with t = t1 equals N = 0",
    sp.simplify((-Q_ * f1 + Q1_ * (f2 - f1)) - (-(Q_ + Q1_) * f1 + Q1_ * f2)) == 0)
# worked case: 400 and 300, Qh = 40
chk("D worked case Qc = 30", Fraction(40) * Fraction(300) / Fraction(400) == 30)
chk("D worked case efficiency", Fraction(40 - 30, 40) == Fraction(400 - 300, 400))
# conduction of Q = 100 from 400 to 300: N by the rule of p. 498
Ncond = Fraction(100) * (Fraction(1, 300) - Fraction(1, 400))
chk("D conduction N = 1/12", Ncond == Fraction(1, 12))
chk("D conduction N > 0", Ncond > 0)

# ---------------------------------------------------------------- E reduction to a reference reservoir
T_res = [Fraction(500), Fraction(400), Fraction(300)]
Q_rec = [Fraction(-100), Fraction(20), Fraction(45)]  # heat received by each reservoir
S = sum(q / t for q, t in zip(Q_rec, T_res))
chk("E example cycle has N = 0", S == 0)
T0 = Fraction(300)
q_ref = [-(-q) * T0 / t for q, t in zip(Q_rec, T_res)]  # engine E_i gives K0: q_i = Q_i T0/T_i
chk("E reference reservoir receives T0 * N", sum(q_ref) == T0 * S)
chk("E heat balance: work done = heat lost by reservoirs", -sum(Q_rec) == 35)
for _ in range(300):
    n = random.randint(2, 6)
    Ts = [Fraction(random.randint(100, 900)) for _ in range(n)]
    Qs_ = [Fraction(random.randint(-50, 50)) for _ in range(n)]
    S_ = sum(q / t for q, t in zip(Qs_, Ts))
    T0_ = Fraction(random.randint(100, 900))
    # engine i: K_i gives Q_i (receives -Q_i), K0 receives q_i with -Q_i... N=0 for the engine
    qi = [q * T0_ / t for q, t in zip(Qs_, Ts)]
    chk("E K0 receives T0 * S", sum(qi) == T0_ * S_)
    # each engine satisfies N = 0 (heat received by K_i is -Q_i, by K0 is q_i)
    chk("E each engine has N = 0",
        all((-q) / t + qv / T0_ == 0 for q, t, qv in zip(Qs_, Ts, qi)))

# ---------------------------------------------------------------- F complete differential
t, v, A = sp.symbols("t v A", positive=True)
U = sp.Function("U")(t, v)
p = sp.Function("p")(t, v)
Tf = sp.Function("T")(t)
Qt = sp.diff(U, t)                  # dQ/dt  from (2): dQ = dU + A p dv
Qv = sp.diff(U, v) + A * p          # dQ/dv
# (3)
eq3 = sp.diff(Qv, t) - sp.diff(Qt, v)
chk("F (3)", sp.simplify(eq3 - A * sp.diff(p, t)) == 0)
# exactness of dQ/T : d/dt(Qv/T) = d/dv(Qt/T)
cond = sp.diff(Qv / Tf, t) - sp.diff(Qt / Tf, v)
# (12): Qv T' = T (Qvt - Qtv)
cond12 = sp.simplify(cond * Tf ** 2 - (Tf * (sp.diff(Qv, t) - sp.diff(Qt, v)) - Qv * sp.diff(Tf, t)))
chk("F (12)", cond12 == 0)
# (13): with (3): Qv T' = A T dp/dt
cond13 = sp.simplify(cond * Tf ** 2 - (Tf * A * sp.diff(p, t) - Qv * sp.diff(Tf, t)))
chk("F (13)", cond13 == 0)
# (13a): Qv = A T dp/dT, T as independent variable
Tvar = sp.symbols("Tvar", positive=True)
P = sp.Function("P")(Tvar, v)
Tt = sp.Function("T")(t)
p_of_t = P.subs(Tvar, Tt)
chk("F chain rule for dp/dt",
    sp.simplify(sp.diff(p_of_t, t) - sp.Subs(sp.diff(P, Tvar), Tvar, Tt).doit() * sp.diff(Tt, t)) == 0)
# (14) with T = a + t gives C = A (a + t)
a, C = sp.symbols("a C", positive=True)
Tg = a + t
chk("F (14) with T = a + t gives C = A (a + t)",
    sp.simplify(sp.solve(sp.Eq(sp.diff(Tg, t) / Tg, A / C), C)[0] - A * (a + t)) == 0)

# ---------------------------------------------------------------- G gas assumption (15)-(18)
c = sp.symbols("c", positive=True)
pg = c * (a + t) / v
# (13) with Qv = A p : A p T' = A T dp/dt   ->  T'/T = (dp/dt)/p   (15)
chk("G (15) rewrite", sp.simplify(sp.diff(pg, t) / pg - 1 / (a + t)) == 0)  # (16)
Tsol = sp.dsolve(sp.Eq(sp.diff(Tf, t), Tf / (a + t)), Tf)
chk("G (17) T = const (a + t)", sp.simplify(Tsol.rhs.subs(sp.Symbol("C1"), 1) - (a + t)) == 0)
# (13) is satisfied by T = K (a + t), Qv = A p, p = c (a + t)/v
K = sp.symbols("K", positive=True)
Tk_ = K * (a + t)
chk("G (13) holds for T = K(a + t)",
    sp.simplify(A * pg * sp.diff(Tk_, t) - A * Tk_ * sp.diff(pg, t)) == 0)
near("G a for alpha .003665", 1 / 0.003665, 272.851, 0.0006)
near("G a for alpha .00367", 1 / 0.00367, 272.48, 0.0006)

# ---------------------------------------------------------------- H the assumption in terms of U
Uv = sp.diff(U, v)
chk("H Qv = A p iff dU/dv = 0", sp.simplify((Uv + A * p) - A * p - Uv) == 0)

print("checks:", N)
print("PASS")
