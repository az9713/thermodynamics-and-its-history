"""ep226_lecture.py: the Bakerian lecture of 8 Feb 1866 (ch22/ep226.md): the motion of the air between the disks, the edge strip, the reduction,
the forty experiments, the erratum, the tests of pressure, temperature and slip, the values, Meyer. Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep226_lecture.py   (sympy, mpmath, numpy)"""
import datetime as dt
import math
import mpmath as mp
import numpy as np
import sympy as sp

N_ = 0


def ok(c, m=""):
    global N_
    N_ += 1
    if not c:
        import sys
        raise SystemExit("FAIL line %d: %s" % (sys._getframe(1).f_lineno, m,))


D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
# ---- dates
for d, w in [(D(1865, 11, 23), "Thu"), (D(1866, 2, 8), "Thu"), (D(1866, 2, 6), "Tue"), (D(1865, 12, 7), "Thu"), (D(1865, 5, 9), "Tue")]:
    ok(WD[d.weekday()] == w, (d, w))
ok((D(1866, 2, 8) - D(1865, 11, 23)).days == 77 and (D(1866, 2, 8) - D(1866, 2, 6)).days == 2)
ok((D(1865, 12, 7) - D(1865, 11, 23)).days == 14 and (D(1866, 2, 8) - D(1865, 12, 7)).days == 63)

# ---- (22.302) the equation of the strata and the roots p, q
rho, mu_, l_, n_, y, t = sp.symbols("rho mu l n y t", positive=True)
p, q = sp.symbols("p q", real=True)
s = -l_ + sp.I * n_
sig = p + sp.I * q
theta = sp.exp(s * t) * sp.sinh(sig * y)                       # the complex form of (5): Re of 2 e^{st} sinh(sigma y)
res = sp.simplify(sp.diff(theta, t, 2) * rho - mu_ * sp.diff(theta, y, 2, t, 1))
# res = e^{st} s sinh(sig y) (rho s - mu sig^2): zero iff sig^2 = rho s/mu
ok(sp.simplify(res - sp.exp(s * t) * s * sp.sinh(sig * y) * (rho * s - mu_ * sig ** 2)) == 0)
for pv, qv, lv, nv, rv, mv in [(1.3, 0.7, 0.2, 0.9, 2.0, 0.5)]:
    # choose rho so that 2pq = rho n / mu ; then p^2 - q^2 must be -rho l / mu only for l determined; test the algebra on sigma^2 = rho s/mu
    sg = mp.sqrt(rv * mp.mpc(-lv, nv) / mv)
    pp, qq = sg.real, sg.imag
    ok(abs(2 * pp * qq - rv * nv / mv) < 1e-12 and abs((pp ** 2 - qq ** 2) + rv * lv / mv) < 1e-12)   # (6) and (7) with the sign MINUS

