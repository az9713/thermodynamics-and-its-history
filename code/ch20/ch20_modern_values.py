# ponytail: modern values for chapter 20, each from one cited table; prints PASS. Run from the book root.
# Tables, read 2026-12-14: (1) NIST, CODATA value of the molar gas constant R = 8.314 462 618... J/(mol K), exact (physics.nist.gov/cgi-bin/cuu/Value?r; CODATA 2022);
# (2) CIAAW, Standard Atomic Weights 2024 (ciaaw.org/atomic-weights.htm): H [1.00784, 1.00811], N [14.00643, 14.00728], O [15.99903, 15.99977]; the conventional
# values 1.008, N 14.007, O 15.999 lie inside these intervals and are used here; (3) 0 degC = 273.15 K and 1 ft = 0.3048 m, exact (NIST SP 811, as in code/ch13/ch13_modern_values.py).
# What this file computes: the root-mean-square speed sqrt(3 R T/M) of hydrogen, nitrogen and oxygen at 273.15 K, for the comparison with the speeds that Clausius prints
# (1857 p. 377: 461, 492, 1844 m/s) and with Joule's 6055 ft/s (32 F) and Waterston's 2244 ft/s. It is a [comparison by this book]. The mean path of air in metres is NOT
# computed: the paper of 1858 gives none, and the modern value needs a collision diameter from a cited table that this file does not hold (CH20-FRAME.md, Part 4).
import math
R = 8.314462618
T = 273.15
FT = 0.3048
M = {"hydrogen": 2 * 1.008e-3, "nitrogen": 2 * 14.007e-3, "oxygen": 2 * 15.999e-3}   # kg/mol
PRINTED = {"oxygen": 461, "nitrogen": 492, "hydrogen": 1844}
urms = {k: math.sqrt(3 * R * T / m) for k, m in M.items()}
for k in urms:
    print("%-9s modern u_rms at 273.15 K = %.2f m/s; Clausius prints %d; ratio printed/modern = %.4f" % (k, urms[k], PRINTED[k], PRINTED[k] / urms[k]))
assert abs(urms["oxygen"] - 461.44) < 0.01 and abs(urms["nitrogen"] - 493.16) < 0.01 and abs(urms["hydrogen"] - 1838.37) < 0.01, urms
assert all(abs(PRINTED[k] / urms[k] - 1) < 0.005 for k in PRINTED)            # each printed speed is within 0.5 per cent of the modern value
# Joule: hydrogen at 32 F = 273.15 K: 6055 ft/s in m/s; at 60 F = 288.71 K
j32 = 6055 * FT; T60 = (60 - 32) * 5 / 9 + 273.15
j_mod60 = math.sqrt(3 * R * T60 / M["hydrogen"])
print("Joule 6055 ft/s = %.2f m/s against modern %.2f m/s at 273.15 K (ratio %.4f); 6225 ft/s = %.2f m/s against modern %.2f m/s at %.2f K (ratio %.4f)" %
      (j32, urms["hydrogen"], j32 / urms["hydrogen"], 6225 * FT, j_mod60, T60, 6225 * FT / j_mod60))
assert abs(j32 / urms["hydrogen"] - 1.0039) < 5e-5 and abs(6225 * FT / j_mod60 - 1.0039) < 5e-5
# air: Waterston's 2244 ft/s (with 6gn) and 1586,7 ft/s (with 3gn) against the root-mean-square speed of air at 273.15 K for a mean molar mass of dry air.
# The molar mass of dry air (28.9647 g/mol) is NOT from the tables above and is not used; instead the air-equivalent that Clausius uses (485 m/s at rho = 1) is the comparison.
print("Clausius air-equivalent constant 485 m/s = %.1f ft/s; Waterston 2244 ft/s = %.2f m/s (ratio to 485: %.4f); 2244/sqrt 2 = %.1f ft/s = %.2f m/s (ratio to 485: %.4f)" %
      (485 / FT, 2244 * FT, 2244 * FT / 485, 2244 / math.sqrt(2), 2244 / math.sqrt(2) * FT, 2244 / math.sqrt(2) * FT / 485))
assert abs(2244 * FT / 485 - 1.410) < 5e-4 and abs(2244 / math.sqrt(2) * FT / 485 - 0.9971) < 5e-4
print("PASS")
