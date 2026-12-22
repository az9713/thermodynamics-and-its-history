# Planck 1887, first memoir: dw, the factor 1/theta, Clapeyron, eqs (4) and (5). Offline.
import sympy as sp
th, p, dM = sp.symbols('theta p dM', positive=True)
g1, g2 = sp.Function('g1')(th, p), sp.Function('g2')(th, p)     # specific Gibbs energies of the two bodies

def body(g):
    s, v = -g.diff(th), g.diff(p)
    u = g + th*s - p*v
    return s, v, u, th*s - u - p*v                              # last: Planck's w (= -g)

s1, v1, u1, w1 = body(g1); s2, v2, u2, w2 = body(g2)
assert sp.simplify(w1.diff(th) - s1) == 0 and sp.simplify(w1.diff(p) + v1) == 0      # dw = s dth - v dp
dS = ((s1 - s2) - ((u1 - u2) + p*(v1 - v2))/th)*dM
assert sp.simplify(dS - (w1 - w2)*dM/th) == 0                                        # factor is 1/theta
assert sp.simplify(dS - th*(w1 - w2)*dM) != 0                                        # printed factor fails

# along the coexistence curve p(theta): g1 = g2 gives dp/dth = (s1-s2)/(v1-v2)
pp = (s1 - s2)/(v1 - v2)
r = th*(s1 - s2)
along = lambda f: f.diff(th) + f.diff(p)*pp                                          # total derivative
assert sp.simplify(along(w1 - w2)) == 0
c1, c2 = th*s1.diff(th), th*s2.diff(th)
eq4 = r/th - r/(v1 - v2)*(v1.diff(th) - v2.diff(th)) + c1 - c2
assert sp.simplify(along(r) - eq4) == 0                                              # eq (4)
h1, h2 = th*along(s1), th*along(s2)
assert sp.simplify((h1 - h2) - (along(r) - r/th)) == 0                               # eq (5)
assert abs(4.5*101325/760 - 599.95) < 0.05                                           # 4.5 mm Hg in Pa (value of the time)
print("PASS")