# ---- (22.303) the boundary condition gives (8); the series (9)
pv, qv, lv, nv, bv = 0.8, 0.45, 0.3, 0.9, 1.1
sg = mp.mpc(pv, qv); ss = mp.mpc(-lv, nv)
lhs = (ss * sg * mp.coth(sg * bv)).imag * (mp.cosh(2 * pv * bv) - mp.cos(2 * qv * bv))
rhs = ((pv * nv - lv * qv) * mp.sinh(2 * pv * bv) + (qv * nv + lv * pv) * mp.sin(2 * qv * bv))
ok(abs(lhs - rhs) < 1e-12, (lhs, rhs))                          # the identity behind (8)
c = sp.symbols("c", positive=True); z = sp.symbols("z")
G = sp.series(sp.sqrt(z) * sp.cosh(sp.sqrt(z)) / sp.sinh(sp.sqrt(z)), z, 0, 5).removeO()
ok(sp.expand(G - (1 + z / 3 - z ** 2 / 45 + 2 * z ** 3 / 945 - z ** 4 / 4725)) == 0, G)
lx, nx = sp.symbols("lx nx", real=True)
sx = -lx + sp.I * nx
R = sp.expand(sp.im(sp.expand(sx * G.subs(z, c * sx / 4))) / nx)
co = [sp.simplify(R.coeff(c, k)) for k in range(5)]
ok(co[0] == 1)
ok(sp.simplify(co[1] + lx / sp.factorial(3)) == 0)                                                    # -(1/3!) c l
ok(sp.simplify(co[2] - (nx ** 2 - 3 * lx ** 2) / sp.factorial(6)) == 0)                               # (1/6!) c^2 (n^2 - 3 l^2)
ok(sp.simplify(co[3] - sp.Rational(2, 3) * (nx ** 2 * lx - lx ** 3) / sp.factorial(7)) == 0)          # (1/7!)(2/3) c^3 (n^2 l - l^3)
ok(sp.simplify(co[4] - (-3 * nx ** 4 + 30 * nx ** 2 * lx ** 2 - 15 * lx ** 4) / sp.factorial(10)) == 0)   # the c^4 term of this book
printed4 = (sp.Rational(7, 16) * nx ** 4 + sp.Rational(215, 16) * nx ** 2 * lx ** 2 - sp.Rational(145, 4) * lx ** 4) / sp.factorial(10)
ok(sp.simplify(co[4] - printed4) != 0)                                                                  # the printed c^4 term differs
# the numerical example of p. 260 (t = 36 s from rest to rest, 1 inch, 29.9 inches): c from the third term
nn = math.pi / 36
cn = math.sqrt(0.24866 * 720)
c1 = cn / nn
ok(abs(cn - 13.38) < 0.01, cn)
l1 = 0.00508 * 6 / c1                                                   # second term -c l/6 = -.00508
t4 = (2 / 3) * c1 ** 3 * (nn ** 2 * l1) / math.factorial(7)
t5p = (7 / 16) * c1 ** 4 * nn ** 4 / math.factorial(10)
t5 = -3 * c1 ** 4 * nn ** 4 / math.factorial(10)
ok(abs(t4 - 0.00072) < 0.00005 and abs(t5p - 0.00386) < 0.00001, (t4, t5p))
ok(abs(1.0 - 0.00508 + 0.24866 + 0.00072 + 0.00386 - 1.24816) < 1e-9 and abs(1.0 - 0.0002448 + 0.0005768 + 0.00000008 + 0.00000002 - 1.0003321) < 2e-7)
ok(abs(1 - 0.000858 + 0.000278 - (1 - 0.00058)) < 1e-6)
mp.mp.dps = 30
sN = mp.mpc(-l1, nn)
zN = c1 * sN / 4
exact = (sN * mp.sqrt(zN) * mp.coth(mp.sqrt(zN))).imag / nn
ok(abs(exact - 1.2204) < 0.0002, exact)                                                                 # exact bracket 1.2204
ok(abs(1 - 0.00508 + 0.24866 + 0.00072 + t5 - 1.2178) < 0.0005, t5)                                    # the series with this book's c^4 term
ok(abs(1.24816 / exact - 1) > 0.02 and abs(1.24816 / exact - 1) < 0.025)                               # the printed sum is 2.3 per cent above it

# ---- (22.304) the edge strip, (17) to (19)
v0, b, bet = sp.symbols("v0 b beta", positive=True)
w0 = 1 - 2 * v0 / sp.pi                                              # w on the curve v = v0 (w = 1 - 2v/pi, see ep225)
alpha_formula = lambda h, B: (2 * (h + B) / math.pi) * math.log(2 * math.sin(math.pi * h / (2 * (h + B))))   # (19) with h = b - beta, b = h + B
for h, B in [(0.683, 0.038), (0.425, 0.038), (0.1847, 0.038), (1.0, 0.114), (0.5, 0.114)]:
    bb = h + B
    w0n = h / bb                                                      # the curve has w = (b - beta)/b so that its distance from the fixed plate is b - beta
    v0n = math.pi * (1 - w0n) / 2
    xv = (2 * bb / math.pi) * math.log(math.cos(v0n))                   # the vertex of the curve, x' = (2b/pi) ln r, r = cos v0 on y = 0
    alp = xv + (2 * bb / math.pi) * math.log(2)
    ok(abs(alp - alpha_formula(h, B)) < 1e-12, (h, B))
r = 5.28
pi2r4 = math.pi / 2 * r ** 4
ok(round(pi2r4, 2) == 1220.83)
EDGEp = [446.09, 235.0, 292.95, 186.7, 86.1]
H = [1.0, 0.5, 0.683, 0.425, 0.1847]
BETA = [0.114, 0.114, 0.038, 0.038, 0.038]
for e, h, B, tol in zip(EDGEp, H, BETA, [0.0005, 0.0005, 0.0006, 0.0006, 0.0006]):
    calc = 2 * math.pi * r ** 3 * alpha_formula(h, B)
    ok(abs(calc / e - 1) < tol, (h, B, calc, e))                      # 446.13, 234.99, 292.80, 186.69, 86.12: three disks in contact have a half-thickness of 3 x .038
ok(abs(3 * 0.076 / 2 - 0.114) < 1e-12)
for B in (0.038,):                                                     # with the half-thickness .038 for the contact stack the print is not reproduced
    ok(abs(2 * math.pi * r ** 3 * alpha_formula(1.0, B) / 446.09 - 1) > 0.05)
