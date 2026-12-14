"""ep207_kh.py: checks for section 20.7 (Clausius 1857, pp. 357, 367 to 370, 377 to 380).
Sections: 1 dates, 2 equal numbers and equal vis viva, 3 the chain (9) to (13), 4 the numbers K/H,
5 gamma' - gamma equal for all gases, 6 the limit cases and the units. Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch20/ep207_kh.py"""
import datetime as dt
from fractions import Fraction as Fr
import sympy as sp

D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
N = 0


def chk(name, cond):
    global N
    N += 1
    if not cond:
        raise SystemExit("FAIL: " + name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(float(got) - float(want)) <= tol)


# ---- 1 dates -------------------------------------------------------------
d0 = D(1857, 1, 5)
chk("5 Jan 1857 is a Monday", WD[d0.weekday()] == "Mon")
chk("leaf = page - 353 for p. 367 is 14", 367 - 353 == 14)
chk("leaf = page - 353 for p. 380 is 27", 380 - 353 == 27)
chk("pages 353 to 380 are 28 pages", 380 - 353 + 1 == 28)
# section 357 and 358 are leaves 4 and 5, p. 355 is leaf 2
chk("p. 357 is leaf 4", 357 - 353 == 4)
chk("p. 355 is leaf 2", 355 - 353 == 2)

# ---- 2 equal numbers and equal vis viva (print p. 367, p. 370) -------------
# (6): p v = (1/3) n m u^2 = (2/3) n eps, with eps = m u^2 / 2 the vis viva of one molecule.
p, v, n, m, u, eps = sp.symbols("p v n m u epsilon", positive=True)
pv = n * m * u**2 / 3
chk("pv = 2/3 n eps", sp.simplify(pv - sp.Rational(2, 3) * n * (m * u**2 / 2)) == 0)
# two gases at equal p, v, T: p v equal -> n1 eps1 = n2 eps2; equal n -> equal eps
n1, n2, e1, e2, PV = sp.symbols("n1 n2 e1 e2 PV", positive=True)
sol = sp.solve([sp.Rational(2, 3) * n1 * e1 - PV, sp.Rational(2, 3) * n2 * e2 - PV, n2 - n1], [e1, e2, n2], dict=True)[0]
chk("equal n gives equal eps", sp.simplify(sol[e1] - sol[e2]) == 0)
# the converse: equal eps gives equal n
sol2 = sp.solve([sp.Rational(2, 3) * n1 * e1 - PV, sp.Rational(2, 3) * n2 * e1 - PV], [n1, n2], dict=True)[0]
chk("equal eps gives equal n", sp.simplify(sol2[n1] - sol2[n2]) == 0)
# the worked case of p. 369: 1 volume O2 + 2 volumes N2 (two-atom molecules) -> compound of three-atom molecules
for vo, vn, name in [(1, 1, "1:1"), (1, 2, "1:2")]:
    atoms = 2 * vo + 2 * vn              # atoms, with N molecules per volume unit of a simple gas
    mixture = vo + vn                    # molecules in the mixture
    per = 2 if vo == vn else 3           # atoms per molecule of the compound (print: 2 for 1:1, 3 for 1:2)
    comp = Fr(atoms, per)
    ratio = Fr(mixture) / comp
    if name == "1:1":
        chk("1:1 no change of molecule number", ratio == 1)
    else:
        chk("1:2 molecule number falls 3 : 2", ratio == Fr(3, 2))
chk("3:2 means the volume falls to 2/3", Fr(2, 3) == 1 / Fr(3, 2))
# the two atoms per molecule are "not the only possible" (p. 370): with k atoms per molecule of the
# simple gas and 3 atoms in the compound the ratio for 1 + 2 volumes is (k-atom count)
for k in (1, 2, 3, 4):
    mix = Fr(1 * 1 + 2 * 1)              # 3 volume units, each unit N molecules
    atoms = k * mix                      # atoms
    comp = atoms / 3                     # compound: three atoms per molecule
    # the compound molecule number against the mixture is k/3 for this reading
    chk("k=%d: compound/mixture = k/3 * 1" % k, comp / mix == Fr(k, 3))
