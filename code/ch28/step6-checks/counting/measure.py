"""Modern numerical checks against 1877 Vienna II 76, (61)-(65), pp. 427-428."""
from fractions import Fraction as F
from math import exp, fsum, isclose, log, pi, sqrt

assert F(2,3) * F(2,3) == F(4,9) != 1  # exponent printed on p. 427
assert F(2,3) * F(3,2) == 1

def check(left, right):
    assert isclose(left, right, rel_tol=3e-11, abs_tol=3e-11), (left, right)

def omega(n, v, t, m):
    return n * (1.5 + log(v * (4*pi*t/(3*m))**1.5 / n))

def radial_integrals(n, v, t, m):
    """Integrate in speed c by Simpson quadrature, 0 <= c sqrt(a) <= 12."""
    a = 3*m/(4*t)
    log_f0 = log(n/v) + 1.5*log(a/pi)
    h = 12/(sqrt(a)*4000)
    vals = [[] for _ in range(4)]
    shell = 4*pi*sqrt(2)/m**1.5
    for i in range(4001):
        c = i*h
        weight = h/3 * (1 if i in (0,4000) else (4 if i%2 else 2))
        log_f = log_f0 - a*c*c
        d_count = weight*4*pi*c*c*v*exp(log_f)
        energy = m*c*c/2
        # At c=0 the density divided by sqrt(energy) uses its continuous limit.
        if i:
            check(4*pi*c*c/(m*c), shell*sqrt(energy))
        for target, val in zip(vals, (1,energy,-log_f, log(shell)+log_f-1)):
            target.append(val*d_count)
    count, total, integral, ve = map(fsum,vals)
    check(count,n)
    check(total,n*t)
    check(integral,omega(n,v,t,m))
    check(ve, -integral+n*(log(shell)-1))
    return count,total,integral,ve

for n,v,t,m in ((7,3,2,1), (27,13,5,2.5), (10,0.6,0.23,3.12)):
    print("N, NT, Omega, V E", *radial_integrals(n,v,t,m))
    for a,b in ((2,1),(1,2),(0.4,1.27)):
        delta = omega(n,a*v,b*t,m)-omega(n,v,t,m)
        clausius = n*log(b) + (2*n/3)*log(a)
        check((2/3)*delta,clausius)
        check(delta,1.5*clausius)  # modern dS/k_B
        check((2/3)*n*log(a*b**1.5),clausius)
        if b != 1:
            assert not isclose((2/3)*n*log(a*b**(2/3)),clausius)
print("PASS: equilibrium normalization, kinetic energy, (62), (65), exponent repair, sign versus 1872")
