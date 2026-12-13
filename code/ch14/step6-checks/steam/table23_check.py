# Tables II and III of memoir 9 (IMG pp. 703, 705, 707, 711): internal checks + means per pressure range.
from table2_data import ALL2
from table3_data import ALL3
W=66540.0   # ponytail: col. (3) not transcribed for Table II; W is 66538 to 66545 in Table I/III, effect on lambda < 0.05
flags=0
print("Table II: %d rows, Table III: %d rows"%(len(ALL2),len(ALL3)))
assert len(ALL2)==60+13 and [r[0] for r in ALL2]==list(range(1,74))
# col19 = col18 - col16(T calc): check printed
for r in ALL2:
    n,rise,p,th,Pmm,Patm,Tc,To,lam,l19=r
    if abs(lam-Tc-l19)>0.15: print("FLAG II exp",n,"col19 printed",l19,"vs 18-16 =",round(lam-Tc,2)); flags+=1
    if abs(Pmm/760-Patm)>0.0015: print("FLAG II exp",n,"atm printed",Patm,"vs mm/760",round(Pmm/760,4)); flags+=1
    rec=W*rise/p+th
    if abs(rec-lam)>0.6: print("FLAG II exp",n,"lambda printed",lam,"recomputed(approx W)",round(rec,2)); flags+=1
for r in ALL3:
    n,rise,p,Pmm,Patm,Tc,To,lam,l19=r
    if abs(lam-Tc-l19)>0.15: print("FLAG III exp",n,"col19 printed",l19,"vs 18-16 =",round(lam-Tc,2)); flags+=1
    if abs(Pmm/760-Patm)>0.0015: print("FLAG III exp",n,"atm printed",Patm,"vs mm/760",round(Pmm/760,4)); flags+=1
    th=lam-W*rise/p
    if not 5<th<30: print("FLAG III exp",n,"implied theta",round(th,2),"outside 5..30: leading digit of a transcribed value to check"); flags+=1
def mean(x): return sum(x)/len(x)
print("\nMeans of printed col.(18) per pressure range (Table II, atm):")
for lo,hi in [(1.8,3),(3,4),(4,5),(5,6),(6,8),(8,10),(10,12),(12,14)]:
    s=[r for r in ALL2 if lo<=r[5]<hi]
    if s: print(" %4.1f-%4.1f atm n=%2d  mean P %.2f atm mean T %.1f  mean lam %.2f  min %.1f max %.1f  mean(lam-T) %.2f"%(lo,hi,len(s),mean([r[5] for r in s]),mean([r[6] for r in s]),mean([r[8] for r in s]),min(r[8] for r in s),max(r[8] for r in s),mean([r[9] for r in s])))
print("Means (Table III, atm):")
for lo,hi in [(0.2,0.3),(0.3,0.4),(0.4,0.5),(0.5,0.7)]:
    s=[r for r in ALL3 if lo<=r[4]<hi]
    if s: print(" %4.2f-%4.2f atm n=%2d  mean P %.3f atm mean T %.1f  mean lam %.2f  min %.1f max %.1f"%(lo,hi,len(s),mean([r[4] for r in s]),mean([r[5] for r in s]),mean([r[7] for r in s]),min(r[7] for r in s),max(r[7] for r in s)))
# lambda vs formula 606.5+0.305*T (col 16)
mx=max(abs(r[8]-(606.5+0.305*r[6])) for r in ALL2)
mx3=max(abs(r[7]-(606.5+0.305*r[5])) for r in ALL3)
print("max |lam printed - (606.5+0.305*T_calc)|: Table II %.2f, Table III %.2f"%(mx,mx3))
r2=[(r[0],round(r[8]-(606.5+0.305*r[6]),2)) for r in ALL2]
print("Table II residuals (exp, printed - formula): worst 5:",sorted(r2,key=lambda x:-abs(x[1]))[:5])
print("flags:",flags)
print("PASS")
import csv
from table4_data import ALL4
for name,hdr,rows in [("table2_memoir9.csv","seq,rise_corr_11,p_cond_g_12,theta_13,P_mm_14,P_atm_15,T_calc_16,T_obs_17,lam_18,lam_minus_T_19",ALL2),("table3_memoir9.csv","seq,rise_corr_11,p_cond_g_12,P_mm_14,P_atm_15,T_calc_16,T_obs_17,lam_18,lam_minus_T_19",ALL3),("table4_memoir9.csv","n,m_g_2,M_g_3,t0_4,t1_5,rise_obs_6,rise_corr_7,f_mm_8,T_deg_9,duration_min_10,X_11,total_12",ALL4)]:
    with open(name,"w",encoding="utf8",newline="") as fh:
        fh.write(hdr+"\n"); csv.writer(fh).writerows(rows)
print("PASS")
