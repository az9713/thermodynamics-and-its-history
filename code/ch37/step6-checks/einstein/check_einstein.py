"""Checks for Einstein 1905, 1906 (two), 1911. Writes no files. Last line PASS."""
from math import pi, sqrt
import sympy as sp

x, y, z = X = sp.symbols('x y z', real=True)
A, B, k = sp.symbols('A B k', real=True)
P = sp.Symbol('P', positive=True)
C = -A - B
r = sp.sqrt(x*x + y*y + z*z)
E = (A, B, C)
M = A*x*x + B*y*y + C*z*z

# eqs (5),(5a),(6) with the misprints corrected: full field, rigid sphere at rest
u = [E[i]*X[i] - sp.Rational(5, 2)*P**3*X[i]*M/r**5 + sp.Rational(5, 2)*P**5*X[i]*M/r**7
     - P**5*E[i]*X[i]/r**5 for i in range(3)]
p = -5*k*P**3*M/r**5
pt = {x: sp.Rational(3, 7), y: sp.Rational(5, 11), z: sp.Rational(7, 13), A: 2, B: -5, k: 3, P: sp.Rational(1, 4)}


def zero(e):
    return abs(sp.N(e.subs(pt), 30)) < 1e-20


for i in range(3):
    assert zero(sp.diff(p, X[i]) - k*sum(sp.diff(u[i], v, 2) for v in X))
assert zero(sum(sp.diff(u[i], X[i]) for i in range(3)))
on = {x: sp.Rational(2, 3)*P, y: sp.Rational(2, 3)*P, z: sp.Rational(1, 3)*P}
for i in range(3):
    assert sp.simplify(u[i].subs(on)) == 0
# misprinted eq (6), last bracket "(A x^2 + B y^2 + C) z^2", does not vanish on the sphere
bad = A*x - sp.Rational(5, 2)*P**3*x*M/r**5 + sp.Rational(5, 2)*P**5*x*(A*x*x + B*y*y + C)*z*z/r**7 - P**5*A*x/r**5
assert sp.simplify(bad.subs(on)) != 0
print('eqs (4) and boundary condition: corrected field passes, printed (6) fails')

# p. 296: stresses of the truncated field (6a), Einstein sign convention X_x = p - 2k du/dx
ua = [E[i]*X[i] - sp.Rational(5, 2)*P**3*X[i]*M/r**5 for i in range(3)]


def S(i, j):
    return (p if i == j else 0) - k*(sp.diff(ua[i], X[j]) + sp.diff(ua[j], X[i]))


rho = sp.Symbol('rho', positive=True)
Xxx = -2*k*A + 10*k*P**3*A*x*x/r**5 - 25*k*P**3*x*x*M/r**7
Xxy11 = 5*k*P**3*(A + B)*x*y/r**5 - 25*k*P**3*x*y*M/r**7
Xxz11 = 5*k*P**3*(A + C)*x*z/r**5 - 25*k*P**3*x*z*M/r**7
Xxy06 = 10*k*P**3*A*x*y/r**5 - 25*k*P**3*x*y*M/r**7
assert zero(S(0, 0) - Xxx) and zero(S(0, 1) - Xxy11) and zero(S(0, 2) - Xxz11)
assert not zero(S(0, 1) - Xxy06)
assert zero(sp.diff(ua[0], y) - sp.diff(ua[1], x) - (-sp.Rational(5, 2)*P**3*2*(B - A)*x*y/r**5))
print('p. 296: X_x correct; 1911 X_y, X_z correct; 1906 X_y wrong')


# exact surface integrals over the sphere of radius R
def sphint(expr, R):
    th, ph = sp.symbols('th ph')
    f = sp.expand(expr.subs({x: R*sp.sin(th)*sp.cos(ph), y: R*sp.sin(th)*sp.sin(ph), z: R*sp.cos(th)}, simultaneous=True))
    total = 0
    for term in sp.Add.make_args(f):
        c, fs = term.as_independent(th, ph)
        pw = fs.as_powers_dict()
        a, b = pw.get(sp.sin(th), 0), pw.get(sp.cos(th), 0)
        m, n = pw.get(sp.sin(ph), 0), pw.get(sp.cos(ph), 0)

        def wallis(s, cc, period):
            if period == 'pi':  # 0..pi
                return 0 if cc % 2 else sp.beta(sp.Rational(s + 1, 2), sp.Rational(cc + 1, 2))
            if s % 2 or cc % 2:
                return 0
            return 2*sp.beta(sp.Rational(s + 1, 2), sp.Rational(cc + 1, 2))
        total += c*wallis(a + 1, b, 'pi')*wallis(m, n, '2pi')
    return sp.simplify(sp.gammasimp(total.rewrite(sp.gamma))*R**2)


R = sp.Symbol('R', positive=True)
q = A*A + B*B + C*C
m2 = sp.expand(sphint(M*M, R))
assert sp.simplify(m2 - sp.Rational(8, 15)*sp.pi*R**6*q) == 0
assert sp.simplify(m2 - sp.Rational(4, 15)*sp.pi*R**6*q) != 0
print('int M^2 ds = 8/15 pi R^6 (A^2+B^2+C^2); printed 4/15 is a misprint')


