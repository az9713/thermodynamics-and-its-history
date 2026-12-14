"""Checks of Kronig 1856 (Ann. Phys. 99, pp. 315-322) with SymPy. Prints PASS last. FLAG lines are findings, not failures."""
import sympy as sp
x, y, z, c, m, n, g = sp.symbols("x y z c m n g", positive=True)
# p. 317: one atom moving parallel to x hits the wall yz every time it has run 2x: a = c/(2x)
a = c / (2 * x)
# impulse per impact as printed: m c ; number of atoms moving parallel to x: n/3
P_print = m * c * a * (n / 3)
p_print_unreduced = sp.simplify(P_print / (y * z))
v = sp.symbols("v", positive=True)
p_in_v = sp.simplify(p_print_unreduced.subs(x, v / (y * z)))
print("p from the printed steps (p. 317):", p_in_v)
assert sp.simplify(p_in_v - n * m * c**2 / (6 * v)) == 0
print("the print writes p = n m c^2 / v after leaving out 'den constanten Factor': the left-out factor is", sp.simplify((n * m * c**2 / v) / p_in_v) , "= 6 (as a divisor, 1/6)")
# with the impulse 2 m c of an elastic reflection, same counting:
p_2mc = sp.simplify((2 * m * c * a * (n / 3) / (y * z)).subs(x, v / (y * z)))
print("with impulse 2 m c per impact:", p_2mc)
assert sp.simplify(p_2mc - n * m * c**2 / (3 * v)) == 0
print("FLAG step 5 has p = n m c^2/(3 v) [R]; the print has p = n m c^2 / v (factor left out); the print's steps give n m c^2/(6 v); with 2 m c they give n m c^2/(3 v)")
# p. 318: t = m c^2, p = n t / v
t = sp.symbols("t", positive=True)
assert sp.simplify((n * m * c**2 / v).subs(c, sp.sqrt(t / m)) - n * t / v) == 0
# p. 318: p = P' t / (s v) with P' = n m, m proportional to s: p = (m n t)/(m v)
# p. 319: one atom leaving the earth with vertical component c: top at time c/g, back at 2c/g, impacts per unit time g/(2c)
imp = g / (2 * c)
weight_print = sp.simplify(m * c * imp)
print("weight of one atom as printed, m c (g/2c):", weight_print)
assert sp.simplify(weight_print - m * g / 2) == 0
print("with impulse 2 m c the weight would be", sp.simplify(2 * m * c * imp), "= m g (the true weight of an atom of mass m)")
print("FLAG the print's weight m g/2 uses the impulse m c per impact (the same convention as p. 317)")
# p. 319: horizontal walls at distance z < c^2/(2g): atom reaches the upper wall after time (c - sqrt(c^2-2gz))/g
zz = sp.symbols("zz", positive=True)
tt = (c - sp.sqrt(c**2 - 2 * g * zz)) / g
# check: z = c t - g t^2/2
assert sp.simplify(c * tt - g * tt**2 / 2 - zz) == 0
# speed at the upper wall: c - g t = sqrt(c^2 - 2 g z)
assert sp.simplify(c - g * tt - sp.sqrt(c**2 - 2 * g * zz)) == 0
# time down after the bounce from the top: same time as up (symmetry): period T = 2 (c - sqrt)/g ... the print gives pressures down and up
# the print: pressure down = m c g / (2 (c - sqrt(c^2-2gz))), up = m sqrt(c^2-2gz) g / (2 (c - sqrt(c^2-2gz)))
r = sp.sqrt(c**2 - 2 * g * zz)
down = m * c * g / (2 * (c - r))
up = m * r * g / (2 * (c - r))
assert sp.simplify(down - up - m * g / 2) == 0
print("difference of the two pressures:", sp.simplify(down - up), "(print: mg/2)")
# the period used by the print: 2 t_up where t_up = (c - r)/g ; impacts per unit time on each wall = 1/(2 t_up) = g/(2 (c-r))
assert sp.simplify(1 / (2 * tt) - g / (2 * (c - r))) == 0
# p. 320: n atoms: n m g / 2
print("n atoms:", n * m * g / 2)
# p. 320: oxygen/hydrogen: m_O = 16 m_H, m_H c_H^2 = m_O c_O^2 -> c_H = 4 c_O
mH, cH, cO = sp.symbols("mH cH cO", positive=True)
sol = sp.solve(sp.Eq(mH * cH**2, 16 * mH * cO**2), cH)
print("c_H =", sol)
assert sol == [4 * cO]
# Q = n m c^2 = n t
assert sp.simplify(n * m * c**2 - n * t.subs(t, m * c**2)) == 0
# p. 321: two atoms between walls at distance x: 2 . c/(2x) impacts per unit time
print("p. 321, impacts of the two atoms:", sp.simplify(2 * c / (2 * x)))
print("PASS")
