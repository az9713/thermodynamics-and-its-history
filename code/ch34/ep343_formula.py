"""Section 34.3: every formula and number of the text. Ends with PASS."""
import datetime as dt
from math import exp, log, sinh, asinh, sqrt, isclose

ok = True
def check(name, good):
    global ok
    ok &= bool(good)
    if not good:
        print("FAIL", name)

def d1(f, x, h=1e-6):
    return (f(x * (1 + h)) - f(x * (1 - h))) / (2 * x * h)

def d2(f, x, h=1e-4):
    return (f(x * (1 + h)) - 2 * f(x) + f(x * (1 - h))) / (x * h) ** 2

def integral(f, a, b, n=4000):              # Simpson
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))

kap, beta = 1.3, 0.7                        # arbitrary positive constants; alpha = -kap
alpha = -kap

# dates
check("7 Oct 1900 Sunday", dt.date(1900, 10, 7).weekday() == 6)
check("19 Oct 1900 Friday", dt.date(1900, 10, 19).weekday() == 4)

def S(U):                                   # second integration
    y = U / beta
    return kap * ((1 + y) * log(1 + y) - y * log(y))

def invT(U):                                # first integration, constant 0
    return (alpha / beta) * log(U / (beta + U))

for U in (0.01, 0.3, 1.0, 7.0, 200.0):
    check("partial fractions", isclose(1 / (U * (beta + U)), (1 / U - 1 / (beta + U)) / beta))
    check("S' = 1/T", isclose(d1(S, U), invT(U), rel_tol=1e-6))
    check("S'' = choice", isclose(d2(S, U), alpha / (U * (beta + U)), rel_tol=1e-4))
    T = 1 / invT(U)
    check("U(T)", isclose(beta / (exp(-beta / (alpha * T)) - 1), U, rel_tol=1e-9))
    check("reciprocals add", isclose(-1 / d2(S, U), beta * U / kap + U * U / kap, rel_tol=1e-4))
check("S -> 0", abs(S(1e-12)) < 1e-9)
check("1/T -> 0", invT(1e12) < 1e-11)

# signs: with beta<0, alpha<0, S'' changes sign at U=-beta
b = -0.7
check("beta<0 not concave", alpha / (0.3 * (b + 0.3)) > 0 > alpha / (1.0 * (b + 1.0)))
# constant K: K>0 bounds the temperature, K<0 gives negative temperatures
check("K>0", isclose(invT(1e12) + 0.5, 0.5, rel_tol=1e-9))
check("K<0", invT(1e6) - 0.5 < 0 < invT(1e-6) - 0.5)

# limits of U(T)
for T in (50.0, 500.0):
    check("long waves", abs(beta / (exp(beta / (kap * T)) - 1) - (kap * T - beta / 2)) < beta**2 / (10 * kap * T))
for x in (8.0, 15.0):
    check("Wien ratio", isclose((beta / (exp(x) - 1)) / (beta * exp(-x)), 1 / (1 - exp(-x))))

# displacement law: 1/Sigma''(y) = (beta/(alpha nu)) y + y^2/alpha
bb = 0.4
for nu in (0.5, 3.0):
    for y in (0.2, 5.0):
        U, be = nu * y, bb * nu
        lhs = 1 / (nu**2 * alpha / (U * (be + U)))
        check("Sigma'' free of nu", isclose(lhs, (bb / alpha) * y + y * y / alpha))

# wavelength form: u_lambda = u_nu c/lambda^2
c, T, lam = 2.0, 1.7, 0.9
nu = c / lam
u_nu = 8 * 3.141592653589793 * nu**2 / c**3 * bb * nu / (exp(bb * nu / (kap * T)) - 1)
c2 = bb * c / kap
check("u_lambda", isclose(u_nu * c / lam**2,
                          8 * 3.141592653589793 * bb * c * lam**-5 / (exp(c2 / (lam * T)) - 1)))

# premise on n resonators
Phi = lambda U: -0.6 * alpha / (U * (beta + U))
for n in (2, 10, 1000):
    for U in (1e-4, beta, 1e4):
        r = n * Phi(n * U) / Phi(U)
        check("ratio", isclose(r, (beta + U) / (beta + n * U)) and r < 1)
check("2/11", isclose(10 * Phi(10 * beta) / Phi(beta), 2 / 11))
check("ratio -> 1", isclose(10 * Phi(10e-10) / Phi(1e-10), 1, rel_tol=1e-7))
check("ratio -> 1/n", isclose((beta + 1e9) / (beta + 1e10), 0.1, rel_tol=1e-8))

# the family S_p'' = -kap/(U (beta^p+U^p)^(1/p))
def F(p, z):
    return integral(lambda w: (1 + w**p) ** (-1 / p), 0.0, z)
for z in (0.3, 2.0, 10.0):
    check("F1", isclose(F(1, z), log(1 + z), rel_tol=1e-7))
    check("F2", isclose(F(2, z), asinh(z), rel_tol=1e-7))
    check("F increases with p", F(1, z) < F(1.5, z) < F(2, z) < F(4, z))
for p in (0.5, 1, 2, 5):                    # F_p passes any bound: F_p(z) >= ln((1+z)/2) * 2^(-1/p)
    for z in (10.0, 1000.0):
        check("F grows", integral(lambda w: (1 + w**p) ** (-1 / p), 1.0, z, 200000) >= 2 ** (-1 / p) * log(z) - 1e-6)
for U in (0.2, 3.0):
    dS2 = lambda x: (kap / beta) * asinh(beta / x)
    check("S2'", isclose(d1(dS2, U), -kap / (U * sqrt(beta**2 + U**2)), rel_tol=1e-6))
    S2 = lambda x: (kap / beta) * (x * asinh(beta / x) + beta * asinh(x / beta))
    check("S2 closed form", isclose(d1(S2, U), dS2(U), rel_tol=1e-6))
for p in (0.5, 2.0, 3.0):
    small, big = beta * 1e-12, beta * 1e12
    val = lambda U: U * (beta**p + U**p) ** (1 / p) / kap
    check("small U: Wien", isclose(val(small), beta * small / kap, rel_tol=1e-4))
    check("large U: long waves", isclose(val(big), big**2 / kap, rel_tol=1e-4))
x = 12.0
U2 = beta / sinh(x)
check("factor 2", isclose(U2 / (beta * exp(-x)), 2, rel_tol=1e-6))
T = 100.0
check("rival long waves", isclose(beta / sinh(beta / (kap * T)), kap * T, rel_tol=1e-4))
check("p<0 swaps limits", isclose(1e-9 * (beta**-2 + 1e-9**-2) ** -0.5, 1e-18, rel_tol=1e-3))

print("PASS" if ok else "FAIL")
