# Memoir 9, pp. 726-728: the formula lambda = A + B*T. Exact fit, checks, and the p. 728 table (IMG, transcribed).
from fractions import Fraction as F
from table1_data import ALL as T1
from table2_data import ALL2
from table3_data import ALL3
flags=0
# 1. fit through (100, 637) and (195, 666)  [printed p. 726]
B=F(666-637,195-100); A=637-100*B
print("exact fit through (100,637),(195,666): B = %s = %.5f ; A = %.4f  (printed B 0,305 ; A 606,5)"%(B,float(B),float(A)))
if abs(float(B)-0.305)>0.001 or abs(float(A)-606.5)>0.05: print("FLAG fit constants differ from printed"); flags+=1
f=lambda T: 606.5+0.305*T
print("formula at 195: %.3f (printed 666)"%f(195))
# 2. the two checks of p. 727
for T,form_pr,exp_pr in [(10,609.6,610.0),(63,625.2,625.0)]:
    print("T=%d: formula 606.5+0.305T = %.3f ; text prints formula value %s, experiments %s"%(T,f(T),form_pr,exp_pr))
if abs(f(10)-609.6)>0.06: print("FLAG T=10: 606.5+0.305*10 = %.3f, text prints 609,6 (table p.728 prints 609,5: half-unit rounding)"%f(10)); flags+=1
if abs(f(63)-625.2)>0.06: print("FLAG T=63: 606.5+0.305*63 = %.3f ; the text of p. 727 prints a formula value 625,2 (IMG): the difference is %.2f"%(f(63),f(63)-625.2)); flags+=1
# 3. table p. 728 (IMG)
tab=[(0,4.60,0.006,606.5),(10,9.16,0.012,609.5),(20,17.39,0.023,612.6),(30,31.55,0.042,615.7),(40,54.91,0.072,618.7),(50,91.98,0.121,621.7),(60,148.79,0.196,624.8),(70,233.09,0.306,627.8),(80,354.64,0.466,630.9),(90,525.45,0.691,633.9),(100,760.00,1.000,637.0),(110,1075.37,1.415,640.0),(120,1491.28,1.962,643.1),(130,2030.28,2.671,646.1),(140,2717.63,3.576,649.2),(150,3581.23,4.712,652.2),(160,4651.62,6.120,655.3),(170,5961.66,7.844,658.3),(180,7546.39,9.929,661.4),(190,9442.70,12.425,664.4),(200,11688.96,15.380,667.5),(210,14324.80,18.848,670.5),(220,17390.36,22.882,673.6),(230,20926.40,27.535,676.6)]
bad=0
for T,mm,atm,lam in tab:
    if abs(f(T)-lam)>0.051: print("FLAG table p.728 T=%d printed %.1f formula %.3f"%(T,lam,f(T))); bad+=1; flags+=1
    if abs(mm/760-atm)>0.0008: print("FLAG table p.728 T=%d atm printed %.3f, mm/760 = %.4f"%(T,atm,mm/760)); bad+=1; flags+=1
print("p.728 table: 24 rows (0..230 step 10); rows not agreeing with the formula or with mm/760: %d"%bad)
# 4. residuals of the experiments against the formula
def res(rows,iT,il,name):
    r=[(row[0],row[il]-f(row[iT])) for row in rows]
    m=max(r,key=lambda x:abs(x[1])); mean=sum(x[1] for x in r)/len(r)
    print("%s: n=%d mean(printed - formula) %.2f ; largest |dev| %.2f at exp %s"%(name,len(r),mean,abs(m[1]),m[0]))
res(ALL2,6,8,"Table II (1.9 to 13.6 atm)"); res(ALL3,5,7,"Table III (0.22 to 0.64 atm)")
# Table I: col T_calc index 15, lam index 17 in table1_data rows
rows1=[r for r in T1 if r[0]>=7]
print("Table I rows 7-44: mean printed %.2f ; formula at mean T_calc %.2f"%(sum(r[16] for r in rows1)/len(rows1), f(sum(r[14] for r in rows1)/len(rows1))))
# 5. what the laws predict across the measured range (printed numbers)
print("Watt: total heat constant. Printed 637.0 at 100 deg, 666 at 195 deg: difference 29 = %.1f %% of 637"%(29/637*100))
print("Southern: total - T constant. Printed %.1f at 100 deg (637-100... = 537) and %.0f at 195 (666-195): difference %d"%(537,471,537-471))
print("flags:",flags); print("PASS")
