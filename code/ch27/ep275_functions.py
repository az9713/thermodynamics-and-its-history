"""Checks for the numbers and identities of section 27.5. Python 3 with SymPy. No file writes."""
from datetime import date

import sympy as sp


def zero(*terms):
    for term in terms:
        assert sp.simplify(term) == 0, term


def scaling_and_transforms():
    # (27.241)-(27.245) on an invertible test phase; every coordinate is dimensionless.
    s, v, m, w, t, p, lam = sp.symbols("S V m w T p l", positive=True)
    total = m + w
    energy = (s**2 + m**2 + w**2) / (2*total) + total**2/v
    amounts = [s, v, m, w]
    dilation = {a: lam*a for a in amounts}
    derivatives = [energy.diff(a) for a in amounts]
    temperature, neg_pressure, *mu = derivatives
    zero(energy.subs(dilation, simultaneous=True) - lam*energy,            # 27.241
         *(d.subs(dilation, simultaneous=True) - d for d in derivatives),  # 27.241a
         energy - sum(a*energy.diff(a) for a in amounts))                  # 27.241b
    jac = sp.Matrix([temperature, -neg_pressure]).jacobian([s, v])
    zero(jac.det() + sp.hessian(energy, [s, v]).det())                     # 27.243
    S, V = total*t, total/sp.sqrt(p)
    F = (energy - t*s).subs(s, S)
    H = (energy + p*v).subs(v, V)
    G = (energy - t*s + p*v).subs({s: S, v: V}, simultaneous=True)
    zero(F.diff(t) + S, F.diff(v) - neg_pressure,                          # 27.243a
         H.diff(s) - temperature, H.diff(p) - V,
         G.diff(t) + S, G.diff(p) - V,
         G - t*G.diff(t) - p*G.diff(p) - energy.subs({s: S, v: V}, simultaneous=True))
    for i, mass in enumerate([m, w]):                                      # 27.244
        zero(F.diff(mass) - mu[i].subs(s, S),
             H.diff(mass) - mu[i].subs(v, V),
             G.diff(mass) - mu[i].subs({s: S, v: V}, simultaneous=True))
    C = m*mu[0] + w*mu[1]
    zero(F - (neg_pressure*v + C).subs(s, S),                              # 27.245
         H - (temperature*s + C).subs(v, V),
         G - C.subs({s: S, v: V}, simultaneous=True))
    n, M = sp.symbols("n M", positive=True)
    zero(G.subs(m, M*n).diff(n) - M*G.diff(m).subs(m, M*n))                # 27.244a
    # 27.244b: partial volume and entropy with their sum rules.
    for x in (m, w):
        zero(V.diff(x) - G.diff(x).diff(p), S.diff(x) + G.diff(x).diff(t))
    zero(m*V.diff(m) + w*V.diff(w) - V, m*S.diff(m) + w*S.diff(w) - S)
    print("27.241-27.244b: ok")

    for z in amounts:                                                      # 27.246
        zero(s*temperature.diff(z) + v*neg_pressure.diff(z)
             + m*mu[0].diff(z) + w*mu[1].diff(z))
    for x in (m, w):                                                       # second proof
        zero(m*G.diff(m, x) + w*G.diff(w, x))
    pure_mu = sp.simplify(G.subs(w, 0) / m)
    zero(pure_mu.diff(p) - V.subs(w, 0)/m)                                 # reading of (98)
    assert pure_mu.diff(p).is_positive
    mu1 = sp.symbols("mu1")
    pressure = ((mu1 + (t**2 - 1)/2)/2)**2
    zero(pressure.subs(mu1, pure_mu) - p,                                  # 27.247, 27.248
         pressure.diff(t).subs(mu1, pure_mu) - (S/V).subs(w, 0),
         pressure.diff(mu1).subs(mu1, pure_mu) - (m/V).subs(w, 0),
         (t*pressure.diff(t) - pressure + mu1*pressure.diff(mu1)).subs(mu1, pure_mu)
         - (energy/v).subs({s: S, v: V}, simultaneous=True).subs(w, 0))
    print("27.245-27.248: ok")


def binary_integral():
    # 27.246a on the quadratic solution of section 27.6, g(z) = c + 2 (z - b)^2.
    z, z0, b, c = sp.symbols("z z_0 b c")
    g = c + 2*(z - b)**2
    mu1, mu2 = g - z*g.diff(z), g + (1 - z)*g.diff(z)
    zero((1 - z)*mu1.diff(z) + z*mu2.diff(z))
    integral = sp.integrate(sp.cancel(z/(1 - z)*mu2.diff(z)), (z, z0, z))
    zero(mu1 - (mu1.subs(z, z0) - integral))
    # Proposed problem in the assembler comment.
    a, k = sp.symbols("a k")
    second = a*sp.log(z) + k*(1 - z)**2
    first = a*sp.log(1 - z) + k*z**2
    zero((1 - z)*first.diff(z) + z*second.diff(z))
    print("27.246a: ok")


