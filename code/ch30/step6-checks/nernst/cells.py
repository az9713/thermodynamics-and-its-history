"""Symbolic checks for E:Nernst:R1-R3: ambipolar diffusion, junction potential, cells,
and the two-electrolyte junction of Tab. VI. No network. Ends with PASS."""
from math import log
import sympy as sp

Dp, Dm, zp, zm, np_, c, dc, F, RT, u, v = sp.symbols("Dp Dm zp zm nup c dc F RT u v", positive=True)
g = sp.symbols("g")                      # g = d(phi)/dx
nm = zp * np_ / zm                       # neutrality: zp*nup = zm*num
Jp = -Dp * (np_ * dc + zp * np_ * c * F * g / RT)
Jm = -Dm * (nm * dc - zm * nm * c * F * g / RT)
sol = sp.solve(sp.Eq(zp * Jp - zm * Jm, 0), g)[0]
g_expected = -(RT / F) * (Dp - Dm) / (zp * Dp + zm * Dm) * dc / c
assert sp.simplify(sol - g_expected) == 0
D = sp.simplify(-(Jp.subs(g, sol) / np_) / dc)
assert sp.simplify(D - Dp * Dm * (zp + zm) / (zp * Dp + zm * Dm)) == 0
assert sp.simplify(Jp.subs(g, sol) / np_ - Jm.subs(g, sol) / nm) == 0      # equal salt flux

# Kohlrausch u = zp*F*Dp/RT, v = zm*F*Dm/RT
sub = {Dp: u * RT / (zp * F), Dm: v * RT / (zm * F)}
pref = sp.simplify(g_expected.subs(sub) / (dc / c))
assert sp.simplify(pref + (RT / F) * (u / zp - v / zm) / (u + v)) == 0
assert sp.simplify(D.subs(sub).subs({zp: 1, zm: 1}) - (RT / F) * 2 * u * v / (u + v)) == 0

# Nernst's printed eqs (9), (11), (19); L = ln(p1/p2)
L, lP1, lP2, lp1, lp2 = sp.symbols("L lP1 lP2 lp1 lp2")
t = (u - v) / (u + v)
assert sp.simplify((-L) + t * L - (2 * v / (u + v)) * (-L)) == 0          # (9): result 2v/(u+v) ln(p2/p1)
assert sp.simplify(L + t * L - (2 * u / (u + v)) * L) == 0                # (11)
eq19 = ((lP1 + lp2 - lP2 - lp1) + t * (lp1 - lp2)) / 2
assert sp.simplify(eq19 - ((lP1 - lP2) / 2 + v / (u + v) * (lp2 - lp1))) == 0

# reversible work, electrodes reversible to the anion: t+ mole of 1:1 salt moved per faraday
assert sp.simplify((u / (u + v)) * 2 - 2 * u / (u + v)) == 0

# general valence: field, salt diffusivity, two-electrolyte integral, salt moved per faraday
Dp, Dm, z, w, c, gc, gpsi = sp.symbols("Dp Dm z w c gc gpsi", positive=True)
np_, nm_ = w, z                                   # nu+ z = nu- w
Jp = -Dp * np_ * (gc + z * c * gpsi)
Jm = -Dm * nm_ * (gc - w * c * gpsi)
sol = sp.solve(z * Jp - w * Jm, gpsi)[0]
assert sp.simplify(sol + (Dp - Dm) / (z * Dp + w * Dm) * gc / c) == 0
assert sp.simplify(Jp.subs(gpsi, sol) / np_ + Dp * Dm * (z + w) / (z * Dp + w * Dm) * gc) == 0
D1, D2, v_, x, C = sp.symbols("D1 D2 v x C", positive=True)
dpsi = -(D1 - D2) / ((D1 - D2) * x + (D2 + v_) * C)          # d psi / d c1, c1 from C to 0
F1 = -sp.log((D1 - D2) * x + (D2 + v_) * C)                   # antiderivative
assert sp.simplify(sp.diff(F1, x) - dpsi) == 0
step = F1.subs(x, 0) - F1.subs(x, C)
assert abs(float((step - sp.log((D1 + v_) / (D2 + v_))).subs({D1: 7, D2: 2, v_: 3, C: 0.4}))) < 1e-12
nup, num = sp.symbols("nup num", positive=True)
tp = sp.Symbol("tp", positive=True)
# per faraday, anion-reversible cell: cations crossing the junction = tp/z mole, salt = tp/(nup z)
E_over = (tp / (nup * z)) * (nup + num)
assert sp.simplify(E_over.subs({tp: u / (u + v), nup: 1, num: 1, z: 1}) - 2 * u / (u + v)) == 0

