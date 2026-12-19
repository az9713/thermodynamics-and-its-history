# Two equal hard disks, 2D velocities, collision sum over a grid of velocities (task htheorem, case b).
# Run: python -X utf8 -I htheorem_collision.py     Exact fractions for the conservation laws, floats for dE/dt.
import math, random, itertools
from fractions import Fraction as Fr
import sympy as sp

# collision of equal masses along an (unnormalised) normal n: a' = a - (g.n/n.n) n, b' = b + (g.n/n.n) n, g = a - b
def coll(a, b, n):
    g = (a[0]-b[0], a[1]-b[1]); c = (g[0]*n[0] + g[1]*n[1]) / (n[0]*n[0] + n[1]*n[1])
    return (a[0]-c*n[0], a[1]-c*n[1]), (b[0]+c*n[0], b[1]+c*n[1])
# exact test with rational velocities and normals from Pythagorean triples
random.seed(7)
for _ in range(500):
    a = (Fr(random.randint(-30, 30), 7), Fr(random.randint(-30, 30), 7)); b = (Fr(random.randint(-30, 30), 7), Fr(random.randint(-30, 30), 7))
    n = random.choice([(3, 4), (4, 3), (5, 12), (12, 5), (1, 0), (0, 1), (8, 15), (7, 24)])
    a2, b2 = coll(a, b, n)
    assert (a[0]+b[0], a[1]+b[1]) == (a2[0]+b2[0], a2[1]+b2[1])                                   # momentum
    assert a[0]**2 + a[1]**2 + b[0]**2 + b[1]**2 == a2[0]**2 + a2[1]**2 + b2[0]**2 + b2[1]**2     # vis viva
    assert coll(a2, b2, n) == (a, b)                                                               # reverse collision is the same map (involution)
    g = (a[0]-b[0], a[1]-b[1]); g2 = (a2[0]-b2[0], a2[1]-b2[1])
    assert abs(g[0]*n[0] + g[1]*n[1]) == abs(g2[0]*n[0] + g2[1]*n[1])                             # |g.n| kept: same weight for the reverse
# the map (a,b) -> (a',b') for fixed n is linear; its determinant has modulus 1 (the print's theorem of p. 357 in this case)
n1, n2 = sp.symbols('n1 n2'); M = sp.Matrix(4, 4, lambda i, j: 0)
P = sp.Matrix([[n1*n1, n1*n2], [n1*n2, n2*n2]]) / (n1**2 + n2**2)
I2 = sp.eye(2); Mx = sp.Matrix(sp.BlockMatrix([[I2 - P, P], [P, I2 - P]]))
assert sp.simplify(abs(Mx.det())) == 1 and sp.simplify(Mx * Mx - sp.eye(4)) == sp.zeros(4, 4)
print("exact: momentum, vis viva kept in 500 random collisions; the map is an involution with |det| = 1 and keeps |g.n|")

# collision sum on a grid of integer velocities in [-L,L]^2, normals (1,0),(0,1),(1,1),(1,-1); weight |g.n|; images outside the box are dropped
L = 3
V = [(i, j) for i in range(-L, L+1) for j in range(-L, L+1)]; idx = {v: k for k, v in enumerate(V)}
normals = [(1, 0), (0, 1), (1, 1), (1, -1)]
events = []                                  # (a, b, a', b', weight) for ordered pairs
for a in V:
    for b in V:
        for n in normals:
            a2, b2 = coll((Fr(a[0]), Fr(a[1])), (Fr(b[0]), Fr(b[1])), n)
            if a2[0].denominator == 1 and a2[1].denominator == 1 and b2[0].denominator == 1 and b2[1].denominator == 1:
                a2 = (int(a2[0]), int(a2[1])); b2 = (int(b2[0]), int(b2[1]))
                if a2 in idx and b2 in idx and a2 != a:
                    w = abs((a[0]-b[0])*n[0] + (a[1]-b[1])*n[1])
                    if w: events.append((idx[a], idx[b], idx[a2], idx[b2], w))
S = set((e[0], e[1], e[2], e[3], e[4]) for e in events)
assert all((e[2], e[3], e[0], e[1], e[4]) in S for e in events)     # every collision has its reverse with equal weight
def dfdt(f):
    d = [0.0] * len(V)
    for a, b, a2, b2, w in events:
        d[a] += w * (f[a2] * f[b2] - f[a] * f[b])
    return d
