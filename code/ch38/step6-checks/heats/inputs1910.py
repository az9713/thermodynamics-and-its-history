"""Sutherland, Phil. Mag. (6) 20 (1910) 657-660, and Madelung, Phys. Z. 11 (1910) 898-905: printed tables."""
from math import pi, sqrt
# Sutherland p.658: lambda = 973.6 (M/rho)^(1/3) / (l rho)^(1/2), with 1e-6 M l^(1/2) and rho from p.659
S = {'Li':(2.4,7,3.50,19.12),'Na':(3.5,23,3.11,70.69),'K':(4.6,39,2.10,151.0),'Rb':(6.0,85.5,2.485,286.2),
     'Cs':(7.3,133,2.375,440.3),'F':(0.9,19,2.11,294.2),'Cl':(2.1,35.4,1.86,351.6),'Br':(2.7,80,3.08,505.9),'I':(3.6,127,3.53,603.9)}
got = {}
for el,(Ml,M,rho,p) in S.items():
    got[el] = 973.6*(M/rho)**(1/3)/(Ml*1e6/M*sqrt(rho))*1e4
    print('%-2s lambda %.1f um, printed %.1f, ratio %.3f' % (el, got[el], p, got[el]/p))
# Cl and Br do not reproduce from the printed 1e-6*M*l^(1/2): finding, not an assert
for el in S:
    if el not in ('Cl','Br'): assert abs(got[el]/S[el][3]-1) < .01, el
for el, used in (('Cl',354.6),('Br',505.9)):
    print('%s: value used in the sums %.1f needs 1e-6 M l^0.5 = %.2f (printed %.1f)' % (el, used, S[el][0]*got[el]/used, S[el][0]))
assert abs(425.3-70.69-354.6) < .1 and abs(505.6-151.0-354.6) < .1   # sums use 354.6, table prints 351.6
for salt, a, b, pc, pe, pr in [('NaCl','Na','Cl',425.3,51.7,8.23),('KCl','K','Cl',505.6,63.4,7.97),('KBr','K','Br',656.9,82.3,7.98),('KI','K','I',754.9,96.4,7.83)]:
    print('%-4s printed sum %.1f, sum of printed table values %.1f, sum of recomputed %.1f; printed ratio %.2f' % (salt, pc, S[a][3]+S[b][3], got[a]+got[b], pr))
    assert abs(pc/pe-pr) < .006
mean = (8.23+7.97+7.98+7.83)/4
print('mean ratio %.2f' % mean); assert abs(mean-8.0) < .01
# Madelung table p.904: calculated against observed wavelength (um); C fitted to NaCl
for salt, lc, lo in [('NaCl',51.2,51.2),('KCl',61,61.1),('KBr',79.5,82.3),('KI',96.2,97.7),('CaF2',33.3,31.6)]:
    print('Madelung %-4s calc %.1f obs %.1f diff %+.1f %%' % (salt, lc, lo, (lc/lo-1)*100))
print('PASS')
