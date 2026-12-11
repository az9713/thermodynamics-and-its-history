from fractions import Fraction as F
B=F(28)  # pouces, "le poids entier de l'Atmosphere" (p.22,26)
print("Barometer-tube tests (pp.22-25): tube 40 in, immersed 1 in")
for lab,air0,h in [("test 1 (Hubin)",F(25,2),F(14)),("test 2",F(24),F(7))]:
    rest=F(39)-h  # air dilated = 39 - mercury height (tube 40, 1 immersed)
    pred=air0*B/(B-h)
    print(f" {lab}: initial air {air0}, mercury {h}, dilated air from geometry {rest}, predicted {pred}, ratio dilated/initial {rest/air0} vs 28/(28-h) {B/(B-h)}")
print(" test 2 geometry check: printed dilated 32; 24+? tube length implied = 32+7+1 =",32+7+1, "(tube length for test 2 not stated: 'le mesme tuyau' not said)")
print("Bent tube (pp.28-33): short leg air 12 in")
for air,extra in [(8,14),(6,28),(3,84)]:
    print(f" air {air}: load 28+{extra}={28+extra}; 12/air={F(12,air)}; (28+extra)/28={F(28+extra,28)}; equal={F(12,air)==F(28+extra,28)}; mercury in short leg rose {12-air}, long leg level above base = {12-air+extra}")
print("Probleme I (pp.34-37)")
print(" tube 37, immersed 1 -> 36; mercury 4; dilated 32; 28:24::32:x x=",F(32*24,28))
print(" tube 24, immersed 1 -> 23; mercury 7; dilated 16; 28:21::16:x x=",F(16*21,28))
print("Probleme II (pp.37-42): tube 25, immersed 1 -> 24; air 9; (9+A)(15-A)=28A")
import math
A=(-22+math.sqrt(22**2+4*135))/2; print(" A^2+22A-135=0 -> A=",A," mercury 15-A=",15-A, "check (9+5)*10=",14*10,"28*5=",28*5, "check ratio 14/9 vs 28/18:",F(14,9),F(28,18))
print("Probleme III (1717 OCR p.155; 1679 page not opened): tube 10, mercury enters 1 -> air 9; 9:10::28:x x=",F(28*10,9), "= 31 1/9; excess 3 1/9; immersion 4 1/9")
print("Units: 1 pouce = 12 lignes; 28 pouces = 336 lignes (Mariotte p.193 '336 parties ... une ligne de mercure')")
print("Bent tube, 4 pouces air case (p.32): 12/4 =",F(12,4)," (28+56)/28 =",F(84,28))
print("Bottle (pp.47-52, IMG): bottle 123 2/3 lignes, mercury 1 pouce=12 lignes -> air",F(371,3)-12)
air0=F(371,3)-12; air1=air0+F(1,3)
print(" air after NE=1/3 ligne:",air1," ratio air1/air0 =",air1/air0," vs 336/335 =",F(336,335))
print(" column in tube = 1/3 ligne * 1005 =",F(1005,3)," lignes =",divmod(335,12),"(pouces, lignes); support 336*air0/air1 =",336*air0/air1)
