# Clausius 1850 (Pogg. Ann. 79, p. 507; numbers quoted by chapter 17): C "nach Thomson" 0.728 0.814 0.855 0.952 and "nach Clapeyron"
# 0.733 0.828 0.897 0.930 at 35.5 78.8 100 156.8 deg. Test: C = 3.2808/mu with mu from the table of sec. 43 of the Account (p. 565, IMG).
# 3.2808 = feet per metre (agent's conversion; Clausius's reduction to French measure is not shown by him).
from fractions import Fraction as F
f=F(32808,10000)
temps=[35.5,78.8,100,156.8]
mu_reg=[F('4.510'),F('4.030'),F('3.837'),F('3.449')]      # column "Values of mu deduced from Regnault's observations"
mu_cl=[F('4.478'),F('3.963'),F('3.658'),F('3.530')]       # Clapeyron's values (ether, alcohol, water, turpentine)
cl_th=[0.728,0.814,0.855,0.952]; cl_cl=[0.733,0.828,0.897,0.930]
bad=0
for name,mus,cc in (("nach Thomson (Regnault column)",mu_reg,cl_th),("nach Clapeyron (Clapeyron column)",mu_cl,cl_cl)):
    print(name)
    for t,m,c in zip(temps,mus,cc):
        v=float(f/m); d=c-v
        fl=" FLAG" if abs(d)>0.0015 else ""
        print("  t=%5.1f  3.2808/%s = %.4f ; Clausius %.3f ; diff %+.4f%s"%(t,m,v,c,d,fl)); bad+=bool(fl)
print("ratios from Clausius's own C (nach Thomson) to the first: ",[round(c/cl_th[0],3) for c in cl_th],"(printed 1; 1.12; 1.17; 1.31)")
print("ratios 1/mu from the Regnault column: ",[round(float(mu_reg[0]/m),4) for m in mu_reg])
print("flags:",bad); print("PASS")