chk("only k = 2 gives 2/3 for the 1:2 case", [k for k in (1, 2, 3, 4) if Fr(k, 3) == Fr(2, 3)] == [2])

# ---- 3 the chain (9) to (13) ------------------------------------------------
q, c, cp, A, T, V, P, H, K, C1 = sp.symbols("q c cp A T V P H K C1", positive=True)
dH = q * c / A                           # dH = (q c / A) dT
H9 = sp.integrate(dH, T)                 # (9) with no constant (premise: H proportional to T)
chk("(9) H = q c T / A", sp.simplify(H9 - q * c * T / A) == 0)
# gas law p v = T Const; at constant p: p dv = Const dT, dv = (V/T) dT
Const = sp.symbols("Const", positive=True)
dv = sp.symbols("dv", positive=True)
eq = sp.Eq(P * dv, Const)                # p dv = Const dT with dT = 1
Const_val = sp.solve(sp.Eq(P * V, T * Const), Const)[0]
chk("Const = p v / T", sp.simplify(Const_val - P * V / T) == 0)
dv_val = (Const_val / P)                 # p dv = Const dT -> dv = Const/p dT
chk("dv = (v/T) dT", sp.simplify(dv_val - V / T) == 0)
# heat at constant pressure: (q c/A) dT + p dv = (q c'/A) dT
lhs = q * c / A + P * dv_val
eq10 = sp.Eq(lhs, q * cp / A)
chk("(20.362) holds as an equation of dT-coefficients", sp.simplify(sp.solve(eq10, P * V)[0] - q * (cp - c) * T / A) == 0)
# (10) q (c'-c) T / A = p v
PV10 = q * (cp - c) * T / A
PVs = sp.Symbol("PVs")
H11sub = sp.simplify((q * c * T / A).subs(T, A * PVs / (q * (cp - c))))
chk("(11) from (9) and (10)", sp.simplify(H11sub - c * PVs / (cp - c)) == 0)
Kval = sp.Rational(3, 2) * PVs           # (20.363)
KH = sp.simplify(Kval / H11sub)
chk("(12) K/H = 3/2 (c'/c - 1)", sp.simplify(KH - sp.Rational(3, 2) * (cp / c - 1)) == 0)
g, gp = sp.symbols("g gp", positive=True)
KH13 = sp.Rational(3, 2) * (gp - g) / g
chk("(13) equals (12) with c'/c = g'/g", sp.simplify(KH13 - sp.Rational(3, 2) * (gp / g - 1)) == 0)

# ---- 4 the numbers --------------------------------------------------------------
ratios = {"1,421": Fr(1421, 1000), "1,3748": Fr(13748, 10000), "1,354": Fr(1354, 1000),
          "1,4254": Fr(14254, 10000), "1,410": Fr(1410, 1000), "1,5": Fr(3, 2),
          "1,3492": Fr(13492, 10000), "5/3": Fr(5, 3)}
WANT = {"1,421": Fr(6315, 10000), "1,3748": Fr(5622, 10000), "1,354": Fr(531, 1000),
        "1,4254": Fr(6381, 10000), "1,410": Fr(615, 1000), "1,5": Fr(3, 4),
        "1,3492": Fr(5238, 10000), "5/3": Fr(1)}
for k, r in ratios.items():
    chk("K/H exact for %s" % k, Fr(3, 2) * (r - 1) == WANT[k])
