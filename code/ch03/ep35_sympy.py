# code/ch03/ep35_sympy.py -- symbolic steps of ch03/ep35.md (Krafft 1739, Richmann 1750).
# Run from ROOT:  python -X utf8 code/ch03/ep35_sympy.py     (prints PASS)
import sympy as sp

N = 0


def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1


a, b, c, d, m, n, o, p, x, g, de, al, be, k = sp.symbols("a b c d m n o p x gamma delta alpha beta kappa", positive=True)
M1, M2, G1, G2, t1, t2, t3, t4, tx, z = sp.symbols("M1 M2 G1 G2 t1 t2 t3 t4 t_x z", real=True)

# --- 1. Richmann p. 153: spread the heat over the sum of the masses (section 2) --------------------------------
part1, part2 = a * m / (a + b), b * n / (a + b)           # (1) mass a with degree m over a+b; (2) mass b with degree n over a+b
check(sp.simplify(part1 + part2 - (a * m + b * n) / (a + b)) == 0, "(3) sum = (am + bn)/(a+b)")
# --- 2. same result from conservation: sum M_i (t_x - t_i) = 0 -------------------------------------------------
sol = sp.solve(sp.Eq(M1 * (tx - t1) + M2 * (tx - t2), 0), tx)[0]
check(sp.simplify(sol - (M1 * t1 + M2 * t2) / (M1 + M2)) == 0, "two masses: weighted mean")
sol4 = sp.solve(sp.Eq(M1 * (tx - t1) + M2 * (tx - t2) + G1 * (tx - t3) + G2 * (tx - t4), 0), tx)[0]
check(sp.simplify(sol4 - (M1 * t1 + M2 * t2 + G1 * t3 + G2 * t4) / (M1 + M2 + G1 + G2)) == 0, "vessel and thermometer: four terms")
# --- 3. translation invariance: the unknown zero of the scale cancels (Richmann p. 167 note) ----------------------
shifted = ((m + z) * a + (n + z) * b) / (a + b)
check(sp.simplify(shifted - (z + (m * a + n * b) / (a + b))) == 0, "((m+z)a + (n+z)b)/(a+b) = z + (ma + nb)/(a+b)")
w1, w2 = sp.symbols("w1 w2", positive=True)
check(sp.simplify(((w1 * (t1 + z) + w2 * (t2 + z)) / (w1 + w2)) - z - (w1 * t1 + w2 * t2) / (w1 + w2)) == 0, "any weights: shift of every degree by z shifts the mean by z")
# --- 4. the vessel term: equal-heat form (p. 155) with c = thermometer mass, d = vessel mass ------------------------
mix4 = (a * m + b * n + c * o + d * p) / (a + b + c + d)
check(sp.simplify(mix4.subs({c: 0, d: 0}) - (a * m + b * n) / (a + b)) == 0, "c = d = 0 gives the two-mass mean")
# vessel and thermometer at the degree m of the cold part (Richmann's column C. VII reading)
cm = sp.simplify(mix4.subs({o: m, p: m}))
check(sp.simplify(cm - ((a + c + d) * m + b * n) / (a + b + c + d)) == 0, "vessel and thermometer at the cold degree m")
check(sp.simplify(cm - m - b * (n - m) / (a + b + c + d)) == 0, "rise above m = b(n-m)/(a+b+c+d), smaller than b(n-m)/(a+b)")
# --- 5. Krafft p. 229: x = (alpha m + beta n)/(gamma a + delta b) -------------------------------------------------
X = (al * m + be * n) / (g * a + de * b)
beta_sol = sp.solve(sp.Eq(X.subs(n, m), m), be)[0]                      # condition (i): equal degrees give that degree
check(sp.simplify(beta_sol - (g * a + de * b - al)) == 0, "(i): beta = gamma a + delta b - alpha")
X1 = sp.simplify(X.subs(be, beta_sol))
check(sp.simplify(X1 - (n + al * (m - n) / (g * a + de * b))) == 0, "x = n + alpha (m-n)/(gamma a + delta b)")
# (ii) a -> infinity gives x = m  <=>  alpha/(gamma a + delta b) -> 1; alpha = gamma a satisfies it
Xa = X1.subs(al, g * a)
check(sp.limit(Xa, a, sp.oo) == m, "(ii): alpha = gamma a gives x -> m as a -> oo")
check(sp.limit(Xa, b, sp.oo) == n, "(iii): beta = delta b gives x -> n as b -> oo")
check(sp.simplify(Xa - (g * a * m + de * b * n) / (g * a + de * b)) == 0, "Krafft: x = (gamma a m + delta b n)/(gamma a + delta b)")
# Gap: (i) to (iii) do not force alpha = gamma a. A constant kappa added to alpha meets all three limits.
Xk = X1.subs(al, g * a + k)
check(sp.limit(Xk, a, sp.oo) == m and sp.limit(Xk, b, sp.oo) == n and sp.simplify(Xk.subs(n, m) - m) == 0, "alpha = gamma a + kappa also meets (i), (ii), (iii)")
# exchange symmetry (a, m, gamma) <-> (b, n, delta) forces kappa = 0 within this family
Xk_swapped = Xk.subs({a: b, b: a, m: n, n: m, g: de, de: g}, simultaneous=True)
check(sp.simplify(sp.numer(sp.together(Xk - Xk_swapped))) != 0, "with kappa != 0 the family is not symmetric under exchange")
check(sp.simplify(Xk.subs(k, 0) - Xk_swapped.subs(k, 0)) == 0, "kappa = 0 is symmetric")
# the constants from the first pair, then the second as a result
G, D = sp.symbols("G D", positive=True)
solg = sp.solve(sp.Eq((G * 44 + D * 120) / (G + D), 76), G)[0]
check(sp.simplify(solg - sp.Rational(11, 8) * D) == 0, "pair 1: gamma = 11 delta/8")
x2 = ((G * 64 + D * sp.Rational(223, 2)) / (G + D)).subs(G, sp.Rational(11, 8) * D)
check(sp.simplify(x2) == 84, "pair 2: the formula gives 84 with no further constant")
# Krafft's corollary (p. 230): the rise of the colder fluid
check(sp.simplify(Xa - m - de * b * (n - m) / (g * a + de * b)) == 0, "rise = delta b (n-m)/(gamma a + delta b)")
check(sp.simplify((de * b * (n - m) / (g * a + de * b)).subs(b, a) - de / (g + de) * (n - m)) == 0, "a = b: delta/(gamma+delta) (n-m)")
# --- 6. Boerhaave: equal masses ---------------------------------------------------------------------------------
eq = sp.simplify(((a * m + a * n) / (2 * a)) - (m + (n - m) / 2))
check(eq == 0, "equal masses: mean = m + (n-m)/2")
check(sp.simplify(sp.solve(sp.Eq((n - m) / 2, m), n)[0] - 3 * m) == 0, "(n-m)/2 < m exactly when n < 3m")
# --- 7. Richmann's cooling law: eps_{k+1} = eps_k (1 - b/a)  [p. 193 table: columns II and III] --------------------
kk = sp.symbols("k", integer=True, positive=True)
eps = lambda j: (a - b) ** j / a ** (j - 1)
u = sp.symbols("u", positive=True)                      # u stands for a - b with 0 < u < a (symbol kept positive for symbolic powers)
epsu = lambda j: u ** j / a ** (j - 1)
check(sp.simplify(epsu(kk + 1) / epsu(kk) - u / a) == 0, "ratio of successive excesses is (a-b)/a = u/a")
check(sp.simplify(eps(1) - (a - b)) == 0 and sp.simplify(eps(2) - (a - b) ** 2 / a) == 0 and sp.simplify(eps(3) - (a - b) ** 3 / a ** 2) == 0, "rows 1, 2, 3 of the table: a-b, (a-b)^2/a, (a-b)^3/a^2")
# column III: the loss in moment j is eps_{j-1} - eps_j; the table prints b (a-b)^(j-1)/a^(j-1)
loss = lambda j: sp.simplify(((a - b) ** (j - 1) / a ** (j - 2) if j > 1 else a) - eps(j)) if j >= 1 else 0
check(all(sp.simplify(loss(j) - b * (a - b) ** (j - 1) / a ** (j - 1)) == 0 for j in range(1, 8)), "column III: loss in moment j = b (a-b)^(j-1)/a^(j-1)")
check(sp.simplify(epsu(kk) - a * (u / a) ** kk) == 0, "eps_k = a (1 - b/a)^k = a (u/a)^k")
# a^(n-1) : (a-b)^n = 1 : D_n  (section 26)
Dn = sp.symbols("D_n", positive=True)
check(sp.simplify(sp.solve(sp.Eq(a ** (kk - 1) / u ** kk, 1 / Dn), Dn)[0] - epsu(kk)) == 0, "section 26: a^(n-1) : (a-b)^n = 1 : D_n")
# --- 8. numbers: the ratio per moment, the time constant ---------------------------------------------------------
lam = sp.Rational(153, 162)
check(lam == sp.Rational(17, 18), "lambda = 17/18")
tau5 = 5 / sp.log(sp.Rational(18, 17))              # minutes; one moment = 5 min (Exp. IX: n = minutes/5)
half = 5 * sp.log(2) / sp.log(sp.Rational(18, 17))
print("1 - 17/18 = %s = %.4f per 5 min; time constant %.1f min; halving time %.1f min" % (sp.Rational(1, 18), 1 / 18, float(tau5), float(half)))
check(round(float(tau5), 1) == 87.5 and round(float(half), 1) == 60.6, "time constant 87.5 min; halving time 60.6 min")
check(round(float(sp.log(sp.Rational(18, 17))), 4) == 0.0572, "ln(18/17) = 0.0572 per moment")
print("\nep35_sympy.py: %d checks" % N)
print("PASS")
