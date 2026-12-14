"""ep195_clausius_cycle.py: checks for episode 19.5 (Clausius, Annalen 97 No. 3, pp. 441 to 476).
Run from ROOT: python -X utf8 code/ch19/ep195_clausius_cycle.py   (needs sympy). Prints PASS on the last line.
Printed values are values read on the page images of sim_annalen-der-physik_1856_97_3 (page = leaf + 337) unless marked COMPUTED.
Pages read on the image: 441, 444, 448, 449, 452, 453, 454, 459, 460, 461, 462, 463, 466 to 471, 473, 474, 475, 476.
Section numbers are the code anchors of the text: <!-- code: code/ch19/ep195_clausius_cycle.py §n -->.
The g table (section 8) is the table of Part 2 (pp. 555 to 558 of No. 4), used here only for Tables 1 and 2 of p. 461 and p. 462."""
import csv
import datetime as dt
import math
import os
import sympy as sp

FAILS = []
N = 0
HERE = os.path.dirname(os.path.abspath(__file__))


def chk(name, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(name)
        print("FAIL", name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(got - want) <= tol)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


# ---------------------------------------------------------------- 1. the days
d = dt.date
near("19 Jan 1854 to 20 Mar 1856", (d(1856, 3, 20) - d(1854, 1, 19)).days, 791, 0)
near("25 Apr 1855 to 20 Mar 1856", (d(1856, 3, 20) - d(1855, 4, 25)).days, 330, 0)
near("19 Jan 1854 to 25 Apr 1855", (d(1855, 4, 25) - d(1854, 1, 19)).days, 461, 0)
chk("19 Jan 1854 is a Thursday", d(1854, 1, 19).weekday() == 3)
chk("25 Apr 1855 is a Wednesday", d(1855, 4, 25).weekday() == 2)
chk("20 Mar 1856 is a Thursday", d(1856, 3, 20).weekday() == 3)

# ---------------------------------------------------------------- 2. (III) and (IV) from (I) and (II)
# Premises: P1 = (I), A W = Q on a closed cycle; P2 = (II) with N = 0 for a reversible cycle;
# P3 the state is given by (v, T); dQ = X dv + Y dT with X = dQ/dv, Y = dQ/dT; p = p(v, T);
# P4 the functions are differentiable, so a loop of zero integral for every small loop gives a zero integrand.
# Gap: P4 is an assumption of the print (it is not argued); a reversible small loop is assumed to exist for every (v, T).
v, T, A = sp.symbols("v T A", positive=True)
X = sp.Function("X")(v, T)
Y = sp.Function("Y")(v, T)
p = sp.Function("p")(v, T)
# Green's theorem, counter-clockwise in the (v, T) plane: loop integral of (L dv + M dT) = area integral of (dM/dv - dL/dT).
green_dQ = sp.diff(Y, v) - sp.diff(X, T)
green_pdv = -sp.diff(p, T)                       # L = p, M = 0
# (I): green_dQ = A * green_pdv. This is (III) written as X_T - Y_v = A p_T:
chk("(III) is (I) in the small loop", zero((sp.diff(X, T) - sp.diff(Y, v)) - A * sp.diff(p, T) + (green_dQ - A * green_pdv)))
# (II) with N = 0: the integrand of dQ/T is zero
II_integrand = sp.diff(Y / T, v) - sp.diff(X / T, T)
# T**2 * (II integrand) = X - T (X_T - Y_v); under (III) this is X - A T p_T
expr = sp.expand(T ** 2 * II_integrand)
chk("T^2 x (II integrand) = X - T (X_T - Y_v)", zero(expr - (X - T * (sp.diff(X, T) - sp.diff(Y, v)))))
chk("(IV): X = A T p_T follows", zero(expr.subs(sp.diff(Y, v), sp.diff(X, T) - A * sp.diff(p, T)) - (X - A * T * sp.diff(p, T))))
# a gas with dU = c_v(T) dT (premise P5, Joule's result): X = A p, Y = c_v(T); p v = R T
R_, cv = sp.symbols("R cv", positive=True)
pg_ = R_ * T / v
chk("gas: (III) holds with X = A p, Y = c_v", zero(sp.diff(A * pg_, T) - 0 - A * sp.diff(pg_, T)))
chk("gas: (IV) holds, A T p_T = A p", zero(A * T * sp.diff(pg_, T) - A * pg_))
# saturated steam: p depends on T only; dv = u dm, dQ = r dm at constant T, so X = r/u; (IV) gives (VI): u = r/(A T dp/dT)
r_, u_, dpdT = sp.symbols("r u dpdT", positive=True)
chk("(VI) from (IV) with X = r/u", zero(sp.solve(sp.Eq(r_ / u_, A * T * dpdT), u_)[0] - r_ / (A * T * dpdT)))

# ---------------------------------------------------------------- 3. (2), (3), (4) and the bound
# Premises: (I), (II); Q = Q1 + Q0 with Q1 taken at temperatures up to T1, Q0 given up at the constant T0; N >= 0 (stated by the print,
# p. 449, from the paper of 1854; NOT proved here).
Q1, Q0, T0, T1, N_, J1, W = sp.symbols("Q1 Q0 T0 T1 N J1 W")
Q0_sol = sp.solve(sp.Eq(J1 + Q0 / T0, -N_), Q0)[0]                 # (II) split in the two parts
chk("p. 452: Q0 = -T0 J1 - T0 N", zero(Q0_sol - (-T0 * J1 - T0 * N_)))
W2 = (Q1 + Q0_sol) / A                                              # (I): W = (Q1 + Q0)/A
chk("(2): W = (1/A)(Q1 - T0 J1 - T0 N)", zero(W2 - (Q1 - T0 * J1 - T0 * N_) / A))
W3 = W2.subs(N_, 0)
chk("(2) - (3) = -(T0/A) N", zero(W2 - W3 + T0 * N_ / A))
W4 = W3.subs(J1, Q1 / T1)
chk("(4): W = (Q1/A)(T1 - T0)/T1", zero(W4 - Q1 / A * (T1 - T0) / T1))
# the bound: if every element of Q1 is taken at T <= T1, then J1 >= Q1/T1, and W <= (Q1/A)(T1 - T0)/T1 (N = 0) -- check on heat taken
# in a liquid warmed from T0 to T1 (dQ = M c dT): J1 = M c ln(T1/T0) >= M c (T1 - T0)/T1 = Q1/T1
Mc = sp.symbols("Mc", positive=True)
t_, Ta, Tb = sp.symbols("t Ta Tb", positive=True)
for Ta_, Tb_ in [(323, 383), (323, 423), (323, 453)]:
    J = float(sp.integrate(1 / t_, (t_, Ta_, Tb_)))
    chk("J1 >= Q1/T1 for T from %d to %d" % (Ta_, Tb_), J >= (Tb_ - Ta_) / Tb_)
# heat passing from a fire at T' to the body at T1 (T' > T1): the work of p. 473, (4) with T' against (4) with T1
Tp = sp.symbols("Tp", positive=True)
lost = Q1 / A * (Tp - T0) / Tp - Q1 / A * (T1 - T0) / T1
Ncond = Q1 / T1 - Q1 / Tp                     # the uncompensated transformation of the conduction (N >= 0 when Tp >= T1)
chk("work gained by heat at the fire temperature = (T0/A) N_cond", zero(lost - T0 / A * Ncond))

# ---------------------------------------------------------------- 4. (13) to (VII): the adiabatic expansion
# Premises: (II); dQ = r dm + [(M - m) c + m h] dT (m the vapour mass, h the specific heat of the saturated vapour, c of the liquid);
# for the loop in (m, T) the integrand of dQ/T is zero, which gives (12); dQ = 0 gives (13).
m, M, c, h = sp.symbols("m M c h")
r = sp.Function("r")(T)
L_dm = r / T                                    # coefficient of dm in dQ/T
L_dT = ((M - m) * c + m * h) / T                # coefficient of dT in dQ/T
exact = sp.diff(L_dm, T) - sp.diff(L_dT, m)
h_sol = sp.solve(sp.Eq(exact, 0), h)[0]
chk("(12): h - c = dr/dT - r/T", zero(h_sol - c - (sp.diff(r, T) - r / T)))
dm, dT = sp.symbols("dm dT")
eq13 = r * dm + (m * (h - c) + M * c) * dT
eq13 = eq13.subs(h, h_sol)
chk("(13) to (14): r dm + m dr - (m r/T) dT + M c dT", zero(eq13 - (r * dm + m * sp.diff(r, T) * dT - m * r / T * dT + M * c * dT)))
# (15): d(mr/T) + M c dT/T = 0 -> (VII)
m1, r1, T1s, T2s, mr = sp.symbols("m1 r1 T1s T2s mr", positive=True)
Ts = sp.symbols("Ts", positive=True)
Fm = sp.Function("F")(Ts)                        # F = m r / T
sol = sp.dsolve(sp.Eq(Fm.diff(Ts), -M * c / Ts), Fm)
C1 = sp.symbols("C1")
Fgen = sol.rhs
Fval = Fgen.subs(Ts, T1s)
Cs = sp.solve(sp.Eq(Fval, m1 * r1 / T1s), C1)[0]
F_T2 = sp.simplify(Fgen.subs(C1, Cs).subs(Ts, T2s))
VII = m1 * r1 / T1s - M * c * sp.log(T2s / T1s)
chk("(VII): m r/T = m1 r1/T1 - M c ln(T/T1)", zero(sp.expand_log(F_T2 - VII, force=True)))

# ---------------------------------------------------------------- 5. (19) from (17), (VI), (VII); (18) to (22) sum to (X); (X) to (XI)
# W2 = integral of p dv with dv = d(m u) (sigma constant, p. 462); (17): p dv = d(m u p) - m u (dp/dT) dT; (VI): u dp/dT = r/(A T).
m2, r2, u1, u2, p1, p2, p0, sig = sp.symbols("m2 r2 u1 u2 p1 p2 p0 sigma", positive=True)
Tt = sp.symbols("Tt", positive=True)
mr_over_T = m1 * r1 / T1s - M * c * sp.log(Tt / T1s)                    # (VII), m r / T as a function of Tt
integral = sp.integrate(mr_over_T, (Tt, T1s, T2s))                       # integral of (m r/T) dT from T1 to T2
W2_derived = m2 * u2 * p2 - m1 * u1 * p1 - integral / A
m2r2 = T2s * (m1 * r1 / T1s - M * c * sp.log(T2s / T1s))               # (VII) at T2
W2_print = m2 * u2 * p2 - m1 * u1 * p1 + (m1 * r1 - m2r2 + M * c * (T1s - T2s)) / A    # (19)
chk("(19) is the integral of (17) with (VI) and (VII)", zero(sp.expand_log(W2_derived - W2_print, force=True)))
W1 = m1 * u1 * p1 + M * sig * p1                                          # (18)
W3_ = -m2 * u2 * p0 - M * sig * p0                                        # (20)
W4_ = M * sig * p0                                                        # (21)
W5_ = -M * sig * p1                                                       # (22)
X_ = (m1 * r1 - m2 * r2 + M * c * (T1s - T2s)) / A + m2 * u2 * (p2 - p0)  # (X)
# (19) written with r2 in place of the (VII) product: replace m2r2 by the symbol product
W2_sym = m2 * u2 * p2 - m1 * u1 * p1 + (m1 * r1 - m2 * r2 + M * c * (T1s - T2s)) / A
chk("(18) + (19) + (20) + (21) + (22) = (X)", zero(W1 + W2_sym + W3_ + W4_ + W5_ - X_))
# (23): T2 = T1, m2 r2 = m1 r1, m2 u2 = m1 u1, p2 = p1
chk("(23): W' = m1 u1 (p1 - p0)", zero(X_.subs({T2s: T1s, m2: m1, r2: r1, u2: u1, p2: p1}) - m1 * u1 * (p1 - p0)))
# (24) and (XI): T2 = T0, p2 = p0 (the premise: the steam is at the condenser pressure when it is at the condenser temperature)
T0s = sp.symbols("T0s", positive=True)
m0r0 = T0s * (m1 * r1 / T1s - M * c * sp.log(T0s / T1s))
W24 = (m1 * r1 - m0r0 + M * c * (T1s - T0s)) / A
XI = (m1 * r1 * (T1s - T0s) / T1s + M * c * (T1s - T0s + T0s * sp.log(T0s / T1s))) / A
chk("(XI) from (24) and (VII) at T0", zero(sp.expand_log(W24 - XI, force=True)))
# the route of p. 471: (3) with Q1 = m1 r1 + M c (T1 - T0) and J1 = m1 r1/T1 + M c ln(T1/T0)
Q1_ = m1 * r1 + M * c * (T1s - T0s)
J1_ = m1 * r1 / T1s + M * c * sp.log(T1s / T0s)
chk("(XI) = (3) with N = 0", zero(sp.expand_log((Q1_ - T0s * J1_) / A - XI, force=True)))

# ---------------------------------------------------------------- 6. (25) to (27): the series
z = sp.symbols("z", positive=True)
f = 1 + (1 - z) / z * sp.log(1 - z)
ser = sum(z ** n / (n * (n + 1)) for n in range(1, 9))
chk("f(z) series to z^8", zero(sp.series(f, z, 0, 9).removeO() - ser))
S = sp.simplify(f / z)
chk("1 + T0/(T1-T0) ln(T0/T1) = f(z), z = (T1-T0)/T1", zero(sp.expand_log((1 + T0s / (T1s - T0s) * sp.log(T0s / T1s)).subs(T0s, T1s * (1 - z)) - f, force=True)))
Tz = sp.symbols("Tz", positive=True)
chk("(26): T0/(T1-T0) = (1-z)/z", zero((T0s / (T1s - T0s) - (1 - z) / z).subs(T0s, T1s * (1 - z))))
chk("sum of 1/(n(n+1)) is 1", sp.summation(1 / (sp.Symbol("n", integer=True, positive=True) * (sp.Symbol("n", integer=True, positive=True) + 1)), (sp.Symbol("n", integer=True, positive=True), 1, sp.oo)) == 1)
Sf = sp.lambdify(z, f / z, "math")
vals = [Sf(x / 1000) for x in range(1, 1000)]
chk("S(z) between 1/2 and 1 on a grid of 999 points", all(0.5 < s < 1 for s in vals))
chk("S(z) increases on the grid", all(vals[i] < vals[i + 1] for i in range(len(vals) - 1)))
near("S(0.001) near 1/2", vals[0], 0.5, 0.001)
near("S(0.999) near 1", vals[-1], 1.0, 0.01)

# ---------------------------------------------------------------- 7. the bound of p. 474, and the cycle in numbers
T0n = 273 + 50
for t1, printed in [(110, 0.157), (150, 0.236), (180, 0.287)]:
    zz = (273 + t1 - T0n) / (273 + t1)
    near("p. 474: (T1-T0)/T1 for t1 = %d" % t1, round(zz, 3), printed, 1e-9)
zf = (273 + 1000 - T0n) / (273 + 1000)
near("p. 474: fire 1000 degrees", round(zf, 3), 0.746, 1e-9)
near("fire bound / 110-degree bound", zf / ((273 + 110 - T0n) / (273 + 110)), 4.76, 0.01)
Ainv, cw = 423.55, 1.0130
rr = lambda t: 607 - 0.708 * t
cycle = {}
for t1 in (110, 150, 180):
    Tn1 = 273 + t1
    zz = (Tn1 - T0n) / Tn1
    Q1n = rr(t1) + cw * (Tn1 - T0n)                                   # M = m1 = 1 (the print has m1 a little less than M)
    Wn = Ainv * (rr(t1) * zz + cw * (Tn1 - T0n) * zz * float(Sf(zz)))
    Wxi = Ainv * (rr(t1) * zz + cw * (Tn1 - T0n + T0n * math.log(T0n / Tn1)))
    near("(25) = (XI) numerically, t1 = %d" % t1, Wn, Wxi, 1e-6 * Wxi)
    cycle[t1] = (Q1n, Wn, Wn / (Ainv * Q1n), float(Sf(zz)), zz)
    chk("work below (Q1/A) z, t1 = %d" % t1, Wn < Ainv * Q1n * zz)
near("Q1 at 110", cycle[110][0], 589.9, 0.05)
near("Q1 at 150", cycle[150][0], 602.1, 0.05)
near("Q1 at 180", cycle[180][0], 611.25, 0.05)
near("W' at 110", cycle[110][1], 37239, 2)
near("W' at 150", cycle[150][1], 55672, 2)
near("W' at 180", cycle[180][1], 67192, 2)
near("W'/(Q1/A) at 110", cycle[110][2], 0.1490, 0.0002)
near("W'/(Q1/A) at 150", cycle[150][2], 0.2183, 0.0002)
near("W'/(Q1/A) at 180", cycle[180][2], 0.2595, 0.0002)
near("S at 110", cycle[110][3], 0.5284, 0.0002)
near("S at 150", cycle[150][3], 0.5448, 0.0002)
near("S at 180", cycle[180][3], 0.5562, 0.0002)
# m1 r1 against M c (T1 - T0): "bei Weitem groesser" (p. 470)
near("m1 r1 / (M c (T1-T0)) at 150, 50", rr(150) / (cw * 100), 4.94, 0.01)
near("W'/(Q1/A) = z x (r z + c dT S)/(r + c dT) at 150 (algebra)", cycle[150][2], cycle[150][4] * (rr(150) + cw * 100 * cycle[150][3]) / (rr(150) + cw * 100), 1e-9)

# ---------------------------------------------------------------- 8. Tables 1 and 2 of pp. 461 and 462 (inputs of Part 2: r = 607 - 0,708 t, c = 1,0130, the g table)
T = {}
with open(os.path.join(HERE, "step6-checks", "clausius", "gtable.csv")) as fh:
    for row in csv.DictReader(fh):
        T[int(row["t"])] = (float(row["p_mmHg"]), float(row["g_mmHg_per_deg"]))
k, sigma = 13.596, 0.001
t1 = 150
T1n = 273 + t1
p1t, g1t = T[150]
u1n = rr(150) * Ainv / (T1n * g1t * k)
tab1 = {125: 0.956, 100: 0.911, 75: 0.866, 50: 0.821}
tab2a = {125: 1.88, 100: 3.90, 75: 9.23, 50: 25.7}
tab2b = {125: 1.93, 100: 4.16, 75: 10.21, 50: 29.7}
for tt in (125, 100, 75, 50):
    Tn = 273 + tt
    mm = Tn / rr(tt) * (rr(150) / T1n - cw * math.log(Tn / T1n))
    near("Table 1 m/M at %d (VII), r linear in t, 0.003" % tt, mm, tab1[tt], 0.003)
    ptt, gtt = T[tt]
    mu = (u1n * g1t * k - cw * Ainv * math.log(Tn / T1n)) / (gtt * k)    # (VIII), M = m1 = 1
    vr = (mu + sigma) / (u1n + sigma)
    near("Table 2 v/v1 at %d (VIII), 1.5 per cent" % tt, vr, tab2a[tt], 0.015 * tab2a[tt])
    near("Table 2 (p1/p)(T/T1) at %d" % tt, p1t / ptt * Tn / T1n, tab2b[tt], 0.005 * tab2b[tt])
    # the same m u from (VI): m u = m r/(A T g): a second route to the same number
    mu2 = mm * rr(tt) * Ainv / (Tn * gtt * k)
    near("m u from (VI) and from (VIII) at %d" % tt, mu2, mu, 0.002 * mu)
near("26-fold: 25.7 rounds to 26", round(25.7), 26, 0)
near("ratio 29.7/25.7", 29.7 / 25.7, 1.156, 0.001)

# ---------------------------------------------------------------- 9. the loss of work by incomplete expansion (COMPUTED BY THIS BOOK)
# N(T2) = (Q1 - A W)/T0 - J1, from (2) with Q0 = -(Q1 - A W), for M = m1 = 1, t1 = 150, t0 = 50; W from (X) and (VII).
t0n = 50
T0n_ = 273 + t0n
p0t, g0t = T[50]
Q1n = rr(150) + cw * (T1n - T0n_)
J1n = rr(150) / T1n + cw * math.log(T1n / T0n_)
Wxi = Ainv * (rr(150) * (T1n - T0n_) / T1n + cw * (T1n - T0n_ + T0n_ * math.log(T0n_ / T1n)))
Ns = {}
for t2 in range(50, 151, 10):
    T2n = 273 + t2
    p2t, g2t = T[t2]
    m2 = T2n / rr(t2) * (rr(150) / T1n - cw * math.log(T2n / T1n))
    u2n = rr(t2) * Ainv / (T2n * g2t * k)
    P = m2 * u2n * (p2t - p0t) * k                                           # m2 u2 (p2 - p0) in kgm
    Wt = Ainv * (rr(150) - m2 * rr(t2) + cw * (T1n - T2n)) / 1.0 * 1.0 + P     # (X)
    Nn = (Q1n - Wt / Ainv) / T0n_ - J1n
    Ns[t2] = (Wt, Nn, P)
near("N at T2 = T0 is zero", Ns[50][1], 0.0, 1e-9)
near("W at T2 = T0 equals (XI)", Ns[50][0], Wxi, 1e-6 * Wxi)
chk("N >= 0 at every sampled T2 (a test of the premise in this model, not a proof)", all(Ns[t][1] >= -1e-9 for t in Ns))
chk("N increases with T2 on the sample", all(Ns[a][1] < Ns[b][1] for a, b in zip(range(50, 150, 10), range(60, 151, 10))))
near("dN/dP = -A/T0: N(T2) - N with P removed, t2 = 100", Ns[100][1] - (((Q1n - (Ns[100][0] - Ns[100][2]) / Ainv) / T0n_) - J1n), -Ns[100][2] / (Ainv * T0n_), 1e-9)

# ---------------------------------------------------------------- 10. Table 3 of p. 463 by (IX), and the 18700 of p. 463
# (IX): W = m u p - m1 u1 p1 + (1/A)[m1 r1 - m r + M c (T1 - T)], M = m1 = 1 kg, p in kg per square metre (mm Hg x 13,596)
tab3 = {125: 11300, 100: 23200, 75: 35900, 50: 49300}
tab3c = {}
for tt in (125, 100, 75, 50):
    Tn = 273 + tt
    ptt, gtt = T[tt]
    mm = Tn / rr(tt) * (rr(150) / T1n - cw * math.log(Tn / T1n))
    mut = mm * rr(tt) * Ainv / (Tn * gtt * k)
    Wt9 = mut * ptt * k - u1n * p1t * k + Ainv * (rr(150) - mm * rr(tt) + cw * (T1n - Tn))
    tab3c[tt] = Wt9
    near("Table 3 W/M at %d by (IX), 1 per cent" % tt, Wt9, tab3[tt], 0.01 * tab3[tt])
near("p. 463: work of evaporation at 150 degrees, p1 u1 in kgm, 0.5 per cent", u1n * p1t * k, 18700, 0.005 * 18700)
print("checks run:", N)
if FAILS:
    print("FAILS:", FAILS)
else:
    print("computed values: W' (kgm) %s; N(T2) %s" % ({t: round(cycle[t][1]) for t in cycle}, {t: round(Ns[t][1], 4) for t in Ns}))
    print("PASS")
