# Smallest-case checks for Boltzmann 1868 (P1). Exact fractions where possible. Stdlib only.
from fractions import Fraction as F
import math, itertools
flags = []

def det(M):
    M = [r[:] for r in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n): M[r][c] -= f * M[i][c]
    return d

# 1. 1D elastic collision of masses m, M (print p. 527 form): c' and C'
for m, M in [(F(1), F(1)), (F(1), F(2)), (F(3), F(5)), (F(2,7), F(9,4))]:
    A = [[(m-M)/(m+M), 2*M/(m+M)], [2*m/(m+M), (M-m)/(m+M)]]   # (c,C)->(c',C')
    assert det(A) == -1, (m, M, det(A))
    for c, C in [(F(1), F(-2)), (F(5,3), F(7,4))]:
        c2 = A[0][0]*c + A[0][1]*C; C2 = A[1][0]*c + A[1][1]*C
        assert m*c*c + M*C*C == m*c2*c2 + M*C2*C2                # vis viva conserved
        assert m*c + M*C == m*c2 + M*C2                          # momentum conserved
print("1D collision: |det|=1 and vis viva m c^2 + M C^2 conserved (exact).")
# stationarity J=J' for phi ~ exp(-h m c^2/2): exponent sum is equal before and after, det=-1 -> product measure unchanged
print("factor exp(-h m c^2/2): exponent h(m c^2 + M C^2)/2 equal before/after (exact), measure dc dC unchanged -> J = J' in the smallest case.")

# 2. h in P1 section 1 (exp(-h c^2)), sections 2-3 (exp(-h m c^2/2)), Maxwell 1860 alpha (exp(-c^2/alpha^2))
def second_moment_3d(a):   # <c^2> for weight exp(-a c^2) in 3D: 3/(2a), exact
    return 3/(2*a)
alpha2 = F(7,5)                 # test value of alpha^2
h1 = 1/alpha2                   # section 1 form: h = 1/alpha^2
m = F(3)
h2 = 2/(m*alpha2)               # sections 2-3 form: h*m/2 = 1/alpha^2
assert h1*alpha2 == 1 and h2*m/2 == alpha2**-1
assert h2 == 2*h1/m
assert second_moment_3d(h1) == alpha2*F(3,2)
assert (m/2)*second_moment_3d(h2*m/2) == F(3,2)/h2           # mean m c^2/2 = 3/(2h)
print("h(section 1) = 1/alpha^2; h(sections 2-3, with m) = 2/(m alpha^2) = 2 h(section 1)/m (exact). Print mean vis viva 3/(2h) for e^{-h m c^2/2}: PASS")
print("Mean of c^2 for e^{-h c^2}: 3/(2h); mean of m c^2 for e^{-h m c^2/2}: 3/h.  Factor 2 between the two h only through the m c^2/2 vs c^2 convention.")

# 3. Normalisation b = sqrt(2 h^3 / pi) (print section 2) and Maxwell 4 sqrt(h^3/pi) c^2 e^{-h c^2} (P2 p. 397)
def simpson(f, a, b, n=20000):
    hh = (b-a)/n; s = f(a)+f(b)
    for i in range(1, n): s += (4 if i % 2 else 2)*f(a+i*hh)
    return s*hh/3
h = 0.83
b = math.sqrt(2*h**3/math.pi)
# 4 pi c^2 b' e^{-h c^2/2}: b'=(h/(2 pi))^{3/2} (m=1); 4 pi (h/2pi)^{3/2} = sqrt(2 h^3/pi)
assert abs(4*math.pi*(h/(2*math.pi))**1.5 - b) < 1e-12
n1 = simpson(lambda c: b*c*c*math.exp(-h*c*c/2), 0, 40)
assert abs(n1-1) < 1e-9, n1
n2 = simpson(lambda c: 4*math.sqrt(h**3/math.pi)*c*c*math.exp(-h*c*c), 0, 40)
assert abs(n2-1) < 1e-9, n2
print("b = sqrt(2 h^3/pi) normalises b c^2 exp(-h c^2/2) (m=1); Maxwell form 4 sqrt(h^3/pi) c^2 exp(-h c^2) normalises to 1: PASS")

