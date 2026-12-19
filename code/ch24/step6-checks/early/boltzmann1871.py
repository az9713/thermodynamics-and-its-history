# Smallest-case checks for Boltzmann 1871 (P2 and P3). Exact fractions where possible. Stdlib only.
from fractions import Fraction as F
import math
flags = []

def det(M):
    M = [r[:] for r in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n): M[r][c] -= f*M[i][c]
    return d

# 1. P2 p. 412: the calculation "etwas weitlaeufig ... nicht die mindeste Schwierigkeit" is not shown in the print.
#    Smallest case: two single atoms (masses m, M) in 3D, collision with fixed unit normal n (rational).
n = [F(1,3), F(2,3), F(2,3)]; assert sum(x*x for x in n) == 1
m, M = F(1), F(2)
# map (v1, v2) -> (v1', v2'): v1' = v1 - 2M/(m+M) (n.(v1-v2)) n ; v2' = v2 + 2m/(m+M) (n.(v1-v2)) n
Jm = [[F(0)]*6 for _ in range(6)]
for i in range(3):
    for j in range(3):
        d_ij = F(1) if i == j else F(0)
        Jm[i][j]     = d_ij - 2*M/(m+M)*n[i]*n[j]
        Jm[i][3+j]   =        2*M/(m+M)*n[i]*n[j]
        Jm[3+i][j]   =        2*m/(m+M)*n[i]*n[j]
        Jm[3+i][3+j] = d_ij - 2*m/(m+M)*n[i]*n[j]
dt = det(Jm)
assert abs(dt) == 1, dt
v1 = [F(1), F(-2), F(3)]; v2 = [F(0), F(5,2), F(-1)]
rel = sum(n[i]*(v1[i]-v2[i]) for i in range(3))
w1 = [v1[i] - 2*M/(m+M)*rel*n[i] for i in range(3)]
w2 = [v2[i] + 2*m/(m+M)*rel*n[i] for i in range(3)]
e0 = m*sum(x*x for x in v1) + M*sum(x*x for x in v2); e1 = m*sum(x*x for x in w1) + M*sum(x*x for x in w2)
assert e0 == e1
print(f"hard-sphere-type collision map at fixed normal: 6x6 det = {dt} (|det|=1), vis viva conserved (exact).")
print("  -> the sum stated without calculation on P2 p. 412 holds in this smallest case: measure dv1 dv2 is unchanged; omega-part of the print not tested (needs the geometry of F(p)=b).")

# 2. P2 smallest multi-atom case: molecule A = atoms 1,2 on a line, equal mass m, spring chi=(x2-x1)^2/2 (potential energy, 1871 convention)
mm = F(2); h = F(3, 7)
def phi(x1, x2, u1, u2): return (x2-x1)**2/2 + mm*(u1*u1+u2*u2)/2
# molecule B same. collision: atom 2 of A with atom 1 of B, equal masses -> velocity exchange (instantaneous, positions unchanged)
A = (F(0), F(1,2), F(3), F(-1)); B = (F(5), F(11,2), F(2,3), F(7,5))
before = phi(*A) + phi(*B)
A2 = (A[0], A[1], A[2], B[2]); B2 = (B[0], B[1], A[3], B[3])
after = phi(*A2) + phi(*B2)
assert before == after
# the factor exp(-h phi) f f* is equal before and after (exponent -h*sum, equal sums); Jacobian of the velocity exchange has |det| = 1
Jx = [[F(1) if i == j else F(0) for j in range(4)] for i in range(4)]
Jx[1][1] = F(0); Jx[1][2] = F(1); Jx[2][2] = F(0); Jx[2][1] = F(1)     # swap u2 <-> u1* (indices 1,2 of (u1,u2,u1*,u2*))
assert abs(det(Jx)) == 1
print("two-atom molecules (1D, spring): phi_A + phi_B equal before and after the collision (exact):", before)
print("  eq. (21) factor exp(-h phi) is unchanged by the collision in this smallest case: stationarity PASS. Uniqueness is NOT tested (print p. 415: proof 'bis jetzt noch nicht gelungen').")

# conservation of phi under free motion (print p. 404-405: f function of integrals phi): spring molecule, m du/dt = -dchi/dx
for (x1, x2, u1, u2) in [(F(0), F(1,2), F(3), F(-1)), (F(1,3), F(-2), F(1,5), F(2))]:
    k = x2 - x1
    a1 = +k/mm; a2 = -k/mm                      # forces from chi=(x2-x1)^2/2
    dphi = k*(u2-u1) + mm*(u1*a1 + u2*a2)       # d/dt phi
    assert dphi == 0
print("free motion conserves phi = chi + sum m c^2/2 (exact, two-atom spring molecule).")

# 3. Equal mean vis viva of each atom under exp(-h phi): per axis weight exp(-a u^2), a = h m/2 -> <m u^2/2> = 1/(2h)
for mass in (F(1), F(2), F(7,3)):
    hh = F(5,3)
    a = hh*mass/2
    assert mass*F(1)/(2*a)/2 == F(1)/(2*hh)       # <u^2> = 1/(2a)
print("each atom: <m u^2/2> = 1/(2h) per axis, 3/(2h) in 3D, independent of its mass m (exact): PASS")

