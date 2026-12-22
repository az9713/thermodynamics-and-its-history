# Section 31.1: every number of the text, the equations (31.3)-(31.14) and the worked exercise.
import datetime as dt
import math, random
import sympy as sp

# dates and ages
assert dt.date(1891, 9, 24).strftime("%A") == "Thursday"
born = dt.date(1858, 4, 23)
assert (dt.date(1891, 9, 24) - born).days // 365 == 33
assert 1945 - 1879 == 66 and 1891 - 1879 == 12 and 1886 - 1881 == 5
halle, note94 = dt.date(1891, 9, 24), dt.date(1894, 5, 5)
assert (note94 - halle).days < 3 * 365

# (31.3)-(31.4): reversible isotherm work, adiabat
T, V, C, B = sp.symbols('T V C B', positive=True)
S = C*sp.log(T) + B*sp.log(V)
assert sp.diff(S, T) == C/T and sp.diff(S, V) == B/V          # dS = dQ/T with dQ = C dT + B T dV/V
# (31.5): V* < V_B exactly when S_B > S_A
random.seed(1)
for _ in range(2000):
    c, b = random.uniform(1, 50), random.uniform(1, 50)
    TA, VA, TB, VB = (random.uniform(1, 10) for _ in range(4))
    SA, SB = c*math.log(TA) + b*math.log(VA), c*math.log(TB) + b*math.log(VB)
    Vs = math.exp((SA - c*math.log(TB))/b)
    assert (Vs < VB) == (SB > SA)
# (31.7): every split of a given sum is reached with gas 2 at fixed volume
for _ in range(500):
    C1, C2, B1, B2 = (random.uniform(5, 50) for _ in range(4))
    Sig, s1, V2 = random.uniform(-30, 30), random.uniform(-30, 30), random.uniform(0.5, 5)
    lnT = (Sig - s1 - B2*math.log(V2))/C2
    lnV1 = (s1 - C1*lnT)/B1
    assert abs(C1*lnT + B1*lnV1 - s1) < 1e-9 and abs(C2*lnT + B2*math.log(V2) - (Sig - s1)) < 1e-9
# (31.8): gases 2..N and T1 back at the start, sum smaller -> V1 smaller
for _ in range(500):
    C1, B1 = (random.uniform(5, 50) for _ in range(2))
    T1, V1, deficit = random.uniform(1, 10), random.uniform(1, 10), random.uniform(1e-3, 30)
    V1new = math.exp((C1*math.log(T1) + B1*math.log(V1) - deficit - C1*math.log(T1))/B1)
    assert V1new < V1
# (31.11): van der Waals gas (one phase), S(U,V) rises with U, so smaller S at equal V means smaller U
def S_vdw(U, V):  # c_v = 3, R = a = b = 1, one mole
    return 3*math.log((U + 1/V)/3) + math.log(V - 1)
for _ in range(500):
    UA, VA, UB, VB = random.uniform(5, 50), random.uniform(2, 20), random.uniform(5, 50), random.uniform(2, 20)
    if S_vdw(UB, VB) > S_vdw(UA, VA):
        Us = 3*math.exp((S_vdw(UA, VA) - math.log(VB - 1))/3) - 1/VB
        assert abs(S_vdw(Us, VB) - S_vdw(UA, VA)) < 1e-9 and Us < UB
# recurrence sentence of subsection 2: a rotation of the circle returns closer than any chosen distance
x, k = math.sqrt(2) % 1, 1
for eps in (1e-1, 1e-3, 1e-5):
    while min((k*x) % 1, 1 - (k*x) % 1) >= eps:
        k += 1
# (31.9): ln(1-x) <= -x for x < 1, both signs
assert all(math.log1p(-x) <= -x + 1e-15 for x in [k/1000 for k in range(-5000, 1000)])
# (31.10): (dU + p dV)/T exact for a van der Waals gas as a non-ideal test
a, bb, n, R, cv = sp.symbols('a b n R c_v', positive=True)
U = n*cv*T - a*n**2/V
p = n*R*T/(V - n*bb) - a*n**2/V**2
assert sp.simplify(sp.diff(sp.diff(U, T)/T, V) - sp.diff((sp.diff(U, V) + p)/T, T)) == 0

# (31.12): free expansion, one mole
R = 8.314462618
dS = R*math.log(2); W = R*300*math.log(2)
print("free expansion dS = %.3f J/K, W = %.0f J" % (dS, W))
assert round(dS, 3) == 5.763 and round(W) == 1729

def two_bodies(C1, C2, T1, T2):
    f = lambda Q: C1*math.log1p(-Q/(C1*T1)) + C2*math.log1p(Q/(C2*T2))
    Qm = C1*C2*(T1 - T2)/(C1 + C2)
    Tf = (C1*T1 + C2*T2)/(C1 + C2)
    lo, hi = Qm, C1*T1*(1 - 1e-12)            # f(lo) > 0 > f(hi)
    assert f(lo) > 0 > f(hi)
    for _ in range(200):
        m = (lo + hi)/2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return f, Qm, Tf, f(Qm), lo, T1 - lo/C1, T2 + lo/C2

# (31.13)-(31.14): the numbers of the text
f, Qm, Tf, top, Q0, Ta, Tb = two_bodies(100, 200, 400, 300)
print("Q*=%.1f Tf=%.2f dSmax=%.4f Q0=%.1f T1=%.3f T2=%.3f" % (Qm, Tf, top, Q0, Ta, Tb))
assert round(Qm) == 6667 and round(Tf, 1) == 333.3 and "%.3f" % top == "2.840"
assert round(Q0) == 12915 and round(Ta, 1) == 270.8 and round(Tb, 1) == 364.6
assert abs((1 - Q0/40000)*(1 + Q0/60000)**2 - 1) < 1e-9
assert Ta < Tb                                  # beyond Q* the second body is the hotter
Q, c1, c2, t1, t2 = sp.symbols('Q c1 c2 t1 t2', positive=True)
F = c1*sp.log(1 - Q/(c1*t1)) + c2*sp.log(1 + Q/(c2*t2))
assert sp.simplify(sp.diff(F, Q) - (1/(t2 + Q/c2) - 1/(t1 - Q/c1))) == 0
assert sp.simplify(sp.diff(F, Q).subs(Q, c1*c2*(t1 - t2)/(c1 + c2))) == 0

# equal heat capacities: at the second zero the temperatures are exchanged
f, Qm, Tf, top, Q0, Ta, Tb = two_bodies(100, 100, 400, 300)
assert abs(Q0 - 10000) < 1e-6 and abs(Ta - 300) < 1e-6 and abs(Tb - 400) < 1e-6

# worked exercise: C1=200, C2=100, T1=500, T2=200
f, Qm, Tf, top, Q0, Ta, Tb = two_bodies(200, 100, 500, 200)
x = (9 - math.sqrt(21))/10
print("exercise Q*=%.0f Tf=%.1f dSmax=%.3f Q0=%.0f T1=%.2f T2=%.2f" % (Qm, Tf, top, Q0, Ta, Tb))
assert round(Qm) == 20000 and round(Tf) == 400 and "%.2f" % top == "24.69"
assert abs(Q0 - 100000*x) < 1e-6 and round(Q0) == 44174 and "%.1f" % Ta == "279.1" and "%.1f" % Tb == "641.7"
print("PASS")