# dissipation W = surface work at rho=R with X_n = -(stress . n); terms in P^6 dropped
def work(xy, xz, yy_off):
    # rows: stresses at a point; diagonal from S, off-diagonal from the given 1906 or 1911 form
    T = [[S(i, j) for j in range(3)] for i in range(3)]
    if yy_off == 1906:
        for i in range(3):
            for j in range(3):
                if i != j:
                    T[i][j] = 10*k*P**3*E[i]*X[i]*X[j]/r**5 - 25*k*P**3*X[i]*X[j]*M/r**7
    s = 0
    for i in range(3):
        xn = -sum(T[i][j]*X[j]/r for j in range(3))
        s += xn*ua[i]
    s = sp.expand(s.subs(r, R))
    s = sum(t for t in sp.Add.make_args(s) if t.as_powers_dict().get(P, 0) <= 3)
    return sp.factor(sphint(s, R))


V = sp.Rational(4, 3)*sp.pi*R**3
Phi = sp.Rational(4, 3)*sp.pi*P**3
W11 = work(None, None, 1911)
W06 = work(None, None, 1906)
# X_n carries the sign of the print, so W comes out positive
assert sp.simplify(W11 - 2*q*k*(V + Phi/2)) == 0, W11
assert sp.simplify(W06 - 2*q*k*(V - Phi)) == 0, W06
print('W(1906 stresses) = 2 d^2 k (V - Phi); W(correct) = 2 d^2 k (V + Phi/2)')

phi = sp.Symbol('phi')
assert sp.series((1 - phi)/(1 - 2*phi), phi, 0, 2).removeO() == 1 + phi
assert sp.series((1 + phi/2)/(1 - 2*phi), phi, 0, 2).removeO() == 1 + sp.Rational(5, 2)*phi
print('k*/k: 1906 1+phi; corrected 1+5phi/2')

# surface flux of the disturbance field is independent of radius (conditional convergence)
flux = sphint(sp.expand(((ua[0] - A*x)*x/r).subs(r, R)), R)
assert sp.simplify(flux + sp.Rational(4, 3)*sp.pi*P**3*A) == 0
print('outer-surface flux of u_x disturbance = -(4 pi/3) P^3 A for every radius')

# stresslet (modern averaging step): traction on rigid sphere = 5 k E n
T = [[(p if i == j else 0) - k*(sp.diff(u[i], X[j]) + sp.diff(u[j], X[i])) for j in range(3)] for i in range(3)]
for i in range(3):
    tr = -sum(T[i][j]*X[j]/P for j in range(3))  # true traction = -(Einstein stress).n
    assert sp.simplify(tr.subs(on) - (5*k*E[i]*X[i]/P).subs(on)) == 0
print('traction at rho=P = 5 k E n; stresslet 5 k Phi E')

# p. 305, main text
N3 = 3/(4*pi)*342/0.01*0.0245
NP = 8.31e7*282.65/(6*pi*0.0135*(0.384/86400))
assert abs(N3 - 200) < 0.1 and abs(NP/2.08e16 - 1) < 0.005
Pm = sqrt(N3/NP)
Nm = NP/Pm
assert abs(Pm - 9.81e-8) < 2e-10 and abs(Nm - 2.12e23) < 2e21
assert abs(2.08e16/2.1e23 - 9.9e-8) < 1e-10
print(f'p305: NP^3={N3:.1f} NP={NP:.4g} P={Pm:.3g} cm N={Nm:.3g}; printed P=9.9e-8 is NP/2.1e23')
assert abs(1/1.00388 - 0.99 - 0.01*0.61) < 5e-5

# Nachtrag: water viscosity at 18.5 C is not printed; solve for the value that gives 4.15e23
D = 0.33/86400


def nach(eta, factor=1.0):
    n3 = 3/(4*pi)*342/0.01*(0.00025/eta)/factor
    np_ = 8.31e7*291.65/(6*pi*eta*D)
    pr = sqrt(n3/np_)
    return pr, np_/pr


for eta in (0.0104, 0.01046, 0.01052):
    a, b = nach(eta)
    _, c = nach(eta, 2.5)
    print(f'eta={eta}: k*/k-1={0.00025/eta:.5f} P={a:.3g} cm N1906={b:.3g} N1911={c:.3g}')
    assert abs(a - 0.78e-7) < 1e-9 and abs(c/b - sqrt(2.5)) < 1e-9
assert abs(4.15*sqrt(2.5) - 6.56) < 0.005
assert abs(2.45/2.5 - 0.98) < 1e-9
print(f'4.15*sqrt(2.5)={4.15*sqrt(2.5):.4f} (printed 6.56)')

# p. 559 and pp. 379-381
RT_N = 8.31e7*290/6e23
for eta in (0.0135, 0.0108):
    l1 = sqrt(RT_N/(3*pi*eta*5e-5))
    print(f'p559 k={eta}: lambda(1 s)={l1*1e4:.2f} um, lambda(60 s)={l1*sqrt(60)*1e4:.2f} um')
