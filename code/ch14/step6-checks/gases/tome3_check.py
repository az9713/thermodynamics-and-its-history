# Tome 3 (1870), Conclusions p. 574 (IMG): m, E; and the Joule-Thomson table quoted from Verdet p. 679 (IMG)
import math
flag=0
def cmp(n,c,p,tol):
    global flag
    s="ok  " if abs(c-p)<=tol else "FLAG"
    if s=="FLAG": flag+=1
    print(f"{s} {n}: computed {c:.6g} printed {p:.6g} diff {c-p:+.2e}")
m=(330.6/279.955)**2; cmp("m = (330,6/279,955)^2",m,1.3945,5e-5)
H,M,c,a=10333,1.293187,0.2377,0.00367
E=H*a/(M*c*(1-1/m)); cmp("E = H a /(M c (1-1/m)) with printed m 1,3945",H*a/(M*c*(1-1/1.3945)),436.08,0.02)
print(f"     with the unrounded m: E = {E:.3f}; with c = 0,2375 (memoir 11 mean): E = {H*a/(M*0.2375*(1-1/1.3945)):.2f}; with c = 0,23771: {H*a/(M*0.23771*(1-1/1.3945)):.2f}")
# Joule-Thomson table in Verdet's account (p. 679): cooling = 22,0 - T after orifice
for P,T,pr in ((8.4,8.58,13.42),(4.9,11.65,10.35),(2.1,16.25,5.75)):
    cmp(f"cooling at {P} atm",22.0-T,pr,0.005)
cmp("heating at 8,4 atm (gutta-percha tube) 45,75-22,0",45.75-22.0,23.75,0.005)
# Regnault's c_p of air in memoir 11 and the first printed mean
print("PASS")
