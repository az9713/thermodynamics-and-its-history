# ep245_collision.py  -  episode 24.5. Run: python -X utf8 -I ep245_collision.py   (last line: PASS)
# s1: two equal hard disks, collision along a fixed normal n: momentum, vis viva, involution, weight |g.n| (exact fractions)
# s2: the matrix of the map (sympy): T*T = I, det T = -1 (modulus 1)
# s3: a collision sum over the 49 integer velocities of [-3,3]^2: number, momentum, vis viva kept exactly; closure under reverse and under exchange of the two molecules
# s4: three energies 1, 2, 3 and the collision (1,3) <-> (2,2): loss and gain, number and energy kept; the product form is the assumption; a counter-case
import random
from fractions import Fraction as Fr
import sympy as sp

def coll(a, b, n):
    g = (a[0] - b[0], a[1] - b[1]); c = (g[0] * n[0] + g[1] * n[1]) / Fr(n[0] * n[0] + n[1] * n[1])
    return (a[0] - c * n[0], a[1] - c * n[1]), (b[0] + c * n[0], b[1] + c * n[1])

# s1
random.seed(7)
NORMALS = [(3, 4), (4, 3), (5, 12), (12, 5), (1, 0), (0, 1), (8, 15), (7, 24)]
for _ in range(500):
    a = (Fr(random.randint(-30, 30), 7), Fr(random.randint(-30, 30), 7)); b = (Fr(random.randint(-30, 30), 7), Fr(random.randint(-30, 30), 7))
    n = random.choice(NORMALS); a2, b2 = coll(a, b, n)
    assert (a[0] + b[0], a[1] + b[1]) == (a2[0] + b2[0], a2[1] + b2[1])
    assert a[0]**2 + a[1]**2 + b[0]**2 + b[1]**2 == a2[0]**2 + a2[1]**2 + b2[0]**2 + b2[1]**2
    assert coll(a2, b2, n) == (a, b)
    g = (a[0] - b[0], a[1] - b[1]); g2 = (a2[0] - b2[0], a2[1] - b2[1])
    assert abs(g[0] * n[0] + g[1] * n[1]) == abs(g2[0] * n[0] + g2[1] * n[1])
    assert g2[0] * n[0] + g2[1] * n[1] == -(g[0] * n[0] + g[1] * n[1])   # the normal component of the relative velocity changes sign
print("s1 500 random exact collisions: momentum, vis viva kept; the map is an involution; |g.n| is the same for the reverse collision; g.n changes sign")

# s2
n1, n2 = sp.symbols('n1 n2', real=True)
P = sp.Matrix([[n1 * n1, n1 * n2], [n1 * n2, n2 * n2]]) / (n1**2 + n2**2)
I2 = sp.eye(2); T = sp.Matrix(sp.BlockMatrix([[I2 - P, P], [P, I2 - P]]))
assert sp.simplify(T * T - sp.eye(4)) == sp.zeros(4, 4)
assert sp.simplify(T.det()) == -1
print("s2 T = [[I-P, P], [P, I-P]]: T*T = I and det T = -1 (symbolic in n1, n2)")

# s3
L = 3
V = [(i, j) for i in range(-L, L + 1) for j in range(-L, L + 1)]; idx = {v: k for k, v in enumerate(V)}
events = []
for a in V:
    for b in V:
        for n in [(1, 0), (0, 1), (1, 1), (1, -1)]:
            a2, b2 = coll((Fr(a[0]), Fr(a[1])), (Fr(b[0]), Fr(b[1])), n)
            if all(q.denominator == 1 for q in a2 + b2):
                a2 = (int(a2[0]), int(a2[1])); b2 = (int(b2[0]), int(b2[1]))
                w = abs((a[0] - b[0]) * n[0] + (a[1] - b[1]) * n[1])
                if a2 in idx and b2 in idx and a2 != a and w:
                    events.append((idx[a], idx[b], idx[a2], idx[b2], w))
S = set(events)
assert len(events) == 5320
assert all((e[2], e[3], e[0], e[1], e[4]) in S for e in events)        # reverse collision, equal weight
assert all((e[1], e[0], e[3], e[2], e[4]) in S for e in events)        # exchange of the two molecules, equal weight
f = [Fr(random.randint(1, 9), 10) for _ in V]
d = [Fr(0)] * len(V)
for a, b, a2, b2, w in events:
    d[a] += w * (f[a2] * f[b2] - f[a] * f[b])
assert sum(d) == 0
assert sum(V[k][0] * d[k] for k in range(len(V))) == 0 and sum(V[k][1] * d[k] for k in range(len(V))) == 0
assert sum((V[k][0]**2 + V[k][1]**2) * d[k] for k in range(len(V))) == 0
print("s3 %d ordered events on %d integer velocities; closed under reverse and under exchange; sums of df/dt, v df/dt, |v|^2 df/dt are exactly 0" % (len(events), len(V)))
# s3b: the coefficient of (24.254). For ANY q (kept or not): sum_v q_v df_v/dt = (1/4) sum_events W (q_a+q_b-q_a'-q_b') (F'-F), with F = f_a f_b, F' = f_a' f_b'.
# One factor 1/2 comes from the closure under exchange of the two molecules, one from the closure under the reverse event; it is not 1/2.
random.seed(11)
for _ in range(5):
    q = [Fr(random.randint(-9, 9)) for _ in V]
    lhs = sum(q[k] * d[k] for k in range(len(V)))
    s = sum(w * (q[a] + q[b] - q[a2] - q[b2]) * (f[a2] * f[b2] - f[a] * f[b]) for a, b, a2, b2, w in events)
    assert lhs == s / 4
    assert lhs != 0 and lhs != s / 2
print("s3b for random integer q (not kept): sum q df/dt = (1/4) sum W (q_a+q_b-q_a'-q_b')(F'-F) exactly (5 trials); the factor 1/2 fails")

# s4: energies 1, 2, 3; the rate of (1,3) -> (2,2) is n = K (f1 f3 - f2^2) when the pair counts are products
f1, f2, f3, K = sp.symbols('f1 f2 f3 K', positive=True)
n_prod = K * (f1 * f3 - f2**2)
d1 = sp.Matrix([-n_prod, 2 * n_prod, -n_prod])
assert sp.simplify(d1[0] + d1[1] + d1[2]) == 0 and sp.simplify(d1[0] + 2 * d1[1] + 3 * d1[2]) == 0
# loss of cell 1: collisions whose before-range is 1 (the pair (1,3)): K f1 f3 ; gain of cell 1: collisions whose after-range is 1: K f2 f2 (pair (2,2)) -> df1/dt = K f2^2 - K f1 f3
assert sp.simplify(d1[0] - (K * f2**2 - K * f1 * f3)) == 0
# counter-case: pair counts that are not products. Pair count of (1,3): m13, of (2,2): m22; net rate n = K (m13 - m22).
def dEdt(f1v, f2v, f3v, m13, m22, Kv=1.0):
    import math
    n = Kv * (m13 - m22)
    return n * (-math.log(f1v) + 2 * math.log(f2v) - math.log(f3v))
fv = (0.5, 0.3, 0.2)
prod = dEdt(*fv, fv[0] * fv[2], fv[1]**2)
corr = dEdt(*fv, 0.05, 0.15)
assert prod < 0 and corr > 0
print("s4 f = (0.5, 0.3, 0.2): product pair counts give dE/dt = %.6f; pair counts m13 = 0.05, m22 = 0.15 (not products) give dE/dt = %.6f" % (prod, corr))
print("PASS")
