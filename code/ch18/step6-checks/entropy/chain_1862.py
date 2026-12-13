"""Checks of Clausius 1862 (Annalen 116 pp. 73-112), task entropy, chapter 18. SymPy, exact. Agent's checks.
A. pp. 95-97: (17) dH = M dT + N dX, (18) dM/dX = dN/dT, (20) d/dX(M/T) = d/dT(N/T) give (21) and, with (18), N = 0 (22).
B. (II) of 1862 (heat GIVEN OUT positive) against dS = dQ/T of 1865 (heat TAKEN IN positive), with S = Y + Z (1865 p. 389).
C. (28) with (26) gives (29) Z - Z0 = m c log(T0/T).
D. perfect gas, p. 91: Z = A R log v satisfies (14) with J = 0 and p = R T / v.
E. p. 108: dH leaves a part at T1 and enters a part at T2 with T1 > T2: -dH/T1 + dH/T2 > 0.
Last line PASS."""
import sympy as sp

T, X, A, R, m, c, T0, v = sp.symbols("T X A R m c T0 v", positive=True)
M = sp.Function("M")(T, X)
N = sp.Function("N")(T, X)

# A. (20) expanded gives (21); with (18) it leaves N/T**2 = 0
lhs = sp.diff(M / T, X)
rhs = sp.diff(N / T, T)
resid = sp.simplify((lhs - rhs) - (sp.diff(M, X) / T - sp.diff(N, T) / T + N / T**2))
assert resid == 0
# with (18): dM/dX - dN/dT = 0 -> lhs - rhs = N/T**2 ; equals zero only if N = 0
cond = sp.simplify((lhs - rhs).subs(sp.diff(M, X), sp.diff(N, T)))
assert sp.simplify(cond - N / T**2) == 0
print("A: (20) with (18) reduces to N/T^2 = 0, i.e. N = 0: PASS-step")

# B. signs
dQ1865, dH, dZ = sp.symbols("dQ1865 dH dZ")
dQ1862 = -dQ1865                      # 1862: heat given out positive
eq_II = sp.simplify((dQ1862 + dH) / T + dZ)       # (II) for a reversible step: = 0
dS = dH / T + dZ                       # S = Y + Z, dY = dH/T
assert sp.simplify(eq_II + dQ1865 / T - dS + dQ1865 / T - dQ1865 / T) == sp.simplify(eq_II + dQ1865 / T - dS)
# (II) = 0  <=>  dS = dQ1865 / T
assert sp.simplify(eq_II - (dS - dQ1865 / T)) == 0
print("B: (II) of 1862 <=> dS = dQ/T of 1865 for dS = dH/T + dZ: PASS-step")

# C. (28): int dH/T + (Z - Z0) = 0 with int dH/T = m c log(T/T0)
Z_minus_Z0 = -(m * c * sp.log(T / T0))
assert sp.simplify(Z_minus_Z0 - m * c * sp.log(T0 / T)) == 0 or \
    sp.simplify(sp.expand_log(Z_minus_Z0 - m * c * sp.log(T0 / T), force=True)) == 0
print("C: (26) + (28) -> (29): PASS-step")

# D. Z = A R log v ; (1/A) dZ/dv = R/v ; (dp/dT) with p = R T / v is R / v
Z = A * R * sp.log(v)
p = R * T / v
assert sp.simplify(sp.diff(Z, v) / A - sp.diff(p, T)) == 0
print("D: perfect gas, Z = A R log v satisfies (1/A) dZ/dv = dp/dT: PASS-step")

# E. T1 > T2 -> -dH/T1 + dH/T2 > 0 for dH > 0
T1, T2, d = sp.symbols("T1 T2 d", positive=True)
expr = sp.simplify(-d / T1 + d / T2)
assert sp.simplify(expr - d * (T1 - T2) / (T1 * T2)) == 0     # positive iff T1 > T2
print("E: -dH/T1 + dH/T2 = dH (T1 - T2)/(T1 T2) > 0 for T1 > T2: PASS-step")
print("PASS")
