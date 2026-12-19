# ep246_fourforms.py  -  episode 24.6. Run: python -X utf8 -I ep246_fourforms.py   (last line: PASS)
# Discrete energies 1..6. Collisions (k,l) -> (m,n) with k + l = m + n. Weights W(k,l,m,n) > 0 with the two premises
#   (13)-like: W(k,l,m,n) = W(l,k,n,m)   (exchange of the two colliding molecules)
#   (14)-like: W(k,l,m,n) = W(m,n,k,l)   (exchange of before and after)
# d f_k/dt = sum_{l,m,n} W(k,l,m,n) (f_m f_n - f_k f_l);  E = sum f log f.
import itertools, math, random
random.seed(11)
P = 6
quads = [(k, l, m, n) for k in range(1, P + 1) for l in range(1, P + 1) for m in range(1, P + 1) for n in range(1, P + 1) if k + l == m + n]
orbit = {}
W = {}
for q in quads:
    if q in W: continue
    k, l, m, n = q
    members = {q}
    changed = True
    while changed:
        changed = False
        for (a, b, c, d) in list(members):
            for r in ((b, a, d, c), (c, d, a, b)):
                if r not in members: members.add(r); changed = True
    w = random.uniform(0.1, 2.0)
    for r in members: W[r] = w
assert all(W[(k, l, m, n)] == W[(l, k, n, m)] == W[(m, n, k, l)] for (k, l, m, n) in quads)
f = {k: random.uniform(0.05, 1.0) for k in range(1, P + 1)}
df = {k: 0.0 for k in f}
for (k, l, m, n) in quads:
    df[k] += W[(k, l, m, n)] * (f[m] * f[n] - f[k] * f[l])
# number and energy kept
assert abs(sum(df.values())) < 1e-12 and abs(sum(k * df[k] for k in f)) < 1e-12
# dE/dt = sum (log f_k + 1) df_k = sum log f_k df_k (the +1 drops: the number is kept)
dE = sum(math.log(f[k]) * df[k] for k in f)
# the four forms
forms = [0.0, 0.0, 0.0, 0.0]
for (k, l, m, n) in quads:
    w = W[(k, l, m, n)]; D = f[m] * f[n] - f[k] * f[l]
    forms[0] += w * math.log(f[k]) * D
    forms[1] += w * math.log(f[l]) * D
    forms[2] += -w * math.log(f[m]) * D
    forms[3] += -w * math.log(f[n]) * D
for x in forms: assert abs(x - dE) < 1e-10 * max(1, abs(dE))
quarter = 0.25 * sum(W[q] * math.log(f[q[0]] * f[q[1]] / (f[q[2]] * f[q[3]])) * (f[q[2]] * f[q[3]] - f[q[0]] * f[q[1]]) for q in quads)
assert abs(quarter - dE) < 1e-10 * max(1, abs(dE)) and quarter < 0
print("%d collisions (k,l)->(m,n) on energies 1..%d; dE/dt = %.8f; the four forms: %s; (1/4) sum W log(f_k f_l/(f_m f_n)) (f_m f_n - f_k f_l) = %.8f" % (len(quads), P, dE, ", ".join("%.8f" % x for x in forms), quarter))
# two-bump example on the 49 integer velocities of [-3,3]^2 (collision events as in the disk script): dE/dt = -299.655957
from fractions import Fraction as Fr
def coll(a, b, n):
    g = (a[0] - b[0], a[1] - b[1]); c = (g[0] * n[0] + g[1] * n[1]) / Fr(n[0] * n[0] + n[1] * n[1])
    return (a[0] - c * n[0], a[1] - c * n[1]), (b[0] + c * n[0], b[1] + c * n[1])
V = [(i, j) for i in range(-3, 4) for j in range(-3, 4)]; idx = {v: k for k, v in enumerate(V)}
ev = []
for a in V:
    for b in V:
        for n in [(1, 0), (0, 1), (1, 1), (1, -1)]:
            a2, b2 = coll((Fr(a[0]), Fr(a[1])), (Fr(b[0]), Fr(b[1])), n)
            if all(q.denominator == 1 for q in a2 + b2):
                a2 = (int(a2[0]), int(a2[1])); b2 = (int(b2[0]), int(b2[1]))
                w = abs((a[0] - b[0]) * n[0] + (a[1] - b[1]) * n[1])
                if a2 in idx and b2 in idx and a2 != a and w: ev.append((idx[a], idx[b], idx[a2], idx[b2], w))
fn = [math.exp(-((v[0] - 2)**2 + v[1]**2)) + 0.8 * math.exp(-((v[0] + 2)**2 + (v[1] - 1)**2)) + 1e-3 for v in V]
dn = [0.0] * len(V)
for a, b, a2, b2, w in ev: dn[a] += w * (fn[a2] * fn[b2] - fn[a] * fn[b])
dE2 = sum((math.log(fn[k]) + 1) * dn[k] for k in range(len(V)))
q2 = 0.25 * sum(w * (fn[a2] * fn[b2] - fn[a] * fn[b]) * math.log(fn[a] * fn[b] / (fn[a2] * fn[b2])) for a, b, a2, b2, w in ev)
assert len(ev) == 5320 and abs(dE2 - q2) < 1e-9 * abs(dE2) and abs(dE2 - (-299.655957)) < 1e-4
print("two-bump f on 49 velocities (%d events): dE/dt from the collision sum = %.6f; from (1/4) sum W (f_a' f_b' - f_a f_b) log(f_a f_b/(f_a' f_b')) = %.6f" % (len(ev), dE2, q2))
print("PASS")
