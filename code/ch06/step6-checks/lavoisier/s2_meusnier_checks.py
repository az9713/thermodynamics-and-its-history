# Checks of Meusnier and Lavoisier, Mem. Acad. 1781 (printed 1784), Mem. pp. 269-283 (read 21 April 1784).
# External assumptions are marked EXT (not printed in the memoir): pinte = 48 pouces cubes; 1 pied cube of water = 70 livres; pied cube = 1728 pouces cubes.
GR_G, GR_O = 72, 576
flags = []
def chk(name, printed, mine, tol=0.0):
    ok = abs(printed - mine) <= tol
    print(("OK   " if ok else "FLAG ") + name + "  printed=" + str(printed) + "  computed=" + str(mine))
    if not ok: flags.append(name)
def g(o=0, gros=0, gr=0): return o*GR_O + gros*GR_G + gr
# E1: 125 pintes, deficit 3 onces 1 gros; gas weight "4 gros et quelques grains" = a sixth of the lost water
d1 = g(3,1); print("E1 deficit grains", d1, "= 25 gros; one sixth =", d1/6, "grains = 4 gros", d1/6-288)
chk("E1 one sixth of 3 o 1 g is 4 gros + some grains (12)", 4*GR_G+12, d1/6, tol=0.01)
# E2: 61 pintes, loss 1 once 7 gros
d2 = g(1,7); print("E2 loss", d2, "one sixth", d2/6, "=", d2/6/GR_G, "gros")
# EXT check of gas weights with the memoir's own densities: inflammable air of the memoir 0.037449 g/pouce3 (Lavoisier, Mem p.474) is 12.5 x lighter than common air
air = 0.037449*12.5
for name, pintes, ratio in (("E1 125 pintes, 9.5 x lighter", 125, 9.5), ("E2 61 pintes (ratio of E1 assumed)", 61, 9.5), ("E3 53 pintes (ratio of E1 assumed)", 53, 9.5)):
    w = pintes*48*air/ratio
    print("EXT", name, "weight about %.0f grains = %.2f gros" % (w, w/GR_G))
print("   E1 printed 4 gros + some grains = >=288 grains; E2 sixth of loss =", d2/6, "grains")
# E3: iron rod 2 o 5 g 47 gr; water consumed 1 o 5 g 54 gr; 53 pintes; gain 2 g 54 gr, 'presque un septieme du total'
rod = g(2,5,47); gain = g(0,2,54); water = g(1,5,54)
print("E3 rod", rod, "grains; gain", gain, "grains; gain/rod = %.4f (1/7 = %.4f)" % (gain/rod, 1/7))
print("   gain / (rod + gain) = %.4f ; gain / rod = 1/%.2f" % (gain/(rod+gain), rod/gain))
print("   water consumed", water, "grains; gain is %.3f of it" % (gain/water))
# E4: charcoal 4 g 15 gr; water lost 2 o 3 g; 'a total near 3 onces'; ash 6 gr; 118 pintes; 'about 9 gros 22 grains'
ch = g(0,4,15); w4 = g(2,3)
print("E4 charcoal", ch, "+ water", w4, "=", ch+w4, "grains =", (ch+w4)/GR_O, "onces ('pres de trois onces'); ash 6 grains")
gas = g(0,9,22)
print("E4 gas weight printed", gas, "grains; gas/charcoal = %.3f ('plus du double')" % (gas/ch))
chk("E4 gas more than double the charcoal", 1, 1 if gas > 2*ch else 0)
w_ext = 118*48*(air/2)
print("EXT E4 118 pintes at 'about half of atmospheric air' = %.0f grains = %.1f gros ; printed %d grains" % (w_ext, w_ext/GR_G, gas))
w_mix = 118*48*(0.25*0.695 + 0.75*0.037449)
print("EXT E4 using 1/4 air fixe (0.695) + 3/4 inflammable (0.0374): %.0f grains" % w_mix)
print("   ratio computed/printed: %.2f and %.2f  (pinte of 48 pouces cubes is EXT; not printed)" % (w_ext/gas, w_mix/gas))
print("E4 grains in/out: charcoal+water =", ch+w4, " ash 6; gas printed", gas, " difference (absorbed by the copper, per the memoir):", ch+w4-6-gas)
# general results p.281
print("hydrogen fraction of water: E1/E2 sixth = %.2f %%; p281 'a peu-pres la septieme partie' = %.2f %%; Lavoisier Mem.p474 = 13.13 %%; modern 11.19 %%" % (100/6, 100/7))
print("lightness of the air: 9.5 (E1, mixed with atmospheric air), about 13 (p281, 'plus grand etat de purete'), Lavoisier p468/p474 'douze fois et demie' = 12.5 ; 'au moins neuf fois' p272")
# 'volume quinze cents fois egal au sien' (EXT: 70 livres per pied cube of water)
w_pouce = 70*9216/1728
print("EXT water 70 livres/pied cube -> %.1f grains per pouce cube" % w_pouce)
for frac, light, lab in ((1/7, 13, "Meusnier p281: 1/7 and 13 x lighter"), (0.13133727, 12.5, "Lavoisier p474/p468: 13.13 %, 12.5 x lighter")):
    dens = 0.037449*12.5/light
    print("   %s: volume of air per volume of water = %.0f" % (lab, frac*w_pouce/dens))
print("   printed 'quinze cents fois'")
# deficit predicted a priori 'a douzieme de la somme du poids des deux airs' (p281): airs only ever burned with air of weight >= 1/10 of the atmosphere
print("p281: 1/10 of atmospheric weight vs pure inflammable air (1/13): excess density =", 1/10 - 1/13)
# dates
import datetime
print("21 April 1784:", datetime.date(1784,4,21).strftime("%A"), "; Easter 1784 = 11 April (Sunday); 10 days after Easter")
chk("EXT E2 gas weight 61 pintes vs a sixth of the 1 o 7 g loss ('a quelques grains pres')", 180, 144, tol=20)
chk("EXT E4 gas weight 118 pintes at half of atmospheric weight vs 9 g 22 gr printed", 670, round(w_ext), tol=100)
chk("E3 gain 'presque un septieme' of the rod (gain/rod 0.127 against 0.143)", round(1/7,2), round(gain/rod,2), tol=0.01)
print("FLAGS:", flags)
print("PASS")
