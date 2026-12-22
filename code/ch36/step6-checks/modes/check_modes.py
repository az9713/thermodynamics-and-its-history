"""Checks for Chapter 36, task modes. Printed values: see ch36-modes.md."""
from math import pi, isqrt
import sympy as sp

def ok(name, cond, info=""):
    print(("ok  " if cond else "BAD ") + name, info)
    assert cond, name

# 1. exact Maxwell mode count in a perfectly conducting cube; R = 2 L nu / c
def counts(R):
    pos = face = 0
    for a in range(1, R + 1):
        face += isqrt(R*R - a*a)                       # one index zero, other two positive
        for b in range(1, isqrt(R*R - a*a) + 1):
            pos += isqrt(R*R - a*a - b*b)              # three positive indices
    return pos, face
for R in (100, 400):
    pos, face = counts(R)
    N = 2*pos + 3*face                                 # 2 polarisations; 1 if one index is 0
    weyl = pi*R**3/3                                   # = 8 pi V nu^3 / (3 c^3)
    ok("Weyl leading term R=%d" % R, abs(N/weyl - 1) < 3/R, "ratio %.6f" % (N/weyl))
    ok("positive octant only, 2 pol. R=%d" % R, abs(2*pos/weyl - 1) < 3/R, "ratio %.6f" % (2*pos/weyl))
    allint = sum((2*isqrt(R*R-a*a-b*b)+1) for a in range(-R, R+1)
                 for b in range(-isqrt(R*R-a*a), isqrt(R*R-a*a)+1))
    ok("all integers = 8 x positive octant R=%d" % R, abs(allint/(pos) - 8) < 40/R, "ratio %.4f" % (allint/pos))

# 2. Rayleigh: (9) 128 pi e lambda^-4, e = k theta/2, against (11) 8 pi k theta lambda^-4
k, th, N, lam = sp.symbols('k th N lam', positive=True)
e = k*th/2
ok("(9)/(11) = 8", sp.simplify(128*sp.pi*e/(8*sp.pi*k*th)) == 8)
kk = sp.Rational(1013, 1000)*10**6/(273*N)            # (12)
eq15 = 64*sp.pi*sp.Rational(1013, 1000)*10**6*th/(273*N*lam**4)
ok("(14),(9) give (15)", sp.simplify(128*sp.pi*(kk*th/2)/lam**4 - eq15) == 0)
ok("(15)/(8 pi k theta/lambda^4) = 8", sp.simplify(eq15/(8*sp.pi*kk*th/lam**4)) == 8)

# 3. Jeans July 1905
V = 3e10
lim = 2/(V*1e-14)                                      # per cm of edge
ok("sec.8 limit 20000 l/3", abs(lim - 20000/3) < 1e-6)
s = 4*(pi*lim**3/6)                                    # four coordinates for each (p,q,r)
ok("sec.8 s = 16 pi 1e12 l^3/81", abs(s/(16*pi*1e12/81) - 1) < 1e-12)
ratio = s/(3*4e19)
ok("sec.8 s/3N = 4 pi/(243e7) ~ 5e-9", abs(ratio/(4*pi/243e7) - 1) < 1e-12 and round(ratio*1e9) == 5, "%.3e" % ratio)
R_J = 1.013e6/(273*4e19)
ok("R = 9.3e-17 follows from N=4e19", round(R_J*1e17, 1) == 9.3, "%.4e; ratio to k_B %.3f" % (R_J, R_J/1.380649e-16))
K, l, Vs, T, R = sp.symbols('K l Vs T R', positive=True)
n_below = 4*(sp.pi/6)*(K*l/(sp.pi*Vs))**3              # sec.10
ok("sec.10 count needs V^3", sp.simplify(n_below - sp.Rational(2, 3)*l**3*K**3/(sp.pi**2*Vs**3)) == 0)
u_K = sp.diff(n_below, K)*(R*T/2)/l**3
ok("sec.10 energy RT k^2/(pi^2 V^3)", sp.simplify(u_K - R*T*K**2/(sp.pi**2*Vs**3)) == 0)
ok("(7) 8 pi R T lambda^-4", sp.simplify(u_K.subs(K, 2*sp.pi*Vs/lam)*(2*sp.pi*Vs/lam**2) - 8*sp.pi*R*T/lam**4) == 0)

# 4. Jeans eq. (3): correct form of dX1/dt
t, ph, a2, b2, V_, kap = sp.symbols('t ph a2 b2 V_ kap')
nx, ny, nz = sp.sin(t)*sp.cos(ph), sp.sin(t)*sp.sin(ph), sp.cos(t)
g2 = -(a2*nx + b2*ny)/nz                               # div H = 0
X1dot = V_*kap*(ny*g2 - nz*b2)                         # dX/dt = V curl H, coefficient of cos
right = -(V_*kap/nz)*((sp.sin(t)**2*sp.sin(ph)**2 + nz**2)*b2 + sp.sin(t)**2*sp.sin(ph)*sp.cos(ph)*a2)
ok("corrected (3)", sp.simplify(X1dot - right) == 0)
printed = (1/(V_*nz))*((sp.sin(t)**2*sp.sin(ph)**2 - nz**2)*b2 + sp.sin(t)**2*sp.sin(ph)*sp.cos(ph)*a2)
ok("printed (3) differs", sp.simplify(printed - right.subs(kap, 1).subs(V_, 1).subs(V_, 1)) != 0)

# 5. Lorentz 1908, pp.158-159 and 164
alpha = sp.Rational(3, 2)*k                            # mean translational energy = alpha T
count = 4*sp.pi/lam**4                                 # p.159, per unit volume
F = 2*count*2*alpha*th/3                               # 2 coordinates, electric + magnetic
ok("(16) = 16 pi alpha T/(3 lambda^4)", sp.simplify(F - 16*sp.pi*alpha*th/(3*lam**4)) == 0)
ok("(16) = 8 pi k T/lambda^4", sp.simplify(F - 8*sp.pi*k*th/lam**4) == 0)
ok("note: 288/1473 ~ 1/5, then 1/50", abs(288/1473 - 0.2) < 0.005 and round(1/(0.1*288/1473)) == 51, "exact factor 1/%.1f" % (1/(0.1*288/1473)))

# 6. Lummer and Pringsheim 1908
ok("30^4 = 810000 (printed 800 000, rounding)", 30**4 == 810000)
ok("1700/300 = 5.67 (printed 6, rounding)", round(1700/300, 2) == 5.67)
print("PASS")
