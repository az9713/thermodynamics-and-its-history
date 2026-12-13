"""Helmholtz 1847, Ueber die Erhaltung der Kraft, chapters I and II (pp. 10 to 19 of the first printing).
SymPy re-derivation of each algebra step of the proof. Symbols as the pamphlet defines them.
Prints PASS on the last line if every check holds. A check that fails raises AssertionError.
Run: python -X utf8 -I proof_steps.py
"""
import sympy as sp

t = sp.symbols('t', real=True)
m = sp.symbols('m', positive=True)

# ---- Step [p11-a]: eq. 1) and 2) of chapter I ---------------------------------------------------
# Pamphlet p. 11: u = dx/dt, v = dy/dt, w = dz/dt; X = m du/dt, Y = m dv/dt, Z = m dw/dt; q^2 = u^2+v^2+w^2.
x, y, z = [sp.Function(n)(t) for n in 'xyz']
u, v, w = x.diff(t), y.diff(t), z.diff(t)
X, Y, Z = m * u.diff(t), m * v.diff(t), m * w.diff(t)
q2 = u**2 + v**2 + w**2
# d(q^2) = 2u du + 2v dv + 2w dw   (p. 11)
lhs = q2.diff(t)
assert sp.simplify(lhs - (2*u*u.diff(t) + 2*v*v.diff(t) + 2*w*w.diff(t))) == 0
# eq. 2): d(q^2) = (2X/m) dx + (2Y/m) dy + (2Z/m) dz   (substituting u = dx/dt and du = X dt / m)
rhs = (2*X/m)*x.diff(t) + (2*Y/m)*y.diff(t) + (2*Z/m)*z.diff(t)
assert sp.simplify(lhs - rhs) == 0
print('[p11-a] eq. 2) follows from the equations of motion: PASS')

# ---- Step [p11-b]: from "q^2 is a function of x,y,z only" to the force components ---------------
# If q^2 = F(x,y,z) along every motion, then dF/dt = F_x u + F_y v + F_w w must equal eq. 2)/dt.
F = sp.Function('F')
Fx = sp.symbols('F_x F_y F_z')
ux, vy, wz = sp.symbols('u v w')
Xs, Ys, Zs = sp.symbols('X Y Z')
# coefficient comparison for arbitrary (u, v, w):  F_x u + F_y v + F_z w = (2X/m) u + (2Y/m) v + (2Z/m) w
diff = (Fx[0]*ux + Fx[1]*vy + Fx[2]*wz) - ((2*Xs/m)*ux + (2*Ys/m)*vy + (2*Zs/m)*wz)
poly = sp.Poly(sp.expand(diff), ux, vy, wz)
sol = sp.solve(poly.coeffs(), [Xs, Ys, Zs], dict=True)[0]
assert sp.simplify(sol[Xs] - m*Fx[0]/2) == 0 and sp.simplify(sol[Ys] - m*Fx[1]/2) == 0 and sp.simplify(sol[Zs] - m*Fx[2]/2) == 0
print('[p11-b] d(q^2)/dx = 2X/m etc. follows IF dx, dy, dz are arbitrary (u, v, w arbitrary at a point). GAP-G1: the pamphlet says "für jedes beliebige dx, dy, dz" and does not say that the principle must hold for every initial velocity at the point.')

# ---- Step [p12]: the converse, X = (x/z) Z and Y = (y/z) Z -----------------------------------
# eq. 3): 2X dx + 2Y dy + 2Z dz = 0 whenever x dx + y dy + z dz = 0.
xx, yy, zz, dx, dy = sp.symbols('x y z dx dy')
X_, Y_, Z_ = sp.symbols('X Y Z')
dz = -(xx*dx + yy*dy)/zz
expr = sp.expand(X_*dx + Y_*dy + Z_*dz)
c_dx = sp.simplify(expr.coeff(dx))
c_dy = sp.simplify(expr.coeff(dy))
# pamphlet: (X - (x/z) Z) dx + (Y - (y/z) Z) dy = 0
assert sp.simplify(c_dx - (X_ - xx/zz*Z_)) == 0
assert sp.simplify(c_dy - (Y_ - yy/zz*Z_)) == 0
sol = sp.solve([c_dx, c_dy], [X_, Y_], dict=True)[0]
assert sp.simplify(sol[X_] - xx/zz*Z_) == 0 and sp.simplify(sol[Y_] - yy/zz*Z_) == 0
# the resultant (X, Y, Z) = (Z/z)(x, y, z): parallel to the radius vector
rvec = sp.Matrix([xx, yy, zz])
fvec = sp.Matrix([sol[X_], sol[Y_], Z_])
assert sp.simplify(fvec.cross(rvec)) == sp.zeros(3, 1)
print('[p12] X = (x/z) Z, Y = (y/z) Z, so the force is parallel to the radius vector from a: follows from eq. 3). GAP-G2: eq. 3) assumes that q^2 depends on r alone; the page gives only "Da nun die Lage von m ... nur noch der Entfernung ma nach bestimmt ist".')

