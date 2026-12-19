# ponytail: numbers of episode 23.3 (Thomson, Nature 1, 31 March 1870). Run from the book root: python -X utf8 code/ch23/ep233_thomson.py ; prints PASS.
import math
from datetime import date
import sympy as sp

def near(a, b, rel): return abs(a - b) <= rel * abs(b)

# (23.121) date
d_th = date(1870, 3, 31)
assert d_th.weekday() == 3 and (d_th - date(1870, 3, 10)).days == 21 and (d_th - date(1868, 7, 14)).days == 625

# (23.122) first argument: 1/10 000 of the wavelength
lam = 5e-5                                                      # cm (the print gives no wavelength; the two-hundred-millionth implies it)
assert near(lam / 1e4, 1 / 2e8, 1e-12)
assert near(1 / 2e8 / 1e-8, 0.5, 1e-12)                         # 0.5 tenth-metres

# (23.123) second argument: contact electricity
F = 2e-10 / (1e-5) ** 2                                         # g weight on plates of 1 cm2 at 1e-5 cm
assert near(F, 2.0, 1e-12)
pairs_work = F * 1e-5                                           # g-cm per pair (force x 1e-5 cm)
assert near(pairs_work, 2e-5, 1e-12)
W = 100000 * pairs_work                                         # 100 000 spaces
assert near(W, 2.0, 1e-12)
mass = 8.0                                                      # the print: "the whole mass of metal is eight grammes"
vol_cm3 = 100001 * 1e-5                                         # 1.00001 cm3 of plates of 1 cm2 and 1e-5 cm: about 1 cm3
assert near(vol_cm3, 1.0, 1e-4)
per_g = W / mass
assert near(per_g, 0.25, 1e-12)
J_ZN = 4030.0                                                   # g-cm per gram per degree for zinc or copper (print)
assert near(per_g / J_ZN, 1 / 16120, 1e-3) and near(1 / (per_g / J_ZN), 16120, 1e-3)
deg_1e8 = per_g / J_ZN * 1e6                                    # thickness 1e-8 cm: work 1e6 larger
assert near(deg_1e8, 62.03, 2e-3)
deg_4e8 = deg_1e8 * 16                                          # thickness 1/(4e8) cm: 16 times more
assert near(deg_4e8, 992.5, 1e-3)
assert near(deg_4e8 / 10, 99.25, 1e-3) and not near(deg_4e8 / 10, 990, 0.01)   # FLAG: the print has 990 times the heat for 10 degrees
F8 = 2e-10 / (1e-8) ** 2                                        # force at 1e-8 cm
assert near(F8 / F, 1e6, 1e-9) and near(F8 * 1e-8 / pairs_work, 1e3, 1e-9) and near(1e-5 / 1e-8, 1e3, 1e-9)   # work per pair x1e3, plates x1e3
deg_3e8 = deg_1e8 * (1e8 / 3e8) ** -2
assert near(deg_3e8, 558.3, 2e-3)                               # plate of 1/(3e8) cm: 558 degrees (not printed)

# (23.125) third argument: soap film
tension = 16.0                                                  # mg weight per mm
energy = tension * 1.5                                          # mg-mm per mm2
assert near(energy, 24.0, 1e-12)
work_stretch = energy * 1e4                                     # film of 1 mm thickness (1 mg per mm2) stretched 10 001 fold: area added 10 000 per mm2 of original
assert near(work_stretch, 240000, 1e-12)
J_W = 42400.0                                                   # g-cm per gram per degree of water (not printed)
deg_film = work_stretch / 10.0 / J_W                            # 240 000 mm-mg per mg = 24 000 cm-g per g... (1 mm = 0.1 cm)
assert near(deg_film, 0.566, 5e-3)
heat_ratio = deg_film * 2000
assert near(heat_ratio, 1132, 1e-3)                             # print 1,130
assert near(2e7 / 1e4, 2000, 1e-12)

