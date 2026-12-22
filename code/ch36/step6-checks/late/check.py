"""Numbers of ch36-late.md. Writes no file."""
from math import exp, log, log10

# Jeans, book 1904, sections 242-243
tau = (2e-10) / (0.5 * 5e4)                     # path / mean speed
assert abs(tau - 8e-15) < 1e-18
assert abs(tau * 2e15 - 16) < 1e-9 and 50 * 16 == 800
assert round(log10(exp(-16))) == -7
assert round(-800 / log(10)) == -347
lt = 800 / log(10) - 10                         # log10 of the e-folding time in s
assert round(lt) == 337
assert abs(lt - log10(3.156e7) - 330) < 1

# Salzburg: exp(h nu / k T) - 1 at 0.5 micrometre, 1700 K
h_k, c, lam, T = 4.866e-11, 3e10, 0.5e-4, 1700
x = h_k * c / (lam * T)
assert abs(x - 17.17) < 0.01
assert abs((exp(x) - 1) / 1e7 - 2.87) < 0.01
x65 = log(6.5e7 + 1)                            # what 6.5e7 would need
T65 = h_k * c / (lam * x65)
lam65 = h_k * c / (T * x65)
assert abs(x65 - 17.99) < 0.01
assert abs(T65 - 1623) < 1
assert abs(lam65 * 1e4 - 0.477) < 0.001
print(f"x={x:.3f} ratio={exp(x)-1:.3g}; 6.5e7 needs x={x65:.3f}, T={T65:.0f} K or lambda={lam65*1e4:.3f} um")
# Stark 1908: proton at 390 V, and the two tables
v390 = (2 * 1.602e-19 * 390 / 1.6726e-27) ** 0.5 * 100   # cm/s
assert 2.7e7 < v390 < 2.8e7 and v390 > 1.39e7
for r, sq in ((1.57, 2.46), (1.39, 1.93), (1.37, 1.88)):
    assert abs(r * r - sq) < 0.011
assert abs(1.39 / 1.07 - 1.30) < 0.005 and abs((6563 / 4101.8) ** 0.5 - 1.265) < 0.001
print("PASS")