# ---- Step [p13]: eq. 1) to eq. 2) of chapter II ---------------------------------------------
r = sp.sqrt(xx**2 + yy**2 + zz**2)
phi = sp.Function('phi')
dxs, dys, dzs = sp.symbols('dx dy dz')
Xc, Yc, Zc = -xx/r*phi(r), -yy/r*phi(r), -zz/r*phi(r)
md_q2 = 2*Xc*dxs + 2*Yc*dys + 2*Zc*dzs                  # m d(q^2), eq. 3) of chapter I
dr = (xx*dxs + yy*dys + zz*dzs)/r                          # dr from r dr = x dx + y dy + z dz
assert sp.simplify(md_q2 - (-2*phi(r)*dr)) == 0            # "1/2 m d(q^2) = - phi dr"
print('[p13-a] (1/2) m d(q^2) = - phi dr follows: PASS')
# eq. 2): (1/2) m Q^2 - (1/2) m q^2 = - int_r^R phi dr. Test with phi = k / s^2 and with phi = k s (Hooke).
s, k, R_, r_ = sp.symbols('s k R r', positive=True)
for ph in (k/s**2, k*s, k/s**3):
    # exact check that the integral of d((1/2) m q^2) = -phi ds between r and R is the antiderivative difference
    Phi = sp.integrate(ph, s)
    val = -(Phi.subs(s, R_) - Phi.subs(s, r_))
    assert sp.simplify(val - (-sp.integrate(ph, (s, r_, R_)))) == 0
print('[p13-b] eq. 2) by integration of [p13-a] from r to R follows (the pamphlet does not state that phi must be integrable on [r, R]: GAP-G3).')
# GAP-G3: the integral over [0, R] of phi = k/s^2 diverges, but p. 14 writes int_0^R phi dr as "noch vorhandene Spannkräfte"
div = sp.integrate(k/s**2, (s, 0, R_))
assert div == sp.oo
print('[p14] int_0^R k/s^2 ds = oo: the sum of the Spannkräfte between r = 0 and r = R is infinite for the inverse-square law that the pamphlet cites on p. 20. GAP-G3.')

# ---- Step [p15-p17]: the system of N points, eq. 3) -------------------------------------------
# Three points with symmetric central forces phi_ab = phi_ba (the pamphlet writes one phi_ab for the pair, p. 15).
N = 3
pos = [sp.symbols(f'x{i} y{i} z{i}') for i in range(N)]
vel = [sp.symbols(f'u{i} v{i} w{i}') for i in range(N)]
phis = {}
for a in range(N):
    for b in range(a+1, N):
        phis[(a, b)] = phis[(b, a)] = sp.Symbol(f'phi{a}{b}')
def rab(a, b):
    return sp.sqrt(sum((pos[a][c]-pos[b][c])**2 for c in range(3)))
# m_n du_n/dt = sum_a (x_a - x_n) phi_an / r_an   (p. 15); multiply by dx_n = u_n dt, add the three components and all n:
# left side: sum_n m_n (u du + v dv + w dw)/dt = sum_n (1/2) m_n d(q_n^2)/dt
lhs = 0
for n in range(N):
    for a in range(N):
        if a == n:
            continue
        lhs += sum((pos[a][c]-pos[n][c])*vel[n][c] for c in range(3)) * phis[(a, n)]/rab(a, n)
# right side of eq. 3): - sum over pairs of phi_ab dr_ab/dt, with dr/dt = sum_c (x_a - x_b)(u_a - u_b)/r
rhs = 0
for a in range(N):
    for b in range(a+1, N):
        drdt = sum((pos[a][c]-pos[b][c])*(vel[a][c]-vel[b][c]) for c in range(3))/rab(a, b)
        rhs += -phis[(a, b)]*drdt