# 4. P2 p. 418 numbers
def beta(gamma): return 2/(3*(gamma-1))
assert beta(F(4,3)) == 2
b141 = beta(F(141,100)); b133 = beta(F(133,100))
print(f"gamma = 4/3 -> beta = 2 (two atoms share vis viva equally: 2 x progressive). gamma = 1.33 -> beta = {float(b133):.4f}; gamma = 1.41 -> beta = {float(b141):.4f}; half = {float(b141/2):.4f}")
assert round(float(b141), 2) == 1.63
assert round(float(b141/2), 2) == 0.81
if round(1.63/2, 2) != 0.81:
    print("note: half of the printed 1.63 is 0.815 (round to 0.82 or 0.81 by rule); the print's 0.81 follows from the unrounded 0.8130.")
print("p. 418: printed 1.63 and 0.81 agree with 1.41 under gamma = (3 beta/2 + 1)/(3 beta/2) [beta = total/progressive vis viva]: PASS")

# 5. P3 p. 706: coefficient of dt3 normalises the c1 integral to 1 (print formula, m1 = 1.3, a-chi = 2.1)
def simpson(f, a, b, N=40000):
    hh = (b-a)/N; s = f(a)+f(b)
    for i in range(1, N): s += (4 if i % 2 else 2)*f(a+i*hh)
    return s*hh/3
for lam in (2, 3, 5, 10):
    m1 = 1.3; E = 2.1
    coef = math.gamma(1.5*lam)/(math.gamma(1.5)*math.gamma((3*lam-3)/2))*math.sqrt(m1**3/2)
    cmax = math.sqrt(2*E/m1)
    I = simpson(lambda c: coef*c*c*max(E-m1*c*c/2, 0.0)**((3*lam-5)/2)/E**(1.5*lam-1), 0, cmax)
    assert abs(I-1) < 1e-5, (lam, I)
print("P3 p. 706 dt3 coefficient Gamma(3 lambda/2)/(Gamma(3/2) Gamma((3 lambda-3)/2)) sqrt(m1^3/2) normalises: PASS (lambda = 2, 3, 5, 10)")
# mean vis viva (25): <m1 c1^2/2> = E/lambda
lam = 6; m1 = 1.3; E = 2.1
coef = math.gamma(1.5*lam)/(math.gamma(1.5)*math.gamma((3*lam-3)/2))*math.sqrt(m1**3/2)
cmax = math.sqrt(2*E/m1)
mv = simpson(lambda c: (m1*c*c/2)*coef*c*c*max(E-m1*c*c/2, 0.0)**((3*lam-5)/2)/E**(1.5*lam-1), 0, cmax)
assert abs(mv - E/lam) < 1e-6
print("P3 (25): mean m1 c1^2/2 = (a_n - chi)/lambda for fixed positions: PASS")

# 6. P3 pp. 709-710 limit: [1 - (f'/f) chi1/lambda]^lambda -> exp(-(f'/f) chi1); the print writes exp(+...) in the line before dt5
h_ = 0.7; chi1 = 1.9; lam = 10**6
lim = (1 - h_*chi1/lam)**lam
assert abs(lim - math.exp(-h_*chi1)) < 1e-5
assert abs(lim - math.exp(+h_*chi1)) > 1
print("FLAG: print p. 710 shows e^{(f'/f) chi1} (no minus sign) after the bracket [1 - (f'/f) chi1/lambda]^lambda; the limit is e^{-(f'/f) chi1}, and the next line of the print has e^{-h chi1}. The sign is a printed slip (IMG).")
flags.append("p710 sign")
print("FLAG: print p. 708 dt5 denominator exponent reads 3 lambda/1 - 1 (IMG, zoom): should read 3 lambda/2 - 1 (consistent with (24)).")
flags.append("p708 exponent")

# 7. P3 p. 690: arc-sine example. exact algebra for A = 2 (rational): x = sin t, y = sin 2t -> y^2 = 4 x^2 (1-x^2)
for c, s in [(F(4,5), F(3,5)), (F(12,13), F(5,13)), (F(-8,17), F(15,17))]:    # (cos t, sin t) rational points
    x = s; y = 2*s*c
    assert y*y == 4*x*x*(1-x*x)
print("A = 2 (rational): y^2 = 4 x^2 (1 - x^2), so y takes at most 2 values for a given x: the point (x,y) stays on a curve (exact).")
# irrational A: grid coverage
A_irr = math.sqrt(2); N = 8
def cover(A, T=4000.0, step=0.0137):
    seen = set(); t = 0.0
    while t < T:
        x = math.sin(t); y = math.sin(A*t)
        seen.add((min(int((x+1)/2*N), N-1), min(int((y+1)/2*N), N-1))); t += step
    return len(seen)
c_irr = cover(A_irr); c_rat = cover(2.0)
print(f"cells of an {N}x{N} grid visited: A = sqrt(2): {c_irr} of {N*N}; A = 2: {c_rat} of {N*N}")
assert c_irr == N*N and c_rat < N*N
# time fraction in dx for x = sin t: density 1/(pi sqrt(1-x^2)) (arc-sine law), tested on [0.2, 0.5]
a_, b_ = 0.2, 0.5
frac_exact = (math.asin(b_) - math.asin(a_))/math.pi*2/2    # per half period monotone branch: (asin b - asin a)/(pi/2) /2 per quarter... use direct count below
cnt = 0; tot = 0; t = 0.0
while t < 20000.0:
    x = math.sin(t); tot += 1; cnt += (a_ <= x <= b_); t += 0.0137
emp = cnt/tot; ana = (math.asin(b_) - math.asin(a_))/math.pi
assert abs(emp - ana) < 2e-3, (emp, ana)
print(f"time fraction of x=sin t in [0.2,0.5]: counted {emp:.5f}, arc-sine law {ana:.5f}: PASS")
print("The print does not give this law; it states only that x and y are independent between limits (p. 691).")
print("PASS")
