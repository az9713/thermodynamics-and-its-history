"""Chapter 27, S6b equilibrium. Run with Python 3 and SymPy. Offline."""
from datetime import date
import sympy as sp

R = sp.Rational


def same(value, expected=0):
    assert sp.simplify(value - expected) == 0, (value, expected)


def dates():
    days = [date(1869, 10, 18), date(1869, 11, 22), date(1877, 11, 26),
            date(1882, 2, 2)]
    assert [d.weekday() for d in days] == [0, 0, 0, 3]
    assert [(b - a).days for a, b in zip(days, days[1:])] == [35, 2926, 1529]
    print("Massieu sessions and Helmholtz dates", *[d.isoformat() for d in days])
    print("Days between successive dates", 35, 2926, 1529)
    assert [p+20 for p in [113, 137, 145, 153, 241, 343, 519]] == [
        133, 157, 165, 173, 261, 363, 539]
    assert [p+30 for p in [55, 87, 88]] == [85, 117, 118]
    assert [p+6 for p in [841, 858, 862, 1037, 1057, 1061]] == [
        847, 864, 868, 1043, 1063, 1067]
    assert [p+15 for p in [21, 22, 26, 39]] == [36, 37, 41, 54]
    assert [p+5 for p in [17, 36, 37, 78, 79]] == [22, 41, 42, 83, 84]


def differential(f, variables, directions):
    return sum(f.diff(z)*dz for z, dz in zip(variables, directions, strict=True))


def gibbs():
    S, V, a, b = X = sp.symbols("S V a b", positive=True)
    ds, dv, da, db = dx = sp.symbols("dS dV da db")
    T, p, u, w = Y = sp.symbols("T p u w", positive=True)
    dt, dp, du, dw = dy = sp.symbols("dt dp du dw")
    U = sp.Symbol("U")
    dU = T*ds - p*dv + u*da + w*db
    C, B = u*a + w*b, u*da + w*db
    F, H, G = U-T*S, U+p*V, U-T*S+p*V
    for potential, target, euler in [
        (F, -S*dt-p*dv+B, -p*V+C),
        (H, T*ds+V*dp+B, T*S+C),
        (G, -S*dt+V*dp+B, C),
    ]:
        same(differential(potential, (U,)+X+Y, (dU,)+dx+dy), target)
        same(potential.subs(U, T*S-p*V+C), euler)
    gd = S*dt - V*dp + a*du + b*dw
    same(differential(T*S-p*V+C, X+Y, dx+dy)-dU, gd)
    same(sp.solve(gd, dp)[0], (S*dt+a*du+b*dw)/V)
    assert gd.subs({S: 2, V: 1, dt: 1, dp: 2, du: 0, dw: 0}) == 0
    # The printed terminal equality in (98) would force dp = 0 even here.
    lam = sp.Symbol("lam", positive=True)
    model = (S**2 + a**2 + b**2)/V
    same(model.subs({i: lam*i for i in X}, simultaneous=True), lam*model)
    same(differential(model, X, X), model)
    coeff = [model.diff(z) for z in X]
    same(sum(x*differential(c, X, dx) for x, c in zip(X, coeff)))
    x = sp.Symbol("x")
    assert [f.diff(x).subs(x, 0) for f in (x*x, sp.Integer(0), -x*x)] == [0]*3
    assert [f.diff(x, 2).subs(x, 0) for f in (x*x, sp.Integer(0), -x*x)] == [2, 0, -2]
    print("Gibbs (86)-(98), scaling, pressure counterexample and second variations")


