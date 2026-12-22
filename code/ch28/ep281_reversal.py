"""Reversible paths, the insulated bar, and Thomson's two jar comparisons."""

from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb

import mpmath as mp
import sympy as sp


def check_paths():
    t, s, tau, m = sp.symbols("t s tau m", positive=True)
    q = sp.Function("q")
    p = sp.Function("p")
    qr, pr = q(tau - s), -p(tau - s)
    assert (qr.subs(s, 0), pr.subs(s, 0)) == (q(tau), -p(tau))
    assert (qr.subs(s, tau), pr.subs(s, tau)) == (q(0), -p(0))
    assert qr.diff(s) == -q(t).diff(t).subs(t, tau - s)
    assert -(p(t) / m).subs(t, tau - s) == pr / m
    assert pr.diff(s) == p(t).diff(t).subs(t, tau - s)

    # Reflection in an arbitrary nonzero normal, normalized by its squared norm.
    n = sp.Matrix(sp.symbols("n1 n2 n3", real=True))
    reflection = sp.eye(3) - 2 * n * n.T / n.dot(n)
    assert (reflection.T * reflection - sp.eye(3)).applyfunc(sp.cancel) == sp.zeros(3)
    assert reflection == reflection.T
    v = sp.Matrix(sp.symbols("vx vy vz"))
    field = sp.Matrix(sp.symbols("Bx By Bz"))
    assert (-v).cross(field) == -v.cross(field)
    assert (-v).cross(-field) == v.cross(field)


def check_bar():
    x, length, t, diffusivity = sp.symbols("x L t kappa", positive=True)
    hot, cold = sp.symbols("Th Tc", real=True)
    w = sp.pi / length
    mode = sp.cos(w * x)
    mean = (hot + cold) / 2
    first = (sp.integrate((hot - mean) * mode, (x, 0, length / 2))
             + sp.integrate((cold - mean) * mode, (x, length / 2, length))) / length
    assert sp.simplify(first - (hot - cold) / sp.pi) == 0
    assert mode.diff(x).subs(x, 0) == mode.diff(x).subs(x, length) == 0
    amplitude = first * sp.exp(-diffusivity * w**2 * t)
    assert sp.simplify((amplitude * mode).diff(t) - diffusivity * amplitude * mode.diff(x, 2)) == 0


