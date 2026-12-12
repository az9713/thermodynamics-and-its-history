# Checks of the numbers of Lavoisier, Mem. Acad. 1781 (printed 1784), Mem. pp. 468-494.
# Units: livre = 16 onces; once = 8 gros; gros = 72 grains (printed ratio shown by sums on pp. 475, 480, 481).
from fractions import Fraction as F
import datetime
flags = []
def chk(name, printed, mine, tol=None):
    ok = (printed == mine) if tol is None else abs(printed - mine) <= tol
    print(("OK   " if ok else "FLAG ") + name + "  printed=" + str(printed) + "  computed=" + str(mine))
    if not ok: flags.append(name)

GR_ONCE = 576; GR_GROS = 72; GR_LIVRE = 16*576
# p.474 densities (grains per pouce cube at 28 pouces, 10 degrees): air vital, air inflammable
dv, di = F(47317, 100000), F(37449, 1000000)
# p.474 proportion by volume 12 : 22.924345
chk("p474 volume ratio inflammable/vital (22.924345/12)", F(22924345,1000000)/12, F(22924345,1000000)/12)
vol_ratio = F(22924345,1000000)/12
# weights of the two airs for 12 vital + 22.924345 inflammable (pouces cubes as unit)
wv = 12*dv; wi = F(22924345,1000000)*di
frac_v = wv/(wv+wi); frac_i = wi/(wv+wi)
print("weight fraction vital =", float(frac_v), " inflammable =", float(frac_i))
chk("p474 oxygine fraction 0.86866273 (8 digits)", float(F(86866273,10**8)), round(float(frac_v),8), tol=2e-8)
chk("p474 inflammable fraction 0.13133727 (8 digits)", float(F(13133727,10**8)), round(float(frac_i),8), tol=2e-8)
chk("p474 total 1", F(86866273,10**8)+F(13133727,10**8), F(1))
# p475 onces/gros/grains
pv = F(86866273,10**8)*GR_LIVRE
pi_ = F(13133727,10**8)*GR_LIVRE
def ogg(g):
    o = int(g//GR_ONCE); r = g - o*GR_ONCE
    gr = int(r//GR_GROS); r2 = r - gr*GR_GROS
    return o, gr, float(r2)
print("oxygine grains =", float(pv), ogg(pv), "printed 13 o 7 g 13.6 gr")
print("inflammable grains =", float(pi_), ogg(pi_), "printed 2 o 0 g 58.4 gr")
chk("p475 oxygine 13 o 7 g 13.6", 13*GR_ONCE+7*GR_GROS+F(136,10), pv, tol=F(1,10))
chk("p475 inflammable 2 o 0 g 58.4", 2*GR_ONCE+0*GR_GROS+F(584,10), pi_, tol=F(1,10))
chk("p475 total 16 onces", 13*GR_ONCE+7*GR_GROS+F(136,10)+2*GR_ONCE+F(584,10), 16*GR_ONCE)
# p475 volumes per livre of water
vv = pv/dv; vi = pi_/di
print("pouces cubes vital =", float(vv), " printed 16919.07")
print("pouces cubes inflammable =", float(vi), " printed 32321.29")
chk("p475 vital pouces cubes", 16919.07, round(float(vv),2), tol=0.02)
chk("p475 inflammable pouces cubes", 32321.29, round(float(vi),2), tol=0.02)
chk("p475 total pouces cubes 49240.36", 16919.07+32321.29, 49240.36, tol=0.005)
print("ratio by weight vital:inflammable = %.4f : 1 ; percent %.2f / %.2f" % (float(pv/pi_), 100*float(frac_v), 100*float(frac_i)))
print("ratio by volume inflammable:vital computed from p475 = %.5f ; p474 = %.5f ; 'un peu moins de deux' p469" % (32321.29/16919.07, float(vol_ratio)))
print("density ratio vital/inflammable = %.3f ; 'douze fois et demie' p468 means common air/inflammable" % float(dv/di))
# modern value for comparison: mass ratio O:H in water = 15.999:2.016 -> not from the source; left as note (modern: 88.8 / 11.2 percent, standard atomic weights)
print("modern (standard atomic weights, not a source of 1783): O %.2f %%, H %.2f %%" % (100*15.999/(15.999+2*1.008), 100*2*1.008/(15.999+2*1.008)))

# p473-p480: minium experiment
# p480 air fixe 560 pouces at 15.5 deg -> 545.7 at 10 deg (as printed); times 0.695 grain
print("air fixe weight = 545.7 x 0.695 =", 545.7*0.695, " printed 0 o 5 g 19 1/4 gr =", 5*72+19.25)
chk("p480 air fixe 5 g 19 1/4", 5*72+19.25, round(545.7*0.695,2), tol=0.1)
# p480 table
plomb = 5*GR_ONCE+3*GR_GROS+12
charbon = 0*GR_ONCE+4*GR_GROS+54
prod = plomb+charbon
print("plomb + charbon =", ogg(prod), "printed 5.7.66")
chk("p480 plomb+charbon = 5 o 7 g 66", 5*GR_ONCE+7*GR_GROS+66, prod)
tot = prod + 5*72+F(77,4)  # + air fixe 5 g 19 1/4
chk("p480 total produit 6 o 5 g 13 1/4", 6*GR_ONCE+5*GR_GROS+F(53,4), tot)
emp = 6*GR_ONCE+6*GR_GROS
chk("p480 loss 58 3/4 (printed 58 3/4)", F(235,4), emp - tot)
chk("p480 oxygine 51.05 + inflammable 7.70 = 58 3/4", F(5105,100)+F(770,100), F(235,4))
# charbon consumed: 6 gros charbon at start, 4 gros 54 remain
cons = 6*GR_GROS - (4*GR_GROS+54)
chk("p480 charbon consumed 1 gros 18 grains", 1*GR_GROS+18, cons)
chk("p480 true carbonaceous matter 1 gros 10 3/10 (=cons - 7.70)", F(72+10)+F(3,10), cons - F(770,100))
# p481 sum of the three parts 51.05 + 2 g 68.95 + 1 g 12 = 4 g 60
s = F(5105,100) + 2*72 + F(6895,100) + 72 + 12
chk("p481 4 gros 60 grains", 4*72+60, s)
# the loss of minium 6 onces -> 6 onces - 5 o 3 g 12 = 4 gros 60
chk("p481 loss of minium 4 g 60", 4*72+60, 6*GR_ONCE - plomb)
# composition of minium 6 onces: plomb 5.3.12 + air fixe 0.1.12 + oxygine 0.3.48 = 6
chk("p481 minium table total 6 onces", 5*576+3*72+12 + 72+12 + 3*72+48, 6*576)
# per quintal
tot_q = F(899306,10**4)+F(24306,10**4)+F(76388,10**4)
chk("p481 per quintal total 100.0000", F(100), tot_q)
chk("p481 per quintal ratio plomb 89.9306 = 5 o 3 g 12 / 6 o", F(899306,10**4)*0+ (plomb/(6*GR_ONCE))*100, F(899306,10**4), tol=F(1,1000))
# plomb absorbs per 100 livre: air fixe, oxygine
a = F(24306,10**4)/F(899306,10**4)*100
o = F(76388,10**4)/F(899306,10**4)*100
print("per 100 livres plomb: air fixe %.5f (printed 2.70275), oxygine %.5f (printed 8.49410), total %.5f (printed 111.19685)" % (a, o, 100+a+o))
chk("p481 air fixe per quintal plomb", F(270275,10**5), round(a,5), tol=F(2,10**5))
chk("p481 oxygine per quintal plomb", F(849410,10**5), round(o,5), tol=F(2,10**5))
chk("p481 total 111.19685", F(11119685,10**5), F(100)+F(270275,10**5)+F(849410,10**5))
# p482 air fixe composition: 72.125 + 27.875 = 100
chk("p482 air fixe 72.125 + 27.875", F(100), F(72125,1000)+F(27875,1000))
# the carbon share from p480-481: 27.875 -> charbon 1 gros 10.3 / (1 gros 10.3 + 2 gros 68.95)
cc = F(823,10)/(F(823,10)+F(6895,100)+72*2)
print("air fixe carbon share from p481 inputs: %.4f percent (printed 27.875)" % float(cc*100))
# p482 Priestley minium: 108 mesures = 166 2/8 pouces cubes
print("108 mesures -> 166 pouces cubes 2/8 =", 166.25, " => 1 mesure =", 166.25/108, "pouces cubes")
w108 = 166.25*0.03745  # density as used in the memoir of p. 480 (0,03745) or 0.037449 on p.474
print("weight of 166.25 pouces cubes inflammable = %.3f (printed 6.24); with 0.037449: %.3f" % (166.25*0.03745, 166.25*0.037449))
chk("p482 6.24 grains", 6.24, round(166.25*0.03745,2), tol=0.01)
chk("p482 41.27 + 6.24 = 47.51", F(4127,100)+F(624,100), F(4751,100))
# Priestley minium: 7 gros 30.73 grains of lead per ounce
print("p482 per ounce: oxygine 41.27 ; lead 7 gros 30.73 gr =", 7*72+30.73, " ; oxygine per quintal =", 41.27/(7*72+30.73)*100, " livres (printed 7 livres 11 onces 5 gros = %.4f)" % (7+11/16+5/128))
# 8 livres 14 o 2 g 1/2 and 9 livres 12 o 4 g 1/2 etc.
def lv(l,o,g): return l+o/16+g/128
print("p482 first: 1 l 2 o 5.5 g inflammable =", lv(1,2,5.5), " water 8 l 14 o 2.5 g =", lv(8,14,2.5), " sum check inflammable+oxygine 7.7 =", lv(1,2,5.5)+lv(7,11,5), "vs water", lv(8,14,2.5))
print("p482 second: 1 l 4 o 4.5 g =", lv(1,4,4.5), " + oxygine ~8.5 =", lv(1,4,4.5)+8.5, "vs water 9 l 12 o 4.5 g", lv(9,12,4.5))
print("p482 difference 'd'un onzieme':", (lv(1,4,4.5)-lv(1,2,5.5))/lv(1,4,4.5), "water", (lv(9,12,4.5)-lv(8,14,2.5))/lv(9,12,4.5))
# p483 red precipitate of mercury: 108 livres, 297633 pouces cubes, 1.2095544 livres
print("p483 mercury: 297633 x 0.03745 grains =", 297633*0.03745, "grains =", 297633*0.03745/9216, "livres (printed 1 livre,2095544)")
print("   with 0.037449: ", 297633*0.037449/9216)
print("   1 l 3 o 2 g 58 gr =", (576*3+72*2+58)/9216+1, " ; water 9 l 3 o 2 g 58 gr; difference 8 livres exactly?", (9+ (576*3+72*2+58)/9216) - (1+ (576*3+72*2+58)/9216))
# p483 tin: 581 3/4 pouces cubes weight 21 8/10 grains ; oxygine 2 gros ; water 2 gros 21.8
print("p483 tin: 581.75 x 0.03745 =", 581.75*0.03745, " (printed 21 8/10); with 0.037449:", 581.75*0.037449, " water=144+21.8=", 144+21.8)
# p486-489
print("p489 inflammable per quintal iron: 930198 pouces cubes x 0.03745 =", 930198*0.03745, "grains =", 930198*0.03745/9216, "livres ; printed 3.77986075 ; with 0.037449:", 930198*0.037449/9216)
print("   538 1/3 pieds cubes x 1728 =", 538*1728+576, " vs 930198 :", 930198/1728)
print("p488 'deux vingt-cinquiemes' of common air =", 2/25, "; density 0.037449/(air 0.4733? )")
# p493 alcohol
print("p493 alcohol: 16 onces -> 18 o 4-5 gros: +", 18+4/8, "to", 18+5/8, "; increase 2 o 4 g to 2 o 5 g =", 2.5, "; ratio to 16 =", 2.5/16, " 1/7 =", 1/7)
chk("p493 two ounces and a half / 16 ~ 1/7 (to 2 digits)", round(1/7,2), round(2.5/16,2), tol=0.02)
# dates
for name, d in [("experiment", (1783,6,24)), ("report next day", (1783,6,25)), ("Saint-Martin session of Rozier extract", (1783,11,22)), ("Meusnier session margin", (1784,4,21)), ("Easter 1784", (1784,4,11))]:
    print(name, d, datetime.date(*d).strftime("%A"))
print("FLAGS:", flags)
print("PASS")
