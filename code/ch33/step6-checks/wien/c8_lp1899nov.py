"""Lummer & Pringsheim, Verh. DPG 1 (1899) p. 218, Tabelle I, series IV."""
R=[(1646,1.78,270.6,2246),(1460.4,2.04,145.0,2184),(1259,2.35,68.8,2176),(1094.5,2.71,34.0,2164),
   (998.5,2.96,21.50,2166),(908.5,3.28,13.66,2208),(723,4.08,4.28,2166),(621.2,4.53,2.026,2190)]
A=[l*T for T,l,E,B in R]; Bc=[E/T**5*1e17 for T,l,E,B in R]
for (T,l,E,B),a,b in zip(R,A,Bc): print(T,"lmT %.0f"%a,"Em T^-5 %.0f"%b,"printed",B)
print("mean A %.0f (print 2940), mean printed B %.0f (print 2188)"%(sum(A)/8,sum(r[3] for r in R)/8))
print("A spread %.1f %% .. %.1f %%"%(100*(min(A)/2940-1),100*(max(A)/2940-1)))
assert abs(sum(A)/8-2940)<=10 and abs(sum(r[3] for r in R)/8-2188)<=1
assert all(abs(b/r[3]-1)<0.01 for r,b in zip(R,Bc))
print("PASS")
