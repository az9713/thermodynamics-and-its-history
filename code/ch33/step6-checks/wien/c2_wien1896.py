"""Wien, Wied. Ann. 58 (1896) 662-669: printed algebra."""
import math
C, c, th = 1.0, 2.0, 1.7
phi = lambda l, T=th: C / l**5 * math.exp(-c / (l*T))
h = 1e-5
d1 = lambda l: (phi(l+h) - phi(l-h)) / (2*h)
d2 = lambda l: (phi(l+h) - 2*phi(l) + phi(l-h)) / h**2
for l in (.2, .5, 1.3):
    e = math.exp(-c/(l*th))
    assert abs(d1(l) - (-C*e/l**6*(5 - c/(l*th)))) < 1e-4*(abs(d1(l))+1)
    assert abs(d2(l) - C*e/l**7*(30 - 12*c/(l*th) + (c/(l*th))**2)) < 1e-2*(abs(d2(l))+1)
lm = c/(5*th)
assert abs(d1(lm)) < 1e-5
assert abs((30 - 60 + 25) - (-5)) == 0
for s in (-1, 1):                                     # inflexion points lm(1 +- sqrt(1/6))
    y = c / (lm*(1 + s*math.sqrt(1/6))*th); assert abs(30 - 12*y + y*y) < 1e-9
for eps in (.05, -.05):
    lhs = math.log(phi(lm*(1+eps)) / phi(lm))
    rhs = -5*(eps**2/2 - 2*eps**3/3 + 3*eps**4/4)
    assert abs(lhs - rhs) < 2e-5
# Stefan: integral C l^-alpha exp(-c/(l T)) = C Gamma(alpha-1) (T/c)^(alpha-1): only alpha=5 gives T^4
def total(T, alpha=5, n=100000, ymax=60):
    k = ymax/n                                        # y = c/(l T)
    return (T/c)**(alpha-1) * sum(((i+.5)*k)**(alpha-2)*math.exp(-(i+.5)*k) for i in range(n))*k
assert abs(total(2.0)/total(1.0) - 16) < 1e-9
assert abs(total(1.0) - math.gamma(4)/c**4) < 1e-6
assert abs(math.log2(total(2.0, 5.5)/total(1.0, 5.5)) - 4.5) < 1e-9
# slope bound |dphi/dl| <= 5C/l^6
assert max(abs(5-y/100)*math.exp(-y/100) for y in range(1, 5000)) <= 5
# p. 666 scaling: phi = T^5 psi(l T). Ordinates must scale as T^-5, not T^-4
x = c/3
assert abs(phi(x/2.0, 2.0)/2**5 - phi(x/1.0, 1.0)) < 1e-12
assert abs(phi(x/2.0, 2.0)/2**4 - 2*phi(x/1.0, 1.0)) < 1e-12
# Maxwell: normalised density carries alpha^-3 ~ T^-3/2 which the paper drops
mx = lambda v, a: 4/math.sqrt(math.pi)*v*v/a**3*math.exp(-(v/a)**2)
ratio = (mx(1, 2)/mx(1, 1)) / math.exp(-1/4 + 1)
assert abs(ratio - 2**-3) < 1e-12
print("PASS")