WHOLE = [1558.9, 1347.8, 1405.75, 1299.5, 1198.9]
for e, wl in zip(EDGEp, WHOLE):
    ok(abs(1112.8 + e - wl) < 0.011)
LEAHY = [(pi2r4 + e) / wl for e, wl in zip(EDGEp, WHOLE)]
ok(round(min(LEAHY), 4) == 1.0693 and round(max(LEAHY), 4) == 1.0901)
ok(abs(pi2r4 - 1112.8 - 108.03) < 0.01 and round(1112.8 / pi2r4, 4) == 0.9115)
rprint = (1112.8 / (math.pi / 2)) ** 0.25                               # radius that would give 1112.8
ok(abs(rprint - 5.1591) < 0.0005 and abs(2 * rprint - 10.318) < 0.001)

# ---- (22.305) the reduction: Q
Iv = 175337.0
NN = [2, 2, 6, 6, 6]
Qp = [0.003815, 0.007398, 0.015110, 0.022448, 0.047640]
Qc = [N * A / (2 * Iv * h * math.log(10)) for N, A, h in zip(NN, WHOLE, H)]
ratio = [a / b_ for a, b_ in zip(Qp, Qc)]
for k in (0, 2, 3, 4):
    ok(abs(ratio[k] - 1 / 1.012) < 0.0006, (k, ratio[k]))
ok(abs(ratio[1] - 1.108) < 0.001, ratio[1])                              # case 2 does not follow
ok(round(1 / 1.012, 4) == 0.9881)
q1 = [x / Qp[0] for x in Qp]
ok(max(abs(a - b_) / b_ for a, b_ in zip(q1, [1, 2, 4, 6, 12])) < 0.0411 and max(abs(a - b_) / b_ for a, b_ in zip(q1, [1, 2, 4, 6, 12])) > 0.0405)  # "roughly 1, 2, 4, 6, 12"
ok(7 + 6 + 6 + 9 + 12 == 40)

# ---- (22.306) Table III and the combination
ROWS = [(3, 1, 6.3647, 'K1', 0.00023167, 0.00022779), (3, 2, 11.2893, 'K1', 0.00028280, 0.00030214), (6, 4, 71.2412, 'K1', 0.00135467, 0.00133897),
        (4, 1, 8.7221, 'K2', 0.00034562, 0.00034127), (3, 2, 11.6680, 'K2', 0.00031505, 0.00033335), (12, 5, 297.7880, 'K2', 0.00511708, 0.00512666),
        (3, 4, 36.0551, 'K2', 0.00069607, 0.00070159), (6, 3, 48.8911, 'K2', 0.00108215, 0.00105333)]
ok(sum(r_[0] for r_ in ROWS) == 40)
m0, K1, K2 = 1.510e-5, 4.39e-5, 5.24e-5
worst = 0
for Nx, arr, cf, kk, obs, calc in ROWS:
    cc = cf * m0 + Nx * (K1 if kk == 'K1' else K2)
    worst = max(worst, abs(cc / calc - 1))
ok(worst < 0.0007, worst)                                              # the column "result of calculation" is rebuilt from m, K1, K2
ok(abs(1.510 / 1.492 - 1 - 0.012) < 0.0003)
res = [(o - c_) / c_ * 100 for (_, _, _, _, o, c_) in ROWS]
ok(round(min(res), 1) == -6.4 and round(res[4], 1) == -5.5 and round(res[7], 1) == 2.7, res)


def fit(f=None, weights=None):
    Amat = np.array([[cf * (f[arr - 1] if f else 1.0), Nx if kk == 'K1' else 0, Nx if kk == 'K2' else 0] for Nx, arr, cf, kk, _, _ in ROWS])
    yv = np.array([o for *_, o, _ in ROWS])
    w = np.ones(len(ROWS)) if weights is None else np.array(weights)
    sol, *_ = np.linalg.lstsq(Amat * w[:, None], yv * w, rcond=None)
    return sol


calc_col = [c_ for *_, c_ in ROWS]
u0 = fit()[0]
w0_ = fit(weights=[1 / c_ for c_ in calc_col])[0]
ok(abs(u0 / 1.510e-5 - 1 + 0.0052) < 0.0005 and abs(w0_ / 1.510e-5 - 1 - 0.0012) < 0.0005, (u0, w0_))
uL = fit(f=LEAHY)[0]
wL = fit(f=LEAHY, weights=[1 / c_ for c_ in calc_col])[0]
ok(abs(uL / u0 - 0.9144) < 0.0006 and abs(wL / w0_ - 0.9191) < 0.0006, (uL / u0, wL / w0_))

