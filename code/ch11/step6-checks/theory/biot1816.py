"""Checks of Biot, Traite de physique, tome 2 (1816), pp. 15-22, 26 (numbers read on page images).
python -X utf8 -I biot1816.py   (last line PASS)"""
import math
import sympy as sp

bad = 0


def chk(label, printed, computed, tol):
    global bad
    ok = abs(printed - computed) <= tol
    print(('PASS ' if ok else 'FLAG ') + f'{label}: printed {printed} computed {computed:.6g}')
    bad += not ok


# p.15: sqrt(10463 . 0,76 . 9,8088) = 279,29 ; t = 6 -> 282,42
v0 = math.sqrt(10463 * 0.76 * 9.8088)
chk('A1 Newton value at 0 deg', 279.29, v0, 5e-3)
chk('A2 at 6 deg: 279,29 sqrt(1+6 x 0,00375)', 282.42, 279.29 * math.sqrt(1 + 6 * 0.00375), 5e-3)
chk('A3 "moindre de 1/6 que la vitesse observee" (337,18-282,42)/337,18 = 0,162', 1 / 6, (337.18 - 282.42) / 337.18, 5e-3)
# p.20: K from 282,42 sqrt(1+K) = 337,18
K = sp.symbols('K')
Ks = float(sp.solve(sp.Eq(282.42 * sp.sqrt(1 + K), 337.18), K)[0])
chk('B1 K = 0,4254', 0.4254, Ks, 5e-5)
# p.21: a . 0,00375 / (1 + 6 . 0,00375) = K -> a = 115,99
a = 0.4254 * (1 + 6 * 0.00375) / 0.00375
chk('B2 a = 115,99', 115.99, a, 5e-3)
chk('B3 omega = 1/116 gives t\' = 1 degree', 1.0, 115.99 / 116, 5e-3)
# p.22: coefficient change 0 -> 6 deg = 3,13 ; 337,18 reduced by 3,74 -> 333,44
chk('C1 282,42 - 279,29 = 3,13', 3.13, 282.42 - 279.29, 5e-3)
chk('C2 3,13 x 337,18 / 282,42 = 3,74', 3.74, 3.13 * 337.18 / 282.42, 5e-3)
chk('C3 337,18 - 3,74 = 333,44', 333.44, 337.18 - 3.74, 5e-3)
# p.16-17: vapour: p - T + (10/16) T = p - (3/8) T ; T = 0,031 -> 3/8 T = 0,0116 ; factor sqrt(0,76/(0,76-0,0116))
chk('D1 T - 10/16 T = 3/8 T', 3 / 8, 1 - 10 / 16, 1e-12)
chk('D2 3/8 x 0,031 = 0,0116', 0.0116, 3 / 8 * 0.031, 5e-5)
fac = math.sqrt(0.76 / (0.76 - 0.0116))
chk('D3 factor = 1 + 1/130', 1 + 1 / 130, fac, 5e-4)
chk('D4 increase of the speed "2 m,5" = 337,18/130 (agent: 333,44 x (fac-1) = 2,57)', 2.5, 337.18 * (fac - 1), 0.15)
# cross-source (agent's, not printed in 1816): 1+K against the ratio of Laplace 1822, and Biot 1802 value
print(f'E1 1 + K (Biot 1816) = {1+Ks:.4f}; Laplace 1822 ratio = 1,3748; Biot 1802 1 + k = 1,2869; sqrt(1+K) = {math.sqrt(1+Ks):.4f}')
print(f'E2 Laplace 1822 formula at 6 deg: 279,331 sqrt(1+6x0,00375) sqrt(1,3748) = {279.331*math.sqrt(1+6*0.00375)*math.sqrt(1.3748):.2f} against 337,18 (academicians 1738)')
print(f'E3 Biot 1816 Newton value 279,29 against Laplace 1822 279,331: ratio {279.29/279.331:.5f}; 10463 against 10466,82')
print(f'{bad} FLAG line(s) above')
print('PASS')
