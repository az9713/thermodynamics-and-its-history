# Section 35.9: every number of the text (standard library only).
import math, random
ok = True
def check(name, a, b, tol):
    global ok
    good = abs(a - b) <= tol * abs(b)
    ok &= good
    print(("ok  " if good else "BAD ") + name, f"{a:.6g}", f"{b:.6g}")

R, N_print, N_mole, c_print = 8.31e7, 6.4e23, 1.29e24, 7.06e-15
kap = R/(2*N_print)
check("kappa printed", kap, 6.49e-17, 2e-3)
check("2 g gram-molecule from 640e18 per mg", 640e18*1000*2.016, N_mole, 2e-3)
check("kappa with 1,29e24", R/(2*N_mole), 3.22e-17, 3e-3)
kap_now = 1.380649e-16/2
check("kappa present", kap_now, 6.90e-17, 2e-3)
check("print below present by 6 percent", 1-kap/kap_now, 0.06, 0.05)

edge = lambda k, c, q=1.0: 2*(k/(q*c))**(1/3)
check("edge constant printed", edge(kap, c_print), 0.4190, 1e-3)
check("edge constant, printed kappa", edge(6.5e-17, c_print), 0.4192, 1e-4)
check("edge constant, recomputed kappa 6.49e-17", edge(6.49e-17, c_print), 0.4190, 1e-4)
check("Thiesen, Log sigma1 = 15bar,849", 10**(0.849-15), c_print, 1e-3)
check("edge q=0.1", edge(kap, c_print, 0.1), 0.90, 5e-3)
check("ratio 0,42/0,293", 0.42/0.293, 1.43, 3e-3)
check("edge with 1,29e24", edge(R/(2*N_mole), c_print), 0.33, 1e-2)
check("edge with later constants", edge(kap_now, 7.5657e-15), 0.42, 5e-3)

# (35.483)-(35.484), the two entropies: difference -> ln(pi n)/2 - ln 2h
h = 0.7
for n in (10**3, 10**5):
    x = n/2
    E = n/(4*h)
    diff = x + math.lgamma(x) - x*math.log(2*h) - (x-1)*math.log(E)
    check(f"entropy difference/2kappa, n={n}", diff, 0.5*math.log(math.pi*n) - math.log(2*h), 2e-2)

# (35.489): mean kinetic energy 3 kappa T
random.seed(2)
k, T, m = 0.5, 2.0, 3.0
s = math.sqrt(2*k*T/m)
ke = sum(m/2*sum(random.gauss(0, s)**2 for _ in range(3)) for _ in range(300000))/300000
check("mean kinetic energy", ke, 3*k*T, 1e-2)

# (35.493) on an n-square density by quadrature: mean square = 2 kappa T^2 dE/dT
def moments(T, n=8, k=0.5):
    dE, top = 0.002, 120.0
    w = [(i*dE, (i*dE)**(n/2-1)*math.exp(-i*dE/(2*k*T))) for i in range(1, int(top/dE))]
    Z = sum(b for _, b in w)
    m1 = sum(a*b for a, b in w)/Z; m2 = sum(a*a*b for a, b in w)/Z
    return m1, m2 - m1*m1
e = 1e-3
var = moments(2.0)[1]
check("fluctuation formula", var, 2*0.5*4.0*(moments(2.0+e)[0]-moments(2.0-e)[0])/(2*e), 1e-4)

# (35.488): measure-preserving permutation of cells, P(b small) <= K delta
random.seed(3)
sizes = [1, 3, 10, 30, 100, 300, 1000]
cells = [i for i, s_ in enumerate(sizes) for _ in range(s_)]
for _ in range(200):
    perm = cells[:]; random.shuffle(perm)
    a = 6
    start = [perm[j] for j, c_ in enumerate(cells) if c_ == a]
    delta = 0.05
    p = sum(sizes[b] <= delta*sizes[a] for b in start)/len(start)
    ok &= p <= len(sizes)*delta
print("    (35.488) 200 volume-keeping maps checked")
dk = -(1e20/2 - 1)*math.log1p(-1e-16)
check("Delta/2kappa for n=1e20, fraction 1e-8", dk, 5000, 1e-3)
ok &= math.log(1e20) - dk < -4900
print("PASS" if ok else "FAIL")