# ---- Table IV
T4 = [(62, 529, 0.55, 362.66, .15719, .15886, 167), (77, 516, 0.50, 362.80, .15378, .15260, -118), (80, 527, 0.56, 364.04, .15648, .15946, 279),
      (63, 527.5, 5.57, 362.72, .15680, .15628, -52), (64, 535, 5.97, 362.94, .15875, .15838, -37), (81, 516, 5.52, 363.80, .15379, .15389, 10),
      (65, 524, 25.58, 362.64, .15555, .15422, -133), (71, 513, 19.87, 362.50, .15299, .15144, -155), (72, 514.5, 20.31, 362.86, .15338, .15269, -69),
      (75, 517, 29.90, 363.8, .15398, .15377, -21), (76, 512.5, 29.76, 362.89, .15280, .15146, -134), (79, 521, 28.22, 363.9, .15502, .15510, 8)]
bad = [r_[0] for r_ in T4 if abs(round((r_[5] - r_[4]) * 1e5) - r_[6]) > 0.5]
ok(bad == [80], bad)
ok(round((0.15946 - 0.15648) * 1e5) == 298)
ok(abs(sum(r_[1] for r_ in T4) / 12 - 521.0) < 0.05)                   # mean 461 + theta = 521.0, theta = 60.0 F
Q5, X = 0.047640, {0.5: 1 - .0000157, 5: 1 - .000157, 20: 1 - .000486, 30: 1 - .00058}
def xf(pr):
    return 1 - .0000157 if pr < 1 else 1 - .000157 if pr < 10 else 1 - .000486 if pr < 27 else 1 - .00058
mi = []
for no, T, pr, tt, lc, lo, d in T4:
    mi.append((lo / tt - 5.24e-5) / (Q5 * xf(pr) * T))
low = np.mean(mi[0:3]); high = np.mean(mi[9:12])
ok(abs(low - 1.5214e-5) < 3e-9 and abs(high - 1.5023e-5) < 3e-9, (low, high))
ok(abs(high / low - 0.9874) < 0.0003)
ok(abs(mi[9] / mi[1] - 1.0042) < 0.0003)                                # experiment 75 against 77
ok(abs(max(mi) / min(mi) - 1.0278) < 0.0004, max(mi) / min(mi))
ok(round(29.90 / 0.50, 1) == 59.8)
ok(round((0.15377 / 0.15260 - 1) * 100, 2) == 0.77)
ok(abs((0.15377 / 363.8) / (0.15260 / 362.80) - 1 - 0.0049) < 0.0002)
share = 5.24e-5 / (0.15260 / 362.80)
ok(abs(share - 0.1246) < 0.002, share)                                  # K2 is 12.5 per cent of L/T
s_hi = math.log(max(mi) / min(mi)) / math.log(59.8)
s_75 = math.log(mi[9] / mi[1]) / math.log(29.90 / 0.50)
ok(abs(s_hi - 0.0068) < 0.0003 and abs(s_75 - 0.00102) < 0.0001, (s_hi, s_75))
meyer_s = math.log(236 / 332) / math.log(251.1 / 757.5)
ok(abs(meyer_s - 0.309) < 0.003 and abs(236 / 332 - 1 + 0.289) < 0.003, meyer_s)
ok(max(abs(r_[6]) for r_ in T4) == 279 and abs(298 / 15648 - 0.019) < 0.0005)
ok(abs(max(abs(r_[5] - r_[4]) / r_[4] for r_ in T4 if r_[0] != 80) - 0.0106) < 0.0002)

# Table III, arrangement 5 row, rebuilt from Table IV: coefficient of m and the sum of L/T
coef5 = sum(Q5 * xf(r_[2]) * r_[1] for r_ in T4)
sumLT = sum(r_[5] / r_[3] for r_ in T4)
ok(abs(coef5 / 297.7880 - 1) < 0.0001 and abs(sumLT / 0.00511708 - 1) < 0.00002, (coef5, sumLT))
ok(abs(0.01901 / 5.24e-5 - 362.8) < 0.2 and abs(0.01568 / 4.39e-5 - 357.2) < 0.2)
# ---- temperature
ok(round((185 + 461) / (51 + 461), 5) == 1.26172)
ok(abs(1.2624 / 1.2605 - 1 - 0.0015) < 0.0001)
ok(abs(math.sqrt(1.26172) - 1.12326) < 0.0001 and abs(1.2624 / math.sqrt(1.26172) - 1.1239) < 0.0003)
ok(round(((185 - 1.2605 * 51) / (1.2605 - 1)), 1) == 463.4)
ok(abs(1.2624 / 1.26172 - 1 - 0.00054) < 0.0001)

