# code/ch03/ep33_numbers.py -- every number printed in episode 3.3 (Bernoulli, Hydrodynamica 1738, Sectio X) that is not a symbolic result.
# Each section is cited in the text as <!-- code: code/ch03/ep33_numbers.py §n -->.
#   §1  the weight (3.43) at example values, and the first-order form (3.45): the size of the next term
#   §2  elasticities at equal heat (3.47); Amontons and Bernoulli (3.48); the scale 6 : 4 : 3 (3.49)
#   §3  the printed constants (3.50), (3.51), (3.52), and the date (3.58)
#   §4  the work of compression (3.53) to (3.56): recomputation of every printed vis viva; the implied logarithms
#   §5  Hales via Bernoulli (3.57)
#   §7  the second-order term of (3.45); the speeds implied by 6 : 4 : 3; a p in the three cases of p. 230
#   §6  Layer 2: the lattice of columns against Bernoulli's factor; the virial comparison (3.64); the speed of the particles
# Run from ROOT:  python -X utf8 code/ch03/ep33_numbers.py      (prints PASS at the end)
import datetime
import math
from fractions import Fraction as F

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


# ----------------------------------------------------------------------------------------------
section("§1 The weight (3.43) and its first order (3.45)")
def factor(s, mu):
    """s Lambda_s / Lambda_0 = s (1 - mu) / (s - mu s^(2/3)) = (1 - mu) / (1 - mu s^(-1/3))   (exact in the model)"""
    return (1 - mu) / (1 - mu * s ** (-1 / 3))


def first_order(s, mu):
    return 1 + mu * (s ** (-1 / 3) - 1)


def printed_form(s, eta):
    """the form on p. 202: (1 - cbrt(m)) / (s - cbrt(m s s))"""
    c = eta ** (1 / 3)
    return (1 - c) / (s - (eta * s * s) ** (1 / 3))


rows = []
for s in (0.5, 0.25, 0.125):
    for mu in (0.01, 0.05, 0.1, 0.2):
        eta = mu ** 3
        lam = printed_form(s, eta)             # Lambda_s / Lambda_0
        check(close(lam * s, factor(s, mu), 1e-12), "printed form equals the factor at s=%s mu=%s" % (s, mu))
        fo, ex = first_order(s, mu), factor(s, mu)
        rows.append((s, mu, ex, fo, ex - fo))
        print("  s=%-5s mu=%-5s eta=%-9.6f  s*L_s/L_0 exact %.5f  first order %.5f  difference %.5f" % (s, mu, eta, ex, fo, ex - fo))
check(all(r[4] > 0 for r in rows), "the first-order form is below the exact factor in every row (the series has positive higher terms)")
check(all(abs(r[4]) < 4 * r[1] ** 2 * (r[0] ** (-2 / 3)) for r in rows), "the difference is of order mu^2 s^(-2/3)")
r = [x for x in rows if x[0] == 0.125 and x[1] == 0.1][0]
check(close(r[3], 1.1, 1e-12), "at s = 1/8, mu = 0.1 the first-order excess is mu itself: 1.1")
check(close(r[2], 0.9 / 0.8, 1e-12), "exact at s = 1/8, mu = 0.1: 0.9 / 0.8 = 1.125")
# the pole: the weight is infinite at s = eta = mu^3; the exact factor at s just above it is large
mu = 0.2
s_pole = mu ** 3
check(close(s_pole, 0.008, 1e-15), "pole at s = mu^3 = 0.008 for mu = 0.2")
check(factor(s_pole * 1.01, mu) > 50, "the factor is above 50 within one percent of the pole")
print("  factor at s = 1.01 * mu^3 (mu = 0.2): %.1f" % factor(s_pole * 1.01, mu))
# the ratio of the particle size to the spacing implied by eta: volume fraction of touching cubic packing
check(close(math.pi / 6, 0.5236, 1e-4), "touching cubic lattice of spheres: volume fraction 0.5236")
print("  mu = 0.1: volume fraction of spheres at the natural density, phi_0 = pi/6 * mu^3 = %.5f" % (math.pi / 6 * 0.1 ** 3))


