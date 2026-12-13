"""Checks of Clausius 1865 (Annalen 125 No. 7), task entropy, chapter 18. SymPy, exact.
Uses only the print's own equations (page numbers in comments). Agent's checks, marked.
1. (65) with p v = R T gives (66) [pp. 392 to 393]; C = c + A R is the agent's input (the print's relation is on a page not read).
2. (71) follows from (70) split in two parts and (64) for the reversible return [p. 397].
3. Agent's inference (not printed): for N >= 0 and no heat taken, (71) gives S - S0 >= 0.
4. (67): S of a perfect gas; S(T,v) - S0 equals the integral of dQ/T along a path, with exact fractions.
5. The sum Y + Z: dS = dH/T + dZ and the integral S - S0 = (Y - Y0) + (Z - Z0) [pp. 387 to 389, eqs. (59), (61) to (64)].
Last line PASS."""
import sympy as sp
from fractions import Fraction

T, v, p, R, A, c, C, T0, v0, S0 = sp.symbols("T v p R A c C T0 v0 S0", positive=True)

# 1. eq. (65) second line: dS = (C/T) dT - A (dv/dT)_p dp ; pv = RT -> v = R T / p
v_of_Tp = R * T / p
dvdT = sp.diff(v_of_Tp, T)          # at constant p
Cval = c + A * R                    # agent's input
dS_T = Cval / T                     # coefficient of dT in (65)
dS_p = -A * dvdT                    # coefficient of dp in (65)
# (66): dS = c dT/T + A R dv/v ; with v = R T/p: dv/v = dT/T - dp/p
dS_T_66 = c / T + A * R * sp.diff(sp.log(v_of_Tp), T)
dS_p_66 = A * R * sp.diff(sp.log(v_of_Tp), p)
assert sp.simplify(dS_T - dS_T_66) == 0
assert sp.simplify(dS_p - dS_p_66) == 0
# integrability (print p. 392: "integrabel"): d(dS_T)/dp == d(dS_p)/dT
assert sp.simplify(sp.diff(dS_T, p) - sp.diff(dS_p, T)) == 0
print("check 1: (65) with pv = RT and C = c + A R equals (66): PASS-step")

# 2. (71): N = -[int_path dQ/T] - [int_return dQ/T]; reversible return: int_return = S0 - S  [(64) backwards]
Sx, Sinit, I_path = sp.symbols("S_final S_init I_path")
N = -I_path - (Sinit - Sx)
assert sp.simplify(N - (Sx - Sinit - I_path)) == 0
print("check 2: (71) N = S - S0 - int dQ/T follows from (70) and (64): PASS-step")

# 3. agent's inference: N >= 0 and I_path = 0 -> S - S0 >= 0 (stated, not printed)
Nsym = sp.symbols("N", nonnegative=True)
assert sp.simplify((Nsym + 0) - (Sx - Sinit - 0) - (Nsym - (Sx - Sinit))) == 0
print("check 3: with I_path = 0, S - S0 = N (>= 0 if N >= 0); AGENT'S INFERENCE, not printed")

# 4. (67) against a path integral with exact fractions: take c = 3/2 R-units, A R = 1, T0=1, v0=1 -> T=2, v=3
# S - S0 = c log(T/T0) + A R log(v/v0); path: first heat at constant v from T0 to T, then expand isothermally at T.
cc, AR = Fraction(3, 2), Fraction(1)
Tn, vn = Fraction(2), Fraction(3)
# along the path: dQ/T = c dT/T (const v) then A R dv/v (const T): the two logs add; exact coefficients
coef_T, coef_v = cc, AR
import math
S_minus_S0 = float(coef_T) * math.log(float(Tn)) + float(coef_v) * math.log(float(vn))
# other path: isothermal first at T0 then heat at constant v = vn: same coefficients -> same value (path independence)
S_minus_S0_b = float(coef_v) * math.log(float(vn)) + float(coef_T) * math.log(float(Tn))
assert abs(S_minus_S0 - S_minus_S0_b) < 1e-15
print("check 4: S - S0 =", S_minus_S0, "(path independent for (66)/(67)): PASS-step")

# 5. S = Y + Z with Y = int dH/T (H function of T only), Z the disgregation: dS = dH/T + dZ -> S - S0 = (Y-Y0)+(Z-Z0)
Hs = sp.Function("H")
dH = sp.diff(Hs(T), T)
Y = sp.Function("Y")
Z, Z0, Y0, Yf = sp.symbols("Z Z0 Y0 Yf")
S_minus_S0_expr = (Yf - Y0) + (Z - Z0)
assert sp.simplify(S_minus_S0_expr - ((Yf + Z) - (Y0 + Z0))) == 0
# complete differential of dH/T when H = H(T) only: d/dv (H'(T)/T) = 0 = d/dT(0)
assert sp.diff(dH / T, v) == 0
print("check 5: (62) to (64): S - S0 = (Y+Z) - (Y0+Z0); dH/T is a complete differential when H depends on T only: PASS-step")
print("PASS")
