"""clement.py: recompute the numbers of Desormes and Clement, Journal de physique, tome 89, Nov. 1819, pp. 331-334 and 344-346 (IA journaldephysiqt89; PDF idx = page + 9).
FLAG where printed and computed differ by more than the last digit printed."""
import math

def chk(name, printed, comp, tol):
    d = float(comp) - float(printed)
    print(('FLAG ' if abs(d) > tol else 'ok   ') + f'{name}: printed {printed}, computed {float(comp):.5f}, diff {d:+.5f}')

V, Pb, d1, d2 = 28.40, 766.5, 13.81, 3.611
P1 = Pb - d1
chk('P inside before = 766.5 - 13.81 = 752.69 (p. 331)', 752.69, P1, 0.005)
v_rest = V * P1 / Pb
chk('volume of the air left, at atmospheric pressure = 27.888 (p. 331)', 27.888, v_rest, 0.0005)
print('   the next line of p. 331 prints 28.4 - 27.880 = 0.52 (27.880, not 27.888): 28.4 - 27.888 = %.3f ; 28.4 - 27.8877 = %.4f' % (28.4 - 27.888, V - v_rest))
P2 = Pb - d2
chk('P inside after = 766.5 - 3.611 = 762.88 (p. 332; computed 762.889)', 762.88, P2, 0.01)
v_after = V * P2 / Pb
chk('volume of the air at atmospheric pressure = 28.26 (p. 332)', 28.26, v_after, 0.005)
v_in = v_after - v_rest
chk('air that entered = 0.377 litre (p. 332)', 0.377, v_in, 0.0005)
T0 = 1 / 0.00375
dT = d2 / P2 * (T0 + 12.5)
chk('excess temperature 1.3212 deg (p. 332), by 3.611/762.889 x (266.67 + 12.5)', 1.3212, dT, 0.0005)
print('   the same with the printed 28.40/0.377 = %.2f (printed 75)' % (V / 0.377))
chk('1.3212 x 75 = 99 deg (p. 332)', 99, 1.3212 * 75, 0.5)
print('   unrounded: 1.3212 x 28.40 / 0.377 = %.2f ; with the computed 0.3785: %.2f' % (1.3212 * V / 0.377, 1.3212 * V / v_in))
print('--- p. 333 ---')
chk('CO2 correction: 77.50 + 77.50/2 = 116.23 (p. 333; the last digit reads 3 or 5)', 116.23, 77.5 + 77.5 / 2, 0.0051)
chk('loss correction: 99 + 99/8 = 110.4 (p. 333)', 110.4, 99 + 99 / 8, 0.05)
print('   mean of 116.25 and 110.4 = %.3f ; mean of 116.25 and 111.375 = %.3f ; printed on p. 334: 113.62 (or 114)' % ((116.25 + 110.4) / 2, (116.25 + 111.375) / 2))
print('   (116.25 + x)/2 = 113.62 needs x = %.2f' % (2 * 113.62 - 116.25))
print('--- p. 344 to 346 ---')
chk('first method: 400 : 1000 :: 112 : x gives x = 280 (p. 344)', 280, 112 * 1000 / 400, 0.5)
chk('280 - 12.5 = 267.5 (p. 344)', 267.5, 280 - 12.5, 0.05)
print('   the memoir uses 112 here, 113.62 or 114 on p. 334 and 114 in the summary on p. 346; 114 x 1000/400 - 12.5 = %.1f ; 113.62 x 1000/400 - 12.5 = %.2f' % (114 * 2.5 - 12.5, 113.62 * 2.5 - 12.5))
chk('second method: 1/0.00375 = 266.66 (p. 345)', 266.66, 1 / 0.00375, 0.01)
print('   101: 102 x 80 / 30.24 = %.2f (printed 269.8); 269.8 - 18 = 251.8 (printed)' % (102 * 80 / 30.24))
print('--- Laplace, 1823, from the same numbers ---')
g = d1 / (d1 - d2)
print('Laplace ratio (P - P\')/(P\'\' - P\') = 13.81/10.199 = %.5f (Laplace prints 1,354)' % g)
gam = 1 + (dT / (T0 + 12.5)) / (v_in / v_after)
print('Cross-check from their own temperature rise: 1 + (dT/T)/(dV/V) = %.4f (Laplace 1.354)' % gam)
print('Footnote p. 334: Poisson 1 deg for a compression of 1/116; whole space 116 deg. Desormes and Clement 99 deg (raw), 110.4 or 111.4, 113.62 or 114 (corrected).')
print('Their own temperature per compression: 1.3212 deg for %.5f = 1/%.1f of the volume -> %.1f deg for the whole (against 116 deg for Poisson as quoted)' % (v_in / V, V / v_in, 1.3212 * V / v_in))
