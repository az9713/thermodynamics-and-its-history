"""Episode 17.7: SymPy checks of the derivations in ep177.md.

Sections:
  A. Thomson (10), (11): mu from the heat of isothermal compression of a gas.
  B. Thomson (12), (13) from (6), (8) with mu = J E/(1 + E t)   -> (17.131)
  C. Proof 4: the footnote formula with exponent k/J            -> (17.134)
  D. Rankine (63.) from (6.) and (11.)                           -> (17.135)
  E. Rankine's cycle: (b) - (d) -> (64.); (a), (c) -> (65.), (66.)
  F. Proof 5, part 2: delta Q/(T - kappa) is exact in Rankine's model
  G. (17.139): (8) and (66.) agree for all S, T iff mu = J/(T - kappa)
  H. (17.140): three forms of mu = J/(a + t)
  I. Thomson art. XVI: (f) from the first law; (5), (6), (III.), (7)
Output is ASCII only. Run: python code/ch17/ep177_sympy.py
"""
import sympy as sp

ok_all = []


def ok(name, cond):
    ok_all.append((name, bool(cond)))
    print("%-70s %s" % (name, "ok" if cond else "FAIL"))


t, S, T, E, J, k, H, a = sp.symbols('t S T E J k H a', positive=True)
p0v0, Wc = sp.symbols('p0v0 W_c', positive=True)
v, v1, v2 = sp.symbols('v v1 v2', positive=True)

# A. Gas p v = p0 v0 (1 + E t); l_v = (1/mu) dp/dt (17.109).
mu = sp.Symbol('mu', positive=True)
p_gas = p0v0 * (1 + E * t) / v
lv = sp.diff(p_gas, t) / mu
Qc = sp.integrate(lv, (v, v1, v2))           # heat received, isothermal
Wexp = sp.integrate(p_gas, (v, v1, v2))      # work done by the gas
ok("A1 Q = E W /(mu (1+E t)) for an isothermal change of a gas",
   sp.simplify(Qc - E * Wexp / (mu * (1 + E * t))) == 0)
mu10 = sp.solve(sp.Eq(Qc, E * Wexp / (mu * (1 + E * t))), mu)
mu_from10 = E * Wexp / (Qc * (1 + E * t))
ok("A2 (10): mu = W E/(Q (1+E t)) is an identity",
   sp.simplify(mu_from10 - mu) == 0)
# Joule's hypothesis: W = J Q  ->  mu = J E/(1 + E t)
mu11 = sp.simplify((E * Wexp / (mu * (1 + E * t))).subs(mu, 1))  # Q*mu
ok("A3 (11): W = J Q gives mu = J E/(1+E t)",
   sp.simplify(sp.solve(sp.Eq(Wexp, J * E * Wexp / (mu * (1 + E * t))), mu)[0]
               - J * E / (1 + E * t)) == 0)

# B. (6): R = H exp(-(1/J) int_T^S mu dt); (8): W = J H (1 - exp(...)).
muJ = J * E / (1 + E * t)
I_J = sp.integrate(muJ / J, (t, T, S))
R = sp.simplify(H * sp.exp(-I_J))
W8 = J * (H - R)
ok("B1 (13): R = H (1/E + T)/(1/E + S)",
   sp.simplify(R - H * (1 / E + T) / (1 / E + S)) == 0)
ok("B2 (12): W = J H (S - T)/(1/E + S)",
   sp.simplify(W8 - J * H * (S - T) / (1 / E + S)) == 0)

# C. Proof 4.  mu = k E/(1 + E t).
muk = k * E / (1 + E * t)
I_k = sp.integrate(muk / J, (t, T, S))
W_true = sp.simplify(J * H * (1 - sp.exp(-I_k)))
ratio = (1 / E + T) / (1 / E + S)
ok("C1 (17.132): W = J H {1 - ((1/E+T)/(1/E+S))^(k/J)}",
   sp.simplify(sp.expand_log(sp.log(1 - W_true / (J * H)), force=True)
               - (k / J) * sp.log(ratio)) == 0)
x, al = sp.symbols('x alpha', positive=True)
ok("C2 x = (S-T)/(1/E+S) gives 1 - x = (1/E+T)/(1/E+S)",
   sp.simplify(1 - (S - T) / (1 / E + S) - ratio) == 0)
f = 1 - (1 - x) ** al - x ** al
ok("C3 at alpha = 1 the two forms agree for every x",
   sp.simplify(f.subs(al, 1)) == 0)
fhalf = sp.simplify(f.subs(x, sp.Rational(1, 2)))
ok("C4 at x = 1/2: difference = 1 - 2^(1-alpha)",
   sp.simplify(fhalf - (1 - 2 ** (1 - al))) == 0)