def rank_tests():
    n, r, h = sp.symbols("n r h", positive=True, integer=True)
    same(2+r*(n-1)-n*(r-1), n+2-r)
    same(n+h+2-r-h, n+2-r)
    tau, pi, x, y, base = sp.symbols("tau pi x y base")
    pairs = [(1, 1), (2, 3), (4, 4)]
    pure = [base-s*tau+v*pi for s, v in pairs]
    W = sp.Matrix([[s, -v, 1] for s, v in pairs])
    J = sp.Matrix([pure[0]-z for z in pure[1:]]).jacobian([tau, pi])
    same(J.det(), 3)
    same(W.det(), 3)
    same(sp.solve(pure[0]-pure[1], pi)[0], tau/2)
    for count in [1, 2, 3]:
        rank = W[:count, :].rank()
        assert rank == count
        assert 3-rank == 2-J[:count-1, :].rank()
        print("pure phases", count, "freedoms", 3-rank)

    a, b = R(1, 4), R(3, 4)
    def potentials(g, z):
        return sp.Matrix([g+(1-z)*g.diff(z), g-z*g.diff(z)])

    diff = potentials(pure[0]+2*(x-a)**2, x) - potentials(pure[1]+2*(y-b)**2, y)
    at = {x: a, y: b, tau: 0, pi: 0}
    assert diff.subs(at) == sp.zeros(2, 1)
    J2 = diff.jacobian([tau, pi, x, y]).subs(at)
    W2 = sp.Matrix([[1, -1, a, 1-a], [2, -3, b, 1-b]])
    same(J2[:, 2:].det(), 8)
    same(W2[:, 2:].det(), -R(1, 2))
    assert 4-W2.rank() == 4-J2.rank() == 2
    print("binary coexistence, Jacobian", J2, "freedoms", 2)
    assert sp.Matrix([tau**2+pi**2]).jacobian([tau, pi]).subs(at).rank() == 0


def massieu():
    T, T0, v, v0, k, kp = sp.symbols("T T0 v v0 k kp", positive=True)
    U, S, p, dv, dt, dp, ds = sp.symbols("U S p dv dt dp ds")
    A = R(1, 424)
    dU = T*ds - A*p*dv
    variables = (S, T, v, p, U)
    directions = (ds, dt, dv, dp, dU)
    H = U+A*p*v
    same(differential(S-U/T, variables, directions), U*dt/T**2+A*p*dv/T)
    same(differential(S-H/T, variables, directions), H*dt/T**2-A*v*dp/T)
    theta = T0*v/v0
    entropy = kp*sp.log(T/T0)+(k-kp)*sp.log(v/v0)
    same(k*sp.log(theta/T0)+kp*sp.log(T/theta), entropy)
    psi = entropy-kp*(T-T0)/T
    same(T*T*psi.diff(T), kp*(T-T0))
    same(T*psi.diff(v), (k-kp)*T/v)
    same(psi+T*psi.diff(T), entropy)
    print("Massieu 1869, primitives and gas inversion")


def electrical():
    T, e = sp.symbols("T e", positive=True)
    F = sp.Function("F")(T, e)
    p = -F.diff(e)
    S = -F.diff(T)
    U = F+T*S
    same(U.diff(T), -T*F.diff(T, 2))
    same(T*p.diff(T), U.diff(e)+p)
    same(T*S.diff(e), T*p.diff(T))
    dU, dS, pressure, dV, de, emf, g, w = sp.symbols("dU dS P dV de E g w")
    dpsi = dU-T*dS
    dzeta = dpsi+pressure*dV
    energy_change = -emf*de+T*dS+g+w
    same((-dpsi+g+w).subs(dU, energy_change), emf*de)
    same((-dzeta).subs(dU, energy_change).subs({g: 0, w: -pressure*dV}), emf*de)
    temp = 273+25
    assert temp == 298
    rates = [R(s) for s in ("0.06", "0.08", "0.03")]
    resolution = R("0.01")/2
    assert resolution == R("0.005")
    release = temp*rates[1]/100
    same(release, R("0.2384"))
    assert round(float(1/release), 1) == 4.2
    assert int(10**8/release) == 419463087
    bounds = [temp*(rates[1]+i*resolution)/100 for i in (-1, 1)]
    assert bounds == [R("0.2235"), R("0.2533")]
    print("Helmholtz and Gibbs electrical work. Signed heat/work", -release)
    print("Heat released/work", float(release), "reciprocal", float(1/release))
    print("Rounding only", [float(x) for x in bounds])


if __name__ == "__main__":
    dates()
    gibbs()
    rank_tests()
    massieu()
    electrical()
    print("PASS")
