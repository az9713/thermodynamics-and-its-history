# Second-order checks of the small cycles (Clausius 1850): (1.), (3.), [p504-b], (7.), [p504-d].
# ponytail: numeric coefficients (random rationals) keep sympy fast; 3 random sets.
import sympy as sp, random
e,x,y,R,a,v,t,dt=sp.symbols('e x y R a v t dt',positive=True)
p=R*(a+t)/v
assert sp.simplify(p-p.subs(t,t-dt)-R*dt/v)==0           # (1.): bk = R dt / v
for trial in range(3):
    q=lambda: sp.Rational(random.randint(1,9),random.randint(1,9))
    M0,Mx,My,N0,Nx,Ny,Mxx,Mxy,Nxy=[q() for _ in range(9)]
    M=M0+Mx*x+My*y+Mxx*x**2/2+Mxy*x*y
    N=N0+Nx*x+Ny*y+Nxy*x*y
    al,be=q(),q(); dV,dT=e*al,e*be
    def adiabat(x0):   # solve M dx + N dy = 0 from y=0 to y=-dT, series in y to order 2
        c1,c2=sp.symbols('c1 c2'); X=x0+c1*y+c2*y**2
        ode=sp.expand((M*sp.diff(X,y)+N).subs(x,X))
        s=sp.solve([ode.subs(y,0),sp.diff(ode,y).subs(y,0)],[c1,c2],dict=True)[0]
        return X.subs(s).subs(y,-dT)
    xc,xd=adiabat(dV),adiabat(0)
    Qin=sp.integrate(M.subs(y,0),(x,0,dV)); Qout=sp.integrate(M.subs(y,-dT),(x,xd,xc))
    ser=lambda E: sp.series(E,e,0,3).removeO()
    assert sp.simplify(ser(Qin-Qout)-(My-Nx)*dV*dT)==0                 # (3.)
    assert sp.simplify(ser(Qout)-(ser(Qin)-(My-Nx)*dV*dT))==0         # [p504-b]: out = in - consumed
print('(1.), (3.), [p504-b] verified to second order (3 random coefficient sets)')
r,rp,c,h,mu,m,dm,d,k=sp.symbols('r rp c h mu m dm d k')
dlm,dlpm,dpm=sp.symbols('dlm dlpm dpm')
sol=sp.solve([sp.Eq(dm+dlpm,dpm+dlm),sp.Eq(r*dlm-mu*c*d-m*h*d,0),
              sp.Eq(r*dlpm-(mu-dm)*c*d-(m+dm)*h*d,0)],[dlm,dlpm,dpm],dict=True)[0]
assert sp.simplify(sol[dpm]-(dm+(h-c)/r*dm*d))==0
tr=lambda E: sp.series(sp.expand(E.subs({dm:k*dm,d:k*d})),k,0,3).removeO().subs(k,1)
assert sp.simplify(tr(r*dm-(r-rp*d)*sol[dpm])-(rp+c-h)*dm*d)==0       # (7.)
assert sp.simplify(tr((r-rp*d)*sol[dpm])-(r*dm-(rp+c-h)*dm*d))==0     # [p504-d]
print("(7.), d'm relation and [p504-d] verified to second order")
