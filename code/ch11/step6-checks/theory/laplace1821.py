"""Checks of Laplace 1821-1822 (task theory, chapter 11).
Premises are copied from the page images: Annales de chimie et de physique, tome 18 (1821), p.181-190 and p.273-280;
tome 20 (1822), p.266-268. Each check prints PASS or FLAG. Last line: PASS if no script error."""
import sympy as sp
from fractions import Fraction as F
import math

flags = []
def chk(name, ok):
    print(('PASS ' if ok else 'FLAG ') + name)
    if not ok: flags.append(name)

# ---- A. tome 18 p.273-276 (Eclaircissemens): eq (1) p = k n^2 (c^2 - i c); eq (2) n c (c - i') = q u; with i = i'
k, n, c, i, q, u, p = sp.symbols('k n c i q u p', positive=True)
p1 = k*n**2*(c**2 - i*c)                     # (1) p. 273
eq2_lhs = n*c*(c - i)                        # (2) p. 275 with i' = i
# p = k n * [n c (c-i)] = k n q u   (p. 276 "p = q k . n u")
p3 = sp.simplify(p1 - k*n*eq2_lhs)
chk('A1 (1)+(2) with i=i\' give p = q k n u : p - k n [n c (c-i)] = 0', p3 == 0)
# Mariotte: n proportional to density rho, u fixed => p proportional to n
# second gas: p = q' k n' u. Same p, same u: n'/n = q/q'  (p. 276)
qp, npr = sp.symbols('qp npr', positive=True)
sol = sp.solve(sp.Eq(q*k*n*u, qp*k*npr*u), npr)[0]
chk("A2 n'/n = q/q' (p.276)", sp.simplify(sol/n - q/qp) == 0)
# c = i + c p/(k n^2 c^2)  (p. 276)
chk('A3 c = i + c p/(k n^2 c^2) follows from (1)', sp.simplify((i + c*p1/(k*n**2*c**2)) - c) == 0)
# gas with i -> 0 ratio test: n1^2 c1^2 (1 - i1/c1) = p/k  (p. 276)
n1, c1, i1 = sp.symbols('n1 c1 i1', positive=True)
chk('A4 n,^2 c,^2 (1 - i,/c,) = p/k follows from (1)', sp.simplify(n1**2*c1**2*(1 - i1/c1) - (k*n1**2*(c1**2 - i1*c1))/k) == 0)

# ---- B. tome 18 p.181-190 (extract of the Connaissance des tems for 1824): p = k n^2 c^2 ; n c^2 = q phi(t)
phi = sp.Function('phi')
t, tp = sp.symbols('t tp')
rho, rhop, ic, qq = sp.symbols('rho rhop ic qq', positive=True)
# n c^2 = q phi(t)  => p = k n^2 c^2 = k n q phi(t)   (p.186)
pB = (k*n**2*c**2).subs(c**2, q*phi(t)/n)
chk('B1 p = k n q phi(t)', sp.simplify(pB - k*n*q*phi(t)) == 0)
# with n = N rho (n proportional to density): p = i rho phi(t), i = k q N.  Ratio p'/p at equal t = rho'/rho (Mariotte)
Nn = sp.symbols('Nn', positive=True)
pr = k*q*Nn*rho*phi(t); prp = k*q*Nn*rhop*phi(t)
chk('B2 Mariotte: p\'/p = rho\'/rho at fixed t (p.187)', sp.simplify(prp/pr - rhop/rho) == 0)
# at equal pressure for the same gas: rho/rho' = phi(t')/phi(t)  (p.187)
rr = sp.solve(sp.Eq(k*q*Nn*rho*phi(t), k*q*Nn*rhop*phi(tp)), rho)[0]
chk("B3 Gay-Lussac form: rho/rho' = phi(t')/phi(t) (p.187)", sp.simplify(rr/rhop - phi(tp)/phi(t)) == 0)
# heat in a unit volume = n c = sqrt(p/k) from p = k n^2 c^2 (p.183 in words, p.186 as formula).
# Agent's reading of the theorem of p.185 (words only): a fixed mass of gas, volume V1 at (p,t1), cooled at constant p to V2;
# V2/V1 = phi(t2)/phi(t1) (check B3); heat held = V * sqrt(p/k); heat released = (V1 - V2) sqrt(p/k)  proportional to sqrt(p) for V1 fixed.
V1 = sp.symbols('V1', positive=True)
V2 = V1*phi(tp)/phi(t)
rel = lambda pp: (V1 - V2)*sp.sqrt(pp/k)
chk('B4 (agent reading) heat released = (V1-V2) sqrt(p/k) is proportional to sqrt(p) (p.185 words)', sp.simplify(rel(4*p)/rel(p) - 2) == 0)
chk('B5 n c = sqrt(p/k) from p = k n^2 c^2', sp.simplify((n*c)**2 - p1.subs(i, 0)/k) == 0)
# 'c reciprocal to sqrt(n) at constant t' (p.184):
cB = sp.sqrt(q*phi(t)/n)
chk('B6 c proportional to n^(-1/2) at fixed t (p.184)', sp.simplify(sp.diff(sp.log(cB), n)*n + sp.Rational(1, 2)) == 0)

