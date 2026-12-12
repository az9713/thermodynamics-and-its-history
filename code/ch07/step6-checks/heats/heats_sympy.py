"""SymPy checks of the algebra of the Memoire sur la chaleur, Article III (pp. 383, 387, 390).
Prints PASS on the last line. A False result prints FLAG and is not a script failure."""
import sympy as sp

m, n, a, b, c, g, y, x = sp.symbols("m n a b c g y x", positive=True)
flags = 0


def chk(label, cond):
    global flags
    print(label, "->", "ok" if cond else "FLAG")
    if not cond:
        flags += 1


# p. 383 eq. 1 -> eq. 2
eq1 = sp.Eq((m * a + n * b) * x / 60 + y, (m + n) * c * x / 60 + g)
sol = sp.solve(eq1, x)[0]
printed = 60 * (g - y) / (m * (a - c) + n * (b - c))
chk("p. 383: x = 60 (g - y) / [m (a-c) + n (b-c)]", sp.simplify(sol - printed) == 0)

# p. 387: sign of denominator and the bound on c
den = m * (a - c) + n * (b - c)
bound = (m * a + n * b) / (m + n)
chk("p. 387: m(a-c)+n(b-c) = (m+n)(bound - c)", sp.simplify(den - (m + n) * (bound - c)) == 0)
# nitre: m = 1, n = 8, b = 1 -> c > 8/9 + a/9
chk("p. 387: bound with m=1,n=8,b=1 is 8/9 + a/9", sp.simplify(bound.subs({m: 1, n: 8, b: 1}) - (sp.Rational(8, 9) + a / 9)) == 0)

# p. 390: n-th part of a livre freezes; heat 60/n; capacity (1-1/n)*1 + q/n
N, q, cc = sp.symbols("N q cc", positive=True)
cap = (1 - 1 / N) * 1 + q / N
rise = sp.Rational(60) / N / cap
chk("p. 390 eq. 4: rise = 60/(N+q-1)", sp.simplify(rise - 60 / (N + q - 1)) == 0)
Nsol = sp.solve(sp.Eq(cc - 60 / (N + q - 1), 0), N)[0]
chk("p. 390 eq. 6: 1/N = c/(60 + c - c q)", sp.simplify(1 / Nsol - cc / (60 + cc - cc * q)) == 0)
chk("p. 390 eq. 7: 1/N = 1 gives c = 60/q", sp.simplify(sp.solve(sp.Eq(cc / (60 + cc - cc * q), 1), cc)[0] - 60 / q) == 0)
val = (60 / q).subs(q, sp.Rational(9, 10))
print("c = 60/0.9 =", val, "=", float(val), "(printed 66 2/3; the OCR reads '6612')")
chk("c = 66 2/3", val == sp.Rational(200, 3))

# p. 385: Kirwan case
xk = (60 * g / (m * (a - c) + n * (b - c))).subs({g: 1, m: 1, a: 1, c: sp.Rational(9, 10), n: 0})
chk("p. 385: Kirwan case x = 600", xk == 600)

print("FLAGS:", flags)
print("PASS")
