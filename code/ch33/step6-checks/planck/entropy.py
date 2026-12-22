"""Planck, Ann. 1 (1900) pp. 726-733: check the angle integrals, the factor 3/5,
the functional equation, the integration to S, and the gap in the n-resonator step.
Also the (41)->(50)->(51) chain of communication 5. PASS only if all hold."""
from math import pi, sin, cos, log, exp

def integ(g, n=20000):  # integral over solid angle of g(theta)
    h = pi / n
    return sum(g((i + .5) * h) * 2 * pi * sin((i + .5) * h) for i in range(n)) * h

I2 = integ(lambda t: sin(t)**2)
I4 = integ(lambda t: sin(t)**4)
assert abs(I2 - 8 * pi / 3) < 1e-6 and abs(I4 - 32 * pi / 15) < 1e-6
# int sin^2 w/e: ratio of the two terms gives the 2/5 of p. 729
assert abs(I4 / I2 - 4 / 5) < 1e-7
# p.730: d2S - (2/5) (c^2/nu^2)(nu^2/c^2) d2S = (3/5) d2S
assert abs((1 - 2 / 5) - 3 / 5) < 1e-15

# f(nU) = f(U)/n is solved by const/U; then S = -alpha U log(beta U)
al, be, U, h = 0.7, 1.3, 2.0, 1e-4
S = lambda x: -al * x * log(be * x)
assert abs((S(U + h) - 2 * S(U) + S(U - h)) / h**2 + al / U) < 1e-6
assert abs((S(U + h) - S(U - h)) / (2 * h) + al * log(be * exp(1) * U)) < 1e-6

# GAP: for n independent resonators S_n(x) = n S(x/n), so f_n(x) = f(x/n)/n for ANY f,
# and n dU DU f(U) = dU_n DU_n f_n(U_n) holds identically. f_n = f only for f ~ 1/U.
f = lambda x: 1 / (x + x * x)          # an arbitrary positive f (not const/U)
n, dU, DU = 5, 0.01, -0.02
fn = lambda x: f(x / n) / n
assert abs((n * dU) * (n * DU) * fn(n * U) - n * dU * DU * f(U)) < 1e-15
assert abs(fn(n * U) - f(n * U)) > 1e-3   # Planck's step (same f) fails for this f

# comm. 5: S=-(U/(a nu)) log(U/(e b nu)); dS/dU=1/theta gives U=b nu exp(-a nu/theta)
a, b, nu, th, c = 0.4, 2.0, 3.0, 5.0, 1.0
S1 = lambda x: -x / (a * nu) * log(x / (exp(1) * b * nu))
U0 = b * nu * exp(-a * nu / th)
assert abs((S1(U0 + h) - S1(U0 - h)) / (2 * h) - 1 / th) < 1e-8
assert abs(S1(U0) - b * (nu / th + 1 / a) * exp(-a * nu / th)) < 1e-12
print("I2/(8pi/3) =", I2 / (8 * pi / 3), " I4/(32pi/15) =", I4 / (32 * pi / 15))
print("PASS")