# ----------------------------------------------------------------------------------------------
section("§2 Equal heat (3.47), Amontons and Bernoulli (3.48), the scale (3.49)")
check(F(120, 100) == F(240, 200) == F(6, 5), "the same ratio 6/5 at density 1 and density 2")
check((240 - 200) / (120 - 100) == 2, "increments 20 and 40: ratio 2 = the density ratio")
print("(3.47) 100 -> 120 at density 1; 200 -> 240 at density 2; increments 20 and 40")
a55 = F(55, 73)
check(close(a55, 0.7534, 5e-5) and a55 - F(3, 4) == F(1, 292), "(3.48) 55/73 = 0.7534, above 3/4 by 1/292")
check(close(F(523, 1000), 0.523, 1e-12) and F(523, 1000) > F(1, 2), "(3.48) 523/1000 is above 1/2")
check(F(100, 76) == F(25, 19) and close(F(100, 76), 1.3158, 5e-5) and close(F(4, 3), 1.3333, 5e-5), "(3.48) 100/76 = 1.3158 against 4/3")
check(F(523, 1000) * F(100, 76) == F(523, 760) and close(F(523, 760), 0.6882, 5e-5) and close(F(2, 3), 0.6667, 5e-5), "(3.48) 523/760 = 0.6882 against 2/3")
check(F(4, 6) == F(2, 3) and F(3, 6) == F(1, 2), "(3.49) 4/6 = 2/3, 3/6 = 1/2")
print("(3.48) 55/73 = %.4f  523/1000 = 0.523  100/76 = %.4f  523/760 = %.4f  2/3 = %.4f"
      % (float(a55), float(F(100, 76)), float(F(523, 760)), 2 / 3))
# method (d): half of the last printed unit on each printed integer
lo, hi = 522.5 / 1000, 523.5 / 1000
check(close(lo, 0.5225, 1e-12) and close(hi, 0.5235, 1e-12), "523/1000 with 523 read to the half unit: 0.5225 to 0.5235")
rlo, rhi = F(199, 2) / F(153, 2), F(201, 2) / F(151, 2)
check(close(rlo, 1.3007, 5e-5) and close(rhi, 1.3311, 5e-5), "100/76 with each integer read to the half unit: 1.3007 to 1.3311")
check(close((hi - lo) / 0.523 * 100, 0.19, 0.005), "width of the half-unit range is 0.19 % of 0.523")
check(close((float(F(523, 760)) - 2 / 3) / (2 / 3) * 100, 3.2, 0.05), "523/760 is 3.2 % above 2/3")
print("(3.48) (d): 523 +/- 1/2 gives %.4f to %.4f (+/- %.3f %%); 100/76 gives %.4f to %.4f; 4/3 = 1.3333 is %s that range"
      % (lo, hi, 0.5 / 523 * 100, float(rlo), float(rhi), "outside" if not (rlo < F(4, 3) < rhi) else "inside"))
check(not (rlo < F(4, 3) < rhi), "4/3 lies outside the half-unit range of 100/76")
print("(3.49) 523/1000 of the boiling-water value is %.2f on the scale where boiling water is 6" % (6 * 0.523))
check(close(6 * 0.523, 3.138, 1e-9), "6 x 0.523 = 3.138 (printed 3)")
check(close(6 * 0.6882, 4.129, 5e-4), "6 x 0.6882 = 4.129 (printed 4)")
print("  hottest summer air on that scale: %.3f (printed 4)" % (6 * float(F(523, 760))))


