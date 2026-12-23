"""Check the numbers, identities and counterexamples of section 27.4. Writes nothing."""

from sympy import (Function, Matrix, Rational, cos, diag, exp, eye, log, simplify, solve,
                   sqrt, symbols, zeros)


def positive_definite(h):
    return all(h[:k, :k].det() > 0 for k in range(1, h.rows + 1))


def principal_minors(h):
    n = h.rows
    for mask in range(1, 2 ** n):
        keep = [i for i in range(n) if mask >> i & 1]
        yield h.extract(keep, keep).det()


def equivalence():
    # (27.185): S(lam, q(lam)) held fixed gives dU/dlam = -T dS/dlam.
    T, S_l, U_l, qp = symbols("T S_l U_l qp")
    q_slope = solve(S_l + qp / T, qp)[0]
    assert simplify((U_l + q_slope).subs(U_l, 0) + T * S_l) == 0
    # (27.186): two families with no path between them.
    a = lambda u: sqrt(u)
    b = lambda u: 2 + sqrt(u)
    assert a(1) == 1 and b(1) == 3 and b(0) == 2 > 1


def third_case():
    # (27.189): x = x0/(1 - 3 x0 tau) solves dx/dtau = 3 x^2 and S = x^3 does not decrease.
    x0, tau = symbols("x0 tau", positive=True)
    x = x0 / (1 - 3 * x0 * tau)
    assert simplify(x.diff(tau) - 3 * x ** 2) == 0
    assert simplify((x ** 3).diff(tau) - 9 * x ** 4) == 0


def exchange():
    # Three parts, two substances, quadratic model: stationary point has equal gradients.
    y = symbols("y0:6")
    hess = [Matrix([[2, 1], [1, 3]]), Matrix([[4, 0], [0, 1]]), Matrix([[1, 0], [0, 5]])]
    linear = [Matrix([1, 2]), Matrix([3, -1]), Matrix([0, 4])]
    total = Matrix([3, 4])
    parts = [Matrix(y[0:2]), Matrix(y[2:4]), total - Matrix(y[0:2]) - Matrix(y[2:4])]
    energy = sum(((v.T * h * v)[0] / 2 + c.dot(v) for v, h, c in zip(parts, hess, linear)), 0)
    free = list(y[:4])
    point = solve([energy.diff(z) for z in free], free, dict=True)[0]
    grads = [(h * v + c).subs(point) for v, h, c in zip(parts, hess, linear)]
    assert all(simplify(g - grads[0]) == zeros(2, 1) for g in grads)
    # One-sided transfer: 5 g, potentials 7 and 5 kJ/kg, 300 K.
    cost = (7000 - 5000) * Rational(5, 1000)
    assert cost == 10 and -cost / 300 == Rational(-1, 30)
    assert Rational(1, 300) - Rational(1, 310) > 0


def reactions():
    # Water by mass: 9 units of water = 1 of hydrogen + 8 of oxygen (M = 18, 2, 32).
    assert 2 * 18 == 2 * 2 + 32
    assert Rational(2 * 2, 2 * 18) == Rational(1, 9) and Rational(32, 2 * 18) == Rational(8, 9)
    # C, O2, CO, CO2: two reactions, null space of the element matrix, (27.205).
    atoms = Matrix([[1, 0], [0, 2], [1, 1], [1, 2]])
    nu = Matrix([[-2, 0], [-1, -1], [2, -2], [0, 2]])
    assert atoms.T * nu == zeros(2, 2)
    assert nu.rank() == 2 == atoms.rows - atoms.rank() and len(atoms.T.nullspace()) == 2
    lc, lo = symbols("l_C l_O")
    mu = atoms * Matrix([lc, lo])
    assert (nu.T * mu).expand() == zeros(2, 1)
    orthogonal = nu.T.nullspace()
    assert len(orthogonal) == 2 and Matrix.hstack(atoms, *orthogonal).rank() == 2


def new_parts():
    # (27.209): sign change of lam*Phi + sigma*lam^(2/3) at (sigma/-Phi)^3 = 1/8.
    phi, sigma = -2, 1
    change = lambda lam: lam * phi + sigma * lam ** Rational(2, 3)
    assert (Rational(sigma, -phi)) ** 3 == Rational(1, 8)
    assert simplify(change(Rational(1, 8))) == 0
    assert change(Rational(1, 27)).evalf() > 0 > change(Rational(1, 2)).evalf()
    # Cone counterexample of section 8: x = 1/k, y = -1; y >= l x needs l <= -k.
    for l in (-10, -1000):
        k = -l + 1
        assert -1 < Rational(l, k)


def determinants():
    bad = Matrix([[1, 0, 0], [0, 1, 2], [0, 2, 1]])
    assert [bad[:k, :k].det() for k in (1, 2, 3)] == [1, 1, -3]
    w = Matrix([0, 1, -1])
    assert (w.T * bad * w)[0] == -2
    assert all(bad[i, i] - bad[i, 0] ** 2 / bad[0, 0] > 0 for i in (1, 2))  # first-print tests
    good = Matrix([[4, 1, 2], [1, 3, 0], [2, 0, 5]])
    assert positive_definite(good) and min(good.evalf().eigenvals()) .as_real_imag()[0] > 0
    for k in (1, 2):
        h, b, c = good[:k, :k], good[:k, k], good[k, k]
        assert c - (b.T * h.inv() * b)[0] == good[:k + 1, :k + 1].det() / h.det()
    semi = diag(0, -1)
    assert [semi[:k, :k].det() for k in (1, 2)] == [0, 0] and min(principal_minors(semi)) < 0
    # (27.219): one zero direction w with all components nonzero, and one with a zero.
    flat = Matrix([[2, -1, -1], [-1, 2, -1], [-1, -1, 2]])
    assert flat * Matrix([1, 1, 1]) == zeros(3, 1) and flat.rank() == 2
    assert flat.adjugate() == 3 * Matrix.ones(3, 3) and min(principal_minors(flat)) >= 0
    one = diag(1, 0)
    assert one.adjugate() == diag(0, 1) and one.det() / one.adjugate()[1, 1] == 0
    # (27.212): a degree-one energy has a singular Hessian.
    S, V, N = symbols("S V N", positive=True)
    u = N ** Rational(5, 3) * V ** Rational(-2, 3) * exp(Rational(2, 3) * S / N)
    x = (S, V, N)
    h = Matrix(3, 3, lambda i, j: u.diff(x[i], x[j]))
    assert (h * Matrix(x)).applyfunc(simplify) == zeros(3, 1)


def heat():
    ca, cb, t, q = 200, 300, 300, 10
    quadratic = -Rational(q ** 2, 2 * t ** 2) * (Rational(1, ca) + Rational(1, cb))
    assert quadratic == Rational(-1, 216000)
    x = symbols("x")
    exact = ca * log(1 + x / (ca * t)) + cb * log(1 - x / (cb * t))
    assert exact.series(x, 0, 3).removeO().coeff(x, 2) * q ** 2 == quadratic
    # Problem in the notes.
    u = symbols("u", positive=True)
    s = 2 * log(u) + 3 * log(500 - u)
    assert solve(s.diff(u), u) == [200] and s.diff(u, 2).subs(u, 200) == Rational(-1, 12000)


if __name__ == "__main__":
    for check in (equivalence, third_case, exchange, reactions, new_parts, determinants, heat):
        check()
    print("PASS")
