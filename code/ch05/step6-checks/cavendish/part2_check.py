# Cavendish 1766 Parts II and III: tables and sums, inputs from page images (IMG).
from fractions import Fraction as F
def row_check(name, each, whole, remaining=None, total=1):
    s=0; ok=True
    for i,(e,w) in enumerate(zip(each,whole)):
        s+=e
        flag = "" if s==w else f"  <-- sum {s} differs from printed {w}"
        if s!=w: ok=False
        print(f"  {name} row{i+1}: cumulative {s} printed {w}{flag}")
    if remaining:
        for i,(w,r) in enumerate(zip(whole,remaining)):
            c = total - w
            print(f"  remaining row{i+1}: {total}-{w} = {c} printed {r}" + ("" if c==r else "  <-- differs"))
    return ok
# p.163 water, fixed air from marble, bulk of air let up = 1 (thousandths)
print("p.163 water");
row_check("water", [322,481,82,145],[322,803,885,1030])
row_check("air", [374,485,48,79],[374,859,907,986],[626,141,93,14],1000)
print("p.164 spirit of wine")
row_check("spirit",[207,146,74,46],[207,353,427,473])
row_check("air",[453,274,103,30],[453,727,830,860],[547,273,170,140],1000)
print("p.179 sugar and water")
row_check("water",[375,143,153,82],[375,518,673,755])
row_check("air",[517,164,164,103],[517,681,845,948],[483,319,154,52],1000)
print("p.179 marble")
row_check("water",[391,143,284,194],[391,534,818,1012])
row_check("air",[473,133,115,80],[473,606,811,891],[527,394,189,109],1000)
print("  if row3 each-time were 205: cumulative", 606+205, "then +80 =", 606+205+80)
print("  summer: sugar 287 -> remitted", 287-52, "(printed 235); marble 194 ->", 194-109, "(printed 85)")
# p.165 Exp VIII
v=100*480
for rho in (800,):
    air=F(v,rho); fixed=air+34
    print("Exp VIII: 100 oz measures=",v,"; common air at 1/800 =",float(air),"gr; fixed =",float(fixed),"; water/fixed =",float(v/fixed),"printed 511; fixed/common =",float(fixed/air),"printed 1 57/100")
# p.167-168 Exp X marble
print("Exp X: 125 1/2 + 1 3/4 =", F(251,2)+F(7,4), "printed 127 1/4 ; 127.25/311.5 =", float(F(509,4)/F(623,2)), "printed 407/1000 ; second exp 408/1000 ; mean 407.5 printed 407 1/2")
print("  excess for 2700 gr measures with fixed 1/511: ", float(2700*(F(1,511)-F(1,800))), "printed 1 3/4 ('about 2700')")
print("  moisture: 1 3/4 - 3/4 =", F(7,4)-F(3,4), "; 1/127.25 =", float(1/F(509,4)), "printed 'about 1/12?' (see text)")
# Exp XI
print("Exp XI: 134/254 =", 134/254, "printed 528/1000; mean (528+538)/2 =", (528+538)/2, "printed 533; mean salt grains (1680+1643)/2 =",(1680+1643)/2, "printed 1661")
print("  885: 1661*0.533 =", 1661*0.533, "printed 885 ; 885/407.5 =", 885/407.5, "printed 217 to 100")
# Exp XIV
print("Exp XIV: 90 + 3 1/2 =", 90+3.5, "printed 93 1/2 ; 93.5/328.25 =", 93.5/328.25, "printed 284/1000 ; 8.5*0.4075 =", 8.5*0.4075, "printed 3 1/2")
print("  pearl ashes vs marble: 0.2855*1558/407.5 =", 0.2855*1558/407.5, "printed 109 to 100")
# Exp XV
print("Exp XV: crystals 0.423*2035/407.5 =", 0.423*2035/407.5, "printed 211 to 100")
# Part III
print("III Exp I: 931*(1-0.228) =", 931*(1-0.228), "printed 715 (931-715)/931 =", (931-715)/931, "; 412/715 =", 412/715, "printed 57/100 ; 412/718.7 =", 412/718.7)
print("III Exp II: 7060/7 =", 7060/7, "printed 1009 ; 384/1009 =", 384/1009, "printed 381/1000")
# Exp IV  sugar air
v=102*480
print("III Exp IV: 102 oz meas =", v, "; air at 1/826:", v/826, "; +29 1/8 =", v/826+29.125, "; water/air =", v/(v/826+29.125), "printed 554")
print("  826 from rule: 800*(29.75/29.5)*(1+12/500) =", 800*(29.75/29.5)*(1+12/500), "(density prop. to barometer, 1/500 per degree; 50 deg 29 3/4 in. -> 62 deg 29 1/2 in.)")
# Exp VI
print("III Exp VI: 6280/1100 =", 6280/1100, "(1 : 4.7 printed 4 7/10 : (6280-1100)/1100 =", (6280-1100)/1100,")")
for tot,common_printed in ((109,301),(297,113),(5500,None)):
    pure=tot*4.7/5.7
    print(f"  {tot} grain measures: pure = {pure:.1f}, common part = {tot-pure:.1f}")
print("  4540/7840 =", 4540/7840, "printed 58/100 ; 4540/800 =", 4540/800, "printed 5 7/10 ; 5500/800 =", 5500/800)
print("  expected gut increase for 4540 inflam + 960 common: 5500/800 - (0.58+960/800) =", 5500/800-(0.58+960/800), "printed 4 3/4 (zinc mix) and 4 1/2 (putrid air)")
# Rey 1630 (Brun's tin), weights in livres and onces, 1 livre = 16 onces (as printed: 2 livres 6 onces -> 2 livres 13 onces, "7 onces d'avantage")
tin0 = 2*16+6; tin1 = 2*16+13
print("Rey: tin", tin0, "onces ->", tin1, "onces; gain", tin1-tin0, "onces; ratio", (tin1-tin0)/tin0)
# iron trial p.155: weight of air = loss - (a - g); density from 412 om per ounce
from fractions import Fraction as F
loss=13; space=1420
corr = space*(F(1,800)-F(1,8973))
print("iron: correction", float(corr), "weight of air", float(loss-corr), "density", float(F(501,2)*412/F(91,8)), "with 11 1/2:", float(F(501,2)*412/F(23,2)))
print("iron: mean of six densities with 8973:", (8410+8300+8910+9030+8973+8918)/6, "with 9073:", (8410+8300+8910+9030+9073+8918)/6)
