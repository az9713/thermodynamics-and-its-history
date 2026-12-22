"""Wien, Wied. Ann. 52 (1894) 132-165: printed formulas, and three physics tests."""
import math
def integ(f, a, b, n=20000):
    h = (b-a)/n
    return sum(f(a+(i+.5)*h) for i in range(n))*h
e, c = 1.3, 2.0
# p.140 density 4 pi eps / c ; p.141 cone psi_alpha = psi (1-cos alpha)
al = 0.7
cone = 4*math.pi*e/c*integ(math.sin, 0, al)
assert abs(cone - 4*math.pi*e/c*(1-math.cos(al))) < 1e-7
# p.145 maximum at th1 = 3/4 th2, value -(27/256) c th2^3
th2 = 1.7; g = lambda t: c*t**4*(1/t - 1/th2)
t = max((i*th2/100000 for i in range(1, 100000)), key=g)
assert abs(t/th2 - .75) < 1e-4 and abs(g(t) - 27/256*c*th2**3) < 1e-8
# p.154-156 entropy: integrability of dQ/psi^(1/4)
psi, x, a, h = 2.0, .3, 1.0, 1e-6
S = lambda p, x: 4/3*(a-x)*p**.75
assert abs((S(psi+h, x)-S(psi-h, x))/(2*h) - (a-x)/psi**.25) < 1e-6
assert abs((S(psi, x+h)-S(psi, x-h))/(2*h) + 4/3*psi/psi**.25) < 1e-6
# p.161-162 work. Side 1 adiabatic, side 2 isothermal. r = th2/th1
psi1, a1, r = 1.0, 1.0, 0.6
psi2 = psi1*r**4; xx = a1*(r**-3 - 1)
assert abs((a1/(a1+xx))**(4/3)*psi1 - psi2) < 1e-12
gross = integ(lambda y: (a1/(a1+y))**(4/3)*psi1/3, 0, xx)
net = gross - psi2*xx/3
assert abs(gross - psi1*a1*(1-r)) < 1e-6                  # printed formula = work of side 1 only
assert abs(net - psi1*a1*(1 - 4*r/3 + r**4/3)) < 1e-6     # net outward work
assert net < gross
# p.159 per-colour entropy (4/3) u/T: test with a Wien spectrum u = v^3 exp(-v/T)
T, v = 1.0, 2.0
u = lambda T: v**3*math.exp(-v/T)
s_exact = integ(lambda t: (u(t+1e-6)-u(t-1e-6))/2e-6/t, 1e-3, T)
assert abs(s_exact - (u(T)/T + u(T)/v)) < 1e-6
assert abs(s_exact - 4/3*u(T)/T) > 0.05*s_exact          # per colour: not equal
U  = integ(lambda v: v**3*math.exp(-v/T), 1e-9, 60)
St = integ(lambda v: v**3*math.exp(-v/T)*(1/T + 1/v), 1e-9, 60)
assert abs(St - 4/3*U/T) < 1e-4                          # total: equal
# p.152 "rays keep their angle": exact reflections between x=0 and a moving mirror
def run(th0, L0=1.0, L1=0.8, v=-2e-4, beta=True):
    cx, cy, nu, L = math.cos(th0), math.sin(th0), 1.0, L0
    xp, d = 0.0, 1
    while L > L1:
        tau = (L - xp)/(cx - v)                 # hit the moving wall
        L += v*tau
        g2 = 1/(1-v*v)
        kx, ky = cx*nu, cy*nu
        w = g2*((1+v*v)*nu - 2*v*kx); kx2 = g2*(2*v*nu - (1+v*v)*kx)
        nu, cx, cy = w, -kx2/w, ky/w
        t2 = L/(cx + v*0)                        # back to x=0
        L += v*t2; xp = 0.0
    return nu, math.acos(cx), L
th0 = 0.8
nu, th, L = run(th0)
kx0, ky0 = math.cos(th0), math.sin(th0)
exact = math.hypot(kx0*1.0/L, ky0)
assert abs(nu - exact) < 2e-3
assert abs(math.tan(th)/math.tan(th0) - L/1.0) < 2e-3     # tan(theta) scales with L: angle not kept
assert th0 - th > 0.05
print("net/gross at r=0.6:", round(net/gross, 4), "angle", th0, "->", round(th, 4), "PASS")