def constructed_surface():
    s, v, T, p = sp.symbols("s v T p", real=True)
    q = (v - 1)**2*(v - 3)**2
    u = 20*s - 10*v + 7 + (s - (2 + v/2))**2 + q
    s_star = sp.solve(u.diff(s) - T, s)[0]
    F = sp.expand(u.subs(s, s_star) - T*s_star)
    zero(F - ((20 - T)*(2 + v/2) - (T - 20)**2/4 - 10*v + 7 + q))
    zero(F.diff(T, 2)*u.diff(s, 2) + 1)                                    # 27.242c
    F20 = F.subs(T, 20)
    assert [F20.subs(v, x) for x in (1, 2, 3)] == [-3, -12, -23]
    assert (F20.subs(v, 1) + F20.subs(v, 3))/2 == -13
    # G(20,10) = 7, reached at v = 1 and v = 3; F + 10 v - 7 is the square q >= 0.
    zero(F20 + 10*v - 7 - q)
    # Slopes of the corner of G: the volumes in p, minus the entropies in T.
    assert [F.diff(T).subs({T: 20, v: x}) for x in (1, 3)] == [-sp.Rational(5, 2), -sp.Rational(7, 2)]
    # Numerical transform on both sides of the corner.
    import math

    def G20(pv):
        return min(7 - 10*x/1000 + ((x/1000 - 1)*(x/1000 - 3))**2 + pv*x/1000 for x in range(0, 4001))

    assert math.isclose(G20(10), 7)
    h = 1e-2
    assert abs((G20(10) - G20(10 - h))/h - 3) < 0.02
    assert abs((G20(10 + h) - G20(10))/h - 1) < 0.02
    # Double transform in v returns the straight segment, not F.
    grid = [10 + i/100 for i in range(-500, 501)]
    values = {pv: G20(pv) for pv in grid}
    for vv in (1.0, 1.5, 2.0, 2.5, 3.0):
        back = max(values[pv] - pv*vv for pv in grid)
        assert abs(back - (7 - 10*vv)) < 1e-6, (vv, back)
    print("envelope and corner on the constructed surface: ok")


def not_fundamental():
    T, T0, V, V0, C, nR, b = sp.symbols("T T_0 V V_0 C nR b", positive=True)
    F0 = C*(T - T0) - C*T*sp.log(T/T0)
    for g, pressure in [(nR*sp.log(V/V0), nR*T/V), (nR*sp.log((V - b)/V0), nR*T/(V - b)),
                        (sp.Integer(0), sp.Integer(0))]:
        F = F0 - T*g
        zero(F - T*F.diff(T) - C*(T - T0), -F.diff(V) - pressure)
    print("one U(T,V), three pressures: ok")


def massieu():
    A = sp.Rational(1, 424)
    t, p, v, T0, v0, k, kv = sp.symbols("t p v T_0 v_0 k k_v", positive=True)
    T = 273 + t
    U, P = (sp.Function(f)(t, v) for f in ("U", "P"))
    zero((U.diff(v) + A*P).diff(t)/T - (U.diff(v) + A*P)/T**2              # 27.249
         - (U.diff(t)/T).diff(v) - (A*P/T).diff(t) + U.diff(v)/T**2)
    for z, sign, coefficient in [(v, 1, P), (p, -1, sp.Function("v")(t, p))]:  # 27.250, 27.251
        H = sp.Function("H")(t, z)
        entropy = sp.Function("S")(t, z)
        psi = entropy - H/T
        St = H.diff(t)/T
        Sz = (H.diff(z) + sign*A*coefficient)/T
        zero(psi.diff(t).subs(entropy.diff(t), St) - H/T**2,
             psi.diff(z).subs(entropy.diff(z), Sz) - sign*A*coefficient/T)
    tau, x = sp.symbols("tau x", positive=True)                            # 27.252a, b
    free = sp.Function("F")(tau, x)
    zero((free/tau).diff(tau) + (free - tau*free.diff(tau))/tau**2)

    theta = T0*v/v0                                                        # 27.253
    ds = k*sp.log(theta/T0) + kv*sp.log(T/theta)
    S = kv*sp.log(T/T0) + (k - kv)*sp.log(v/v0)
    zero(sp.expand_log(ds - S, force=True))
    U = kv*(T - T0)
    F, G = U - T*S, U + A*p*v - T*S
    psi, other = S - U/T, S - (U + A*p*v)/T
    zero(psi + F/T, other + G/T, (psi - other) - A*p*v/T,
         T**2*psi.diff(t) - U, T*psi.diff(v) - (k - kv)*T/v)
    gas_volume = (k - kv)*T/(A*p)
    psi_p = other.subs(v, gas_volume)
    zero(T**2*psi_p.diff(t) - U - A*p*gas_volume,
         -T*psi_p.diff(p) - A*gas_volume,
         (psi - other).subs(v, gas_volume) - (k - kv))
    print("27.249-27.253: ok")


def work():
    dU, dS, dV, T0, p0 = sp.symbols("dU dS dV T_0 p_0")
    zero(-T0*(dS - (dU + p0*dV)/T0) - (dU - T0*dS + p0*dV))                # 27.253c, 27.254
    # The chosen freezing example.
    L, Tm, T = 334000.0, 273.15, 263.15
    dH, dSample = -L, -L/Tm
    bath = L/T
    total = dSample + bath
    dG = dH - T*dSample
    assert round(dSample, 1) == -1222.8 and round(bath, 1) == 1269.2
    assert round(total, 1) == 46.5 and round(dG/1000, 1) == -12.2
    assert abs(dG + T*total) < 1e-6 and dG < 0
    print(f"freezing example: dS={dSample:.1f} J/K, bath={bath:.1f}, total={total:.1f}, dG={dG/1000:.2f} kJ")


if __name__ == "__main__":
    x, vl, vg = sp.symbols("x v_l v_g")
    zero((((1 - x)*vl + x*vg) - vl)/(vg - vl) - x)
    first, second = date(1869, 10, 18), date(1869, 11, 22)
    assert first.weekday() == second.weekday() == 0
    assert (second - first).days == 5*7
    scaling_and_transforms()
    binary_integral()
    constructed_surface()
    not_fundamental()
    massieu()
    work()
    print("PASS")
