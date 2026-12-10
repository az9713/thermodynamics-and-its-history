# Symbolic checks of the chains in section 5 (Clausius 1850, 1851).
import sympy as sp
v,t,A,R,a,dv,dt=sp.symbols('v t A R a dv dt',positive=True)
U=sp.Function('U')(v,t)
# (IIa.) dQ = dU + A R (a+t)/v dv  ->  M=dQ/dv, N=dQ/dt ; check (II.)
M=sp.diff(U,v)+A*R*(a+t)/v; N=sp.diff(U,t)
assert sp.simplify(sp.diff(M,t)-sp.diff(N,v)-A*R/v)==0
# (II.) from (1.),(3.),(4.): consumed/produced = A  with produced = R dv dt / v
assert sp.simplify((A*R/v*dv*dt)/(R*dv*dt/v)-A)==0
# (IV.) + (IIa.) -> (IIc.)
C=sp.Function('C')(t); B=sp.Function('B')(t)
Uc=R*(C-A*(a+t))*sp.log(v)+sp.integrate(B,t)
Mc=sp.diff(Uc,v)+A*R*(a+t)/v; Nc=sp.diff(Uc,t)
assert sp.simplify(Mc-R*C/v)==0
assert sp.simplify(Nc-(B+R*(sp.diff(C,t)-A)*sp.log(v)))==0
assert sp.simplify(sp.diff(Mc,t)-sp.diff(Nc,v)-A*R/v)==0
# (9.) with (IV.) -> C = A(a+t) ; (10a.) -> (34.)
cp,k=sp.symbols("cp k",positive=True)
c=cp/k
sol=sp.solve(sp.Eq(cp,c+A*R),A)[0]
assert sp.simplify(1/sol-k*R/((k-1)*cp))==0
# (III.) and (Va.) -> (32.); with lambda -> (33.)
T=sp.symbols('T')
r=606.5-0.695*T-0.00002*T**2-0.0000003*T**3
cw=1+0.00004*T+0.0000009*T**2
lam=r+sp.integrate(cw,(T,0,T))
assert all(abs(float(x))<1e-12 for x in sp.Poly(sp.expand(lam-(606.5+0.305*T)),T).all_coeffs())
h=sp.diff(r,T)+cw-r/(273+T)
assert all(abs(float(h.subs(T,x)-(0.305-r.subs(T,x)/(273+x))))<1e-12 for x in (0,77,200))
print('h:',[round(float(h.subs(T,x)),4) for x in (0,50,100,150,200)])
# (21.) integral
s_=sp.symbols('s')
assert sp.simplify(sp.integrate(1/(a+s_)**2,(s_,100,t))-(t-100)/((a+100)*(a+t)))==0
# (22.) from (Va.)
p,dpdt,sig,ss=sp.symbols('p dpdt sigma s',positive=True)
lhs=A*p*(ss-sig)*a/(a+t); rr=A*(a+t)*(ss-sig)*dpdt
assert sp.simplify(lhs-(a*rr/((a+t)**2*dpdt/p)))==0
# (29.) derivative of (28.)
m,n,kk=sp.symbols('m n kk',positive=True)
f=(m-n*sp.exp(kk*t))/(m-n)*(a+t)/a
assert sp.simplify(sp.diff(f,t)-(m-n*(1+kk*(a+t))*sp.exp(kk*t))/(a*(m-n)))==0
# (30.)/(31.) and numbers
import math
mm,nn,ko=31.549,1.0486,0.007138
X=lambda x: mm-nn*math.exp(ko*x)
print('d(t):',[round(0.622*(mm-nn)/X(x),3) for x in (0,50,100,150,200)],'(31) at 0:',round(0.622*mm/X(0),4))
f35=10333*273/(373*X(100)); print('(35.) 1/A =',round(f35,2),'(s-sigma)')
for d in (0.6235,0.622,0.645):
    s=0.7733*373/273/d; print('d',d,'s',round(s,4),'1/A',round(257*s,1),'exact',round(f35*s,1))
print('370:',round(1.421*29.26/(0.421*0.267),2),round(1.421*(10333*0.7733/273)/(0.421*0.267),2))
# Holtzmann 1845 p.13
print('Holtzmann k=',round(10333/1.299,1),' a=',round(7955*0.003668/0.078,1))
# 1851 eq.(3.)/(4.): integration by parts, symbolic check of the identity
pp=sp.Function('p')(t); sf=sp.Function('s')(t); t1,t2=sp.symbols('t1 t2')
# int p ds = [p(s-sigma)] - int (s-sigma) dp/dt dt   (sigma const. here)
expr=sp.diff(pp*(sf-sig),t)-(pp*sp.diff(sf,t)+(sf-sig)*sp.diff(pp,t))
assert sp.simplify(expr)==0
print('all symbolic checks passed')
