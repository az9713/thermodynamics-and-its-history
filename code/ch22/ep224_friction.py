"""ep224_friction.py: Prop. XIII (the friction of a gas), the numbers of p. 32 and the dates of episode 22.4 (ch22/ep224.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 -I code/ch22/ep224_friction.py   (sympy and the standard library)."""
import datetime as dt
import sympy as sp
from sympy import Rational as R

N_ = 0


def ok(c, m=""):
    global N_
    N_ += 1
    if not c:
        raise SystemExit("FAIL: %s" % (m,))


D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for d, w in [(D(1859, 5, 30), "Mon"), (D(1859, 9, 21), "Wed"), (D(1862, 1, 28), "Tue"), (D(1850, 12, 9), "Mon")]:
    ok(WD[d.weekday()] == w, (d, w))
ok((D(1859, 9, 21) - D(1859, 5, 30)).days == 114)
ok((D(1862, 1, 28) - D(1859, 5, 30)).days == 974)

# (22.183) uniform directions: cos(theta) uniform, so the height difference h = n l cos(theta) has the density 1/(2 n l) on [-n l, n l]
th, nl, h = sp.symbols("theta nl h", positive=True)
ok(sp.simplify(sp.integrate(sp.sin(th) / 2, (th, 0, sp.pi)) - 1) == 0)
ok(sp.simplify(sp.integrate(1 / (2 * nl), (h, -nl, nl)) - 1) == 0)
N, M, B, v, l, n, z, zp = sp.symbols("N M B v l n z zp", positive=True)
eq19 = N * (v / l) * sp.exp(-n)                                                              # per dz dn
end = eq19 / (2 * n * l)
ok(sp.simplify(end - N * v / (2 * n * l ** 2) * sp.exp(-n)) == 0)

# (22.184), (22.185) the integrals with the sign z + z' (lower layer at -z')
i1 = sp.integrate(z + zp, (zp, 0, n * l - z))
ok(sp.simplify(i1 - (n ** 2 * l ** 2 - z ** 2) / 2) == 0, i1)
i2 = sp.integrate(n ** 2 * l ** 2 - z ** 2, (z, 0, n * l))
ok(sp.simplify(i2 - R(2, 3) * n ** 3 * l ** 3) == 0, i2)
step2 = sp.simplify(N * M * B * v / (2 * n * l ** 2) * R(1, 2) * i2)
ok(sp.simplify(step2 - R(1, 6) * M * N * B * l * v * n ** 2) == 0, step2)
ok(sp.integrate(n ** 2 * sp.exp(-n), (n, 0, sp.oo)) == 2)
F = sp.integrate(R(1, 6) * M * N * B * l * v * n ** 2 * sp.exp(-n), (n, 0, sp.oo))
ok(sp.simplify(F - R(1, 3) * M * N * l * v * B) == 0, F)
# the sign of the print: (z - z') with z' from 0 to z - n l gives the opposite sign for the middle step
i1p = sp.integrate(z - zp, (zp, 0, z - n * l))
ok(sp.simplify(i1p + (n ** 2 * l ** 2 - z ** 2) / 2) == 0, i1p)                              # equals (z^2 - n^2 l^2)/2

# (22.186) mu and the cancellation of N
s_ = sp.symbols("s", positive=True)
rho = M * N
ell = 1 / (sp.sqrt(2) * sp.pi * s_ ** 2 * N)
mu = R(1, 3) * rho * ell * v
ok(sp.simplify(mu - M * v / (3 * sp.sqrt(2) * sp.pi * s_ ** 2)) == 0)
ok(sp.simplify(sp.diff(mu, N)) == 0)

# (22.188) the path from the friction
kap, mur = sp.symbols("kappa mur", positive=True)                                           # mur = mu/rho
al = sp.sqrt(2 * kap)
vbar = 2 * al / sp.sqrt(sp.pi)
ok(sp.simplify(vbar - 2 * sp.sqrt(2 * kap / sp.pi)) == 0)
ell2 = 3 * mur / vbar
ok(sp.simplify(ell2 - R(3, 2) * mur * sp.sqrt(sp.pi / (2 * kap))) == 0)
ok(abs(float(sp.sqrt(3 * sp.pi / 8)) - 1.0854) < 5e-5)

# (22.181a), (22.189), (22.190), (22.191) the numbers
mur_val = R(116, 1000) ** 2
ok(mur_val == R(13456, 1000000))
v_in = 1505 * 12
ok(v_in == 18060)
ell_in = 3 * mur_val / v_in
ok(abs(float(1 / ell_in) - 447384) < 1.0, float(1 / ell_in))
ok(abs(float(1 / ell_in) / 447000 - 1) < 0.0009)                                             # 0.09 per cent
v_ft = 1505
ok(abs(float(1 / (3 * mur_val / v_ft)) / 12 - 3107) < 1.0, float(1 / (3 * mur_val / v_ft)) / 12)   # read in feet: l = 1/37282 foot = 1/3107 inch
v_flag = 930 * float(sp.sqrt(8 / sp.pi))
ok(abs(v_flag - 1484.07) < 0.01, v_flag)
ok(abs(1505 / v_flag - 1.0141) < 5e-5)
ell_flag = 3 * float(mur_val) / (v_flag * 12)
ok(abs(1 / ell_flag - 441161) < 5, 1 / ell_flag)
ok(abs(447000 / (1 / ell_flag) - 1 - 0.0131) < 5e-4)                                         # 1.31 per cent below the print's number
ell_letter = float(mur_val) / v_in                                                           # no factor 1/3
ok(abs(1 / ell_letter - 1342152) < 5, 1 / ell_letter)
ok(abs((1 / ell_letter) / float(1 / ell_in) - 3) < 1e-9)
print("PASS (%d checks)" % N_)
