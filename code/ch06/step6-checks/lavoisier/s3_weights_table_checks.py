# Checks of the Traite (1789) water chapter (Vol.1 pp.87-100) and the tables (Vol.2 pp.147-165 of the Tables, 250, 263).
# Units: Paris livre poids de marc = 16 onces = 128 gros = 9216 grains. FLAG = printed value differs from computed value.
from fractions import Fraction as F
flags = []
def flag(msg): flags.append(msg); print('FLAG', msg)
def chk(name, printed, comp, tol=0):
    ok = abs(F(printed) - F(comp)) <= F(tol)
    print(('ok  ' if ok else 'DIFF'), name, 'printed', float(F(printed)), 'computed', round(float(F(comp)), 5))
    if not ok: flag(f'{name}: printed {float(F(printed))} computed {float(F(comp)):.5f}')

# Table II (Vol.2 Tables N. II): 0,1 livre = 1 once 4 gros 57,60 grains; so 576 gr/once and 72 gr/gros are implied
chk('0.1 livre in grains = 1*576+4*72+57.6', F(921.6).limit_denominator(10), 576 + 4*72 + F('57.6'))
chk('0.1 livre = 9216/10 grains', F('921.6'), F(9216, 10))
# decimal division (Vol.2 p.9): 2 on 5 gros 3 gr + ... 63 gr = 0,0068359 livre
chk('63 grains in livres (p.9 col. printed 0,0068359)', F('0.0068359'), F(63, 9216), F('0.0000001'))
chk('5 gros in livres (printed 0,0546875 for 7 gros)', F('0.0546875'), F(7, 128))
# Table VIII fluids (Vol.2 p.263): distilled water 70 livres per pied cube, pouce cube 0 on 5 gros 13 1/3 gr
pouce_gr = F(70*9216, 1728)
chk('pouce cube of water in grains (printed 5 gros 13 1/3 = 373.333)', 5*72 + F(40, 3), pouce_gr)
# Table N.VII gases, grains per pouce cube (Vol.2 p.250)
air, azote, oxy, hyd, co2 = F('0.46005'), F('0.44444'), F('0.50694'), F('0.03539'), F('0.68985')
chk('air/hydrogen (text: "13 fois plus leger")', 13, air/hyd, F('0.1'))
print('oxygen/hydrogen weight per volume', float(oxy/hyd))
print('water per pouce cube / hydrogen per pouce cube', float(pouce_gr/hyd), ' / air', float(pouce_gr/air))
# Experiment 2 (pp.90-91): charcoal 28 gr; CO2 144 pouces = 100 gr; H 380 pouces = 13 7/10 gr; water lost 85 7/10
chk('gas total 100 + 13.7 = 113.7 (p.90 "113 grains 7/10")', F('113.7'), 100 + F('13.7'))
chk('85.7 + 28 = 100 + 13.7', F('85.7')+28, 100 + F('13.7'))
chk('100 - 28 = 72 grains oxygen', 72, 100-28)
chk('72 + 13.7 = 85.7', F('85.7'), 72 + F('13.7'))
chk('CO2 144 pouces x 0,68985 = 100 gr', 100, 144*co2, 1)
chk('H 380 pouces x 0,03539 = 13.7 gr', F('13.7'), 380*hyd, F('0.5'))
print('implied H density from exp.2', float(F('13.7')/380), 'table', float(hyd))
# Experiment 3 (p.93): iron 274 gr gains 85; water loss 100; H 15 gr = 416 pouces
chk('exp.3 water lost 100 = 85 + 15', 100, 85+15)
chk('H 416 pouces x 0,03539 = 15 gr', 15, 416*hyd, F('0.5'))
print('implied H density from exp.3', float(F(15, 416)))
print('iron + gain =', 274+85, 'grains')
# Experiment 4 (pp.96-100): 85 : 15 parts in weight for 100 parts of water; "deux-centieme pres"
print('weight ratio O:H', 85/15, ' hydrogen share', 15/100)
vol_h_over_vol_o = (F(15)/hyd)/(F(85)/oxy)
print('volume ratio H:O implied by 85:15 and table densities', float(vol_h_over_vol_o))
print('two-hundredth of 100 parts =', 100/200, 'part')
# alcohol (p.101): 16 onces burn to 17-18 onces of water
print('alcohol 16 onces -> 17 to 18 onces water: ratio', 17/16, 'to', 18/16)
# Meusnier (Mem. 1781 p.): 13 times lighter; and Traite 13
print('PASS')
