# Section 35.8: checks of the numbers and identities (standard library only).
import math, random
ok = True
def check(name, a, b, tol=1e-6):
    global ok
    good = abs(a - b) <= tol * max(1.0, abs(b))
    ok &= good
    print(("ok  " if good else "BAD ") + name, round(a, 8), round(b, 8))

def rk4(f, z, dt):
    k1 = f(z); k2 = f([a + dt/2*b for a, b in zip(z, k1)])
    k3 = f([a + dt/2*b for a, b in zip(z, k2)]); k4 = f([a + dt*b for a, b in zip(z, k3)])
    return [a + dt/6*(b + 2*c + 2*d + e) for a, b, c, d, e in zip(z, k1, k2, k3, k4)]

# (35.424): div = -p2 on the rest line p1 = 0
h = 1e-6
f = lambda p1, p2: -p1*p2
check("div at rest point", (f(h, 2.0) - f(-h, 2.0))/(2*h), -2.0)

# (35.425): D = 1/(xy) is stationary; E kept; m = ln x + ln y
x, y = 0.7, 1.9
g1 = lambda x, y: x*(1-y)/(x*y); g2 = lambda x, y: y*(x-1)/(x*y)
check("div(D phi)", (g1(x+h, y)-g1(x-h, y))/(2*h) + (g2(x, y+h)-g2(x, y-h))/(2*h), 0.0)
F = lambda z: [z[0]*(1-z[1]), z[1]*(z[0]-1), z[0]-z[1]]   # third: integral of div
z = [x, y, 0.0]
for _ in range(20000):
    z = rk4(F, z, 1e-3)
E = lambda x, y: x-math.log(x)+y-math.log(y)
check("E kept", E(z[0], z[1]), E(x, y))
check("m = ln(xy) change", z[2], math.log(z[0]*z[1]/(x*y)))

# (35.428): mean kinetic energy 3/(4h), print has 1/(4h)
random.seed(1)
hh, mu, N = 0.8, 2.0, 400000
s = math.sqrt(1/(2*hh*mu))
ke = sum(mu/2*sum(random.gauss(0, s)**2 for _ in range(3)) for _ in range(N))/N
check("mean KE (Monte Carlo)", ke, 3/(4*hh), 1e-2)
print("    print 1/(4h) =", 1/(4*hh), "ratio", round(3/(4*hh)/(1/(4*hh)), 3))

# (35.431)-(35.432): beta dQ is not exact
n = 1000
U = lambda b, l: n/2*(1/(b+l) + 1/b)
b, l = 1.3, 0.4
dUdb = lambda b, l: (U(b+h, l)-U(b-h, l))/(2*h)
dUdl = lambda b, l: (U(b, l+h)-U(b, l-h))/(2*h)
e = 1e-4
lhs = ((b*dUdb(b, l+e)) - (b*dUdb(b, l-e)))/(2*e) - (((b+e)*dUdl(b+e, l)) - ((b-e)*dUdl(b-e, l)))/(2*e)
check("mixed derivative gap", lhs, n/(2*(b+l)**2), 1e-4)

# (35.431): in pi1 = int_0^p1 exp(-l s^2/2) ds, pi2 = p2, Hamilton's equations with H = E
def pi1(p1, l, m=2000):
    w = p1/m
    return sum(math.exp(-l*((i+0.5)*w)**2/2) for i in range(m))*w
for l in (0.4, -0.3):
    p1, p2 = 0.8, -1.3
    dp1dpi = 2*h/(pi1(p1+h, l)-pi1(p1-h, l))                 # dp1/dpi1
    v1, v2 = math.exp(l*p1*p1/2)*p2, -math.exp(l*p1*p1/2)*p1  # dp1/dt, dp2/dt
    check("dpi1/dt = dE/dpi2", v1/dp1dpi, p2, 1e-5)
    check("dpi2/dt = -dE/dpi1", v2, -p1*dp1dpi, 1e-5)
# mean of p1^2 in exp(-(b+l) p1^2/2), with b+l > 0
b, l = 1.3, -0.3
xs = [-12 + 0.001*i for i in range(24001)]
w = [math.exp(-(b+l)*x*x/2) for x in xs]
check("mean p1^2 = 1/(b+l)", sum(x*x*a for x, a in zip(xs, w))/sum(w), 1/(b+l))

# (35.434): uniform numbers minimize sum N ln N
S = lambda c: sum(k*math.log(k) for k in c if k)
ok &= all(S(c) >= 60*math.log(60/3) - 1e-9 for c in
          ([a, bb, 60-a-bb] for a in range(61) for bb in range(61-a)))
print("    (35.434) all compositions of 60 into 3 cells")

# (35.439): four cells on a circle, density in one cell, turned
def coarse(shift):   # shift in cell units; -sum P ln(P/cell volume)
    f = shift % 1.0
    return -sum(p*math.log(p) for p in (1-f, f) if p > 0)
check("half cell turn gains ln 2", coarse(0.5)-coarse(0.0), math.log(2))
check("full cell turn returns", coarse(1.0), coarse(0.0))

# (35.440)-(35.441): two 2-level parts, a permutation of the joint states
kap = 0.5
ent = lambda p: -2*kap*sum(a*math.log(a) for a in p if a > 0)
def canon(levels, hh):
    w = [math.exp(-2*hh*v) for v in levels]; Z = sum(w); return [a/Z for a in w]
L = [0.0, 1.0, 2.5]
def h_for(mean):
    lo, hi = -40.0, 40.0
    for _ in range(100):
        m = (lo+hi)/2
        if sum(a*v for a, v in zip(canon(L, m), L)) > mean: lo = m
        else: hi = m
    return m
r1, r2 = canon(L, 0.9), canon(L, 0.2)
joint = [a*bb for a in r1 for bb in r2]
worst = 1e9
for t in range(500):
    q = joint[:]; random.shuffle(q)          # any volume-preserving motion
    m1 = [sum(q[3*i:3*i+3]) for i in range(3)]
    m2 = [sum(q[j::3]) for j in range(3)]
    U1 = sum(a*v for a, v in zip(m1, L)); U2 = sum(a*v for a, v in zip(m2, L))
    gain = ent(canon(L, h_for(U1))) + ent(canon(L, h_for(U2))) - ent(r1) - ent(r2)
    worst = min(worst, gain)
ok &= worst >= -1e-9
print("    (35.440) smallest entropy gain in 500 permutations:", round(worst, 6))
print("PASS" if ok else "FAIL")