# ---- C. tome 20 p.266-268: numbers
g = F(980875, 100000)   # 9m,80875 (image p.267 twice; OCR p.266 once reads 80876)
h = F(76, 100)
D = F(1046682, 100)     # 10466,82
newton = math.sqrt(float(g*h*D))
print('C1 Newton v0 =', round(newton, 4), 'printed 279.331')
chk('C1 Newton speed 279,331 (printed)', abs(newton - 279.331) < 0.0006)
newton_876 = math.sqrt(9.80876*0.76*10466.82)
print('   with 9,80876:', round(newton_876, 4))
dil = 0.00375
v16 = newton*math.sqrt(1 + 16*dil)
print('C2 v(16 deg) =', round(v16, 3), 'printed 287,59')
chk('C2 287,59 (printed)', abs(v16 - 287.59) < 0.006)
chk('C3 345,5 -> difference with 340,9: 340.9-287.59 = 53.31 (printed 53,3)', abs((340.9-287.59)-53.3) < 0.06)
ratio = 1.3748
v_eff = 287.59*math.sqrt(ratio)
print('C4 287,59 x sqrt(1,3748) =', round(v_eff, 3), 'printed 337,202')
chk('C4 337,202 (printed)', abs(v_eff - 337.202) < 0.002)
print('   sqrt(1,3748) =', round(math.sqrt(ratio), 6), ' factor on Newton at 16 deg:', round(math.sqrt(ratio), 4))
v_h = 337.202 + 0.574
chk('C5 337,202 + 0,574 = 337,776 (printed)', abs(v_h - 337.776) < 0.0005)
chk('C6 340,9 - 337,776 = 3,1 (printed 3m,1; exact 3.124)', abs((340.9-337.776)-3.1) < 0.03)
print('   relative: 3.124/340.9 =', round(3.124/340.9, 5))
# velocity of Newton times sqrt(1.3748) at 0 deg (agent's number, not printed)
print('   agent: 279,331 x sqrt(1,3748) =', round(279.331*math.sqrt(ratio), 3), '(at 0 deg, not printed in 1822)')
# extremes within 1/136 of mean: the spread implied
print('   1/136 of 1,3748 =', round(1.3748/136, 5), ' -> extremes within', round(1.3748-1.3748/136, 4), 'and', round(1.3748+1.3748/136, 4))
# 1/16 variation over -20..40 deg and 142..2300 mm
print('   1/16 of 1,3748 =', round(1.3748/16, 4))
# conversion 0.00375 -> (1+16*0.00375)
print('   1 + 16 x 0,00375 =', 1+16*dil, ' sqrt =', round(math.sqrt(1+16*dil), 6))

print('FLAGS:', flags if flags else 'none')
print('PASS')
