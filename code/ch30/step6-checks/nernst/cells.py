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

# Tab. VI against the equal-concentration common-anion junction E = (RT/F) ln((u1+v)/(u2+v))
# (formula is NOT in Nernst 1889; it follows from Planck 1890 / Henderson)
RTF = 8.314462618 * 291.15 / 96485.33212
U = dict(H=272, K=52, Na=32, Li=24)
for a, b, obs in (("H", "K", .0215), ("H", "Na", .0265), ("H", "Li", .0299),
                  ("K", "Na", .0040), ("K", "Li", .0069), ("Na", "Li", .0027)):
    th = RTF * log((U[a] + 54) / (U[b] + 54))
    print(f"Tab VI {a}|{b}: formula {th:.5f} obs {obs:.4f} obs/formula {obs/th:.2f}")

# Tab. II absolute values (not printed by Nernst): 0.860e-4*291*ln10*column III
for name, col, obs in (("KCl,HCl", .688, .0357), ("KCl,HNO3", .719, .0378), ("KCl,HC9", .902, .0469)):
    th = 0.860e-4 * 291 * log(10) * col
    print(f"Tab II {name}: predicted {th:.4f} obs {obs} obs/pred {obs/th:.3f}")
print("PASS")
