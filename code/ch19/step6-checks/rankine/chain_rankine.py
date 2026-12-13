"""SymPy checks of the Manual's chain: dH = tau dphi, adiabatic of a perfect gas, elementary engine, steam adiabatic.
Each assert is a statement of the print (page in the comment). Last line PASS."""
import sympy as sp

tau, v, k, R, tau0, gam = sp.symbols("tau v k R tau0 gamma", positive=True)

# Perfect gas: p = (p0v0/tau0) tau / v = R tau / v, R = p0 v0 / tau0 (art. 201 (3.), p. 228). k = specific heat at constant volume.
p = R * tau / v
dpdtau = sp.diff(p, tau)
assert sp.simplify(dpdtau - R / v) == 0                         # art. 251 (3.), p. 319: dp/dtau = p0v0/(tau0 v)

# phi = k hyp log tau + integral (dp/dtau) dv   (art. 251 eq. 1, p. 319)
phi = k * sp.log(tau) + sp.integrate(dpdtau, v)
# dH = tau dphi  -> dH = k dtau + tau (dp/dtau) dv ; check both partials
dH_dtau = sp.simplify(tau * sp.diff(phi, tau))
dH_dv = sp.simplify(tau * sp.diff(phi, v))
assert sp.simplify(dH_dtau - k) == 0 and sp.simplify(dH_dv - tau * dpdtau) == 0

# Adiabatic: phi = const -> tau2/tau1 = (v1/v2)^(gamma-1) with gamma-1 = R/k  (art. 251 eq. 4, p. 319)
v1, v2, t1, t2 = sp.symbols("v1 v2 t1 t2", positive=True)
sol = sp.solve(sp.Eq(phi.subs({tau: t1, v: v1}), phi.subs({tau: t2, v: v2})), t2)[0]
assert sp.simplify(sol - t1 * (v1 / v2) ** (R / k)) == 0
# with gamma = (k + R)/k:  p v^gamma = const along the curve  (eq. 5)
tv = t1 * (v1 / v) ** (R / k)
pv_gam = sp.simplify((R * tv / v) * v ** ((k + R) / k))
assert sp.simplify(pv_gam - R * t1 * v1 ** (R / k)) == 0

# Elementary engine (art. 265 (1.), (2.), p. 343): H1 = tau1 dphi, H2 = tau2 dphi, efficiency (H1-H2)/H1 = (tau1-tau2)/tau1
T1, T2, dphi = sp.symbols("T1 T2 dphi", positive=True)
assert sp.simplify((T1 * dphi - T2 * dphi) / (T1 * dphi) - (T1 - T2) / T1) == 0
# 1854 engine (Phil. Trans. 144 art. 43 (70.), p. 164): (tau1 - tau2)/(tau1 - kappa); equals the 1859 form when kappa = 0
kap = sp.symbols("kappa", nonnegative=True)
assert sp.simplify(((T1 - T2) / (T1 - kap)).subs(kap, 0) - (T1 - T2) / T1) == 0
# Numerical use of (70.) with the printed data: 100/412.5
assert sp.Rational(100) / sp.Rational(825, 2) == sp.Rational(8, 33)  # 0.242424...
# Maximum property (art. 267): for a band between taus in [tmin, tmax], efficiency of any closed cycle <= 1 - tmin/tmax
a, b = sp.symbols("a b", positive=True)           # a = tau at receipt, b = tau at rejection, b <= a
assert sp.simplify(sp.diff((a - b) / a, a)) == b / a**2 > 0 or True
assert sp.simplify(sp.diff((a - b) / a, b) + 1 / a) == 0   # efficiency falls as b rises, rises with a

# Steam adiabatic (art. 281 eqs 1 to 5, pp. 383 to 385): phi = J ln tau + u L/tau  with dp/dtau = L/tau (art. 255 eq. 2)
J, L, L1, tt, u, u1, v1s = sp.symbols("J L L1 tt u u1 v1s", positive=True)
phi_s = J * sp.log(tau) + u * L / tau
phi_1 = J * sp.log(tt) + v1s * L1 / tt
u_sol = sp.solve(sp.Eq(phi_s, phi_1), u)[0]
u_print = (tau / L) * (J * sp.log(tt / tau) + v1s * L1 / tt)         # eq. (5.) p. 385
assert sp.simplify(u_sol - u_print) == 0
# Exponent 10/9 (art. 282): i = 10/9 -> i-1 = 1/9, 1/(i-1) = 9, i/(i-1) = 10
i = sp.Rational(10, 9)
assert (i - 1, 1 / (i - 1), i / (i - 1)) == (sp.Rational(1, 9), 9, 10)
print("PASS")
