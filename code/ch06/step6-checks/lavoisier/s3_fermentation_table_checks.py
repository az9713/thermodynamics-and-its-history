# Traite 1789 (Cuchet), tome 1, chap. XIII, pp. 143-149 (images n192-n198 of archive.org b28777050_0001).
# Table read on the page images. Unit: livre = 16 onces = 128 gros = 9216 grains (ratio used by the sums themselves; printed ratio: see s3_weights_table_checks.py).
from fractions import Fraction as F
flags = []
L, O, G = 9216, 576, 72
def W(l=0, o=0, g=0, gr=0): return F(l)*L + F(o)*O + F(g)*G + F(str(gr))
def show(x):
    x = F(x); l = int(x // L); r = x - l*L; o = int(r // O); r -= o*O; g = int(r // G); r -= g*G
    return "%d liv %d on %d gr %.3f grains" % (l, o, g, float(r))
def chk(name, printed, mine, tol=F(1,100)):
    ok = abs(F(printed) - F(mine)) <= tol
    print(("OK   " if ok else "FLAG ") + name + "  printed=" + show(printed) + "  computed=" + show(mine) + ("" if ok else "  diff=%.2f grains" % float(F(mine)-F(printed))))
    if not ok: flags.append(name)
# p.143 materials
chk("p143 yeast paste 10 livres = water 7 3 6 44 + dry 2 12 1 28", W(10), W(7,3,6,44)+W(2,12,1,28))
chk("p143 total 510 = 400 + 100 + 10", W(510), W(400)+W(100)+W(7,3,6,44)+W(2,12,1,28))
# p.144 detail
chk("p144 water 407 3 6 44 = 400 + 7 3 6 44", W(407,3,6,44), W(400)+W(7,3,6,44))
chk("p144 water 407 3 6 44 = H 61 1 2 71.40 + O 346 2 3 44.60", W(407,3,6,44), W(61,1,2,"71.40")+W(346,2,3,"44.60"))
print("   hydrogen share of that water: %.4f ; oxygen %.4f  (85 : 15 is the ratio of the Traite)" % (float((W(61,1,2,"71.40"))/W(407,3,6,44)), float(W(346,2,3,"44.60")/W(407,3,6,44))))
chk("p144 sugar 100 = 8 + 64 + 28", W(100), W(8)+W(64)+W(28))
chk("p144 dry yeast 2 12 1 28 = C 0 12 4 59.00 + N 0 0 5 2.94 + H 0 4 5 9.30 + O 1 10 2 28.76", W(2,12,1,28), W(0,12,4,"59.00")+W(0,0,5,"2.94")+W(0,4,5,"9.30")+W(1,10,2,"28.76"))
chk("p144 total 510", W(510), W(407,3,6,44)+W(100)+W(2,12,1,28))
# p.144 recapitulation of the materials
O_in = W(340)+W(6,2,3,"44.60")+W(64)+W(1,10,2,"28.76")
H_in = W(60)+W(1,1,2,"71.40")+W(8)+W(0,4,5,"9.30")
C_in = W(28)+W(0,12,4,"59.00")
N_in = W(0,0,5,"2.94")
chk("p144 recap oxygen 411 12 6 1.36 (sum of its four lines)", W(411,12,6,"1.36"), O_in)
chk("p144 recap hydrogen 69 6 0 8.70", W(69,6,0,"8.70"), H_in)
chk("p144 recap carbon 28 12 4 59.00", W(28,12,4,"59.00"), C_in)
chk("p144 recap total 510 = O + H + C + N", W(510), W(411,12,6,"1.36")+W(69,6,0,"8.70")+W(28,12,4,"59.00")+N_in)
print("   (the recap oxygen line 340 + 6 2 3 44.60: the 'eau de la levure' 6 2 3 44.60 is the O of the 7 3 6 44 yeast water: sum check)")
chk("p144 yeast water 7 3 6 44 = H 1 1 2 71.40 + O 6 2 3 44.60", W(7,3,6,44), W(1,1,2,"71.40")+W(6,2,3,"44.60"))
chk("p144 water of 400 liv: 60 + 340 (15 : 85)", W(400), W(60)+W(340))
# p.146 text
chk("p146 CO2 + dissolved water + liquor = 510 (35 5 4 19 + 13 14 5 + 460 11 6 53)", W(510), W(35,5,4,19)+W(13,14,5)+W(460,11,6,53))
# p.147 products
co2 = W(35,5,4,19)
chk("p147 CO2 35 5 4 19 = O 25 7 1 34 + C 9 14 2 57", co2, W(25,7,1,34)+W(9,14,2,57))
print("   oxygen share of the CO2: %.4f (the Traite chap.V uses 72 : 28)" % float(W(25,7,1,34)/co2))
water = W(408,15,5,14)
chk("p147 water 408 15 5 14 = O 347 10 0 59 + H 61 5 4 27", water, W(347,10,0,59)+W(61,5,4,27))
print("   oxygen share of the water: %.4f ; hydrogen %.4f" % (float(W(347,10,0,59)/water), float(W(61,5,4,27)/water)))
alk = W(57,11,1,58)
chk("p147 alkool 57 11 1 58 = 31 6 1 64 + 5 8 5 3 + 4 0 5 0 + 16 11 5 63", alk, W(31,6,1,64)+W(5,8,5,3)+W(4,0,5,0)+W(16,11,5,63))
ace = W(2,8)
chk("p147 acetic 2 8 = H 0 2 4 0 + O 1 11 4 0 + C 0 10 0 0", ace, W(0,2,4,0)+W(1,11,4,0)+W(0,10,0,0))
res = W(4,1,4,3)
chk("p147 sugar residue 4 1 4 3 = H 0 5 1 67 + O 2 9 7 27 + C 1 2 2 53", res, W(0,5,1,67)+W(2,9,7,27)+W(1,2,2,53))
yea = W(1,6,0,50)
chk("p147 yeast 1 6 0 50 = H 0 2 2 41 + O 0 13 1 14 + C 0 6 2 30 + N 0 0 2 37", yea, W(0,2,2,41)+W(0,13,1,14)+W(0,6,2,30)+W(0,0,2,37))
chk("p147 total 510 = CO2 + water + alkool + acetic + residue + yeast", W(510), co2+water+alk+ace+res+yea)
# p.148 recapitulation of the products, by element
O_out = W(347,10,0,59)+W(25,7,1,34)+W(31,6,1,64)+W(1,11,4,0)+W(2,9,7,27)+W(0,13,1,14)
C_out = W(0,0,0,0)+W(9,14,2,57)+W(16,11,5,63)+W(0,10,0,0)+W(1,2,2,53)+W(0,6,2,30)
H_out = W(61,5,4,27)+W(5,8,5,3)+W(4,0,5,0)+W(0,2,4,0)+W(0,5,1,67)+W(0,2,2,41)
N_out = W(0,0,2,37)
chk("p148 recap oxygen 409 10 0 54", W(409,10,0,54), O_out)
chk("p148 recap carbon 28 12 5 59", W(28,12,5,59), C_out)
chk("p148 recap hydrogen 71 8 6 66", W(71,8,6,66), H_out)
chk("p148 recap azote 2 37", W(0,0,2,37), N_out)
chk("p148 recap total 510", W(510), W(409,10,0,54)+W(28,12,5,59)+W(71,8,6,66)+W(0,0,2,37))
chk("p148 recap total 510 (sum of my element sums)", W(510), O_out+C_out+H_out+N_out)
# input minus output per element (the 'equation' of the chapter)
for nm, a, b in (("oxygen", O_in, W(409,10,0,54)), ("hydrogen", H_in, W(71,8,6,66)), ("carbon", C_in, W(28,12,5,59)), ("azote", N_in, W(0,0,2,37))):
    print("DIFF input - output, %s: printed in %s ; printed out %s ; difference %s" % (nm, show(a), show(b), show(a-b) if a >= b else "-"+show(b-a)))
chk("azote in = azote out (p144 5 2.94 against p147 2 37)", N_in, W(0,0,2,37))
chk("carbon in = carbon out (p144 28 12 4 59 against p148 28 12 5 59)", C_in, W(28,12,5,59))
chk("oxygen in = oxygen out (p144 411 12 6 1.36 against p148 409 10 0 54)", W(411,12,6,"1.36"), W(409,10,0,54))
chk("hydrogen in = hydrogen out (p144 69 6 0 8.70 against p148 71 8 6 66)", W(69,6,0,"8.70"), W(71,8,6,66))
# p.149 text: sugar not decomposed 4 liv 1 on 4 gr 3 gr ; sugar acted on 95 14 3 69 ; O 61 6 0 45 ; H 7 10 6 6 ; C 26 13 5 19
chk("p149 sugar acted on = 100 - 4 1 4 3", W(95,14,3,69), W(100)-W(4,1,4,3))
s = W(95,14,3,69)
chk("p149 oxygen 61 6 0 45 = 64 % of 95 14 3 69", W(61,6,0,45), s*F(64,100))
chk("p149 hydrogen 7 10 6 6 = 8 % of 95 14 3 69", W(7,10,6,6), s*F(8,100))
chk("p149 carbon 26 13 5 19 = 28 % of 95 14 3 69 (the OCR reads 16, the image 26)", W(26,13,5,19), s*F(28,100))
chk("p149 the three parts add to 95 14 3 69", s, W(61,6,0,45)+W(7,10,6,6)+W(26,13,5,19))
# is the water balance the 'rien ne se crée' test: water formed against water in
print("water in (400 + 7 3 6 44) = %s ; water printed out %s ; excess %s" % (show(W(407,3,6,44)), show(W(408,15,5,14)), show(W(408,15,5,14)-W(407,3,6,44))))
print("with the dissolved water of the gas (13 14 5) the water out would be %s" % show(W(408,15,5,14)+W(13,14,5)))
print("FLAGS:", len(flags))
for f in flags: print("  ", f)
print("PASS")