# ----------------------------------------------------------------------------------------------
section("§3 Printed constants (3.50) to (3.52) and the date (3.58)")
check(F(29 * 600, 28 * 500) == F(87, 70) and close(F(87, 70), 1.2429, 5e-5), "(3.50) 29 x 600 / (28 x 500) = 87/70 = 1.2429")
check(66 * 144 == 9504 and close(F(1, 9504), 0.0001052, 5e-8), "(3.51) 66 x 144 = 9504 lines; 1/9504 = 0.0001052 (printed 0,000105)")
check(close(F(11000) * F(7, 3), 25666.67, 0.005), "(3.52) 11000 x 7/3 = 25 666.67 (printed 25 666)")
print("(3.50) %s = %.4f  (3.51) 1/9504 = %.7f  (3.52) 11000 x 7/3 = %.2f" % (F(87, 70), 87 / 70, 1 / 9504, 11000 * 7 / 3))
check(datetime.date(1731, 12, 25) + datetime.timedelta(days=11) == datetime.date(1732, 1, 5), "(3.58) 25 Dec 1731 OS = 5 Jan 1732 NS (+11 days)")


# ----------------------------------------------------------------------------------------------
section("§4 The work of compression (3.53) to (3.56)")
def W(a, x, p=2240):
    """a p ln(a/(a - x)) - p x"""
    return p * a * math.log(a / (a - x)) - p * x


check(close(2 * 2240 * math.log(2), 3105.3, 0.05) and int(2 * 2240 * math.log(2)) == 3105, "(3.54) 4480 ln 2 = 3105.3, integer part 3105")
check(close(4 * 1120 * math.log(4), 6210.6, 0.05) and int(4 * 1120 * math.log(4)) == 6210, "(3.54) 4480 ln 4 = 6210.6, integer part 6210")
check(close(3 * 2 * 2240 * math.log(2), 9315.9, 0.05) and int(3 * 4480 * math.log(2)) == 9315, "(3.54) 3 x 3105.3 = 9315.9, integer part 9315")
check(close(4480 * math.log(8), 9315.9, 0.05), "4480 ln 8 = 9315.9 = 3 x 4480 ln 2")
check(int(2240 * 2 * math.log(2)) * 2 == 6210, "6210 = 2 x 3105")
print("(3.54) 4480 ln 2 = %.2f  4480 ln 4 = %.2f  4480 ln 8 = %.2f" % (4480 * math.log(2), 4480 * math.log(4), 4480 * math.log(8)))
check(close(W(2, 1), 865.30, 0.005), "(3.55) a=2, x=1: 865.30 (printed 865)")
check(close(W(3, 2), 2902.67, 0.005), "(3.55) a=3, x=2: 2902.67 (printed 2898)")
check(close(W(360, 359), 3942394, 1), "(3.56) a=360, x=359: 3 942 394 (printed 3 938 000)")
check(close(W(10000, 9999), 183913864.3, 0.5), "(3.56) a=10000, x=9999: 183 913 864.3 (printed 183 913 864)")
d1 = (W(3, 2) - 2898) / W(3, 2) * 100
d2 = (W(360, 359) - 3938000) / W(360, 359) * 100
print("(3.55) 865.30 vs 865; 2902.67 vs 2898: the print is %.2f %% low" % d1)
print("(3.56) 3 942 394 vs 3 938 000: the print is %.2f %% low; 4 x 3 938 000 = %d" % (d2, 4 * 3938000))
check(close(d1, 0.16, 0.005) and close(d2, 0.11, 0.005), "0.16 % and 0.11 % low")
check(4 * 3938000 == 15752000, "4 x 3 938 000 = 15 752 000")
# the logarithm that would give each printed value: W = p (a L - x)  =>  L = (W / p + x) / a
for lab, a, x, pr in (("a=2, x=1", 2, 1, 865), ("a=3, x=2", 3, 2, 2898), ("a=360, x=359", 360, 359, 3938000)):
    L = (pr / 2240 + x) / a
    Lt = math.log(a / (a - x))
    print("  %s: the printed value implies ln(a/(a-x)) = %.5f; the true value is %.5f; difference %.5f" % (lab, L, Lt, L - Lt))
