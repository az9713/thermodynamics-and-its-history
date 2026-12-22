"""Checks for ch36 task `later` (Einstein 1906, 1909). Stdlib only."""
from math import exp, log, pi, comb, isclose, cos, sin

def c_(name, a, b, tol=1e-6):
    assert isclose(a, b, rel_tol=tol), (name, a, b)
    print("ok", name, f"{a:.6g}")

# 1. Einstein 1906 p.206: V12 = 4.2e-15 (nu2-nu1) volt. R, beta, A not printed there.
R, beta, A = 8.31e7, 4.866e-11, 9.6e3
v = R*beta/A*1e-8                      # emu potential -> volt
c_("1906 volt coefficient 4.21e-15", v, 4.2119e-15, 1e-3)
c_("modern h/e", 6.62607015e-34/1.602176634e-19, 4.135668e-15, 1e-5)

# 2. 1906 R9: counting n resonators, P = H/eps elements, gives Planck's mean energy.
n = 10**5; P = 7*10**4
beta_eps = log(comb(n+P, P+1)) - log(comb(n+P-1, P))  # d ln W / dP
c_("1906 beta*eps = ln(1+n/P)", beta_eps, log(1+n/P), 1e-4)

# 3. energy fluctuation: k T^2 dE/dT and -k/(d2S/dE2) from Planck (units h=c=k=1)
h = c = k = 1.0
def rho(nu, T): return 8*pi*h*nu**3/c**3/(exp(h*nu/(k*T))-1)
for nu, T in [(0.3, 1.0), (2.0, 1.0), (6.0, 1.0)]:
    V, dnu = 50.0, 0.01
    E = lambda t: rho(nu, t)*V*dnu
    e = E(T); d = 1e-5
    two = (h*nu*rho(nu, T) + c**3*rho(nu, T)**2/(8*pi*nu**2))*V*dnu
    c_(f"kT^2 dE/dT nu={nu}", k*T*T*(E(T+d)-E(T-d))/(2*d), two)
    invT = lambda x: k/(h*nu)*log(1+8*pi*h*nu**3*V*dnu/(c**3*x))
    s2 = (invT(e*(1+d))-invT(e*(1-d)))/(2*d*e)
    assert s2 < 0                      # hence the print's signs (p.188, p.189) are wrong
    c_(f"-k/S'' nu={nu}", -k/s2, two)
    # mode picture: Z modes, Bose variance n(n+1)
    Z = 8*pi*nu**2*V*dnu/c**3; nb = 1/(exp(h*nu/(k*T))-1)
    c_("modes Z h^2nu^2 n(n+1)", Z*(h*nu)**2*nb*(nb+1), two)
    # Bose variance summed directly
    q = exp(-h*nu/(k*T)); N = 4000
    p = [(1-q)*q**m for m in range(N)]
    m1 = sum(m*x for m, x in enumerate(p)); m2 = sum(m*m*x for m, x in enumerate(p))
    c_("geometric variance", m2-m1*m1, nb*(nb+1))

    # 4. mirror friction P = 3/(2c) (rho - nu/3 drho/dnu) dnu f
    f = 1.0
    M = 20000
    def force(V_):                     # first-order Doppler, both faces
        s = 0.0
        for i in range(M):
            mu = -1 + (2*i+1)/M
            b = V_/c
            I = c*rho(nu*(1+b*mu), T)/(4*pi)*(1-3*b*mu)
            s += I*mu*abs(mu)*2*pi*(2/M)
        return 2*f/c*s*dnu
    eps = 1e-5
    drho = (rho(nu*(1+d), T)-rho(nu*(1-d), T))/(2*d*nu)
    Pf = 3/(2*c)*(rho(nu, T)-nu/3*drho)*dnu*f
    c_("friction coefficient", -(force(eps)-force(-eps))/(2*eps), Pf, 1e-4)
    # 5. Planck substitution: 2 P k T = (1/c)[h rho nu + c^3 rho^2/(8 pi nu^2)] dnu f
    mom = (h*rho(nu, T)*nu + c**3*rho(nu, T)**2/(8*pi*nu**2))/c*dnu*f
    c_("2PkT = momentum variance rate", 2*Pf*k*T, mom)
    # 6. direct photon counting, both faces
    int_cos3 = sum(2*pi*((i+.5)/M)**3/M for i in range(M))
    direct = 2*(2*nu**2/c**2)*f*dnu*int_cos3*(2*h*nu/c)**2*nb*(nb+1)
    c_("direct counting", direct, mom, 1e-6)

# 7. dimensions (M, L, T, Q) with Q = temperature
def mul(*a): return tuple(sum(x) for x in zip(*a))
def inv(a): return tuple(-x for x in a)
energy = (1, 2, -2, 0); Rk = mul(energy, (0, 0, 0, -1))   # R/N = k
action = (1, 2, -1, 0); nuT = (0, 0, -1, -1)              # eps^2/c = action
assert mul(Rk, action, nuT) != (0, 0, 0, 0)               # printed alpha = R eps^2 nu/(N c T)
assert mul(inv(Rk), action, nuT) == (0, 0, 0, 0)          # N eps^2 nu/(R c T)
print("ok p.192 alpha: print is not dimensionless, N/R is")
# Delta^2/tau of p.190: momentum^2/time, not velocity^2/time
RT_N = energy; rhod = (1, -1, -1, 0)                      # energy density per frequency
rhs = mul(RT_N, inv((0, 1, -1, 0)), rhod, (0, 0, -1, 0), (0, 2, 0, 0))
assert rhs == (2, 2, -3, 0)                               # momentum^2/time
assert rhs != (0, 2, -3, 0)                               # velocity^2/time
print("ok p.190: right side is momentum^2/time")

# 8. 1909 p.822/824: e^(h nu/kT)-1 at 0.5 micrometre, 1700 K
for name, hk, cl in [("1909", 4.866e-11, 3e10), ("modern", 6.62607015e-34/1.380649e-23, 2.99792458e10)]:
    x = hk*cl/0.5e-4/1700
    print(name, "x=%.3f eps/E=%.3g printed/ours=%.2f" % (x, exp(x)-1, 6.5e7/(exp(x)-1)))
    assert 2e7 < exp(x)-1 < 3e7

# 9. p.192 orders of magnitude
c_("eps^2/c", (4.69e-10)**2/3e10, 7.33e-30, 1e-3)
assert 2.5 < log(6e-27/7e-30, 10) < 3.5
print("PASS")
