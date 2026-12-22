"""Section 32.3: every computed number of the text. No network. Ends with PASS.

Data read on page images:
  Phil. Trans. A 186 (1895) 187-194, 206
  Strutt, Life of Rayleigh (1924), pp. 193-195, 201-205
  Tilden, Sir William Ramsay (1918), pp. 127, 129-130
  Nature 50 (23 August 1894) 410
Later values: Picard et al., Metrologia 45 (2008) 149, Table 1; CIAAW atomic weights
(both as copied in the chapter's source notes).
"""


def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b)


W_N, W_A = 2.2990, 2.3102                 # g, means printed in 1895
delta = W_A / W_N - 1
print("delta = %.5f" % delta)
near(delta, 0.0049, 5e-5)
delta94 = 2.31017 / 2.29947 - 1           # run means of the data of April 1894
print("delta, runs printed by April 1894 = %.5f" % delta94)

share = lambda D, d=delta: d / (D - 1)
for D in (2.0, 1.5):
    print("D = %.1f: a = %.2f per cent (with 0.0049: %.2f)" % (D, 100 * share(D), 100 * share(D, 0.0049)))
near(share(2, 0.0049), 0.0049, 1e-9); near(share(1.5, 0.0049), 0.0098, 1e-9)

# mixture law: any D > 1 has a share that reproduces the excess
for D in (1.0049, 1.2, 2.0, 5.0):
    a = share(D, 0.0049)
    assert 0 < a <= 1 + 1e-9
    near((1 - a) * 1 + a * D - 1, 0.0049, 1e-12)

# Ramsay, 24 May: 3 per cent of density 16 in nitrogen 14
mix = 0.97 * 14 + 0.03 * 16
print("24 May: mixture %.3f, excess %.4f; share that delta needs with D=16/14: %.2f per cent"
      % (mix, mix / 14 - 1, 100 * share(16 / 14)))
near(mix, 14.06, 1e-9); near(share(16 / 14), 0.034, 5e-4)
d_N = 14.003                              # chemical nitrogen, scale O2 = 32 halved (p. 190)
print("density of the air nitrogen on that scale: %.3f" % (d_N * (2.3102 + .0006) / (2.2990 + .0006)))

# Tilden's added paragraph: 0.8 per cent of density 20; printed ratio 230:231
r = (0.992 * 14 + 0.008 * 20) / 14
a_need = (1 / 230) / (20 / 14 - 1)
print("0.8 per cent of 20 in 14: ratio 1 + 1/%.1f; 230:231 needs %.2f per cent" % (1 / (r - 1), 100 * a_need))
near(1 / (r - 1), 291.7, 0.1); near(a_need, 0.0101, 1e-4)
print("1/120 = %.2f per cent" % (100 / 120))

# 23 April: ratio 251:250; hydrogen needed
x = 1 / 251                               # fractional loss of the heavier weight
yH = x / (1 - 2.016 / 28.01)
print("251:250: hydrogen share %.2f parts in 2000 (printed 7); 7/2000 lightens by 1/%.0f"
      % (2000 * yH, 1 / (0.0035 * (1 - 2.016 / 28.01))))
near(2000 * yH, 8.6, 0.05)

# 4 August: 104 cm3 from 10 or 11 litres; density 19.075
print("104 cm3 of 10-11 litres: %.2f to %.2f per cent" % (100 * 104 / 11000, 100 * 104 / 10000))
D_low = 19.075 / d_N
print("D >= %.3f, a <= %.2f per cent" % (D_low, 100 * share(D_low)))
near(D_low, 1.362, 5e-4); near(share(D_low), 0.01345, 5e-6)
print("19.086 - 19.075 = %.3f" % (19.086 - 19.075))
print("1/230 = %.4f; 1/206 = %.4f" % (1 / 230, 1 / 206))
# residue density rises as nitrogen is absorbed
d_x = 19.9
dens = lambda b: d_x - b * (d_x - d_N)
assert dens(0.5) < dens(0.2) < dens(0.0) == d_x
print("nitrogen share of a residue of density 19.075 if d_x = 19.9: %.1f per cent"
      % (100 * (d_x - 19.075) / (d_x - d_N)))

# 6 August: 0.3 cm3 from 50 cm3 of air
a_R = 0.3 / (0.79 * 50)
print("residue %.2f per cent of air, %.2f per cent of its nitrogen = 1/%.0f" % (100 * 0.3 / 50, 100 * a_R, 1 / a_R))
near(1 / a_R, 132, 1)
for a in (a_R, 1 / 150):
    D = 1 + delta / a
    print("   a = 1/%.0f: D = %.2f, density %.1f" % (1 / a, D, D * d_N))

# Cavendish 1/120
Dc = 1 + delta * 120
print("Cavendish: D >= %.3f, density %.1f" % (Dc, Dc * d_N))
near(Dc, 1.58, 0.006); near(Dc * d_N, 22.2, 0.05)
D19 = 19.9 / d_N
print("density 19.9: D = %.3f, a = %.3f per cent" % (D19, 100 * share(D19)))
near(share(D19), 0.0116, 1e-4)
assert share(D19) > 1 / 120

# later values
a_mod = 0.009332 / (0.780848 + 0.009332)
D_mod = 39.95 / 28.014
print("later values: a = %.3f per cent, D = %.4f, a(D-1) = %.5f, ratio to 1894 %.3f"
      % (100 * a_mod, D_mod, a_mod * (D_mod - 1), a_mod * (D_mod - 1) / delta))
near(a_mod, 0.01181, 5e-6); near(a_mod * (D_mod - 1), 0.00503, 5e-6)
near(delta94, 0.0047, 5e-5); near(100 * share(1.2, 0.0049), 2.45, 1e-9)
near(d_N * 2.3108 / 2.2996, 14.07, 5e-3); near(100 * a_R, 0.76, 5e-3)
print("PASS")
