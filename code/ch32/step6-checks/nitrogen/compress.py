"""Chapter 32, nitrogen task: Rayleigh 1905 (Phil. Trans. A 204, 351-372), the virial limit,
the balance equation. Data copied from page images. No network. Prints PASS."""
from statistics import mean
import sympy as sp

def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b)

runs = {"H2": ([.99974, .99974, .99975], .99974, [10.6, 10.6, 11.0], 10.7),
        "CO": ([1.00033, 1.00024, 1.00024, 1.00023], 1.00026, [11.7, 12.5, 14.5, 16.6], 13.8),
        "N2": ([1.00012, 1.00022, 1.00011, 1.00015, 1.00016], 1.00015, [16.5, 16.4, 15.4, 13.2, 12.9], 14.9),
        "O2": ([1.00034, 1.00042, 1.00038], 1.00038, [12.4, 10.9, 10.2], 11.2),
        "air": ([1.00035, 1.00016, 1.00018], 1.00023, [9.5, 11.3, 13.5], 11.4),
        "N2O": ([1.003295, 1.003252], 1.00327, None, None),
        "NH3": ([1.00647, 1.00631, 1.00630, 1.00617], 1.00632, [10.3, 9.2, 9.6, 9.8], 9.7)}
for k, (b, mb, t, mt) in runs.items():
    near(mean(b), mb, 8e-6)
    if t:
        near(mean(t), mt, 0.051)

# worked example, hydrogen, April 1903 (pp. 361-363), in millionths
near(-38 - 9 + 26 - 775 + 1027, 231, 0)
near(1 - 41e-6 + 19e-6 + 28e-6 - 231e-6 - 21e-6, .999754, 1e-6)
near(.00017 * (.54 - .43), 19e-6, 1e-6)
near((.001 + .007) / 284, 28e-6, 1e-6)
near(50.5 * 5.335 / (85 * 13.54 * 2845), .000082, 1e-6)

# virial expansion: p V = R T (1 + B2/V + C/V^2), M grams per mole, rho = M/V
p, R, T, B2, C, M = sp.symbols("p R T B2 C M", positive=True)
c1, c2 = sp.symbols("c1 c2")
rho = M*p/(R*T)*(1 + c1*p + c2*p**2)
res = sp.series(rho*R*T/M*(1 + B2*rho/M + C*(rho/M)**2) - p, p, 0, 4).removeO()
sol = sp.solve([res.coeff(p, 2), res.coeff(p, 3)], [c1, c2], dict=True)[0]
assert sp.simplify(sol[c1] + B2/(R*T)) == 0
assert sp.simplify(sol[c2] - (2*B2**2 - C)/(R*T)**2) == 0
# hence M = (rho R T / p) (1 + B2 p/(R T) + O(p^2)); alpha = B2 p0/(R T)
a = sp.symbols("alpha")
Bq = sp.symbols("B")
exact = sp.solve(sp.Eq((1 + a/2)/(1 + a), Bq), a)[0]
assert sp.simplify(exact - 2*(1 - Bq)/(2*Bq - 1)) == 0
for k in ("O2", "N2", "H2", "CO", "N2O"):
    b = runs[k][1]
    print(k, "alpha printed rule %.5f exact-linear %.6f" % (2*(1-b), float(exact.subs(Bq, b))))
print("CO2 alpha %.6f exact-linear %.6f" % (2*(1-1.00279), float(exact.subs(Bq, 1.00279))))

# van der Waals and Berthelot forms: B2 = b - a/(R T), alpha per unit pressure = B2/(R T)
th = sp.symbols("theta", positive=True)
vdw = (sp.Rational(1, 3) - 3/(sp.Rational(8, 3)*th))/(sp.Rational(8, 3)*th)
assert sp.simplify(vdw - (1 - sp.Rational(27, 8)/th)/(8*th)) == 0
bb = sp.Rational(1, 4) - (sp.Rational(16, 3)/th)/(sp.Rational(32, 9)*th)
assert sp.simplify(bb - (1 - 6/th**2)/4) == 0
assert sp.simplify(bb/(sp.Rational(32, 9)*th) - 9*(1 - 6/th**2)/(128*th)) == 0
f = lambda x: 1/x - 6/x**3
def factor(Tc, t):
    return f(273/Tc)/f((273 + t)/Tc)
print("O2 factor %.3f (printed 1.236)" % factor(155, 11.2))
near(-.00076*1.236, -.00094, 5e-6)
print("N2 factor with Tc = 127 K (my choice, not printed): %.3f; printed ratio %.3f"
      % (factor(127, 14.9), .00056/.00030))

# p. 367-369
al = {"H2": (.00052, .00053), "N2": (-.00030, -.00056), "CO": (-.00052, -.00081),
      "CO2": (-.00558, -.00668), "N2O": (-.00654, -.00747)}
o = (-.00076, -.00094)
tab = {"H2": (1.00128, 1.00147), "N2": (1.00046, 1.00038), "CO": (1.00024, 1.00013),
       "CO2": (.99518, .99426), "N2O": (.99422, .99347)}
for k in al:
    for i in (0, 1):
        near((1 + al[k][i])/(1 + o[i]), tab[k][i], 2e-5)
near(28.005*1.00038, 28.016, 1e-3); near(28.000*1.00013, 28.003, 1e-3)
near(44.268*.99426, 44.014, 1e-3); near(44.285*.99347, 43.996, 1e-3)
near(2.0149*1.00118, 2.0173, 1e-4); near(32/15.882, 2.0149, 5e-5)
near(28.003-16, 12.003, 1e-9); near(44.014-32, 12.014, 1e-9)
near(56.006-44.014, 11.992, 1e-9); near(56.006-44.004, 12.002, 1e-9)
near((43.996-16)/2, 13.998, 1e-9)
# effect of the second-order term on N2O and CO2 molecular weights
for k, m, b in [("N2O", 43.996, 1.00327), ("CO2", 44.014, 1.00279)]:
    d = float(exact.subs(Bq, b)) - 2*(1-b)
    print(k, "second-order shift of M: %.4f" % (m*d))

# balance with a dummy globe: full  G + m - ra*Ve + wf = D ; empty  G - ra*(Ve-dV) + we = D
G, m, ra, Ve, dV, wf, we, D = sp.symbols("G m rho_a V_e dV w_f w_e D")
s = sp.solve([G + m - ra*Ve + wf - D, G - ra*(Ve - dV) + we - D], [m, D], dict=True)[0]
assert sp.simplify(s[m] - (we - wf + ra*dV)) == 0

# the two discrepancies
big = (2.3102 - 2.2990)/2.3102
fr = 2/(2 + 3*(100 - 20.95)/20.95)
print("all-ammonia deficiency %.3f%% = 1/%.0f; air method, predicted 1/%.0f" % (100*big, 1/big, 1/(big*fr)))
# argon share from weights per litre
for chem in (1.2511, 1.25092):
    print("chem %.5f: argon %.3f%% of atmospheric N2" % (chem, 100*(1.25718-chem)/(1.7816-chem)))
for d in (19.9, 20.6):
    x = (2.3102 - 2.2990)/(2.6270*d/16 - 2.2990)
    print("density %.1f: %.2f%% of atm N2, %.2f%% of air (x 0.79, my value)" % (d, 100*x, 79*x))
print("PASS")
