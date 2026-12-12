# Recompute Cavendish 1766, Part I (inflammable air). Inputs from the page images (IMG), pages in comments.
from fractions import Fraction as F
OZ = 480  # grains in 1 troy ounce, p.143
def show(label, printed, mine, note=""):
    print(f"{label}: printed={printed}  computed={mine}  {note}")

# p.151: 80 ounce measures of inflammable air weigh 41 grains less than the same bulk of common air.
vol = 80 * OZ                      # grain measures = grains of water in that bulk
for rho in (800, 850):             # density of common air against water assumed (p.151, p.152)
    air = F(vol, rho)              # grains of common air in 80 oz measures
    inf = air - 41
    print(f"rho_air=1/{rho}: common air {float(air):.3f} gr; inflammable {float(inf):.3f} gr;"
          f" water/inflammable = {float(vol/inf):.1f}; common/inflammable = {float(air/inf):.2f}")
# printed: 800 -> 5490 and 'near 7'; 850 -> 9200 and 10 8/10
# p.151 four trials of the bladder: 40 3/4, 40 1/2, 41 1/2, 41 grains ; mean
t = [F(163,4), F(81,2), F(83,2), F(41)]
print("mean of four bladder trials", float(sum(t)/4), "printed medium 41")

# p.153-155: zinc, vitriolic acid, 254 gr zinc, apparatus lost 11 3/4, space 980 gr measures, correction 'about one grain'
loss = F(47,4); corr = 1
w = loss - corr
print("weight of air", w, float(w), "printed 10 3/4")
print("254/w =", float(254/w), "printed 1/23 or 1/24")
yield_ = 254*356
print("254*356 =", yield_, "printed 90427 (difference", 90427-yield_, ")")
for y in (yield_, 90427):
    print(f"water/air using {y}: {float(F(y)/w):.1f} printed 8410 ; /800 = {float(F(y)/w/800):.3f} printed 10 1/2")
# 8410 * 10.75
print("8410*10.75 =", float(8410*w))
# zinc in spirit of salt: 244 gr, loss 10 3/4, space 914, printed weight 9 3/4, density 8910
w2 = F(39,4)
print("244*356/(9 3/4) =", float(F(244*356)/w2), "printed 8910 ; 10 3/4 - 1 =", float(F(43,4)-1))
# iron: 250 1/2 gr, loss 13, space 1420, weight printed 11 3/8, 1/22 of iron, density 8973 ; yield 412 oz measures per oz
w3 = F(91,8)
print("iron: 250.5*412/(11 3/8) =", float(F(501,2)*412/w3), "printed 8973 ; 250.5/w =", float(F(501,2)/w3), "printed 1/22 ; 13-w =", float(13-w3))
# tin: 607 gr, loss 14 3/4, space 873, weight 13 3/4, 1/44, density 8918 ; 202 oz measures per oz
w4 = F(55,4)
print("tin: 607*202/(13 3/4) =", float(F(607*202)/w4), "printed 8918 ; 607/w =", float(607/w4), "printed 1/44 ; 14 3/4 - 13 3/4 =", float(F(59,4)-w4))
# mean of six density numbers, printed 8760 ; /800 printed 'eleven'
ds = [8410, 8300, 8910, 9030, 8973, 8918]
print("mean of 6 =", sum(ds)/6, "printed 8760 ; /800 =", 8760/800)
print("mean of 4 (8410,8300,8910,9030)=", sum(ds[:4])/4)
# 192 ounce measures: weight 10 1/2 (from the former experiments); moisture 1 1/4 ; total 11 3/4 ; 7840 ; 'near 1/9'
v = 192*OZ
print("192 oz measures =", v, "grain measures; /8760 =", v/8760, "printed 10 1/2; /7840 =", v/7840, "printed 11 3/4")
print("1 1/4 /(11 3/4) =", float(F(5,4)/F(47,4)), "printed near 1/9 (1/9 =", 1/9, ")")
# Hawksbee footnote: bottle compressed 1/12000 of its bulk; air 1/800 of water
print("compression 1/12000 / (1/800) =", F(800,12000), "printed 'more than 1/15'; 14/15 ; 15/14*800 =", float(F(15,14)*800), "printed 'more than 857'")
