"""§27.6. Exact rank and coexistence checks for the constructed examples.

Run with Python 3 and SymPy. The pure and binary formulas check the
mathematics of the two counts. They are not fits to observations.
"""
import sympy as sp


def zero(*expressions):
    for expr in expressions:
        assert sp.simplify(expr) == 0, expr


def counts():
    n, r, h = sp.symbols("n r h", integer=True, positive=True)
    shared = n + 2 - r
    direct = 2 + r*(n - 1) - n*(r - 1)
    extended = n + h + 2 - h - r
    zero(shared - direct, direct - extended)
    print("27.301–305, 314: independent counts", sp.expand(direct))


tau, pi, mu0 = sp.symbols("tau pi mu_star", real=True)
data = ((1, 1), (2, 3), (4, 4))
branches = [mu0 - s*tau + v*pi for s, v in data]


def pure_phases():
    # Compare nullities directly, without using the phase rule to compute them.
    mu = sp.symbols("mu")
    W = sp.Matrix([mu - model for model in branches]).jacobian((tau, pi, mu))
    assert W == sp.Matrix([[s, -v, 1] for s, v in data])
    J = sp.Matrix([branches[0] - b for b in branches[1:]]).jacobian((tau, pi))
    assert J == sp.Matrix([[1, -2], [3, -3]])
    assert W.det() == J.det() == 3
    for r, expected in [(1, 2), (2, 1), (3, 0)]:
        W_r = W[:r, :]
        J_r = J[:r-1, :]
        assert W_r.rank() == r and J_r.rank() == r - 1
        assert len(W_r.nullspace()) == len(J_r.nullspace()) == expected
        print("27.306–308: pure phases", r, "freedoms", expected)
    line = sp.solve(branches[0] - branches[1], pi)[0]
    zero(sp.diff(line, tau) - sp.Rational(1, 2))
    margin = (branches[2] - branches[0]).subs(pi, line)
    zero(margin + 3*tau/2)
    assert margin.subs(tau, sp.Rational(-1, 100)) > 0
    assert margin.subs(tau, sp.Rational(1, 100)) < 0
    print("Slope", sp.diff(line, tau), "competitor excess", margin)


def binary_phases():
    za, zb = sp.symbols("z_a z_b", real=True)
    m1, m2 = sp.symbols("m_1 m_2", positive=True)
    mass = m1 + m2
    b = (sp.Rational(1, 4), sp.Rational(3, 4))
    ref = {za: b[0], zb: b[1], tau: 0, pi: 0}
    potentials = []
    rows = []
    for z, center, base in zip((za, zb), b, branches):
        g = base + 2*(z-center)**2
        # Derive the potentials independently in the original mass coordinates.
        G = mass * g.subs(z, m1/mass)
        ratio = {m1: z, m2: 1-z}
        mu = sp.Matrix([G.diff(m).subs(ratio, simultaneous=True).simplify()
                        for m in (m1, m2)])
        zero(mu[0] - g - (1-z)*g.diff(z), mu[1] - g + z*g.diff(z),
             mu[0].diff(z) - 4*(1-z), mu[1].diff(z) + 4*z,
             mu[0].subs(ref)-mu0, mu[1].subs(ref)-mu0,
             z*mu[0]+(1-z)*mu[1]-g)
        assert g.diff(z, 2) == 4
        row = sp.Matrix([[-g.diff(tau), -g.diff(pi), z, 1-z]])
        image = sp.Matrix([tau, pi, *mu]).jacobian((tau, pi, z))
        zero(*(row*image))
        assert image.subs(ref).rank() == 3
        potentials.append(mu)
        rows.append(row.subs(ref))
    W = sp.Matrix.vstack(*rows)
    J = (potentials[0]-potentials[1]).jacobian((tau, pi, za, zb)).subs(ref)
    assert W[:, 2:].det() == -sp.Rational(1, 2)
    assert J == sp.Matrix([[1, -2, 3, -1], [1, -2, -1, 3]])
    assert J[:, 2:].det() == 8
    assert len(W.nullspace()) == len(J.nullspace()) == 2
    rate = -J[:, 2:].inv()*J[:, :2]
    assert 2*rate == sp.Matrix([[-1, 2], [-1, 2]])
    # In these quadratic branches even the finite change is exact locally.
    shift = {za: b[0] - tau/2 + pi, zb: b[1] - tau/2 + pi}
    zero(*(potentials[0]-potentials[1]).subs(shift))
    print("27.309–312: binary minors", W[:, 2:].det(), J[:, 2:].det())
    print("Composition rates wrt T,p", rate)


def singular():
    f = tau**2 + pi**2
    origin = {tau: 0, pi: 0}
    assert sp.Matrix([f]).jacobian([tau, pi]).subs(origin).rank() == 0
    # This polynomial is exactly its second-order Taylor expansion.
    z = sp.Matrix([tau, pi])
    H = sp.hessian(f, [tau, pi])
    zero(f - (z.T*H*z)[0]/2)
    assert H.is_positive_definite and f.subs(origin) == 0
    print("Zero gradient, isolated real solution by positive definite quadratic")


def salt_and_water():
    z, q = sp.symbols("z q")
    sw, vw, sc, vc, sl, vl, sd, vd = sp.symbols("sw vw sc vc sl vl sd vd")
    water = sp.Matrix([[sw, -vw, 1, 0]])
    crystal = sp.Matrix([[sc, -vc, 0, 1]])
    solution = sp.Matrix([[sl, -vl, z, 1-z]])
    other = sp.Matrix([[sd, -vd, 0, 1]])
    W = sp.Matrix.vstack(water, crystal, solution, other)
    reduced = sp.Matrix.vstack(solution - z*water - (1-z)*crystal,
                               other - crystal)
    zero(*reduced[:, 2:], W.det() - reduced[:, :2].det())
    assert W.det().expand() != 0  # Generic, not guaranteed for specified data.
    assert sp.Matrix.vstack(water, crystal, solution, crystal).det() == 0

    # Replace the fourth row by that for a fixed-composition compound.
    # Compare the enlarged system and elimination of the extra potential.
    plus = W[:3, :].row_join(sp.zeros(3, 1))
    compound = sp.Matrix([[sd, -vd, 0, 0, 1]])
    relation = sp.Matrix([[0, 0, -q, q-1, 1]])
    enlarged = sp.Matrix.vstack(plus, compound, relation)
    eliminated = sp.Matrix.vstack(W[:3, :], (compound-relation)[:, :4])
    zero(enlarged.det() - eliminated.det())
    assert eliminated[-1, 2:] == sp.Matrix([[q, 1-q]])
    print("27.313–314: salt, vapour, solution, second crystal or compound")


def support():
    # Compare two portions with an arbitrary redistribution at fixed totals.
    T, p, a, b = sp.symbols("T p mu_w mu_s")
    total = sp.Matrix(sp.symbols("S V w s"))
    first = sp.Matrix(sp.symbols("S1 V1 w1 s1"))
    E1, E2 = sp.symbols("E1 E2")
    plane = sp.Matrix([T, -p, a, b])
    R1 = E1 - plane.dot(first)
    R2 = E2 - plane.dot(total-first)
    zero(R1 + R2 - (E1 + E2 - plane.dot(total)))
    print("27.315: cancellation of totals under redistribution")


if __name__ == "__main__":
    counts()
    pure_phases()
    binary_phases()
    singular()
    salt_and_water()
    support()
    print("PASS")
