"""Section 38.2: the free constant, the hypothesis, the counterexamples, sulfur. Writes no file."""
from math import log, sin, cos, sqrt


def near(name, got, want, tol=1e-6):
    print(f"{name}: {got:.6g} (want {want:.6g})")
    assert abs(got - want) <= tol * max(1.0, abs(want)), name


def d(f, T, h=None):
    h = h or T * 1e-6
    return (f(T + h) - f(T - h)) / (2 * h)


def relation(name, A, U, temps):
    """(38.61): A - U = T dA/dT"""
    for T in temps:
        near(f"{name} A-U=TA' at {T}", A(T) - U(T), T * d(A, T), 1e-5)


T_SET = (0.02, 0.7, 3.0, 40.0, 300.0)

# (38.66)-(38.68): series solution and the free constant
U0, a, b, B = 1000.0, 2.5, 0.01, -1.7
U = lambda T: U0 + a * T + b * T * T
A = lambda T: U0 - a * T * log(T) - b * T * T + B * T
relation("series", A, U, T_SET)
for T in T_SET:
    near("(A/T)' = -U/T^2", d(lambda x: A(x) / x, T), -U(T) / T**2, 1e-5)
    near("A' of (38.70)", d(A, T), -a * log(T) - a - 2 * b * T + B, 1e-5)

# (38.69): ideal gas, one concentration raised tenfold changes A' by R nu ln 10
R, nu = 1.985, 2.0
Ag = lambda T, c: -T * log(T) + R * T * nu * log(c)
near("change of A'", d(lambda T: Ag(T, 10.0), 50) - d(lambda T: Ag(T, 1.0), 50), R * nu * log(10), 1e-5)

# (38.71): D(T) = T D'(xi) means A'(T) = A'(xi) - U'(xi). Case a = 0, where the limits exist.
Ap = lambda T: -2 * b * T + B
Up = lambda T: 2 * b * T
T = 8.0
xi = T / 2
near("(38.71)", Ap(T), Ap(xi) - Up(xi))
near("u = 0 (38.72)", Up(1e-12), 0.0)

# Part 7: the four examples
c = 3.0
A1, U1 = lambda T: c * log(T), lambda T: c * log(T) - c
relation("unbounded", A1, U1, T_SET)
for T in T_SET:
    near("unbounded: A'-U'", d(A1, T) - d(U1, T), 0.0, 1e-4)
assert abs(d(A1, 1e-9)) > 1e8

A2, U2 = lambda T: U0 - a * T * log(T) + B * T, lambda T: U0 + a * T
relation("no finite slope", A2, U2, T_SET)
assert abs(A2(1e-9) - U2(1e-9)) < 1e-6
near("A' grows by a ln 1000", d(A2, 1e-6) - d(A2, 1e-3), a * log(1000), 1e-3)

A3, U3 = lambda T: U0 + B * T, lambda T: U0
relation("hypothesis fails", A3, U3, T_SET)
near("slope difference", d(A3, 5.0) - d(U3, 5.0), B, 1e-5)

A4, U4 = lambda T: T * sin(log(T)), lambda T: -T * cos(log(T))
relation("no limit", A4, U4, T_SET)
for T in T_SET:
    near("A'-U' = 2 cos ln T", d(A4, T) - d(U4, T), 2 * cos(log(T)), 1e-5)

# (38.74): F -> F - sT leaves E and C, moves A by nu s T
s = 0.8
F = lambda T: -500 - 1.5 * (T * log(T / 300) - T)
G = lambda T: F(T) - s * T
E = lambda f, T: f(T) - T * d(f, T)
for T in (5.0, 100.0, 400.0):
    near("E unchanged", E(G, T), E(F, T), 1e-5)
    near("C unchanged", d(lambda x: E(G, x), T, T * 1e-3), d(lambda x: E(F, x), T, T * 1e-3), 1e-4)
    near("S rises by s", -d(G, T) + d(F, T), s, 1e-5)

# (38.75)-(38.76): constant atomic heats 1.5, atoms conserved, A = U
T1 = 300.0
body = lambda n, E0, s0: (lambda T: E0 - s0 * T - 1.5 * n * (T * log(T / T1) - T))
# one body with 2 atoms from two with 1 atom each
P, Q1, Q2 = body(2, -900.0, 3.0), body(1, -100.0, 1.0), body(1, -200.0, 2.0)
dF = lambda T: P(T) - Q1(T) - Q2(T)
for T in (0.01, 1.0, 300.0):
    near("A constant", -dF(T), 600.0, 1e-5)
    near("U = A", -(E(P, T) - E(Q1, T) - E(Q2, T)), 600.0, 1e-4)
    Z, h = body(2, 0.0, 3.0), T * 1e-4  # E0 = 0, so that rounding stays small
    near("C_i = 1.5 n", -T * (Z(T + h) - 2 * Z(T) + Z(T - h)) / h**2, 3.0, 1e-4)
    near("S_i", -d(Q1, T), 1.5 * log(T / T1) + 1.0, 1e-5)

# (38.77)-(38.80)
U0s, b1 = 1.57, 1.15e-5
T0 = sqrt(U0s / b1)
near("sulfur T0, K", T0, 369.49, 1e-4)
near("U(T0) = 2 U0", U0s + b1 * T0**2, 2 * U0s)
near("95.6 C with 273", 95.6 + 273, 368.6)
near("difference, K", T0 - 368.6, 0.89, 1e-2)
sigma = 2 * U0s
near("(38.80)", sigma / (2 * b1 * T0), T0)
# the unnumbered line of p. 36 has c0 - c0' = (beta0 - beta0') T0 without the factor 2
dc_printed = b1 * T0  # b1 stands for beta0 - beta0'
near("printed line: T0 = sigma / (2 (c0 - c0'))", sigma / (2 * dc_printed), T0)
near("(43) with the printed line would give 2 T0", sigma / dc_printed, 2 * T0)

# Nernst 1910, p. 280: T, c2, c1, printed difference, printed 2.30e-5 T
rows = [(83, .0854, .0843, .0011, .0019), (93, .0925, .0915, .0010, .0021), (138, .1185, .1131, .0054, .0032),
        (198, .1529, .1473, .0056, .0046), (235, .1612, .1537, .0075, .0054), (290, .1774, .1720, .0054, .0067),
        (293, .1794, .1705, .0089, .0067), (299, .1809, .1727, .0082, .0069), (329, .1844, .1764, .0080, .0076)]
for T, c2, c1, diff, formula in rows:
    assert abs(c2 - c1 - diff) < 5e-5, T
    assert abs(2.30e-5 * T - formula) < 6e-5, T
# the ratios of the text are computed after review, at the end, from the unrounded formula
near("83 K difference / heat", 0.0011 / 0.0854, 0.013, 2e-2)
near("1 percent error / difference", 0.000854 / 0.0011, 0.78, 1e-2)

# Drawing: zeros of A = U0 - b1 T^2 + B T
for Bd, want in ((-0.002, 293), (0.0, 369.5), (0.002, 466)):
    near("zero of A", (Bd + sqrt(Bd**2 + 4 * b1 * U0s)) / (2 * b1), want, 2e-3)

# After review: ratios from the formula before rounding
full = [r[3] / (2.30e-5 * r[0]) for r in rows]
near("lowest ratio, formula unrounded", min(full), 0.47, 1e-2)
near("highest ratio, formula unrounded", max(full), 1.70, 1e-2)

print("PASS")
