"""Check the printed steps of Wien 1893 (Sitzungsber. Berlin, pp. 55-62). Symbolic/numeric."""
import math
a, x0 = 1.0, 0.6
# dlambda/dx = -lambda/(3(a-x))  ->  lambda = cbrt((a-x)/a) lambda0 ; dpsi/dx = 4 psi/(3(a-x))
n = 200000
lam = psi = 1.0
h = x0 / n
for i in range(n):
    x = (i + .5) * h
    lam *= 1 - h / (3 * (a - x)); psi *= 1 + 4 * h / (3 * (a - x))
assert abs(lam - ((a - x0) / a) ** (1/3)) < 1e-5
assert abs(psi - (a / (a - x0)) ** (4/3)) < 1e-4
assert abs(psi - lam ** -4) < 1e-4
# n-fold reflection limit: ((c-2v)/c)^(dx c/(2(a-x)v)) -> exp(-dx/(a-x)) as v/c -> 0
dx, ax = 0.01, 1.0
for v in (1e-4, 1e-6):
    val = (1 - 2*v) ** (dx / (2 * ax * v))
    assert abs(val - math.exp(-dx/ax)) < 3*v*dx/ax + 1e-10
# first-order Doppler (c-2v)/c against exact (c-v)/(c+v): difference 2(v/c)^2
v = 1e-3
assert abs((1-v)/(1+v) - (1-2*v) - 2*v*v) < 1e-8
# isotropic average of cos^2 over solid angle = 1/3 (the modern replacement of the cube model)
m = 100000
assert abs(sum(((i+.5)/m)**2 for i in range(m))/m - 1/3) < 1e-9
# printed sign: with h>0 the shortening, lambda_n = lambda + n h makes n h negative (lambda_n<lambda);
# then f(lambda)=phi(lambda+nh/3) would move features to LONGER waves. Feature test:
phi = lambda l: math.exp(-(l-1)**2/0.02)
peak = lambda f: max((f(i/10000), i/10000) for i in range(5000, 15000))[1]
nh = -0.03
assert peak(lambda l: phi(l + nh/3)) > 1.0      # as printed: feature moves up
assert peak(lambda l: phi(l - nh/3)) < 1.0      # correct sign: feature moves down
print("PASS")
