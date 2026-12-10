"""Episode 17.5: SymPy checks of proof 7 (Rankine's (30.) and Clausius's (32.)).

Chapter symbols (CH17-FRAME 2.2): t temperature; T = a + t; p(t) pressure of
saturation; s, sigma volumes of 1 kg of saturated vapour and of liquid; r latent
heat; lam total heat; c_liq specific heat of the liquid; h specific heat of
saturated steam; A = 1/J; R gas constant of 1 kg of steam; c_v = A*c_r and
c_p = c_v + A*R specific heats of steam as a gas (heat units).
Run: python code/ch17/ep175_sympy.py   -> prints PASS.
"""
import sympy as sp

t, a, A, R, cv, sig = sp.symbols('t a A R c_v sigma', positive=True)
p = sp.Function('p')(t)
r = sp.Function('r')(t)
lam = sp.Function('lam')(t)
cl = sp.Function('c_liq')(t)
T = a + t
cp = cv + A * R
dp = sp.diff(p, t)

results = []


def ok(name, expr):
    e = sp.simplify(expr)
    good = (e == 0)
    results.append(good)
    print("  %-62s %s" % (name, "ok" if good else "FAIL: %s" % e))


print("1. Rankine's author forms of (30.), p. 171, and of the letter, p. 176")
tau, P0, bp, gp, CnM, N = sp.symbols('tau P_0 beta_p gamma_p CnM N', positive=True)
P = P0 * sp.exp(-bp / tau - gp / tau**2)          # [p170-a] in hyperbolic logs
kr = 1 / (CnM * N)                                  # (14.): real specific heat
V = tau / (CnM * P)                                 # perfect gas, (IX.) with kappa = 0
KS1 = kr + P * sp.diff(V, tau)
KS2 = kr * (1 + N * tau / V * sp.diff(V, tau))
KS3 = kr * (1 + N * (1 - tau / P * sp.diff(P, tau)))
KS4 = 1 / CnM * (1 / N + 1 - bp / tau - 2 * gp / tau**2)
ok("(30.) first = second member", KS1 - KS2)
ok("(30.) second = third member", KS2 - KS3)
ok("(30.) third = fourth member, with (29.)", KS3 - KS4)
ok("(29.): dP/(P dtau) = beta'/tau^2 + 2 gamma'/tau^3",
   sp.diff(P, tau) / P - (bp / tau**2 + 2 * gp / tau**3))
ok("letter p. 176: d.log P/d.log tau = tau dP/(P dtau)",
   sp.diff(sp.log(P), tau) * tau - tau * sp.diff(P, tau) / P)

print("2. (17.81): (30.) in chapter symbols, J h = c_r + p ds/dt, s = R T/p")
s_gas = R * T / p
h_R = cv + A * p * sp.diff(s_gas, t)               # (30.) divided by J
ok("h_R = c_p - A R (T/p) dp/dt", h_R - (cp - A * R * T / p * dp))

print("3. Lemma (17.86): first law (17.15) with (C1), (C2)")
# (17.15): h = dlam/dt - A (s - sigma) dp/dt ; (C1),(C2): h = c_v + A p ds/dt
dlam = sp.solve(sp.Eq(sp.diff(lam, t) - A * (s_gas - sig) * dp, h_R), sp.diff(lam, t))[0]
ok("dlam/dt = c_p - A sigma dp/dt", dlam - (cp - A * sig * dp))

print("4. (17.87): (Va.) (17.64) with (C1)")
r_Va = A * T * (s_gas - sig) * dp
ok("r/T = A R (T/p) dp/dt - A sigma dp/dt", r_Va / T - (A * R * T / p * dp - A * sig * dp))

print("5. (17.70) = (17.12)/J under (C1) to (C4): the difference is zero")
# (17.70) with (23a.): dr/dt + c_liq = dlam/dt
h_C = dlam - r_Va / T
ok("h_C - h_R = 0 (sigma kept)", h_C - h_R)
# the two brackets of the difference
br1 = cp - dlam
br2 = A * R * T / p * dp - r_Va / T
ok("bracket 1 = A sigma dp/dt", br1 - A * sig * dp)
ok("bracket 2 = A sigma dp/dt", br2 - A * sig * dp)
ok("h_R - h_C = bracket1 - bracket2", (h_R - h_C) - (br1 - br2))

print("6. (17.88): equality of the second terms fixes J (sigma neglected)")
Jstar = sp.symbols('J_star', positive=True)
x = sp.symbols('Theta', positive=True)      # Theta = T dp/(p dt), (17.81)
rr = sp.symbols('r_0', positive=True)
sol = sp.solve(sp.Eq(R * x / Jstar, rr / T), Jstar)[0]
ok("J* = R T Theta / r", sol - R * T * x / rr)

print("7. (23a.): d/dt [ r + int c dt ] = dr/dt + c")
tt = sp.symbols('tt')
lam_def = r + sp.Integral(cl.subs(t, tt), (tt, 0, t))
ok("dlam/dt = dr/dt + c_liq", sp.diff(lam_def, t).doit() - (sp.diff(r, t) + cl))

print("8. (17.85) and Clausius (33.) from (32.) with (23.): h = 0,305 - r/(a+t)")
lam23 = sp.Rational(6065, 10) + sp.Rational(305, 1000) * t
ok("dlam/dt of (23.) = 0,305", sp.diff(lam23, t) - sp.Rational(305, 1000))

print()
print("PASS" if all(results) else "FAIL")
assert all(results)