# 4. Sections 6-7: n points, total vis viva n*kappa split in p equal parts, uniform on all splits (print pp. 547-549)
def comp(total, parts):   # number of ways total units into parts non-negative ints
    return math.comb(total+parts-1, parts-1)
for n in (2, 3, 4, 5):
    for p in (10, 40, 120):
        tot = F(0); mean = F(0)
        for j in range(p+1):
            w = F(comp(p-j, n-1), comp(p, n))
            tot += w; mean += w*j
        assert tot == 1 and mean == F(p, n)      # equal mean for every point: p/n parts = kappa
print("discrete splitting of n kappa into p parts: marginal sums to 1 and mean = p/n for n=2..5 (exact); every point has the same mean vis viva.")
# continuum limit formula (n-1)(n kappa - k)^(n-2)/(n kappa)^(n-1): mean = kappa exactly
for n in (2, 3, 4, 7):
    L = F(n)   # kappa = 1
    # integral_0^L k (L-k)^(n-2) dk = L^n/((n-1)n)
    mean = (n-1)*(L**n/((n-1)*n))/L**(n-1)
    assert mean == 1
# compare discrete (p=600, n=3) to print formula 2(3k-k')/(3k)^2 at one point
p, n = 600, 3
j = 200   # k'/kappa = j*3/p = 1
disc = comp(p-j, n-1)/comp(p, n) * (p/ n)          # density per unit of k' (kappa = 1 -> unit = n/p)
cont = 2*(3-1)/9
assert abs(disc-cont) < 5e-3, (disc, cont)
print(f"n=3 density at k'=kappa: discrete {disc:.5f}, formula 2(3 kappa-k)/(3 kappa)^2 = {cont:.5f}: PASS")

# 5. Section III: marginal of position ~ (n kappa - chi)^((3n-2)/2): d/dE of ball volume in 3n dims
for n in (1, 2, 3, 6):
    d = 3*n
    E1, E2, eps = 1.7, 2.9, 1e-6
    der = lambda E: ((E+eps)**(d/2) - (E-eps)**(d/2))/(2*eps)      # V(E) ~ E^(d/2) (R^2 = 2E)
    ratio = der(E2)/der(E1)
    assert abs(ratio - (E2/E1)**((3*n-2)/2)) < 1e-5*ratio, (n, ratio)
print("print p. 559 exponent (3n-2)/2 = d/2 - 1 with d = 3n: PASS (n = 1, 2, 3, 6)")

# 6. Sign of chi: 1868 (force = +dchi/dx, energy u^2/2 - chi) against 1871 (force = -dchi/dx, energy chi + u^2/2)
chi68 = lambda x: -(x**2)/2 - (x**4)/4
dchi68 = lambda x: -x - x**3
for x, u in [(F(1,3), F(2)), (F(-5,7), F(3,2))]:
    acc = dchi68(x)                       # m du/dt = +d chi68/dx
    dE = u*acc - dchi68(x)*u              # d/dt (u^2/2 - chi68) = u*acc - chi68'(x)*u
    assert dE == 0
    chi71 = lambda y: -chi68(y); dchi71 = lambda y: -dchi68(y)
    acc71 = -dchi71(x)                    # 1871: force = - d chi71/dx
    assert acc71 == acc
    dE71 = u*acc71 + dchi71(x)*u          # d/dt (chi71 + u^2/2)
    assert dE71 == 0
print("sign convention: chi(1871) = - chi(1868) gives the same motion; both conserve energy (exact). FLAG-LEVEL NOTE: the print uses 'Kraftfunction'/'Potential' for both.")
print("PASS")