# exact moments with rational f: number, momentum, vis viva are not changed by the collision sum
f = [Fr(random.randint(1, 9), 10) for _ in V]
def dfdt_ex(f):
    d = [Fr(0)] * len(V)
    for a, b, a2, b2, w in events:
        d[a] += w * (f[a2] * f[b2] - f[a] * f[b])
    return d
d = dfdt_ex(f)
assert sum(d) == 0
assert sum(V[k][0] * d[k] for k in range(len(V))) == 0 and sum(V[k][1] * d[k] for k in range(len(V))) == 0
assert sum((V[k][0]**2 + V[k][1]**2) * d[k] for k in range(len(V))) == 0
print("exact: %d ordered collision events on a %d-point grid; sum of d f/dt, of v d f/dt and of |v|^2 d f/dt are exactly 0" % (len(events), len(V)))

# dE/dt for a chosen non-equilibrium f (two bumps), E = sum f log f
fn = [math.exp(-((v[0]-2)**2 + v[1]**2)) + 0.8 * math.exp(-((v[0]+2)**2 + (v[1]-1)**2)) + 1e-3 for v in V]
dn = dfdt(fn)
dE = sum((math.log(fn[k]) + 1) * dn[k] for k in range(len(V)))
quarter = 0.25 * sum(w * (f2 * g2 - f1 * g1) * math.log(f1 * g1 / (f2 * g2))
                     for a, b, a2, b2, w in events
                     for f1, g1, f2, g2 in [(fn[a], fn[b], fn[a2], fn[b2])])
print("two-bump f: dE/dt from the collision sum = %.6f ; from (1/4) sum W (f'f1' - f f1) log(f f1/(f' f1')) = %.6f" % (dE, quarter))
assert dE < 0
if abs(dE - quarter) > 1e-9 * max(1, abs(dE)):
    print("FLAG: printed form and direct sum differ")
# the 1/4 form has one factor of 1/2 from ordered pairs and 1/2 from the two ways to name the pair; check the two agree to rounding
assert abs(dE - quarter) < 1e-9 * max(1, abs(dE))
# equilibrium: f = C exp(-h |v|^2) gives a zero collision term and dE/dt = 0
fm = [math.exp(-0.4 * (v[0]**2 + v[1]**2)) for v in V]
assert max(abs(x) for x in dfdt(fm)) < 1e-12
# a distribution that is Maxwellian in each coordinate with different widths is not stationary
fa = [math.exp(-0.2 * v[0]**2 - 0.8 * v[1]**2) for v in V]
da = dfdt(fa); assert max(abs(x) for x in da) > 1e-3
# E falls monotonically along the trajectory (explicit Euler, small step) toward equilibrium
f_ = fa[:]; E_prev = sum(x * math.log(x) for x in f_)
for _ in range(400):
    dd = dfdt(f_); f_ = [x + 0.002 * y for x, y in zip(f_, dd)]
    E_now = sum(x * math.log(x) for x in f_); assert E_now <= E_prev + 1e-12; E_prev = E_now
print("equilibrium f = C exp(-h|v|^2): collision term 0; anisotropic f: E falls over 400 Euler steps, from %.5f to %.5f" % (sum(x * math.log(x) for x in fa), E_prev))

# Boltzmann 1872 (16): the bracket vanishes for f = C sqrt(x) exp(-h x)
x, xp, xi, C, h = sp.symbols('x xp xi C h', positive=True); s = x + xp
fx = lambda q: C * sp.sqrt(q) * sp.exp(-h * q)
bracket = fx(xi) / sp.sqrt(xi) * fx(s - xi) / sp.sqrt(s - xi) - fx(x) / sp.sqrt(x) * fx(xp) / sp.sqrt(xp)
assert sp.simplify(bracket) == 0
print("(16): the bracket f(xi)/sqrt(xi) f(x+x'-xi)/sqrt(x+x'-xi) - f(x)/sqrt(x) f(x')/sqrt(x') is 0 for f = C sqrt(x) exp(-h x)")
print("PASS")