def check_binomial():
    r = Fraction(1, 5)
    for n in range(1, 36):
        masses = [comb(n, i) * r**i * (1-r)**(n-i) for i in range(n+1)]
        assert sum(masses) == 1
        for i in range(n):
            assert masses[i+1] / masses[i] == Fraction(n-i, i+1) * r / (1-r)
        if n % 5 == 0:
            assert masses[n//5] == max(masses) and masses.count(max(masses)) == 1

    oxygen, nitrogen = 2 * 10**12, 8 * 10**12
    assert (oxygen + 3 * nitrogen, oxygen + nitrogen) == (26 * 10**12, 10**13)
    with localcontext() as ctx:
        ctx.prec = 52
        digits_log = oxygen * Decimal(5).log10() + nitrogen * Decimal("1.25").log10()
        closed = (10 - 26 * Decimal(2).log10()) * 10**12
        assert abs(digits_log - closed) < Decimal("1e-35")
        assert int(digits_log * 10**4) == 21732201127364889
        assert int(digits_log) + 1 == 2173220112737
        assert round(digits_log, -6) == 2173220000000

    with mp.workdps(58):
        def log_factorial(n):
            return mp.loggamma(n+1)

        def d(n):
            return log_factorial(n) - (n + mp.mpf("0.5")) * mp.log(n) + n

        for n in (1, 2, 8, 17, 128, oxygen, nitrogen):
            assert 0 < d(n) - d(n+1) < mp.mpf(1)/(12*n*(n+1))
            assert 0 < d(n) - mp.log(2*mp.pi)/2 < mp.mpf(1)/(12*n)
        for n in (1, 5, 10):
            b = mp.mpf(comb(2*n, n)) / 4**n
            for exponent, target in [(2*n, mp.pi*b/2), (2*n+1, 1/((2*n+1)*b))]:
                actual = mp.quad(lambda theta: mp.sin(theta)**exponent, [0, mp.pi/2])
                assert mp.almosteq(actual, target)

        log_product = mp.mpf(0)
        bound = Fraction()
        for n in (oxygen, nitrogen):
            i = n//5
            log_product += log_factorial(n) - log_factorial(i) - log_factorial(n-i)
            log_product += i*mp.log(mp.mpf(1)/5) + (n-i)*mp.log(mp.mpf(4)/5)
            bound += sum(Fraction(1, 12*j) for j in (n, i, n-i))
        leading = 2*mp.pi*4/25 * mp.sqrt(oxygen*nitrogen)
        assert abs(log_product + mp.log(leading)) < mp.mpf(bound.numerator)/bound.denominator
        assert bound < Fraction(4, 10**13)
        assert round(leading/10**7) == 402124
        assert round(leading/10**9) == 4021
        print("log10 reciprocal for separation", digits_log)
        print("proportional reciprocal and leading term", mp.nstr(mp.exp(-log_product), 19),
              mp.nstr(leading, 19))


def check_claims():
    # demons' orders: equal totals keep equal pressure in equal volumes
    n0, m, r, t0 = 1000, 130, 7, Fraction(300)
    na = n0 + r * (m - 100)
    nb = 2 * n0 - na
    assert na + nb == 2 * n0 and t0 * n0 / na < t0 < t0 * n0 / nb
    assert na * (t0 * n0 / na) == nb * (t0 * n0 / nb)
    with mp.workdps(40):
        for x in (mp.mpf("0.01"), 1, 3, 12):
            assert mp.cosh(x) <= mp.exp(mp.mpf(x)**2 / 2)
    chi = sp.symbols("chi", positive=True)
    pdf = sp.sqrt(chi) * sp.exp(-chi / 2) / sp.sqrt(2 * sp.pi)
    m1 = sp.integrate(chi / 2 * pdf, (chi, 0, sp.oo))
    m2 = sp.integrate((chi / 2)**2 * pdf, (chi, 0, sp.oo))
    assert (sp.simplify(m1), sp.simplify(m2)) == (sp.Rational(3, 2), sp.Rational(15, 4))
    assert sp.simplify(m1**2 / m2 / 2) == sp.Rational(3, 10)
    for delta, rate, at_10000 in ((0.8, 0.192, 1920), (0.2, 0.012, 120)):
        assert abs(0.3 * delta**2 - rate) < 1e-12 and round(rate * 10**4) == at_10000
    # exact check of the tail bound by enumeration for unequal energies
    energies = [1, 2, 2, 3, 5, 7, 8, 9, 11, 13, 4, 6]
    total, square = sum(energies), sum(e * e for e in energies)
    diffs = [0]
    for e in energies:
        diffs = [d + s * e for d in diffs for s in (1, -1)]
    for delta in (0.2, 0.4, 0.8):
        share = sum(abs(d) > delta * total for d in diffs) / len(diffs)
        assert share <= 2 * mp.exp(-(delta * total)**2 / (2 * square))
        # lower bound: the k = floor(0.2 N) + 1 largest energies in one half
        if delta == 0.2:
            assert share >= 2.0**-(int(delta * len(energies)) + 1)
    gap = 0.192 - float(0.2 * mp.log(2))
    assert abs(0.2 * float(mp.log(2)) - 0.1386) < 5e-5 and abs(gap - 0.0534) < 5e-5
    assert round(gap * 10**4) == 534
    for p in (Fraction(1, 10**6), Fraction(1, 10**9)):
        for k in (1, 2, 1000):
            q = 1 - (1 - p)**k
            assert k * p - comb(k, 2) * p * p <= q <= k * p
    print("demons' bookkeeping, tail bound and union bounds: PASS")


if __name__ == "__main__":
    check_claims()
    check_paths()
    check_bar()
    check_binomial()
    print("Chapter 28.1 paths, bar, binomial and Stirling checks PASS")
