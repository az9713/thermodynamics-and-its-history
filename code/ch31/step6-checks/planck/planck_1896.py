# Planck 1896: the cycle integral of p dV is not zero on a Carnot cycle of an ideal gas. Offline.
import sympy as sp
n, R, T1, T2, V1, r, g, V = sp.symbols('n R T1 T2 V1 r g V', positive=True)
hot = n*R*T2*sp.log(r)                  # isothermal expansion V1 -> r V1 at T2
cold = -n*R*T1*sp.log(r)                # isothermal compression at T1 (same ratio)
adia = n*R*(T2 - T1)/(g - 1) + n*R*(T1 - T2)/(g - 1)
tot = sp.simplify(hot + adia + cold)
assert sp.simplify(tot - n*R*(T2 - T1)*sp.log(r)) == 0
assert tot.subs({n: 1, R: 1, T1: 1, T2: 2, r: 2}) != 0
print("PASS")
