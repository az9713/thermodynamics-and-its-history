# Chapter 23, S6b task loschmidt: checks of Loschmidt 1865 (Sitzungsber. Wien 52 II 395-413).
# Inputs are the numbers PRINTED on the page images (BSB scan bsb10535933, canvas = page + 36).
# FLAG = printed value differs from the recomputed one by more than the last printed digit.
from fractions import Fraction as F
import math
import sympy as sp

flags = []
def flag(name, printed, mine, unit):
    ok = abs(printed - mine) <= unit
    print(("ok   " if ok else "FLAG ") + f"{name}: printed {printed}, recomputed {mine:.7g}, last digit {unit}")
    if not ok: flags.append(name)

# 1. Algebra of pp. 397-398: 1 = (4/3) N pi l s^2 and eps = N pi s^3/6  =>  s = 8 eps l
N, l, s, eps = sp.symbols("N l s eps", positive=True)
eq_clausius = sp.Eq(1, sp.Rational(4, 3) * N * sp.pi * l * s**2)
N_sol = sp.solve(eq_clausius, N)[0]
eps_expr = sp.simplify(N_sol * sp.pi * s**3 / 6)
print("eps from Clausius's relation =", eps_expr, " => s/(eps*l) =", sp.simplify(s / (eps_expr * l)))
assert sp.simplify(s / (eps_expr * l)) == 8
# p. 397: 1/N = 5 1/3 * pi l s^2 / 4
assert sp.simplify(1 / N_sol - sp.Rational(16, 3) * sp.pi * l * s**2 / 4) == 0
# Maxwell's own relation l = 1/(sqrt2 pi N s^2) gives the factor 6 sqrt 2 (Maxwell 1873)
N_max = 1 / (sp.sqrt(2) * sp.pi * l * s**2)
print("with Maxwell's l = 1/(sqrt2 pi N s^2): s/(eps*l) =", sp.simplify(s / (sp.simplify(N_max * sp.pi * s**3 / 6) * l)))
assert sp.simplify(s / (sp.simplify(N_max * sp.pi * s**3 / 6) * l)) == 6 * sp.sqrt(2)
print("6*sqrt2 =", float(6 * sp.sqrt(2)), "; 6*sqrt2/8 =", float(6 * sp.sqrt(2) / 8), "; 4*sqrt2/3 (ratio of the two N-relations) =", float(4 * sp.sqrt(2) / 3))

# 2. Air: p. 403 and p. 404
eps_air = F(1, 770) / F(3, 2)
print("eps_air exact =", eps_air, "=", float(eps_air))
flag("eps_air = 1/(770*1.5) = 1/1155 printed 0.000866", 0.000866, float(eps_air), 1e-6)
flag("s = 8*0.000866*0.000140 mm (printed 0.000000969)", 0.000000969, 8 * 0.000866 * 0.000140, 1e-9)
print("s with unrounded eps =", float(8 * eps_air * F(14, 100000)), "mm")
flag("1.224 * 1.17 = 1.43 (p. 403)", 1.43, 1.224 * 1.17, 0.01)
# the picture of p. 404: 1 mm^3 of molecules of diameter 1e-6 mm covers 1 m^2 = 1e6 mm^2 as one layer
layer = F(1) / (10**6)          # mm: thickness of the layer if 1 mm^3 spreads over 1e6 mm^2
print("thickness of the layer from 1 mm^3 on 1 m^2 =", float(layer), "mm (= the diameter 1e-6 mm: consistent)")
print("wavelength of red light / 1e-6 mm = 700e-6/1e-6 = 700 (p. 404 'siebenhundertste Theil')")

# 3. Packing ratios p. 399: 1 : 1.17 (closest) and 1 : 1.91 (loosest)
close = math.pi / math.sqrt(18)
cubic = math.pi / 6
flag("loosest packing (cubic) 1 : 1.91", 1.91, 1 / cubic, 0.01)
flag("closest packing 1 : 1.17 (printed) against pi/sqrt18", 1.17, 1 / close, 0.01)
print("closest packing fraction", close, "-> ratio", 1 / close, "; 1/1.17 =", 1 / 1.17, "(no regular packing of equal spheres has this fraction)")

# 4. Epsilon of the liquids against the table pp. 408-413: eps * V_gas = liquid specific volume
V = F(18) / F(81, 100000)   # back-calculated gas volume from water: 18 / 0.00081
print("gas volume implied by water: 18/0.00081 =", float(V))
rows = {"water 0.00081": (0.00081, "18 (0 Punkt)"),
        "N2O 'Stickoxydul' 0.00154": (0.00154, "table: 45.6 at -6 deg; 36.1 boiling"),
        "NO2 'Untersalpetersaeure' 0.00143": (0.00143, "table: 31.7-32.4 (15 deg under boiling)"),
        "NH3 0.00102": (0.00102, "table: 22.4 at 10 deg"),
        "CO2 'Kohlensaeure' 0.00204": (0.00204, "no row in the table pp. 408-413")}
for k, (e, t) in rows.items():
    print(f"   {k}: eps * 22222 = {e * float(V):.2f}   [{t}]")
print("   with the molar gas volume 22414 cm3 (modern, only for comparison): water", 18 / 22414)

