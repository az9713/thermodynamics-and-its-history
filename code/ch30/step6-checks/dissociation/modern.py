"""Modern proof check: particle count, freezing point, dilution law (SymPy), numbers."""
import sympy as sp, math
n,a,nw,R,T,T0,L,M,m=sp.symbols('n a n_w R T T0 L M m',positive=True)
np_,nm=sp.symbols('nu_p nu_m',positive=True,integer=True)
k=np_+nm
total=sp.expand(n*(1-a)+np_*a*n+nm*a*n)
assert sp.simplify(total-n*(1+(k-1)*a))==0
# Gibbs energy of ideal dilute solution; stationarity in alpha gives the dilution law
mu_u,mu_p,mu_m,c=sp.symbols('mu_u mu_p mu_m c',positive=True)
for p,q in [(1,1),(1,2),(2,1),(1,3)]:
    G=(n*(1-a)*(mu_u+R*T*(sp.log(n*(1-a)/nw)-1))+p*a*n*(mu_p+R*T*(sp.log(p*a*n/nw)-1))+q*a*n*(mu_m+R*T*(sp.log(q*a*n/nw)-1)))
    dG=sp.expand_log(sp.diff(G,a)/n,force=True)
    x=sp.Symbol('x',positive=True)  # x=n/nw
    expect=(p*mu_p+q*mu_m-mu_u)+R*T*sp.expand_log(sp.log((p*a*x)**p*(q*a*x)**q/((1-a)*x)),force=True)
    assert sp.simplify(sp.expand_log(dG.subs(n,x*nw),force=True)-expect)==0
    print(f'{p}:{q} law: K = {p}^{p}*{q}^{q}*a^{p+q}*c^{p+q-1}/(1-a)')
# freezing point: -ln x_w to first order
y=sp.Symbol('y')
assert sp.series(-sp.log(1/(1+y)),y,0,2).removeO()==y
Kf=8.314462618*273.15**2*0.01801528/6009.5
print('K_f modern = %.4f K kg/mol  (per 100 g convention %.2f)'%(Kf,10*Kf))
print('van t Hoff form 2*273^2/(100*79) = %.2f'%(2*273**2/(100*79)))
e=1.602176634e-19;eps=8.8541878128e-12;kB=1.380649e-23
lB=e*e/(4*math.pi*eps*78.4*kB*298.15)
NA=6.02214076e23
for conc in (0.001,0.01,0.1):
    d=(1/(2*conc*1000*NA))**(1/3)
    kappa=math.sqrt(8*math.pi*lB*NA*conc*1000)
    print(f'c={conc}: ion spacing {d*1e9:.2f} nm, screening length {1e9/kappa:.2f} nm')
print('Bjerrum length %.3f nm'%(lB*1e9))
# the concentration behind alpha: 1 g per litre or 1 g per 100 cm3 (modern K_a, NOT a source of 1887)
for nm_,Ka,Mw,printed in [('acetic',1.75e-5,60.05,0.01),('formic',1.77e-4,46.03,0.03)]:
    for label,g in (('1 g/L',1),('1 g/100 cm3',10)):
        cc=g/Mw; al=(-Ka+math.sqrt(Ka*Ka+4*Ka*cc))/(2*cc)
        print(f'{nm_}: {label}: alpha={al:.3f} (printed {printed})')
print('PASS')