check(close((2898 / 2240 + 2) / 3, 1.09792, 5e-6) and close(math.log(3), 1.09861, 5e-6), "implied and true ln 3: 1.09792 and 1.09861")
check(close((3938000 / 2240 + 359) / 360, 5.88065, 5e-5) and close(math.log(360), 5.88610, 5e-5), "implied and true ln 360: 5.88065 and 5.88610")
# the derivative of the printed values: the work that the formula assigns to a unit step near the end of the stroke
check(close(2240 * 10000 / 1, 22400000, 0.5), "p a / (a - x) at a = 10000, x = 9999 is 22 400 000 (the force at the end of the stroke)")
# the vis viva in the 4-fold heat: heat ~ v^2 and p ~ heat at common density: 4 p
check(close(W(360, 359, 4 * 2240), 4 * W(360, 359), 1), "W is linear in p: 4 p gives 4 W")
print("(3.56) W(360, 359) with p replaced by 4 p = %.0f" % W(360, 359, 4 * 2240))


# ----------------------------------------------------------------------------------------------
section("§5 Hales via Bernoulli (3.57)")
check(F(180) / F(1, 2) == 360, "180 cubic inches per half a cubic inch = 360 per cubic inch")
check(close(F(51, 158), 0.3228, 5e-5), "Hales Exp. LXVII: 51 / 158 = 0.3228")
air_gr = 180 * (0.0254 ** 3) * 1.204 / 0.00006479891      # [assumption: 20 C, 101.325 kPa; 1 grain = 64.79891 mg; 1 inch = 25.4 mm]
check(close(air_gr, 54.8, 0.05), "180 cubic inches of air weigh 54.8 grains [assumption: 1.204 kg/m3]")
print("(3.57) 180 in^3 of air = %.1f grains [assumption]; Hales Exp. LXVII: 51 grains of air from 158 grains of coal" % air_gr)


# ----------------------------------------------------------------------------------------------
section("§6 Layer 2: the lattice, the virial series, the speed")
# (3.63) the lattice of columns: factor (1 - mu)/(1 - mu s^(-1/3)) [exact, from ep33_sympy.py §3]; compare p s / p_0 of the hard-sphere
# gas to the first two virial terms: Z = 1 + (2 pi/3) x^3 where x = d_p / ell = mu s^(-1/3) is the ratio of size to spacing at the state s.
def virial_ratio(s, mu):
    x0, xs = mu, mu * s ** (-1 / 3)
    return (1 + 2 * math.pi / 3 * xs ** 3) / (1 + 2 * math.pi / 3 * x0 ** 3)


tbl = []
for mu in (0.05, 0.1, 0.2):
    for s in (0.5, 0.125):
        b, v2 = factor(s, mu), virial_ratio(s, mu)
        tbl.append((mu, s, b, v2))
        print("  mu=%-5s s=%-6s Bernoulli (lattice of columns) %.4f   two virial terms %.4f   excess over 1: %.4f against %.4f"
              % (mu, s, b, v2, b - 1, v2 - 1))
check(all((t[2] - 1) > 2.5 * (t[3] - 1) for t in tbl), "the excess of the column model is more than 2.5 times the two-term virial excess in every row")
print("  ratio of the two excesses, at mu = 0.1 and s = 1/8: %.1f" % ((factor(0.125, 0.1) - 1) / (virial_ratio(0.125, 0.1) - 1)))
check(close((factor(0.125, 0.1) - 1) / (virial_ratio(0.125, 0.1) - 1), 8.54, 0.01), "at mu = 0.1, s = 1/8 the excess of the column model is 8.54 times the virial excess")
_ratios = [(t[2] - 1) / (t[3] - 1) for t in tbl]
check(close(min(_ratios), 2.89, 0.01) and close(max(_ratios), 53.0, 0.05), "ratio of the excesses over the six rows: 2.89 to 53.0")
print("  ratios of the excesses over the six rows: from %.2f to %.1f" % (min(_ratios), max(_ratios)))
# B2 n at the state mu, as a number
print("  B_2 n = (2 pi / 3) x^3 at x = 0.1: %.5f; at x = 0.2: %.5f; at x = 0.3: %.5f; the column model, 1/(1-x) - 1: %.4f, %.4f, %.4f"
      % tuple([2 * math.pi / 3 * x ** 3 for x in (0.1, 0.2, 0.3)] + [1 / (1 - x) - 1 for x in (0.1, 0.2, 0.3)]))