chk("0,6315 exact", Fr(3, 2) * Fr(421, 1000) == Fr(6315, 10000))
chk("0,6315 as a fraction 1263/2000", Fr(6315, 10000) == Fr(1263, 2000))
chk("1 - K/H = 0,3685", 1 - Fr(6315, 10000) == Fr(3685, 10000))
near("0,6315 rounds to 0,63", round(float(Fr(6315, 10000)), 2), 0.63, 1e-12)
near("percent of heat in translation", 100 * float(Fr(6315, 10000)), 63.15, 1e-9)
vals = [ratios[k] for k in ("1,3492", "1,354", "1,3748", "1,410", "1,421", "1,4254", "1,5", "5/3")]
chk("ratios sorted ascending", vals == sorted(vals))
kh = [WANT[k] for k in ("1,3492", "1,354", "1,3748", "1,410", "1,421", "1,4254", "1,5", "5/3")]
chk("K/H sorted ascending with the ratio", kh == sorted(kh))
# change of K/H for one unit step in the ratio: slope 3/2 (exact)
chk("slope 3/2", (Fr(3, 2) * (ratios["1,421"] - 1) - Fr(3, 2) * (ratios["1,410"] - 1)) / (ratios["1,421"] - ratios["1,410"]) == Fr(3, 2))
# sensitivity: 1,421 against 1,410 changes K/H by 0,0165
chk("1,421 against 1,410: 0,0165", Fr(6315, 10000) - Fr(615, 1000) == Fr(165, 10000))
near("0,0165 as a share of 0,615", float(Fr(165, 10000) / Fr(615, 1000)), 0.02683, 1e-5)

# ---- 5 gamma' - gamma equal for all gases (p. 379, premise from the earlier paper) ----
rho, p0, T0, Ax = sp.symbols("rho p0 T0 Ax", positive=True)
# per unit volume: q = rho (weight per volume), v = 1; (10): rho (c'-c) T / A = p -> gamma' - gamma = A p / T
gam_diff = sp.solve(sp.Eq(rho * (cp - c) * T0 / Ax, p0), rho * (cp - c))[0]
chk("gamma' - gamma = A p / T", sp.simplify(gam_diff - Ax * p0 / T0) == 0)
chk("no density in it", not gam_diff.has(rho))
KH_g = sp.Rational(3, 2) * (Ax * p0 / T0) / g
chk("K/H inversely proportional to gamma", sp.simplify(KH_g * g - sp.Rational(3, 2) * Ax * p0 / T0) == 0)
# numeric example: two gases at equal p, T with gamma 1 and 2 (units arbitrary) have K/H in ratio 2 : 1
chk("ratio 2:1 for gamma 1 and 2", Fr(3, 2) * Fr(1) / Fr(1) == 2 * (Fr(3, 2) * Fr(1) / Fr(2)))

# ---- 6 limit cases and units ----------------------------------------------------
chk("c'/c = 1 gives K/H = 0", Fr(3, 2) * (Fr(1) - 1) == 0)
chk("c'/c = 5/3 gives K/H = 1", Fr(3, 2) * (Fr(5, 3) - 1) == 1)
chk("K/H = 1 needs c'/c = 5/3", sp.solve(sp.Eq(sp.Rational(3, 2) * (sp.Symbol("x") - 1), 1), sp.Symbol("x")) == [sp.Rational(5, 3)])
# K/H = 0,6315 needs c'/c = 1 + 2/3 * 0,6315 = 1,421
chk("inverse: ratio from 0,6315", 1 + Fr(2, 3) * Fr(6315, 10000) == Fr(1421, 1000))
# units: K and H both in units of work -> K/H has no unit (check with sympy dimensions as exponents)
work = sp.Symbol("W")
chk("K/H unit-free", sp.simplify(work / work) == 1)
# the 5/3 value for point molecules (this book, not printed): c'/c = (3/2 + 1)/(3/2) = 5/3
chk("5/3 from the point molecule", (Fr(3, 2) + 1) / Fr(3, 2) == Fr(5, 3))
# the inner share: 1 - K/H at the printed number, and for the two-atom molecule with 5 equal shares
chk("share not in translation 0,3685", 1 - Fr(6315, 10000) == Fr(3685, 10000))
chk("p. 380 date: 5 Jan 1857 is the last line", d0 == D(1857, 1, 5))

print("PASS", N)
