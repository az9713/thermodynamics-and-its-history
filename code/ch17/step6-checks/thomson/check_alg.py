import sympy as sp
v,t,J,E,S,T,H,k,tau = sp.symbols('v t J E S T H k tau', positive=True)
res=[]
def ok(name, expr):
    r = sp.simplify(expr)
    res.append((name, r==0, r))
# general fluid: internal energy U(v,t) and entropy-like structure. Use p(v,t), mu(t) general.
p = sp.Function('p')(v,t); mu = sp.Function('mu')(t); N = sp.Function('N')(v,t)
M = sp.diff(p,t)/mu                      # (3)
# (2) => dN/dv = dM/dt - (1/J) dp/dt ; (14)
dNdv = sp.diff(M,t) - sp.diff(p,t)/J
ok('(14)', dNdv - (sp.diff(sp.diff(p,t)/mu,t) - sp.diff(p,t)/J))
# (1)<->(2)
Mf = sp.Function('M')(v,t)
ok('(1)->(2)', (sp.diff(p-J*Mf,t)-sp.diff(-J*N,v)) - (sp.diff(p,t) - J*(sp.diff(Mf,t)-sp.diff(N,v))))
# (15),(16)
K = sp.symbols('K')
dvdt = -sp.diff(p,t)/sp.diff(p,v)
KN = M*dvdt
ok('(16)', KN - sp.diff(p,t)**2/(mu*(-sp.diff(p,v))))
# (5)-(8): dq/q = mu/J dt
q = sp.Function('q')(t)
sol = sp.dsolve(sp.Eq(J*sp.diff(q,t), q*mu), q)
res.append(('[p272-a] solution', True, sol))
# (9) series
th = sp.symbols('theta')
ser = sp.series(1-sp.exp(-th), th, 0, 5).removeO()
ok('(9)', sp.expand(ser - th*(1 - th/2 + th**2/6 - th**3/24)))
# (11)-(13)
x = sp.symbols('x')
I = sp.integrate(J*E/(1+E*x),(x,T,S))
ok('[p280-a]', sp.simplify(I - J*sp.log((1+E*S)/(1+E*T))))
R = sp.exp(-I/J)
ok('(13)', sp.simplify(R - (1/E+T)/(1/E+S)))
ok('(12)', sp.simplify(J*(1-R) - J*(S-T)/(1/E+S)))
# footnote p.280
Ik = sp.integrate(k*E/(1+E*x),(x,T,S))
Wk = sp.simplify(J*(1-sp.exp(-Ik/J)))
printed = J*((S-T)/(1/E+S))**(k/J)
num = {J:1390,E:0.00366,S:100,T:0,k:1000}
res.append(('footnote p280: W from (8) with mu=kE/(1+Et)', True, sp.simplify(Wk)))
res.append(('footnote p280 numeric k=1000: from (8) vs printed', True, (float(Wk.subs(num)), float(printed.subs(num)))))
num[k]=1390
res.append(('footnote p280 numeric k=J: from (8) vs printed', True, (float(Wk.subs(num)), float(printed.subs(num)))))
# gas: (24)-(26), §52
pg = sp.symbols('V0')*(1+E*t)/v   # p v = V (1+Et)
Mg = sp.diff(pg,t)/mu
ok('(25)', sp.diff(pg,t)**2/(mu*(-sp.diff(pg,v))) - E**2*pg*v/(mu*(1+E*t)**2))
ok('(26)', E**2*pg*v/(mu*(1+E*t)**2) - E**2*sp.symbols('V0')/(mu*(1+E*t)))
muJ = J*E/(1+E*t)
ok('§52 dN/dv=0', sp.diff(sp.diff(pg,t)/muJ,t) - sp.diff(pg,t)/J)
# (17)-(21)
kap = v*(-sp.diff(p,v)); e = sp.diff(p,t)/kap
ok('(19)', KN - v*kap*e**2/mu)
ok('(20)', M - kap*e/mu)
# mixture (27)-(34)
lam = sp.Function('lam')(t); gam = sp.Function('gam')(t); L = sp.Function('L')(t); c = sp.Function('c')(t); h = sp.Function('h')(t); ps = sp.Function('ps')(t)
xx = (v-lam)/(gam-lam)
Mm = L*sp.diff(xx,v)
Nm = c*(1-xx)+h*xx+L*sp.diff(xx,t)
ok('(30)', Mm - L/(gam-lam))
ok('(31)', Nm - (c*(1-xx)+h*xx - L*((1-xx)*sp.diff(lam,t)+xx*sp.diff(gam,t))/(gam-lam)))
ok('(33) lhs', (sp.diff(Mm,t)-sp.diff(Nm,v)) - (sp.diff(L,t)+c-h)/(gam-lam))
ok('[p285-c] correct form', sp.diff(Nm,v) - ((h-c)/(gam-lam) - L/(gam-lam)**2*sp.diff(gam-lam,t)))
r = sp.simplify(sp.diff(Nm,v) - ((h-c)/(gam-lam) - L/(gam-lam)**2)*sp.diff(gam-lam,t))
res.append(('[p285-c] as printed (brace over both terms) residual', r==0, r))
# Part IV
V1,V2,p0,v0 = sp.symbols('V1 V2 p0 v0', positive=True)
W = sp.integrate(p0*v0*(1+E*t)/v,(v,V1,V2))
ok('IV (3)', sp.diff(W,t) - E/(1+E*t)*W)
Hh,Ww = sp.symbols('Hh Ww')
m = sp.symbols('m')
solm = sp.solve(sp.Eq(Hh,(1/J - E/(m*(1+E*t)))*Ww), m)[0]
ok('IV (7)', solm - (J*E/(1+E*t))/(1-J*Hh/Ww))
for n,b,r in res: print(n, 'OK' if b else 'NOT ZERO', '' if (b and r==0) else r)