# the speed from p = (1/3) rho <v^2>  [assumption: air at 20 C, 101.325 kPa, 1.204 kg/m3]
vrms = math.sqrt(3 * 101325 / 1.204)
check(close(vrms, 502.5, 0.5), "v_rms = sqrt(3 p / rho) = 502 m/s [assumption: 101 325 Pa, 1.204 kg/m3]")
print("  v_rms = sqrt(3 p / rho) = %.1f m/s [assumption: 101 325 Pa, 1.204 kg/m3]" % vrms)
# the axis-only picture of p. 201 (all particles along the three axes, one third on each): p = (1/3) n m v^2 as well
check(F(1, 3) * F(3, 1) == 1, "one third of the particles on each axis: the share along one axis is 1/3")

section("§7 Second-order term of (3.45); speeds implied by 6 : 4 : 3; a p in the three cases of p. 230")
# second-order term of the series (3.45): coefficient of mu^k (k >= 2) is s^(-(k-1)/3) (s^(-1/3) - 1) > 0 for s < 1
s_, mu_ = 0.125, 0.1
second = mu_ ** 2 * s_ ** (-1 / 3) * (s_ ** (-1 / 3) - 1)
rest = factor(s_, mu_) - first_order(s_, mu_) - second
check(close(second, 0.02, 1e-12) and close(rest, 0.005, 1e-12), "at s = 1/8, mu = 0.1: second-order term 0.0200, higher terms 0.0050")
series_sum = 1 + mu_ * (s_ ** (-1 / 3) - 1) + sum(mu_ ** k * s_ ** (-(k - 1) / 3) * (s_ ** (-1 / 3) - 1) for k in range(2, 200))
check(close(series_sum, factor(s_, mu_), 1e-12), "the series with the general coefficient sums to the exact factor (mu s^(-1/3) = 0.2 < 1)")
print("  s = 1/8, mu = 0.1: first order 1.1000 + second order %.4f + higher %.4f = %.4f" % (second, rest, factor(s_, mu_)))
# the speeds that the scale 6 : 4 : 3 implies if heat = <v^2> (Layer 2, (3.65))
vb, vh, vc = math.sqrt(6), math.sqrt(4), math.sqrt(3)
check(close(vh / vb, 0.8165, 5e-5) and close(vc / vb, 0.7071, 5e-5) and close(vc / vh, 0.8660, 5e-5), "speed ratios from 6 : 4 : 3")
print("  rms speeds from 6 : 4 : 3: sqrt6 : sqrt4 : sqrt3 = %.4f : %.4f : %.4f; relative to boiling 1 : %.4f : %.4f" % (vb, vh, vc, vh / vb, vc / vb))
# a p is constant in the three cases of p. 230 (p V = const; the pressure 1120 and 560 are this book's inference from 'twice as rare')
check(2 * 2240 == 4 * 1120 == 8 * 560 == 4480, "a p = 4480 in the three cases (a = 2, 4, 8)")
check(close(8 * 560 * math.log(8), 9315.9, 0.05), "8 x 560 x ln 8 = 9315.9")
check(close(6210.6 / 3105.3, 2.0, 1e-3) and close(9315.9 / 3105.3, 3.0, 1e-3), "6210.6 = 2 x 3105.3; 9315.9 = 3 x 3105.3 (ln 2 : ln 4 : ln 8 = 1 : 2 : 3)")
print("\nPASS  ep33_numbers.py  (%d checks)" % N_CHECKS)
