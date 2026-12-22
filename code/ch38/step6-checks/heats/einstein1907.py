"""Einstein, Ann. Phys. 22 (1907) 180-190: formula (8), the two tables of lambda, the diamond table and figure."""
from math import exp
def c(x, k=5.94):                       # x = T/(beta nu)
    u = 1/x
    return k*u*u*exp(u)/(exp(u)-1)**2
def inv(v):                             # x with c(x) = v
    a, b = 0.02, 10.0
    for _ in range(100):
        m = (a+b)/2
        a, b = (m, b) if c(m) < v else (a, m)
    return a
beta, L = 4.86e-11, 3e10
th = beta*L/11.0e-4
print('beta nu at 11 um = %.1f K' % th)
# formula (8) from formula (7): numerical derivative of 5.94 th/(e^{th/T}-1)
for T in (222.4, 331.3, 1258.0):
    E = lambda t: 5.94*th/(exp(th/t)-1)
    assert abs((E(T+.01)-E(T-.01))/.02 - c(T/th)) < 1e-6
# Planck mean energy from the discrete states (eq. 7)
for u in (.5, 2.0, 5.0):
    s0 = sum(exp(-n*u) for n in range(400)); s1 = sum(n*exp(-n*u) for n in range(400))
    assert abs(s1/s0 - 1/(exp(u)-1)) < 1e-12
# limits
assert abs(c(10)-5.94*(1-1/(12*100))) < 1e-5
print('c/5.94: x=.9 %.3f  x=.1 %.4f' % (c(.9)/5.94, c(.1)/5.94))
assert abs(beta*L*.1/300*1e4 - 4.86) < .01          # p.187: lambda < 4.8 um
# p.188 table, T = 300
for el, v, lam in [('S,P',5.4,42),('Fl',5,33),('O',4,21),('Si',3.8,20),('B',2.7,15),('H',2.3,13),('C',1.8,12)]:
    print('%-4s c=%.1f printed %d um, exact %.1f um' % (el, v, lam, beta*L*inv(v)/300*1e4))
# p.190: lambda from c(331.3) = 1.838
x0 = inv(1.838)
print('c(x=.25)=%.3f ; exact x for 1.838 = %.4f -> beta nu %.0f, lambda %.2f um' % (c(.25), x0, 331.3/x0, beta*L*x0/331.3*1e4))
tab = [(222.4,.762,.1679),(262.4,1.146,.1980),(283.7,1.354,.2141),(306.4,1.582,.2312),(331.3,1.838,.2500),(358.5,2.118,.2705),
       (413.0,2.661,.3117),(479.2,3.280,.3615),(520.0,3.631,.3924),(879.7,5.290,.6638),   # print: 9,6638
       (1079.7,5.387,.8147),(1258.0,5.507,.9493)]
res = []
for T, v, x in tab:
    assert abs(x - T*.25/331.3) < .00011, (T, x, T*.25/331.3)
    res.append(v - c(x))
    print('T %7.1f c %.3f x %.4f theory %.3f residual %+.3f  beta nu from this point %.0f' % (T, v, x, c(x), v-c(x), T/inv(v)))
rms = (sum(r*r for r in res)/12)**.5
print('rms residual %.3f cal' % rms)
assert abs(res[9]-.357) < .002
def ss(t, pts): return sum((v-c(T/t))**2 for T, v in pts)
def best(pts): return min(range(900, 1600), key=lambda t: ss(t, pts))
pts = [(T, v) for T, v, x in tab]
corr = pts[:8] + [(530.0, 12*(61.70-46.54)/50)] + pts[9:]
for name, p in (('printed points', pts), ('257 and 46.54 corrected', corr)):
    t = best(p)
    print('%s: best beta nu %d, rms %.3f; rms at 1325: %.3f' % (name, t, (ss(t,p)/12)**.5, (ss(th,p)/12)**.5))
print('corrected point: T=530 c=%.3f theory %.3f residual %+.3f' % (corr[8][1], c(530/th), corr[8][1]-c(530/th)))
print('PASS')
