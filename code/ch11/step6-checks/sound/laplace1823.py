"""laplace1823.py: check Laplace, Mecanique celeste tome V, livre XII, chap. III, no. 7 (Google scan bub_gb_QjEVAAAAQAAJ, pp. 119-128).
Part A: SymPy check of the chain of the theorem (pp. 120-123).
Part B: recompute the printed numbers (pp. 121, 124-127). FLAG where printed and computed differ by more than the last digit printed."""
import math
import sympy as sp

# ---------- Part A: the chain of the theorem ----------
rho, c, k, P, u, mu = sp.symbols('rho c k P u mu', positive=True)
th = sp.Symbol('theta')
V = sp.Function('V')                       # c + i = V(P, rho) at constant u (p. 122)
Pq, rq = sp.symbols('Pq rq', positive=True)
VP, Vr = sp.symbols('V_P V_rho')           # partial derivatives of V, treated as symbols

# p. 122: dV = 0  ->  (dP/P) P V_P + (d rho/rho) rho V_rho = 0
dP_over_P = sp.Symbol('dP_over_P'); dr_over_r = sp.Symbol('dr_over_r')
sol = sp.solve(sp.Eq(dP_over_P * P * VP + dr_over_r * rho * Vr, 0), dP_over_P)[0]
print('dP/P =', sol)
# P = k rho^2 c^2 -> dP/P = 2 d(rho c)/(rho c); definition d(rho c)/(rho c) = (1-theta) d rho/rho
dP_over_P_def = 2 * (1 - th) * dr_over_r
theta_sol = sp.solve(sp.Eq(dP_over_P_def, sol), th)[0]
print('1 - theta =', sp.simplify(1 - theta_sol))
chk1 = sp.simplify((1 - theta_sol) - (-sp.Rational(1, 2) * rho * Vr / (P * VP)))
print('p. 122  1-theta = -(1/2) rho V_rho / (P V_P) :', 'PASS' if chk1 == 0 else 'FAIL ' + str(chk1))
assert chk1 == 0

# p. 123: heat at constant P for 1 degree = -mu rho V_rho ; at constant volume = mu P V_P ; ratio
gamma = (-mu * rho * Vr) / (mu * P * VP)
chk2 = sp.simplify(gamma - 2 * (1 - theta_sol))
print('p. 123  ratio of the two heats = 2 (1-theta) :', 'PASS' if chk2 == 0 else 'FAIL ' + str(chk2))
assert chk2 == 0

# p. 121: speed^2 = 4 h eps (1-theta) ; Newton speed^2 = 2 h eps ; so (v / v_N)^2 = 2 (1-theta) = gamma
h, eps = sp.symbols('h epsilon', positive=True)
chk3 = sp.simplify(sp.sqrt(4 * h * eps * (1 - theta_sol)) ** 2 / sp.sqrt(2 * h * eps) ** 2 - gamma)
print('p. 121/123 (v/v_Newton)^2 = ratio of the two heats :', 'PASS' if chk3 == 0 else 'FAIL ' + str(chk3))
assert chk3 == 0

# p. 120: from the equation (ddz/dt^2) = (2P/rho0) (1-theta) (ddz/dX^2) the speed is sqrt(2P/rho0 (1-theta)); P/rho0 = h eps ... printed sqrt(4 h eps (1-theta))
print('theta = 0 (i = 0) gives speed sqrt(4 h eps) = sqrt(2) x Newton:', float(sp.sqrt(2)))

# ---------- Part B: the numbers ----------
def chk(name, printed, comp, tol):
    d = float(comp) - float(printed)
    print(('FLAG ' if abs(d) > tol else 'ok   ') + f'{name}: printed {printed}, computed {float(comp):.5f}, diff {d:+.5f}')

print('--- p. 121 ---')
newton75 = 283.4
chk('theta=0: sqrt(2) x 283.4 = 400.4', 400.4, math.sqrt(2) * newton75, 0.05)
print('   400.4 / sqrt(2) = %.3f (the Newton value that gives 400.4)' % (400.4 / math.sqrt(2)))
print('   Newton 283.4 at 7.5 deg against observed 337.2 : ratio %.4f, squared %.4f' % (337.2 / newton75, (337.2 / newton75) ** 2))
print('   Newton 282.42 (1816, 6 deg) scaled to 7.5 deg by sqrt((T0+7.5)/(T0+6)), T0 = 1/0.00375 = 266.67: %.2f (printed 283.4)'
      % (282.42 * math.sqrt((1 / 0.00375 + 7.5) / (1 / 0.00375 + 6))))

