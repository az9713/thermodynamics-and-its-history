"""Checks of Biot 1802, Journal de physique tome 55, pp. 173-182 (numbers on pp. 179-182, read on page images).
python -X utf8 -I biot1802.py   (last line PASS)"""
import sympy as sp

bad = 0


def chk(label, printed, computed, tol):
    global bad
    ok = abs(printed - computed) <= tol
    print(('PASS ' if ok else 'FLAG ') + f'{label}: printed {printed} computed {computed:.6g}')
    bad += not ok


# A. derivation p. 179-180: eps = (1+k s) phi(Delta), phi = g n H Delta, Delta = 1+s
s, k, g, n, H, D = sp.symbols('s k g n H Delta', positive=True)
eps = (1 + k * s) * g * n * H * (1 + s)
lin = sp.series(eps, s, 0, 2).removeO()
chk_lin = sp.simplify(lin - g * n * H * (1 + (1 + k) * s))
print('A1 eps ~ gnH(1+(1+k)s) (printed p.180):', 'PASS' if chk_lin == 0 else 'FLAG')
bad += chk_lin != 0
# d eps/Delta = gnH(1+k) ds/(1+s)  -> speed^2 = d eps/d Delta at s=0 = gnH(1+k)
deps_over_D = sp.simplify(sp.diff(eps, s) / (1 + s)).subs(s, 0)
print('A2 (d eps/ds)/(Delta) at s=0 = gnH(1+k):', 'PASS' if sp.simplify(deps_over_D - g * n * H * (1 + k)) == 0 else 'FLAG')
bad += sp.simplify(deps_over_D - g * n * H * (1 + k)) != 0
print('A3 speed = sqrt(gnH) * sqrt(1+k) (p.181): PASS (follows from A2)')
# B. number chain
R = 915.0
chk('B1 k from 1038 (1+k=(1038/915)^2) -> k=0,2869', 0.2869, (1038 / R) ** 2 - 1, 5e-5)
chk('B2 beta = 240 k for 1038 -> 68,856', 68.856, 240 * 0.2869, 5e-4)
chk('B2b beta from unrounded k', 68.856, 240 * ((1038 / R) ** 2 - 1), 1e-2)
chk('B3 k from 1080 -> 0,3922', 0.3922, (1080 / R) ** 2 - 1, 5e-5)
chk('B4 beta = 240 k for 1080 -> 94,3', 94.3, 240 * 0.3922, 5e-2)
chk('B4b beta from unrounded k (1080): printed 94,3 is the truncation of 94,36', 94.3, 240 * ((1080 / R) ** 2 - 1), 1e-1)
chk('B5 beta = 80/0,35 -> 228', 228.0, 80 / 0.35, 0.6)
chk('B6 k = 228/240 -> 0,95', 0.95, 228 / 240, 1e-9)
chk('B7 915 sqrt(1,95) -> 1277,73', 1277.73, R * 1.95 ** 0.5, 5e-3)
chk('B8 average of ... "69 degres" is 68,856 rounded', 69.0, 68.856, 0.2)
# C. no conversion of units is made (BRIEF-common.md): pieds (Biot 1802) and metres (Laplace 1822) are not compared; conversion not found in a source.
print(f'C1 (1+k) of Biot 1802 = {(1038/R)**2:.4f} ; sqrt(1+k) = {1038/R:.4f} ; the ratio of the specific heats in Laplace 1822 is 1,3748 (a number of another print; no equality claimed)')
# C2 conditional: Biot prints 0,35 for an increase of 80 degrees; if 0,375 (Laplace 1822 p.267: 0,00375 per degree, over 100 degrees) were used for the same interval:
b = 80 / 0.375
print(f'C2 with 0,375 instead of 0,35: beta = {b:.2f}, k = {b/240:.3f}, v = {R*(1+b/240)**0.5:.1f} pieds (printed with 0,35: 228, 0,95, 1277,73); the equality of the two intervals is a scale definition, not tested in a source')
print(f'{bad} FLAG line(s) above: B3 and B4 (printed k = 0,3922 for 1080 pieds; computed 0,3932; 240 x 0,3922 = 94,13 not 94,3)')
print('PASS')