# 5. Densities p. 403
d_air_w = 1 / (0.77 / 1.16 + 0.23 / 1.4545)
d_air_v = 1 / ((4 * 28 / 144) / 1.16 + (32 / 144) / 1.4545)
flag("air density 1.224 from N 1.16 and O 1.4545 (by weight 77/23)", 1.224, d_air_w, 0.001)
print("   by volume 4:1 (weights 112:32):", d_air_v)
print("N in NO2 (N=14, O=16):", 14 / 46 * 100, "printed 30.45;  O:", 32 / 46 * 100, "printed 69.15 (the printed pair sums to", 30.45 + 69.15, ")")
print("N in N2O:", 28 / 44 * 100, "printed 65.45; O:", 16 / 44 * 100, "printed 34.15 (sums to", 65.45 + 34.15, ")")
flag("N in N2O 65.45 %", 65.45, 28 / 44 * 100, 0.01)

# 6. Nobert's lines, p. 405
spacing = F(1, 4000)    # mm
ratio = spacing / F(1, 10**6)
print("spacing / diameter =", float(ratio), "(printed: 250mal)")
assert ratio == 250
print("400^3 =", 400**3, "(printed 64 Millionen)")
print("250 molecules * 2^(1/3) =", 250 * 2 ** (1 / 3), "atoms in a line if a diatomic molecule were two touching spheres of half volume (printed: 400): FLAG: not reproduced")
cube = float(spacing) ** 3
print("64e6 atoms in a cube of side 1/4000 mm:", 64e6 / cube, "per mm^3 =", 64e6 / cube * 1e3, "per cm^3;  100e6:", 100e6 / cube, "per mm^3")

# 7. Anzeiger 2 (1865) Nr. XXII pp. 162-164 (12 Oct 1865, leaves 182-184 of archive.org anzeigerderkaise21865kais): the abstract
#    prints eps = 1/1155, a mean path 170 Millionstel-mm, "l = 1.17" (the diameter s), 866 Billionen molecules per mm^3 of air,
#    "Trillion" if condensed. Recompute each with exact fractions. German long scale: Billion = 10^12, Trillion = 10^18.
eps = F(1, 1155)
flag("abstract s = 8*eps*170e-6 mm in Millionstel-mm (printed 1.17)", 1.17, float(8*eps*170), 0.01)
print("   s with l = 140 (the full paper):", float(8*eps*140), "Millionstel-mm (printed 0.969 in the Sitzungsber., 1 in the abstract's rounding)")
N_liq_mm3 = 10**18                    # one molecule per cube of side 1e-6 mm  ("Trillion")
N_air_mm3 = F(N_liq_mm3) * eps         # = 8.658e14
print("10^18/1155 per mm3 =", float(N_air_mm3), "(printed 866 Billionen = 866e12 = 8.66e14)")
flag("866 Billionen per mm3", 866e12, float(N_air_mm3), 2e-3)
print("   per cm3:", float(N_air_mm3)*1000, " (cube cell, s = 1e-6 mm)")
# the same count from the relation 1 = (4/3) N pi l s^2 with the abstract's own numbers and with the full paper's numbers
import math
for lbl, l_mm, s_mm in (("abstract l=170e-6, s=1.17e-6", 170e-6, 1.17e-6), ("full paper l=140e-6, s=0.969e-6", 140e-6, 0.969e-6)):
    N = 3 / (4 * math.pi * l_mm * s_mm**2)
    print(f"   N from 1=(4/3)N pi l s^2, {lbl}: {N:.4g} per mm3 = {N*1000:.4g} per cm3")
Neps = 6 * float(eps) / (math.pi * (1e-6)**3)
print("   N = 6 eps/(pi s^3) with s = 1e-6 mm:", f"{Neps:.4g} per mm3 (sphere cell); the abstract's 8.66e14 uses a cube cell: ratio", Neps / float(N_air_mm3), "= 6/pi =", 6/math.pi)
# Boltzmann 1895 (Populaere Schriften p. 243): "rund gleich 100 Trillionen" per cm3 of nitrogen at 0 C and normal pressure
B = 100 * 10**18
print("Boltzmann 1895: 100 Trillionen (long scale) =", B, "per cm3; against the abstract's per cm3:", B / (float(N_air_mm3)*1000), "; against the full-paper N:", B/(3/(4*math.pi*140e-6*0.969e-6**2)*1000))
print("   (modern value, outside the sources and only for comparison: 2.687e19 per cm3 at 0 C, 1 atm)")
# the cube of side 1/4000 mm (p. 405) as a number per cm3 of condensed matter
print("p. 405: 64e6 atoms in (1/4000 mm)^3 =", 64e6 / (1/4000)**3 * 1000, "per cm3 of condensed matter")
# Maxwell's 1/447000 inch and the 1/16,000,000 m of Clausius against Loschmidt's 0.000062 mm
inch_mm = F(254, 10)
print("1/447000 inch =", float(inch_mm/447000), "mm; 1/16e6 m =", 1e3/16e6, "mm; Loschmidt's 0.000062 mm; Meyer's 0.00014 mm / Maxwell's 1/447000 inch =", 0.00014/float(inch_mm/447000))
flag("0.000062 mm against 1/16 000 000 m (Clausius's rendering)", 0.000062, 1e3/16e6, 1e-2)

print("FLAGS:", flags)
print("PASS")
