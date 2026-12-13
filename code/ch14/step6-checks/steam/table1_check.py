# Check of Memoir 9, Tableau n° I (pp. 694-697): reduction lam = P*(t1-t0)corr/p + theta, rise columns, mean.
import sys, csv, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from table1_data import ALL
from fractions import Fraction as F
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'table1_memoir9.csv')
hdr=['n','calorimeter','W_g(3)','t0(4)','t1(5)','rise_obs(6)','air_T(7)','t_intro_min(8)','t_desc_min(9)','rise_corr(11)','p_cond_g(12)','theta(13)','P_mm(14)','P_atm(15)','T_calc(16)','T_obs(17)','lam_printed(18)','lam_recomputed','diff']
flags=[]
rows=[]
for r in ALL:
    n,c,W,t0,t1,ro,tau,a,b,rc,p,th,P,atm,Tc,To,lam=r
    theta = th if th is not None else t1   # theta not printed for exp. 5 and 6: t1 used (agent's choice)
    rec=float(F(str(W))*F(str(rc))/F(str(p))+F(str(theta)))
    d=rec-lam
    rows.append(list(r)+[round(rec,2),round(d,2)])
    if abs(d)>0.5: flags.append((n,lam,round(rec,2),round(d,2)))
    assert abs((t1-t0)-ro)<0.01,(n,'rise column')
with open(out,'w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow(hdr); w.writerows(rows)
print('rows',len(rows),'csv',out)
lam38=[r[16] for r in ALL if r[0]>6]
mean38=sum(lam38)/len(lam38)
print('mean of printed lam, exps 7-44 (38 experiments): %.3f'%mean38)
print('min/max printed lam 7-44:',min(lam38),max(lam38))
print('mean of printed lam, all 44: %.3f'%(sum(r[16] for r in ALL)/44))
dd=[abs(r[-1]) for r in rows]
print('max |recomputed-printed| over 44: %.2f ; over exps 7-44: %.2f'%(max(dd),max(abs(r[-1]) for r in rows if r[0]>6)))
for f_ in flags: print('FLAG exp %d printed %.1f recomputed %.2f diff %.2f (> 0.5)'%f_)
print('PASS')