assert abs(sqrt(RT_N/(3*pi*0.0135*5e-5)) - 8e-5) < 2e-6
for N in (6e23, 4e23):
    for Pr in (0.05, 5e-5):
        ang = sqrt(8.31e7*290/N/(4*pi*0.0135*Pr**3))
        print(f'p379 N={N:.0e} P={Pr} cm: angle in 1 s = {ang*180/pi*(3600 if Pr > 1e-3 else 1):.3g} {"arcsec" if Pr > 1e-3 else "deg"}')
mub = 2*1*(5e-5)**2/(9*0.01)
assert 4e-8 < mub < 7e-8
print(f'mu*B for 1 um body = {mub:.2g} s')
# p. 375
assert abs(8.31e7*300/(6e23)/1e-8/5e-6 - 1) < 0.3
print(f'p375 M = {8.31e7*300/6e23/1e-8:.3g} (N=6e23), {8.31e7*300/4e23/1e-8:.3g} (N=4e23)')
# Smoluchowski 1906
from math import cos, comb
for n in (1, 2, 7):
    for eps in (0.3, 1.1):
        c = cos(eps)
        J = 1.0
        for i in range(1, n + 1):
            J += 1 + 2*c*(1 - c**i)/(1 - c)
        J8 = n*(1 + c)/(1 - c) + (1 - 2*c - c*c + 2*c**(n + 2))/(1 - c)**2
        assert abs(J - J8) < 1e-9
for n in (4, 10):  # eq (1), p. 763
    assert abs(2*sum(comb(n, m)*(2*m - n) for m in range(n//2, n + 1))/2**n - n*comb(n, n//2)/2**n) < 1e-12
ratio = (1/sqrt(3))/(8/9)  # Einstein 3D / Smoluchowski, unit kT/(pi mu R)
assert abs(ratio - sqrt(27/64)) < 1e-12
assert abs(sqrt(128/27)/sqrt(6*pi) - 8/(9*sqrt(pi))) < 1e-12  # (23)+(24) -> (25)
assert abs((32/243)/(1/18) - 64/27) < 1e-12
assert abs(sqrt(3*pi/8) - 1.085) < 0.001
alpha = 4*pi/3*981/(8.31e7/6.022e23*293)
assert abs(alpha/1.02e17 - 1) < 0.02
print(f"Smoluchowski: (7)=(8), sqrt(27/64)={ratio:.4f}, D ratio 64/27; alpha modern={alpha:.3g}, printed 1.68e17, implies N={1.68e17/alpha*6.022e23:.2g}")
# Sutherland 1905, p. 783 tables: (10^7 D, B, printed 10^6 B^(1/3) D, printed calcul.)
tab = [(166,30,51,44),(132,21,36,50),(167,19.3,44,51),(178,22.7,50,48),(156,29,48,44),(127,38,43,40),(474,8.6,97,73),(154,38,52,40),(101,52,38,37),
       (137,26,41,46),(111,42.5,39,39),(99,52,37,37),(98,59,38,36),(88,75.5,37,33),(88,92,40,32),(98,51,36,37),(87,75,37,33),(79,72,33,34),(80,80,34,33),(73,85,32,32),(75,85,33,32),
       (66,90,30,32),(57,134,29,29),(55,141,29,29),(57,166,31,28),(41,254,26,26),(35.5,374,26,25)]
for d7, B_, prod, calc in tab:
    a = d7*B_**(1/3)/10
    b = 21 + 220/B_**(2/3)
    if abs(a - prod) > 0.75 or abs(b - calc) > 0.75:
        print(f'  Sutherland table: D={d7} B={B_}: product {a:.1f} (printed {prod}), calcul {b:.1f} (printed {calc})')
x_ = 27000/(8 + 12/52.5*(4*7.2 + 8*15.3/14 + 6*23.5/16 + 18*1.5/32))
assert abs(x_ - 1436) < 2 and abs(x_*12/0.525 - 32814) < 40
C_ = (8.31e7*289*(4*pi/3)**(1/3)/(6*pi*0.0111*21e-6))**1.5
print(f'Sutherland: x={x_:.0f}, mass={x_*12/0.525:.0f}; limit 21 with water eta 0.0111 implies C={C_:.2g} (agent inference)')
# Hosking table (Landolt-Boernstein 1905, p. 81): viscosity rise per 1 % sugar at 18.5 C, log interpolation in T
def _at(t, a, b):
    return a[1]*(b[1]/a[1])**((t-a[0])/(b[0]-a[0]))
e1 = _at(18.5, (13.32, 0.01218), (20.00, 0.01031))
e5 = _at(18.5, (12.58, 0.01381), (20.29, 0.01127))
slope = (e5-e1)/4
assert 0.00027 < slope < 0.00029
w_h = 0.00991*(0.01781/0.00991)**((20.72-18.5)/(20.72-0.21))   # Hosking water, p. 76
w_t = _at(18.5, (5.45, 0.01494), (22.02, 0.00955))             # Thorpe and Rodger water
print(f'Hosking 18.5 C: slope 1-5 % {slope:.5f}; water-1 % {e1-w_h:.5f} / {e1-w_t:.5f}; printed 0.00025')
print('PASS')
