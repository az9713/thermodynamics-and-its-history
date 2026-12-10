import sympy as sp
from math import log10, log
t,V,dt,dV,k_,C,n,M,mu,kap,N,kk=sp.symbols('tau V dtau dV k C n M mu kappa N kfrak',positive=True)
U=sp.Function('U')(t,V); P=sp.Function('P')(t,V)
a=lambda T:(T-kap)/(C*n*M)
# (2)->(6): 2Q mu/(kM) with Q=3k(tau-kappa)/(2Cn mu)
Q=3*k_*(t-kap)/(2*C*n*mu)
print("(2)->(6) factor 2Q mu/(kM) =", sp.simplify(2*Q*mu/(k_*M)), " ; times 1/3 gives", sp.simplify(2*Q*mu/(k_*M)/3))
# cycle of p.162-163, to second order
Ut=sp.diff(U,t); UV=sp.diff(U,V)
H1=-dt*(sp.Symbol('Qt')-a(t)*Ut)
H2=-dV*a(t+dt)*(1/V-sp.diff(U+Ut*dt,V))
H3=+dt*(sp.Symbol('Qt')-a(t)*sp.diff(U+UV*dV,t))
H4=+dV*a(t)*(1/V-UV)
power=dV*(P+sp.diff(P,t)*dt)-dV*P
tot=sp.expand(H1+H2+H3+H4+power)
sol=sp.solve(sp.Eq(tot,0),sp.diff(P,t))
print("(9): dP/dtau =",sp.simplify(sol[0]))
# heat absorbed in isothermal expansion: -dQ' = a(1/V-U_V) dV = (tau-kappa) dP/dtau dV
print("isothermal heat / dV =",sp.simplify(a(t)*(1/V-UV)).subs(1/V-UV,C*n*M*sp.diff(P,t)), "-> (tau-kappa) dP/dtau")
# (13)->(18)/(20)->(30), perfect gas: U=kappa/tau, U_V=0
Vt=sp.Symbol('Vt'); Pt=sp.Symbol('Pt'); Pp=sp.Symbol('Pp')
K=kk*(1+N*(t-kap)*(Vt*(1/V)-sp.diff(kap/t,t)))
Kp=sp.simplify(K.subs(Vt,V*(1/t-Pt/Pp)).subs(Pt,0))
print("K_P exact =",sp.factor(sp.expand(Kp)), " expected kfrak(1+N(1-kap^2/tau^2))")
K0=K.subs(kap,0)
print("K(kappa=0) - (kfrak + P dV/dtau) with P V = kfrak N tau:", sp.simplify(K0-(kk+(kk*N*t/V)*Vt)))
# (30): along saturation Vt/V = 1/tau - x/tau, x = tau Pt/P
x=sp.Symbol('x')
KS=sp.simplify(K0.subs(Vt,V*(1/t-x/t)))
print("K_S =",sp.factor(KS)," = kfrak(1+N(1-x))")
# [p178-a]: K_S dtau = kfrak(dtau + N tau/V dV), and on saturation dV/V = (1-x) dtau/tau
dts=sp.solve(sp.Eq(dV/V,(1-x)*dt/t),dt)[0]
print("[p178-a] dtau =",sp.simplify(dts), " ; paper: -tau/V dV /(x-1)")
L=sp.Symbol('L')
dm_m=sp.simplify(-kk*(dt+N*t/V*dV)/L).subs(dt,dts)
print("(43) dm/m =",sp.simplify(dm_m), " ; paper: -kfrak tau/L (N - 1/(x-1)) dV/V ->",sp.simplify(dm_m-(-kk*t/L*(N-1/(x-1))*dV/V)))
# (44)
nu=sp.Symbol('nu')
dlogV_dlogP=sp.simplify((1-x)/x)  # dlogV/dlogtau=(1-x), dlogP/dlogtau = x
print("(44) dlogV/dlogP =",dlogV_dlogP," paper: -1+1/x ->",sp.simplify(dlogV_dlogP-(-1+1/x)))
print("     dlogm/dlogP =",sp.simplify(-nu*dlogV_dlogP)," paper +nu(1-1/x)")
print("     dlogS/dlogP =",sp.simplify((1-nu)*dlogV_dlogP)," paper -(1-nu)(1-1/x)")
# fifth section (65): H0/H1
print()
ln10=2.3025851; B=10**3.1851091; G=10**5.0827176
X=lambda T: ln10*B/(T+274.6)+2*ln10*G/(T+274.6)**2
# temperature where K_S=0 : x = 1+1/N
for lab,N_ in (("1850 N=2/3",2/3),("supplement N=0.57",0.57)):
    lo,hi=0.0,2000.0
    for i in range(200):
        mid=(lo+hi)/2
        if X(mid)>1+1/N_: lo=mid
        else: hi=mid
    print("K_S = 0 at T =",round(lo,1),"C (",lab,", x =",round(1+1/N_,3),")")
print("x at 230C (end of Regnault range):",round(X(230),3))
# hypothesis-free form: K_S = K_P - (1/CnM) x ; K_P = 0.305 K_W
for T in (0,100,200):
    print("T",T,"K_S/K_W (1850: K_P=382ft,R=153ft,K_W=1252):",round((382-153*X(T))/1252,3),
          " (supplement: K_P=0.305*1389.6, R=153.48, K_W=1389.6):",round((0.305*1389.6-153.48*X(T))/1389.6,3))
print()
print("C12 supplement", 238.66/1.8, 238.66*1.4, 238.66*1.4*0.3048, 238.66*1.4/1.8, 772*1.8, 772*1.8*0.3048, 132.6/772, 185.6/772, 0.2669-0.2404, 0.0265/0.2404,
      "steam", 1389.6*0.305, 1389.6*0.305-153.48, (1389.6*0.305-153.48)*0.3048, 1389.6*0.305*0.3048, 269.35/1389.6, 270.35/1389.6, 422.83/269.35, 423.83/270.35, 269.35/1.8, 270.35/1.8, 423.83/1.8, 422.83/1.8)
print("C12 Annalen 238.66/1389.6",238.66/1389.6,"238.66/1388.6",238.66/1388.6)
print("C13 table", 83.2/568.7, 86.3/558.6, 71.2/617.7, 73.23/617.7, 62.4/418.7, 71.2/374.6*0+ (445.5-374.6)/445.5, (409.8-304.6)/409.8)
print("C13 p210", (381.86-349.26)/381.86, 564.5*0.08542, 564.5*(381.86-349.26)/381.86, 48.22+23.14)
print("C13 p208", 110/414.6, 0.2713/0.2653)
print("art IX Exp F: 98940/1389.6",98940/1389.6,"101756/1389.6",101756/1389.6, "9.493*94*98940",9.493*94*98940, "9.493*94*101756",9.493*94*101756)
print("p183 paper vs agent: 112004 vs", 63234*(7-6*7.877**(-1/6)-7.877/21)-576*8.7825*(20/21)*7.877)
print("p156 lb/in2: 8.276025-log144 =",8.276025-log10(144),"; circ inch 6.117662-log(4/pi)=",6.117662-log10(4/3.14159265))