print('--- p. 124 to 125: Clement and Desormes ---')
Pb = 766.5          # barometer outside, mm (p. 123)
d1 = 13.81          # P - P' (mm) (p. 124)
d2 = 3.611          # P - P'' (mm)
Pp = Pb - d1
chk('P prime = 766.5 - 13.81 = 752.69 (p. 125)', 752.69, Pp, 0.005)
chk('P" - P\' = 13.81 - 3.611 = 10.199 (p. 125)', 10.199, d1 - d2, 0.0005)
g1 = d1 / (d1 - d2)
chk('ratio 13.81 / 10.199 = 1.354 (p. 125)', 1.354, g1, 0.0005)
print('   unrounded ratio = %.5f' % g1)
v1 = 286.1 * math.sqrt(1.354)
chk('speed 286.1 x sqrt(1.354) = 332.9 (p. 125)', 332.9, v1, 0.05)
chk('speed with unrounded ratio', 332.9, 286.1 * math.sqrt(g1), 0.05)
chk('observed 337.2 + 3.2 = 340.4 at 12.5 deg', 340.4, 337.2 + 3.2, 0.005)
chk('3.2 = 337.2 x (286.1/283.4 - 1): Laplace scaled the observed speed by the same factor as the Newton value', 3.2, 337.2 * (286.1 / 283.4 - 1), 0.05)
print('   temperature coefficient implied: 3.2 m over 5 degrees = %.2f m per degree' % (3.2 / 5))
chk('340.4 - 332.9 = 7.5 ("ne surpasse que de 7,5")', 7.5, 340.4 - 332.9, 0.05)

print('--- p. 125 to 126: Gay-Lussac and Welter ---')
P0 = 757.0
a = 16.3644
b = 4.4409
g2 = a / (a - b)
chk('ratio 16.3644 / (16.3644 - 4.4409) = 1.37244 (p. 126; computed 1.372449, last printed digit 1e-5)', 1.37244, g2, 0.000011)
chk('first-experiment ratio, printed again on p. 126: 1.354', 1.354, g1, 0.0005)
print('   the two ratios differ by %.5f = %.2f per cent' % (g2 - g1, (g2 - g1) / g1 * 100))
v2 = 286.1 * math.sqrt(g2)
chk('speed 286.1 x sqrt(1.37244) = 335.2 (p. 126)', 335.2, v2, 0.05)
print('   (286.1 is the Newton value printed for 12.5 deg; the experiment was at 13 deg; no correction printed)')
imp = (340.4 - 332.9) - (340.4 - 335.2)
chk('"elle rapproche la theorie de 2,3" = (340.4-332.9)-(340.4-335.2)', 2.3, imp, 0.05)
print('   reading: the theory moves 2.3 m nearer the observation (7.5 -> 5.2), not "to within 2.3 m"; 340.4 - 335.2 = %.1f m' % (340.4 - 335.2))

print('--- p. 126 to 127: the repeat of the 1738 experiment (Bureau des Longitudes) ---')
chk('337.144 + 0.571 = 337.715 (p. 127)', 337.715, 337.144 + 0.571, 0.0005)
chk('340.889 - 337.715 = 3.174 (p. 127)', 3.174, 340.889 - 337.715, 0.0005)
print('   337.144 / sqrt(1.3748) = %.3f : Newton base implied at 15.9 deg' % (337.144 / math.sqrt(1.3748)))
print('   286.1 scaled from 12.5 to 15.9 deg by sqrt(T ratio), T0 = 266.67: %.3f' % (286.1 * math.sqrt((1 / 0.00375 + 15.9) / (1 / 0.00375 + 12.5))))
print('   NOTE: the brief gives 335.144; the print (image of p. 126, line 2 under "pour le rapport") reads 337,144; the Google OCR reads 337,144; the EPFL OCR reads 335,144 (an OCR error in that scan). 335.144 + 0.571 = %.3f, not the printed 337.715.' % (335.144 + 0.571))

print('--- internal consistency of the 1823 text (IMG): p. 97 against p. 127 ---')
print('   p. 97: -10 to 40 deg, two atmospheres to one twentieth of an atmosphere (= %.0f mm). p. 127: -20 to 40 deg, 144 mm to 1460 mm (= %.2f to %.2f atm). FLAG: lower limits differ (-10 vs -20 deg; 38 mm vs 144 mm = 1/%.1f atm).' % (760 / 20, 144 / 760, 1460 / 760, 760 / 144))
print('   p. 97 ratio 1,3750; p. 126 and p. 127 ratio 1,3748 (diff 0.0002). p. 97 "ne differe que de trois metres"; p. 127 gives 3.174 m (ok).')
print('--- gaps in per cent ---')
print('   Newton 283.4 against observed 337.2: %.1f per cent below the observed value (one sixth = %.1f per cent); observed is %.1f per cent above Newton' % ((337.2 - 283.4) / 337.2 * 100, 100 / 6, (337.2 / 283.4 - 1) * 100))
print('   C&D: %.2f per cent; GL&W: %.2f per cent; Bureau 1822 repeat: %.2f per cent (of the observed value)' % (7.5 / 340.4 * 100, 5.2 / 340.4 * 100, 3.174 / 340.889 * 100))
print('--- p. 128 to 129: La Roche and Berard ---')
print('   printed: P\' = 1000 mm? (OCR unclear), P = 740.5; ratios 1.3137 and 1.2665; Laplace formula with 1.3748 gives 1.249 (OCR "1,2491"); EPFL OCR "1,240": not checked by image')