# Tab. VI against the equal-concentration common-anion junction E = (RT/F) ln((u1+v)/(u2+v))
# (formula is NOT in Nernst 1889; it follows from Planck 1890 / Henderson)
RTF = 8.314462618 * 291.15 / 96485.33212
U = dict(H=272, K=52, Na=32, Li=24)
for a, b, obs in (("H", "K", .0215), ("H", "Na", .0265), ("H", "Li", .0299),
                  ("K", "Na", .0040), ("K", "Li", .0069), ("Na", "Li", .0027)):
    th = RTF * log((U[a] + 54) / (U[b] + 54))
    print(f"Tab VI {a}|{b}: formula {th:.5f} obs {obs:.4f} obs/formula {obs/th:.2f}")

# Planck 1890 p.575 footnote 2: conversion of the HCl rows from 0.086 n to 0.1 n.
# HCl|KCl: small linear extrapolation of the p.166 values at 0.086 n (0.0215 V) and 0.098 n (0.0275 V).
ext = 0.0275 + (0.0275 - 0.0215) / (0.098 - 0.086) * (0.100 - 0.098)
assert abs(ext - 0.0285) < 5e-5
frac = ext / 0.0215                      # HCl|NaCl, HCl|LiCl: raised by the same fraction
print(f"Planck conversion: HCl|KCl {ext:.4f}, factor {frac:.3f}, HCl|NaCl {0.0265*frac:.4f}, HCl|LiCl {0.0299*frac:.4f}")
assert abs(0.0265 * frac - 0.035) < 2e-4 and abs(0.0299 * frac - 0.040) < 5e-4

# Full cell HCl(c) | MCl(0.1), calomel electrodes, if HCl is as dissociated as the salts (Planck 1890, footnote 2):
# E = junction - (RT/F) ln(0.1/c). Junction by the Henderson mixture formula (later knowledge), p.133 mobilities.
def henderson(c1, uM, c2=0.1):
    U1, V1, U2, V2 = 272 * c1, 54 * c1, uM * c2, 54 * c2
    return RTF * ((U1 - V1) - (U2 - V2)) / ((U1 + V1) - (U2 + V2)) * log((U1 + V1) / (U2 + V2))
full = lambda c, uM: henderson(c, uM) - RTF * log(0.1 / c)
for name, uM, c, obs in (("KCl", 52, .086, .0215), ("KCl", 52, .098, .0275),
                         ("NaCl", 32, .086, .0265), ("LiCl", 24, .086, .0299)):
    E = full(c, uM)
    print(f"HCl {c} | {name} 0.1: junction {henderson(c, uM):.4f}, full cell {E:.4f}, obs {obs:.4f}, obs-calc {obs-E:+.4f}")
    assert abs(obs - E) < 0.0025
print("Planck equal-concentration values, factor from 0.086 to 0.1 n (formula): "
      + ", ".join(f"{(henderson(.1, u)) / full(.086, u):.3f}" for u in (52, 32, 24)))

# combined cell p.168: part (3) with the equal-concentration observation 0.0276 (p.166, row 2)
alt = 0.860e-4 * 291 * log(0.103 / 0.0091) + 0.0394 + 0.0276
print(f"combined cell with 0.0276: {alt:.4f} V, {alt/0.118-1:+.1%} against 0.118")

# Tab. II absolute values (not printed by Nernst): 0.860e-4*291*ln10*column III
for name, col, obs in (("KCl,HCl", .688, .0357), ("KCl,HNO3", .719, .0378), ("KCl,HC9", .902, .0469)):
    th = 0.860e-4 * 291 * log(10) * col
    print(f"Tab II {name}: predicted {th:.4f} obs {obs} obs/pred {obs/th:.3f}")
print("PASS")