# ---- slip
ok(abs(0.000015419 / 0.00001492 - 1.0334) < 0.0002)
ok(abs(0.0027 / (0.40 * 0.0027) - 2.5) < 1e-9 and abs(0.033 / 0.016 - 2.1) < 0.1)
ok(abs(0.0027 / 0.1847 - 0.0146) < 0.0001 and abs(0.0027 / 1.0 - 0.0027) < 1e-12)

# ---- values and units
ok(abs(0.00001492 * 523 - 0.007803) < 5e-7 and abs(0.00001492 * 461 - 0.0068781) < 1e-7)
ok(abs(0.00001492 * 521 - 0.007773) < 1e-6 and abs(0.006876 + 0.0000149 * 60 - 0.007770) < 1e-6)
ok(abs(0.007763 / 0.007773 - 1 + 0.0013) < 0.0001 and abs(0.007763 / 0.007770 - 1 + 0.0009) < 0.0001)
ok(abs(0.00001492 * 12 - 0.00017904) < 1e-9)
GRAIN_PER_INCH = 0.06479891 / 0.0254 * 1000 / 1000                  # gram per metre, per grain per inch
ok(abs(GRAIN_PER_INCH - 2.55114) < 5e-5)
mu59 = 0.00001492 * (461 + 59) * GRAIN_PER_INCH * 1e-3                   # kg/(m s)
mu62 = 0.007802 * GRAIN_PER_INCH * 1e-3
ok(abs(mu62 - 1.9904e-5) < 2e-9 and abs(mu59 - 1.9793e-5) < 3e-9, (mu62, mu59))
TABLE15 = 1.7894e-5                                                      # the standard-atmosphere table value at 15 C, SEC (see the footnote)
ok(abs(mu59 / TABLE15 - 1.106) < 0.001)
ok(abs(mu59 * 0.9144 / TABLE15 - 1.011) < 0.001 and abs(mu59 * 0.9191 / TABLE15 - 1.017) < 0.001)
ok(abs(0.00417 / 0.007802 - 0.5345) < 0.0001 and abs(0.007802 / 0.00417 - 1.871) < 0.001)
rho_in = 0.00417 / 0.116 ** 2                                            # grain per cubic inch that makes .116 and .00417 agree
ok(abs(rho_in - 0.3099) < 0.0003)
rho_si = rho_in * 0.06479891 / 16.387064 * 1000                           # kg/m^3
ok(abs(rho_si - 1.2254) < 0.001, rho_si)                                 # the density of air at 15 C of the standard atmosphere: 1.225
ok(abs(0.00417 * 2.55114 / 100 - 1.064e-4) < 1e-6)                        # .00417 inch-grain-second = 1.064e-4 g/(cm s)
# Meyer
ok(round(0.0360 / 0.0200, 1) == 1.8 and abs(0.01878 * (1 + 0.00365 * 18) - 0.020014) < 1e-6)
ok(abs(0.000360 * 100 - 0.0360) < 1e-12)
ok(abs(0.000366 / 0.000333 - 1.0991) < 0.0002 and 0.000323 < 0.000333 and abs(0.000366 / 0.000323 - 1.133) < 0.001)
ok(abs((273.15 + 34.4) / (273.15 + 8.3) - 1.0927) < 0.0002 and abs((1 + 0.00365 * 34.4) / (1 + 0.00365 * 8.3) - 1.0925) < 0.0002)
ok(abs(0.00014 / (25.4 / 447000) - 2.46) < 0.01)                          # Meyer's 0.00014 mm against 1/447000 inch
ok(abs(0.0003 / 1.064e-4 - 2.82) < 0.01)
for tc, mv in [(8.3, 0.000333), (21.5, 0.000323), (34.4, 0.000366)]:
    ok(abs(mv / (0.01878 * (1 + 0.00365 * tc) / 100) - {8.3: 1.721, 21.5: 1.595, 34.4: 1.731}[tc]) < 0.003)
# ---- stage R (reviewer A, N3, N8, N9): Meyer's factor, the exponent of the pressure, the exponent of the temperature
ok(abs(math.log(1.0278) / math.log(25.58 / 0.56) - 0.0072) < 0.0001 and abs(25.58 / 0.56 - 45.7) < 0.05)
ok(abs(math.log(1.2624) / math.log(646 / 512) - 1.0023) < 0.00005)
ok(abs(2.66 / 1.046 - 2.54) < 0.005)
print("PASS (%d checks)" % N_)
