# Checks of Monge, "Memoire sur le resultat de l'inflammation du Gaz inflammable & de l'Air dephlogistique, dans des vaisseaux clos"
# Mem. Acad. Sci. 1783 (printed 1786), pp. 78 to 88. Numbers read on the images of pp. 79, 81, 83, 84, 85 (archive.org histoiredelacad83hist, image n = page + 143).
# Units: Paris livre = 9216 grains, once = 576, gros = 72. FLAG = printed value differs from computed value.
from fractions import Fraction as F
flags = []
def flag(m): flags.append(m); print('FLAG', m)
def chk(name, printed, comp, tol):
    ok = abs(float(printed) - float(comp)) <= tol
    print('ok  ' if ok else 'DIFF', name, 'printed', round(float(printed), 4), 'computed', round(float(comp), 4))
    if not ok: flag(f'{name}: printed {float(printed):.4f} computed {float(comp):.4f}')
def og(o, g, gr): return 576*F(o) + 72*F(g) + F(gr)   # onces, gros, grains -> grains

# p.80-81: weights of 12 pintes + fraction of gas (barometer 27 p 5 l, 15 deg Reaumur)
vol = {'dephlog': 12 + F(27, 48), 'atm': 12 + F(38, 48), 'inflam': 12 + F(41, 48)}
wt = {'dephlog': 4*72 + 13, 'atm': 3*72 + F('56.5'), 'inflam': 39 + F(1, 64)}
pinte = {k: F(wt[k]) / vol[k] for k in vol}
print('weight of the pinte (grains):', {k: round(float(v), 4) for k, v in pinte.items()})
chk('pinte dephlog 23 193/201', 23 + F(193, 201), pinte['dephlog'], 0.001)
chk('pinte atm 21 93/307', 21 + F(93, 307), pinte['atm'], 0.001)
chk('pinte inflam 3 87/2468', 3 + F(87, 2468), pinte['inflam'], 0.001)
# rain water at 12 deg: 69 livres 6 onces 0 gros 39 grains per pied cube; 35,865 pintes per pied cube
water_pied = 69*9216 + og(6, 0, 39)
pintes_per_pied = F('35.865')
print('water pied cube grains', float(water_pied), ' per pouce cube', float(water_pied/1728))
chk('pinte of rain water = 1 livre 14 on. 7 gros 44 gr', 9216 + og(14, 7, 44), water_pied/pintes_per_pied, 1)
print('volume of Monge pinte in pouces cubes = 1728/35.865 =', float(F(1728)/pintes_per_pied))
# table p.81, pied cube
chk('pied cube dephlog 1.3.67,36', og(1, 3, F('67.36')), pinte['dephlog']*pintes_per_pied, 0.1)
chk('pied cube atm 1.2.44,03', og(1, 2, F('44.03')), pinte['atm']*pintes_per_pied, 0.1)
chk('pied cube inflam 0.1.36,86', og(0, 1, F('36.86')), pinte['inflam']*pintes_per_pied, 0.1)
# p.83: 372 explosions; consumed 145 pintes 91/144 inflammable and 74 pintes 9/16 dephlogisticated
vi, vd = 145 + F(91, 144), 74 + F(9, 16)
wi, wd = vi*pinte['inflam'], vd*pinte['dephlog']
chk('weight of inflammable air 0.6.10,03', og(0, 6, F('10.03')), wi, 0.1)
chk('weight of dephlog air 3.0.58,53', og(3, 0, F('58.53')), wd, 0.1)
chk('total 3.6.68,56', og(3, 6, F('68.56')), wi + wd, 0.1)
print('printed parts add:', float(og(0, 6, F('10.03')) + og(3, 0, F('58.53'))), ' vs printed total', float(og(3, 6, F('68.56'))))
print('volume ratio inflammable : dephlogisticated =', float(vi/vd))
# p.84: barometer correction 27 p 5 l -> 26 p 11 l
corr = (wi + wd) * F(26*12 + 11, 27*12 + 5)
chk('corrected total 3.6.27,56', og(3, 6, F('27.56')), corr, 0.1)
# p.85: liquor, remaining air, total, shortfall
liq, rest = og(3, 2, F('45.1')), og(0, 2, F('27.91'))
chk('liquor + remaining air = 3.5.1,01', og(3, 5, F('1.01')), liq + rest, 0.01)
short = og(3, 6, F('27.56')) - og(3, 5, F('1.01'))
chk('shortfall 1 gros 26,55', og(0, 1, F('26.55')), short, 0.01)
print('shortfall in grains', float(short), ' share of the corrected gas weight', float(short/og(3, 6, F('27.56'))))
print('liquor / corrected gas weight', float(liq/og(3, 6, F('27.56'))))
# what the numbers imply
print('hydrogen share of the (uncorrected) gas weight', float(wi/(wi+wd)))
dens_air, dens_h = pinte['atm'], pinte['inflam']
print('air / inflammable air (Monge) =', float(dens_air/dens_h), '; Traite table 12.9994; Cavendish 1766 bladder method "near 7", zinc method 10 1/2')
print('dephlog / air (Monge) =', float(pinte['dephlog']/pinte['atm']), '; Traite 0.50694/0.46005 =', 0.50694/0.46005)
print('inflammable air pied cube Monge', float(pinte['inflam']*pintes_per_pied), 'grains; Traite 61.15 grains; ratio', float(pinte['inflam']*pintes_per_pied)/(0.03539*1728))
print('PASS')