ok("C5 1 - 2^(1-alpha) = 0 only at alpha = 1",
   sp.solve(sp.Eq(1 - 2 ** (1 - al), 0), al) == [1])
# x = 1/2 is reached: S = 2T + 1/E
Sx = sp.solve(sp.Eq((S - T) / (1 / E + S), sp.Rational(1, 2)), S)
ok("C6 x = 1/2 at S = 2 T + 1/E", sp.simplify(Sx[0] - (2 * T + 1 / E)) == 0)
# numbers at k/J = 0.9 and 1.1, x = 0.2665 (140/30 C)
for alv in (0.9, 1.1):
    d = float(f.subs({al: alv, x: 0.2662}))
    print("   alpha = %.1f, x = 0.2662: correct - printed = %+.4f" % (alv, d))

# D. Rankine (63.) from (6.) and (11.).
V, tau, kap, K = sp.symbols('V tau kappa K', positive=True)   # K = C n M
dV, dtau, ck = sp.symbols('dV dtau c_r')
Phi = sp.Function('Phi')(V, tau)          # phi(V, tau), dPhi/dV = dP/dtau
Pt = sp.diff(Phi, V)                      # dP/dtau
dU_dV = 1 / V - K * Pt                    # (11.), first part
dU_dtau = -kap / tau ** 2 - K * sp.diff(Phi, tau)   # (11.), int P_tt dV
dQp = -(tau - kap) / K * (dV * (1 / V - dU_dV) - dtau * dU_dtau)  # (6.)
lhs = dQp - ck * dtau                     # delta Q' - delta Q (actual heat)
rhs63 = (-(tau - kap) * Pt * dV
         - (ck + (kap / tau - kap ** 2 / tau ** 2) / K
            + (tau - kap) * sp.diff(Phi, tau)) * dtau)
ok("D1 (63.) follows from (6.) and (11.)", sp.simplify(lhs - rhs63) == 0)

# E. The cycle.  g(tau) = [c_r + (1/K)(kappa/tau - kappa^2/tau^2)]/(tau-kappa)
pB, pA, pC, pD, psi = sp.symbols('phiB phiA phiC phiD psi')
t1, t0 = sp.symbols('tau1 tau0', positive=True)
H1 = (t1 - kap) * (pB - pA)               # (a)
H0 = (t0 - kap) * (pC - pD)               # (c)
eqb = sp.Eq(pB - pC, psi)                 # (b)
eqd = sp.Eq(pA - pD, psi)                 # (d)
sol = sp.solve([eqb, eqd], [pC, pD])
H0s = H0.subs(sol)
ok("E1 (64.): phiB - phiA = phiC - phiD from (b), (d)",
   sp.simplify((pC - pD).subs(sol) - (pB - pA)) == 0)
ok("E2 (65.): H0/H1 = (tau0 - kappa)/(tau1 - kappa)",
   sp.simplify(H0s / H1 - (t0 - kap) / (t1 - kap)) == 0)
ok("E3 (66.): (H1 - H0)/H1 = (tau1 - tau0)/(tau1 - kappa)",
   sp.simplify((H1 - H0s) / H1 - (t1 - t0) / (t1 - kap)) == 0)
# adiabat: d phi/d tau along the curve = -g(tau)
g = (ck + (kap / tau - kap ** 2 / tau ** 2) / K) / (tau - kap)
dVdt = sp.Symbol('dVdtau')
adiab = sp.Eq(0, rhs63.subs({dV: dVdt, dtau: 1}))
total = sp.diff(Phi, V) * dVdt + sp.diff(Phi, tau)
solt = sp.solve(adiab, dVdt)[0]
ok("E4 on an adiabat d(phi)/d(tau) = -g(tau)",
   sp.simplify(total.subs(dVdt, solt) + g) == 0)
ok("E5 g = c_r/(tau-kappa) + kappa/(K tau^2)",
   sp.simplify(g - (ck / (tau - kap) + kap / (K * tau ** 2))) == 0)

# F. delta Q (received) / (tau - kappa) is exact: coefficients
dQ_recv = -rhs63                          # heat received = -(emitted)
cV = sp.simplify(sp.expand(dQ_recv).coeff(dV) / (tau - kap))
cT = sp.simplify(sp.expand(dQ_recv).coeff(dtau) / (tau - kap))
ok("F1 coefficient of dV is dPhi/dV (= dP/dtau)",
   sp.simplify(cV - sp.diff(Phi, V)) == 0)
ok("F2 coefficient of dtau is g(tau) + dPhi/dtau",
   sp.simplify(cT - (g + sp.diff(Phi, tau))) == 0)
