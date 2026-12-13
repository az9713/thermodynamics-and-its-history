# Five values of mu quoted by chapter 17 (art. XV -h column; art. XVI col. 2; chapter 17 first differences of Table II of the reprint)
# against Table I of the first printing (table1.csv: row n = mu at t = n - 1/2) and against first differences of table2.csv.
import csv, os
here=os.path.dirname(os.path.abspath(__file__))
T1={int(r['n']):float(r['mu']) for r in csv.DictReader(open(os.path.join(here,'table1.csv')))}
T2={int(r['n']):float(r['value']) for r in csv.DictReader(open(os.path.join(here,'table2.csv')))}
artXV=[4.969,4.338,3.832,3.486,3.248]; c17=[4.967,4.337,3.833,3.487,3.247]
print("t   mean(rows t,t+1)  row t+1   II(t+1)-II(t) | art XV  art XVI/c17 | diff(mean-XV) diff(mean-c17)")
bad=0
for k,t in enumerate([0,50,100,150,200]):
    m=(T1[t]+T1[t+1])/2 if t>0 else 1.5*T1[1]-0.5*T1[2]   # t=0: extrapolation (no row 0)
    d2=T2[t+1]-T2.get(t,0.0)
    print("%3d  %.4f          %.3f     %.3f         | %.3f   %.3f      | %+.4f  %+.4f"%(t,m,T1[t+1],d2,artXV[k],c17[k],m-artXV[k],m-c17[k]))
    bad+= abs(m-c17[k])>0.0035
print("flags (|mean - c17| > 0.0035):",bad)
print("PASS" if bad==0 else "CHECK")