# the identity needs phi_ab = phi_ba (action equals reaction in the notation)
assert sp.simplify(sp.expand(lhs - rhs)) == 0
print('[p16] eq. 3): sum (1/2) m_a d(q_a^2) = - sum over pairs phi_ab dr_ab follows for N = 3 with phi_ab = phi_ba: PASS')
# if phi_ab != phi_ba the identity fails: test with an extra symbol
e = sp.Symbol('e')
lhs_bad = lhs.subs(phis[(0, 1)], phis[(0, 1)])  # placeholder (same)
phi01b = sp.Symbol('phi01b')
lhs2 = 0
for n in range(N):
    for a in range(N):
        if a == n:
            continue
        ph = phis[(a, n)]
        if (a, n) == (1, 0):
            ph = phi01b
        lhs2 += sum((pos[a][c]-pos[n][c])*vel[n][c] for c in range(3)) * ph/rab(a, n)
assert sp.simplify(sp.expand(lhs2 - rhs)) != 0
print('[p15] the pair identity uses phi_ab = phi_ba (equal action and reaction, not stated as an assumption on pp. 15 to 16). GAP-G4.')

# ---- numerical check of eq. 4) with the inverse-square law (two bodies, RK4) --------------------
import math
def accel(p, mm, k0):
    dx_ = p[1][0]-p[0][0]; dy_ = p[1][1]-p[0][1]
    rr = math.hypot(dx_, dy_)
    f = k0*mm[0]*mm[1]/rr**2
    ax0 = f*dx_/rr/mm[0]; ay0 = f*dy_/rr/mm[0]
    return [(ax0, ay0), (-f*dx_/rr/mm[1], -f*dy_/rr/mm[1])]
def energy(p, vv, mm, k0):
    T = sum(0.5*mm[i]*(vv[i][0]**2 + vv[i][1]**2) for i in range(2))
    rr = math.hypot(p[1][0]-p[0][0], p[1][1]-p[0][1])
    V = -k0*mm[0]*mm[1]/rr   # = - int_r^infinity? sign: loss of Spannkraft = gain of lebendige Kraft (eq. 4)
    return T + V
mm = [1.0, 2.0]; k0 = 1.0
p = [[0.0, 0.0], [1.0, 0.0]]; vv = [[0.0, -1.0], [0.0, 0.5]]
E0 = energy(p, vv, mm, k0)
h = 1e-3
for step in range(20000):
    def f(state):
        pp = [[state[0], state[1]], [state[2], state[3]]]
        a_ = accel(pp, mm, k0)
        return [state[4], state[5], state[6], state[7], a_[0][0], a_[0][1], a_[1][0], a_[1][1]]
    s0 = [p[0][0], p[0][1], p[1][0], p[1][1], vv[0][0], vv[0][1], vv[1][0], vv[1][1]]
    k1 = f(s0)
    k2 = f([s0[i]+h/2*k1[i] for i in range(8)])
    k3 = f([s0[i]+h/2*k2[i] for i in range(8)])
    k4 = f([s0[i]+h*k3[i] for i in range(8)])
    s1 = [s0[i]+h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(8)]
    p = [[s1[0], s1[1]], [s1[2], s1[3]]]; vv = [[s1[4], s1[5]], [s1[6], s1[7]]]
E1 = energy(p, vv, mm, k0)
print('[eq.4] T + V before = %.9f, after 20 time units = %.9f, difference %.2e' % (E0, E1, E1-E0))
assert abs(E1-E0) < 1e-7

# ---- Step [p18]: eq. 6) and 7) ---------------------------------------------------------------
# eq. 3) with q_a = 0 and dq_a = 0 gives sum phi_ab dr_ab = 0: immediate from eq. 3).
print('[p18] eq. 6): from eq. 3) with all dq_a = 0 the right side is 0: follows (one line). The statement that the statics laws follow is called "bekannt", not proved.')
print('[p19] "Kräfte, welche zwei Puncte einer festen geraden Linie angreifen, halten sich aber nur im Gleichgewicht, wenn sie in dieser Linie selbst liegen, gleich und entgegengesetzt gerichtet sind": a statics proposition used, not derived. GAP-G5: eq. 6) and 7) are written for central forces already; the argument of pp. 18 to 19 therefore does not prove independently that equilibrium forces are central.')
print('PASS')
