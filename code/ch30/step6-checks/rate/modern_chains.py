# symbolic checks of the modern derivations used in the report (no network)
import math, sympy as sp
T,R,H,S,E,n,c,T0,L=sp.symbols('T R H S E n c T0 L',positive=True)
K=sp.exp(S/R-H/(R*T)); k2=c*T**n*sp.exp(-E/(R*T))
# 1 pre-equilibrium, K << 1
Ea=R*T**2*sp.diff(sp.log(K*k2),T); assert sp.simplify(sp.expand_log(Ea,force=True)-(H+E+n*R*T))==0
# 2 K not small
d=sp.diff(sp.log(c*K/(1+K)),T)-H/(R*T**2*(1+K)); assert abs(float(d.subs({c:2,H:3,R:1,S:1,T:sp.Rational(7,5)})))<1e-12
# 3 two parallel channels: ln k convex in x=1/T
x,a1,a2,E1,E2=sp.symbols('x a1 a2 E1 E2',positive=True)
k=a1*sp.exp(-E1*x)+a2*sp.exp(-E2*x); w=a1*sp.exp(-E1*x)/k
assert sp.simplify(sp.diff(sp.log(k),x,2)-w*(1-w)*(E1-E2)**2)==0
# 4 Tolman: -dln k/dbeta = <E>_reacting - <E>_all (three levels)
b=sp.symbols('b'); g=[2,3,5]; en=[0,1,3]; kk=[0,sp.Rational(1,2),4]
Q=sum(gi*sp.exp(-b*e) for gi,e in zip(g,en)); N=sum(gi*ki*sp.exp(-b*e) for gi,e,ki in zip(g,en,kk))
lhs=-sp.diff(sp.log(N/Q),b)
rhs=sum(gi*ki*e*sp.exp(-b*e) for gi,e,ki in zip(g,en,kk))/N-sum(gi*e*sp.exp(-b*e) for gi,e in zip(g,en))/Q
assert abs(float((lhs-rhs).subs(b,0.7)))<1e-12
# 5 fraction of translational energies above x=E0/kT, 3 dimensions, against exp(-x)
u=sp.symbols('u',positive=True)
for X in (1,5,20):
    num=float(sp.N(sp.Integral(2/sp.sqrt(sp.pi)*sp.sqrt(u)*sp.exp(-u),(u,X,sp.oo)),30))
    f=math.erfc(math.sqrt(X))+2*math.sqrt(X/math.pi)*math.exp(-X); assert abs(num/f-1)<1e-9
    print("x=%d fraction3d/exp(-x)=%.3f"%(X,f/math.exp(-X)))
# 6 Planck's mixing term: derivative of -sum n_i log C_i wrt n_j is -log C_j
a,bb,cc=sp.symbols('a bb cc',positive=True); tot=a+bb+cc
Smix=-(a*sp.log(a/tot)+bb*sp.log(bb/tot)+cc*sp.log(cc/tot))
assert sp.simplify(sp.diff(Smix,bb)+sp.log(bb/tot))==0
# 7 freezing: -ln(x_w) = (L/R)(1/T-1/T0) -> x_s = L*(T0-T)/(R*T0^2) + second order
dT=sp.symbols('dT'); xs=1-sp.exp(-(L/R)*(1/(T0-dT)-1/T0))
assert sp.simplify(sp.series(xs,dT,0,2).removeO()-L*dT/(R*T0**2))==0
# 8 curvature of Arrhenius's sets 4, 6, 7: quadratic fit of ln(rho) in 1000/T
sets={4:([0,6,12,18,24,30],[168,354,735,1463,3010,6250]),
      6:([70,80,90,100,110,120,130],[8.22,19.8,49.9,128,305,857,2170]),
      7:([15,40,50,60.2,70.1,80,89.4,101],[4.2,37.5,108,284,734,2000,4540,13800]),
 '7 without 15':([40,50,60.2,70.1,80,89.4,101],[37.5,108,284,734,2000,4540,13800])}
for s,(t,r) in sets.items():
    X=sp.Matrix([[1,(1000/(ti+273))-2.8,((1000/(ti+273))-2.8)**2] for ti in t]); y=sp.Matrix([math.log(v) for v in r])
    M=(X.T*X).inv(); co=M*X.T*y; res=y-X*co; s2=sum(v*v for v in res)/(len(t)-3)
    print("set",s,"quadratic coefficient %.2f +- %.2f"%(co[2],math.sqrt(s2*M[2,2])))
print("PASS")
