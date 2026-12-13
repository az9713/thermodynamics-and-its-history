# Memoir 5 (pp. 271-328): interpolation formula delta_T = b T + c T^2, table p. 328 (IMG leaf 364), Dulong-Petit p. 272-273 (IMG leaves 308, 309).
import math
from fractions import Fraction as F
# 1. constants from the two points printed on p. 326 (IMG leaf 362)
d150,d300=F('0.027419'),F('0.055973')
c=(d300-2*d150)/(90000-2*22500); b=(d150-22500*c)/150
print('c =',float(c),' b =',float(b))
print('printed logs: log a = 4bar.2528690 -> %.6e ; log b = 8bar.4019441 -> %.6e'%(10**(0.2528690-4),10**(0.4019441-8)))
print('log10(b) =',math.log10(float(b))-0,' => characteristic/mantissa',math.log10(float(b)),'; log10(c) =',math.log10(float(c)))
print('NOTE A20: the formula is written dT = bT + cT^2 but the logarithms are called "Log a" and "Log b" (they are those of b and c)')
B=10**(0.2528690-4); C=10**(0.4019441-8)
# 2. table p. 328, rows read on the image
dl=[0,0.001792,0.003590,0.005393,0.007201,0.009013,0.010831,0.012655,0.014482,0.016315,0.018153,0.019996,0.021844,0.023697,0.025555,0.027419,0.029287,0.031160,0.033039,0.034922,0.036811,0.038704,0.040603,0.042506,0.044415,0.046329,0.048247,0.050171,0.052100,0.054034,0.055973,0.057917,0.059866,0.061820,0.063778,0.065743]
worst=0
for i,d in enumerate(dl):
    T=10*i; f=B*T+C*T*T; worst=max(worst,abs(f-d))
    if abs(f-d)>6e-7: print('  row',T,'printed',d,'formula',round(f,6),'diff',round(f-d,7))
print('max |formula - printed delta_T| over 36 rows (with the printed logs):',worst)
print('real coefficient column: b + 2cT at T=0:',B,' (printed 0.00017905) ; at 350:',B+2*C*350,'(printed 0.00019666) ; at 100:',B+2*C*100,'(0.00018305)')
print('mean coefficient at 100:',dl[10]/100,'(0.00018153) ; at 350:',dl[35]/350,'(0.00018784)')
d100=dl[10]
for T,th in ((50,49.650),(200,202.782),(300,308.340),(350,362.160)):
    print('theta(%d) = 100 delta_T/delta_100 = %.3f printed %.3f'%(T,100*dl[T//10]/d100,th))
# 3. Dulong and Petit, p. 272-273
print('DP original: 1/5550, 1/5425, 1/5300 =',1/5550,1/5425,1/5300)
print('DP rescaled by Regnault: 1/5677, 1/5550, 1/5423 =',1/5677,1/5550,1/5423,' printed 0.00017615 0.00018018 0.00018440')
k=0.375/0.3665; print('rescale factor 0.375/0.3665 =',k,'; 100,200,300 ->',100*k,200*k,300*k,'(printed 102.3, 204.6, 306.9; 306.9 vs',300*k,')')
print('rescaled coefficient: 1/5550/k =',1/5550/k,' i.e. 1/',5550*k)
for Tcorr,dp in ((102.3,1/5677),(204.6,1/5550),(306.9,1/5423)):
    r=B+C*Tcorr; print('Regnault mean coefficient at',Tcorr,':',round(r,8),'= 1/%.0f ; DP rescaled %.8f ; DP/Regnault -1 = %.2f per cent'%(1/r,dp,100*(dp/r-1)))
print('Regnault 0-100: 0.00018153 = 1/%.1f ; DP original 1/5550 = 0.00018018 ; DP/R -1 = %.2f per cent'%(1/0.00018153,100*(0.00018018/0.00018153-1)))
print('Lavoisier-Laplace 0.018110 vs Regnault 0.018153: %.2f per cent'%(100*(0.018110/0.018153-1)))
print('Regnault 1/mean coefficient 100..300:',1/(dl[10]/100),1/(dl[20]/200),1/(dl[30]/300),' vs DP 5550 5425 5300')
# 4. means of groups p. 300 and p. 312
G={'p300 s1 g1':([75.24,75.24,75.25,75.01],75.18),'g2':([89.86,90.44,90.28,90.31],90.22),'g3':([100.68,100.51,100.51,100.38],100.52),'g4':([132.25,132.02,132.32,132.19,131.95],132.15),
'p312 s4 g1':([24.15,23.98],24.07),'g2b':([64.00,64.24,64.14,64.07,64.48],64.19),'g3b':([77.09,77.65,77.65,77.28],77.42),'g4b':([80.10,80.11,80.36],80.19),'g5':([121.41,121.51],121.46),'g6':([122.64,122.84],122.74),'g7':([127.52,127.88,127.77],127.72)}
for k_,(v,p) in G.items(): print(k_,'mean',round(sum(v)/len(v),3),'printed',p)
print('XB, BD, DF = 0.018153, 0.018658, 0.019162 (p. 322 OCR) : differences',0.018658-0.018153,0.019162-0.018658,' ; table: d(200)-d(100) =',dl[20]-dl[10],' d(300)-d(200)=',dl[30]-dl[20])
print('PASS')
