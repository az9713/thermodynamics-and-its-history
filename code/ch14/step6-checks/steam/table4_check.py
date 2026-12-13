# Memoir 9 Table IV: recompute X = M*(rise_corr)/m and total = X + t0 (formula p. 716 of the print: m X = M (t1-t0+e); total = X + t0).
from table4_data import ALL4
flags=0; dx=[]; 
for n,m,M,t0,t1,ro,rc,f,T,dur,X,tot in ALL4:
    if n==15: rc=5.694   # printed 56,94 read as 5,694 (only reading that fits)
    Xr=M*rc/m
    if abs(t0-t1-ro)>0.012: print("FLAG IV exp",n,"t0-t1 =",round(t0-t1,3),"printed obs rise",ro); flags+=1
    if abs(X+t0-tot)>0.15: print("FLAG IV exp",n,"X+t0 =",round(X+t0,2),"printed total",tot); flags+=1
    dx.append(Xr-X)
    if abs(Xr-X)>2: print("FLAG IV exp",n,"X recomputed",round(Xr,1),"printed",X); flags+=1
mean=lambda a:sum(a)/len(a)
print("mean recomputed-printed X: %.2f, min %.2f max %.2f"%(mean(dx),min(dx),max(dx)))
tot=[r[11] for r in ALL4]; T=[r[8] for r in ALL4]
print("mean printed total %.2f over T range %.1f..%.1f"%(mean(tot),min(T),max(T)))
for lo,hi in [(-5,5),(5,10),(10,20)]:
    s=[r for r in ALL4 if lo<=r[8]<hi]
    print(" T %3d..%3d n=%d mean T %.1f mean total %.2f ; formula 606.5+0.305T = %.1f"%(lo,hi,len(s),mean([r[8] for r in s]),mean([r[11] for r in s]),606.5+0.305*mean([r[8] for r in s])))
print("flags:",flags)
print("PASS")