ok("F3 d(cV)/dtau = d(cT)/dV (c_r a function of tau only)",
   sp.simplify(sp.diff(cV, tau) - sp.diff(cT.subs(ck, sp.Function('cr')(tau)),
                                          V)) == 0)

# G. (8) against (66.): R/H = exp(-(1/J) int mu) = (tau0-kappa)/(tau1-kappa)
muG = J / (tau - kap)
IG = sp.integrate(muG / J, (tau, t0, t1))
ok("G1 mu = J/(tau - kappa) gives exp(-(1/J) int mu) = (t0-k)/(t1-k)",
   sp.simplify(sp.exp(-IG) - (t0 - kap) / (t1 - kap)) == 0)
# converse: differentiate log(R/H) in tau1
m = sp.Function('m')
eqG = sp.diff(-sp.log((t0 - kap) / (t1 - kap)), t1)
ok("G2 d/d tau1 of -log((t0-k)/(t1-k)) = 1/(tau1 - kappa), so mu/J",
   sp.simplify(eqG - 1 / (t1 - kap)) == 0)

# H. three forms of mu = J/(a + t)
A_ = 1 / J
C_cl = A_ * (a + t)                       # (17.63)
ok("H1 Clausius: 1/C = J/(a+t)", sp.simplify(1 / C_cl - J / (a + t)) == 0)
ok("H2 Thomson (11) with E = 1/a", sp.simplify(muJ.subs(E, 1 / a)
                                                 - J / (a + t)) == 0)
ok("H3 Rankine J/tau with tau = a + t, kappa = 0",
   sp.simplify(muG.subs({kap: 0, tau: a + t}) - J / (a + t)) == 0)
# (17.31) with (17.109): l_v = A R (a+t)/v and l_v = (1/mu) R/v
Rg = sp.Symbol('R', positive=True)
mu31 = sp.solve(sp.Eq(A_ * Rg * (a + t) / v, (1 / mu) * Rg / v), mu)[0]
ok("H4 (17.31) with (17.109) gives mu = J/(a+t)",
   sp.simplify(mu31 - J / (a + t)) == 0)

# I. Thomson art. XVI.
u, u2, pp, pp2 = sp.symbols('u u2 p p2', positive=True)
DU, Qabs, Wp = sp.symbols('DU Q_abs W_p')
Ar = sp.Symbol('A', positive=True)
# reversible route: Qabs = DU + A W_p ; orifice: -Q_e = DU + A (p2 u2 - p u)
Qe = -(Qabs - Ar * Wp) - Ar * (pp2 * u2 - pp * u)
ok("I1 (f): Q_e = A (W_p + p u - p2 u2) - Q_abs",
   sp.simplify(Qe - (Ar * (Wp + pp * u - pp2 * u2) - Qabs)) == 0)
# gas: p v = p u at constant t; varpi = p u / v
c0 = sp.Symbol('c0', positive=True)       # p0 v0 (1 + E t) per unit mass
varpi = p0v0 * (1 + E * t) / v
W5 = sp.integrate(varpi, (v, u, u2))
pu = p0v0 * (1 + E * t)
ok("I2 (5): W = p u log(u2/u)", sp.simplify(W5 - pu * sp.log(u2 / u)) == 0)
Qabs_g = sp.integrate(sp.diff(varpi, t), (v, u, u2)) / mu
ok("I3 Q_abs = E W/(mu (1+E t))",
   sp.simplify(Qabs_g - E * W5 / (mu * (1 + E * t))) == 0)
Qe6 = (W5 + pu - pu) / J - Qabs_g        # p u = p2 u2 for the gas
ok("I4 (6): Q_e = (1/J - E/(mu (1+E t))) W",
   sp.simplify(Qe6 - (1 / J - E / (mu * (1 + E * t))) * W5) == 0)
ok("I5 (III.): Q_e = 0 when mu = J E/(1+E t)",
   sp.simplify(Qe6.subs(mu, muJ)) == 0)
Qe_s, L = sp.symbols('Q_e L', positive=True)   # L = p2 u2 log(p/p2)
mu7 = sp.solve(sp.Eq(Qe_s, (1 / J - E / (mu * (1 + E * t))) * L), mu)[0]
ok("I6 (7): mu = (J E/(1+E t))/(1 - J Q_e/L)",
   sp.simplify(mu7 - (J * E / (1 + E * t)) / (1 - J * Qe_s / L)) == 0)

bad = [n for n, c in ok_all if not c]
print("\n%d checks, %d failed" % (len(ok_all), len(bad)))
assert not bad, bad
print("PASS")