# (23.126) fourth argument: Clausius's theorem as Thomson states it
N, s, l, eps = sp.symbols("N s l epsilon", positive=True)
eps_def = N * sp.pi * s**3 / 6
l_cl = 3 / (4 * sp.pi * N * s**2)
ratio_ls = sp.simplify(l_cl / s)
assert sp.simplify(ratio_ls - 1 / (8 * eps_def)) == 0         # l/s = 1/(8 eps)  ("whole space : eight times the sum of the volumes")
N_formula = sp.simplify((1 / (8 * eps)) ** 2 / (sp.Rational(4, 3) * sp.pi * l**3))
# N in terms of eps and l: from s = 8 eps l and eps = N pi s^3/6:
N_from_eps = sp.simplify(sp.solve(sp.Eq(eps, N * sp.pi * (8 * eps * l) ** 3 / 6), N)[0])
assert sp.simplify(N_from_eps - N_formula) == 0                # N = (l/s)^2 / (4/3 pi l^3)
assert sp.simplify(N_from_eps - sp.Rational(3, 256) / (sp.pi * eps**2 * l**3)) == 0
C = 40000                                                       # the gas cannot be compressed more than C times: eps >= 1/C
assert C / 8 == 5000 and (C / 8) ** 2 == 25_000_000
l_cm = 50000 * 2e-10                                            # 50 000 cm/s x a five-thousand-millionth of a second
assert near(l_cm, 1e-5, 1e-12)
s_min = l_cm / 5000
assert near(s_min, 2e-9, 1e-12) and near(1 / s_min, 5e8, 1e-12)
N_max = 25e6 / (4 / 3 * math.pi * l_cm**3)
assert near(N_max, 5.97e21, 1e-3) and near(N_max, 6e21, 7e-3)
# the two bounds are one assumption: at eps = 1/C the diameter and the number are tied
eps0 = 1 / C
assert near(8 * eps0 * l_cm, s_min, 1e-12)
assert near(N_max * math.pi * s_min**3 / 6, eps0, 1e-9)

# (23.127) the number against the other bounds
assert near(N_max / 1e21, 5.97, 5e-3) and near(6e21 / 19e18, 316, 2e-3) and near(6e21 / 1e21, 6.0, 1e-12)
N_mod = 2.68678e19
assert near(6e21 / N_mod, 223, 2e-3)
assert near(s_min * 1e-2 / 1e-10, 0.2, 1e-9)
assert near(0.2 / 3.65, 0.0548, 5e-3)

# (23.128) liquids and solids
N_liq_lo, N_liq_hi = 500 * N_max, 16000 * N_max
assert near(N_liq_lo, 2.98e24, 2e-3) and near(N_liq_hi, 9.55e25, 2e-3)
sp_lo, sp_hi = N_liq_lo ** (-1 / 3), N_liq_hi ** (-1 / 3)
assert near(sp_lo, 6.95e-9, 2e-3) and near(sp_hi, 2.19e-9, 2e-3)
assert near(1 / 140e6, 7.143e-9, 1e-3) and near(1 / 460e6, 2.174e-9, 1e-3)
assert near(sp_lo / (1 / 140e6), 0.973, 2e-3) and near(sp_hi / (1 / 460e6), 1.007, 3e-3)
assert near(3e24 / N_liq_lo, 1.0053, 1e-3) and near(1e26 / N_liq_hi, 1.0472, 1e-3)
assert near(5e-10 * 1.0, 5e-10, 1e-12)                          # two thousand-millionth of a cm

# (23.129) the conclusion: between a hundred-millionth and two thousand-millionth of a cm
assert near(1 / 1e8, 1e-8, 1e-12) and near(1 / 2e9, 5e-10, 1e-12)

# (23.132) what the same relation gives with Loschmidt's epsilon = 1/1155 and Thomson's path
eps_L = 1 / 1155
N_L = 3 / (256 * math.pi * eps_L**2 * l_cm**3)
s_L = 8 * eps_L * l_cm
assert near(N_L, 4.98e18, 5e-3) and near(N_max / N_L, 1199.5, 1e-3)
assert near(C / 1155, 34.63, 1e-3) and near((C / 1155) ** 2, 1199.5, 1e-3)
assert near(s_L * 1e-2 / 1e-10, 6.93, 3e-3)
assert near(N_L / N_mod, 0.185, 5e-3)
print("PASS")
