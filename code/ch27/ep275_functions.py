"""Exact checks for §27.5. Run with Python 3 and SymPy. No file writes."""
from datetime import date

import sympy as sp


def zero(*terms):
    for term in terms:
        assert sp.simplify(term) == 0, term


def scaling_and_transforms():
    # Check (27.241)–(27.245) in a strictly invertible test phase.
    # This is a mathematical test, with every coordinate dimensionless.
    s, v, m, w, t, p, scale = sp.symbols("S V m w T p l", positive=True)
    total = m + w
    energy = (s**2 + m**2 + w**2) / (2*total) + total**2/v
    amounts = [s, v, m, w]
    dilation = {a: scale*a for a in amounts}
    derivatives = [energy.diff(a) for a in amounts]
    temperature, neg_pressure, *mu = derivatives
    zero(energy.subs(dilation) - scale*energy,
         energy - sum(a*energy.diff(a) for a in amounts),
         *(d.subs(dilation) - d for d in derivatives))
    jac = sp.Matrix([temperature, -neg_pressure]).jacobian([s, v])
    zero(jac.det() + 2*total/v**3,
         jac.det() + sp.hessian(energy, [s, v]).det())
    # The substitutions express S or V in terms of the intensive controls.
    S = total*t
    V = total/sp.sqrt(p)
    zero(temperature.subs(s, S) - t, neg_pressure.subs(v, V) + p)
    F = (energy - t*s).subs(s, S)
    H = (energy + p*v).subs(v, V)
    G = (energy - t*s + p*v).subs({s: S, v: V})
    zero(F.diff(t) + S, F.diff(v) - neg_pressure,
         H.diff(s) - temperature, H.diff(p) - V,
         G.diff(t) + S, G.diff(p) - V,
         G - t*G.diff(t) - p*G.diff(p) - energy.subs({s: S, v: V}))
    for idx, mass in enumerate([m, w]):
        zero(F.diff(mass) - mu[idx].subs(s, S),
             H.diff(mass) - mu[idx].subs(v, V),
             G.diff(mass) - mu[idx].subs({s: S, v: V}))
    C = m*mu[0] + w*mu[1]
    zero(F - (neg_pressure*v + C).subs(s, S),
         H - (temperature*s + C).subs(v, V),
         G - C.subs({s: S, v: V}))
    n, M = sp.symbols("n M", positive=True)
    zero(G.subs(m, M*n).diff(n) - M*G.diff(m).subs(m, M*n))
    print("27.241–245: homogeneity, transformations, held variables, units of amount")

    # Differentiate along an arbitrary nearby state, including volume,
    # entropy, and both masses. The row must annihilate every such change.
    for z in amounts:
        zero(s*temperature.diff(z) + v*neg_pressure.diff(z)
             + m*mu[0].diff(z) + w*mu[1].diff(z))
    for z in (m, w):
        zero(G.diff(m, z) + (w/m)*G.diff(w, z))
    # Pure example of dp != 0 at constant T for the reading of (98).
    pure_mu = sp.simplify(G.subs(w, 0) / m)
    zero(pure_mu.diff(p) - V.subs(w, 0)/m)
    assert pure_mu.diff(p).is_positive
    # Invert a pressure equation as in (27.248), recovering full U at
    # the intensives of this phase. Use the pure branch to keep it small.
    mu1 = sp.symbols("mu1")
    pressure = ((mu1 + (t**2 - 1)/2)/2)**2
    zero(pressure.subs(mu1, pure_mu) - p,
         pressure.diff(t).subs(mu1, pure_mu) - (S/V).subs(w, 0),
         pressure.diff(mu1).subs(mu1, pure_mu) - (m/V).subs(w, 0))
    density = t*pressure.diff(t) - pressure + mu1*pressure.diff(mu1)
    zero(density.subs(mu1, pure_mu) -
         (energy/v).subs({s: S, v: V}).subs(w, 0))
    print("27.246–248: Gibbs–Duhem row, pressure increment and energy density")


def massieu():
    # Heat and mechanical units follow the Paris Academy printing.
    A = sp.Rational(1, 424)
    t, p, v, T0, v0, k, kv = sp.symbols("t p v T_0 v_0 k k_v", positive=True)
    T = 273 + t
    U, P = (sp.Function(f)(t, v) for f in ("U", "P"))
    zero((U.diff(v) + A*P).diff(t)/T - (U.diff(v) + A*P)/T**2
         - (U.diff(t)/T).diff(v) - (A*P/T).diff(t) + U.diff(v)/T**2)
    # 27.250–251 by direct differentiation with arbitrary U, U' and p.
    for z, sign, coefficient in [(v, 1, P), (p, -1, sp.Function("v")(t, p))]:
        H = sp.Function("H")(t, z)
        entropy = sp.Function("S")(t, z)
        psi = entropy - H/T
        St = H.diff(t)/T
        Sz = (H.diff(z) + sign*A*coefficient)/T
        zero(psi.diff(t).subs(entropy.diff(t), St) - H/T**2,
             psi.diff(z).subs(entropy.diff(z), Sz) - sign*A*coefficient/T)

    theta = T0*v/v0
    ds = k*sp.log(theta/T0) + kv*sp.log(T/theta)
    S = kv*sp.log(T/T0) + (k-kv)*sp.log(v/v0)
    zero(sp.expand_log(ds - S))
    U = kv*(T-T0)
    F, G = U - T*S, U + A*p*v - T*S
    psi, other = S - U/T, S - (U + A*p*v)/T
    zero(psi + F/T, other + G/T, (psi - other) - A*p*v/T,
         T**2*psi.diff(t) - U, T*psi.diff(v) - (k-kv)*T/v)
    # Re-express the gas at fixed p before differentiating the second function.
    gas_volume = (k-kv)*T/(A*p)
    psi_p = other.subs(v, gas_volume)
    zero(T**2*psi_p.diff(t) - U - A*p*gas_volume,
         -T*psi_p.diff(p) - A*gas_volume,
         (psi - other).subs(v, gas_volume) - (k-kv))
    print("27.249–253: Massieu identities and both gas inversions")


def work():
    dU, dS, dV, T0, p0, W = sp.symbols("dU dS dV T_0 p_0 W")
    Q = dU + p0*dV
    dG = dU - T0*dS + p0*dV
    zero(-(T0*dS-W) + T0*dS - W, -T0*(dS-Q/T0) - dG)
    print("27.254: sign of the reservoir term")


if __name__ == "__main__":
    x, vl, vg = sp.symbols("x v_l v_g")
    volume = (1-x)*vl + x*vg
    zero((volume-vl)/(vg-vl) - x)
    first, second = date(1869, 10, 18), date(1869, 11, 22)
    assert first.weekday() == second.weekday() == 0
    assert (second-first).days == 5*7
    print("Academy sessions on Mondays", first, second)
    scaling_and_transforms()
    massieu()
    work()
    print("PASS")
