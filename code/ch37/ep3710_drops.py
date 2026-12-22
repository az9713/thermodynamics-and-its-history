"""Section 37.10: Millikan 1911, the shared premises, the table.

Data: Phys. Rev. 32, Table XIV rows 5-29 (l/a, e1 in 1e-10 esu, e printed).
Writes no file. Last line: PASS.
"""
from math import sqrt


def near(a, b, rel=0.005):
    assert abs(a - b) <= rel * abs(b), (a, b)


R = """.0980 5.490 4.892
.0975 5.496 4.889
.0941 5.483 4.903
.0923 5.482 4.916
.0934 5.458 4.891
.0883 5.448 4.908
.0850 5.448 4.921
.0739 5.349 4.900
.0621 5.293 4.910
.0554 5.257 4.918
.0483 5.208 4.913
.0435 5.143 4.884
.0429 5.145 4.885
.0384 5.143 4.912
.0369 5.139 4.913
.0325 5.102 4.901
.0318 5.107 4.915
.0300 5.065 4.884
.0287 5.042 4.882
.0282 5.096 4.923
.0278 5.061 4.894
.0254 5.027 4.880
.0245 5.050 4.903
.0218 4.989 4.858
.0211 5.046 4.918"""
R = [tuple(map(float, l.split())) for l in R.splitlines()]
assert len(R) == 25
A = 0.817

mean = sum(r[2] for r in R) / 25
corr = mean * (1 - .0006) * (1 - .0014)
print("mean of 25 = %.4f; corrected %.4f" % (mean, corr))
near(mean, 4.901, .001); near(corr, 4.891, .001)

# the eight drops left out, Table XIV rows 1-4 and 30-33 (l/a, e1), with A = 0.817
EIGHT = [(.3020, 7.384), (.2172, 6.864), (.1993, 6.142), (.1230, 5.605),
         (.0177, 4.980), (.0157, 5.060), (.0154, 5.033), (.0144, 4.911)]
e8 = [e1 / (1 + A * la) ** 1.5 for la, e1 in EIGHT]
print("eight:", " ".join("%.2f" % v for v in e8))
assert ["%.2f" % v for v in e8] == "5.30 5.37 4.90 4.86 4.87 4.96 4.94 4.83".split()
again = [e1 / (1 + A * la) ** 1.5 - e for la, e1, e in R]
assert max(map(abs, again)) < 0.0125  # the formula returns the 25 printed values
all33 = (sum(r[2] for r in R) + sum(e8)) / 33
print("mean of 33 = %.3f, %+.2f %% from 4.901" % (all33, 100 * (all33 / 4.901 - 1)))
near(all33, 4.926, .0002); near(all33 / 4.901 - 1, .005, .03)

# least squares line e1^(2/3) = e^(2/3) (1 + A l/a)
x = [r[0] for r in R]; y = [r[1] ** (2 / 3) for r in R]
mx, my = sum(x) / 25, sum(y) / 25
b = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sum((u - mx) ** 2 for u in x)
c = my - b * mx
print("least squares: e = %.4f, A = %.3f" % (c ** 1.5, b / c))
near(c ** 1.5, 4.893, .001); near(b / c, .837, .003)

# exercise: two drops, drops 5 and 27 of Table XIII
(x1, e1a), (x2, e1b) = R[0][:2], R[22][:2]
y1, y2 = e1a ** (2 / 3), e1b ** (2 / 3)
q = (y2 * x1 - y1 * x2) / (x1 - x2)
Ax = (y1 - y2) / (x1 - x2) / q
print("exercise: y1=%.4f y2=%.4f e^(2/3)=%.4f e=%.4f A=%.3f" % (y1, y2, q, q ** 1.5, Ax))
near(y1 - y2, 0.1686, .01); near(q ** 1.5, 4.905, .001); near(Ax, .793, .003)
# ... the same with e1 of the second drop 0.3 percent higher (its stated error is below 1 percent)
y3 = (e1b * 1.003) ** (2 / 3)
q3 = (y3 * x1 - y1 * x2) / (x1 - x2)
print("second drop +0.3 %%: e=%.4f A=%.3f" % (q3 ** 1.5, (y1 - y3) / (x1 - x2) / q3))

# viscosity
up = 1.005 ** 1.5 - 1
print("eta +0.5 %%: e %+.2f %%, N %+.2f %%" % (100 * up, 100 * (1 / (1 + up) - 1)))
near(up, .0075, .01)
print("A +3 %%: e %+.2f %%" % (100 * (sum(r[1] / (1 + 1.03 * A * r[0]) ** 1.5 for r in R)
                                      / sum(r[1] / (1 + A * r[0]) ** 1.5 for r in R) - 1)))

# constants
N = 9655 * 3e10 / 4.891e-10
print("N = %.4g" % N); near(N, 5.922e23, .001)
e_mod, N_mod = 4.80320, 6.02214
print("Millikan: e %+.2f %%, N %+.2f %%" % (100 * (4.891 / e_mod - 1), 100 * (5.922 / N_mod - 1)))
near(4.891 / e_mod - 1, .0183, .02)

# Einstein 1906 and 1911: factor 1 against 2.5 in the viscosity formula
print("sqrt(2.5) = %.3f; 65.6/41.5 = %.3f" % (sqrt(2.5), 65.6 / 41.5))
near(sqrt(2.5), 65.6 / 41.5, .001)

# values that stood in May 1911 (superseded ones left out), N in 1e22
standing = [61.75, 62, 65, 65.6, 68.3, 68.8, 70, 70.6, 59.2]
charges = [4.69, 4.65, 4.79, 4.2, 4.891]
rn, re_ = max(standing) / min(standing), max(charges) / min(charges)
print("N %.1f to 70.6, ratio %.2f; e %.2f to %.2f, ratio %.2f" % (min(standing), rn, min(charges), max(charges), re_))
near(rn, 1.19, .005); near(re_, 1.165, .003)
# displacement value of the memoir and the change by the factor
near((70 + 73) / 2, 71.5, 1e-9); near(6.56 / 4.15 - 1, .58, .01)
near(4.803 / 4.2 - 1, .14, .03)
# the gamboge mean of the four series, and the printed exponent of the decay constant
near((80 + 73 + 68 + 56) / 4, 69.25, 1e-9)
near(3.4e10 * 226.5 / 1.09e-11 / 1e22, 70.6, .1)
# standard errors of the line y = q + qA x through the 25 drops
xs = [.0980,.0975,.0941,.0923,.0934,.0883,.0850,.0739,.0621,.0554,.0483,.0435,.0429,.0384,.0369,.0325,.0318,.0300,.0287,.0282,.0278,.0254,.0245,.0218,.0211]
es = [5.490,5.496,5.483,5.482,5.458,5.448,5.448,5.349,5.293,5.257,5.208,5.143,5.145,5.143,5.139,5.102,5.107,5.065,5.042,5.096,5.061,5.027,5.050,4.989,5.046]
ys = [v ** (2 / 3) for v in es]
n, mx, my = len(xs), sum(xs) / len(xs), sum(ys) / len(ys)
sxx = sum((x - mx) ** 2 for x in xs)
b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
q = my - b * mx
s2 = sum((y - q - b * x) ** 2 for x, y in zip(xs, ys)) / (n - 2)
sq = (s2 * (1 / n + mx ** 2 / sxx)) ** .5
sb = (s2 / sxx) ** .5
cov = -mx * s2 / sxx
se_e = 1.5 * sq / q
se_A = ((sb / b) ** 2 + (sq / q) ** 2 - 2 * cov / (b * q)) ** .5
print("LSQ e %.3f A %.3f se %.2f%% %.1f%%" % (q ** 1.5, b / q, 100 * se_e, 100 * se_A))
near(q ** 1.5, 4.893, .001); near(b / q, .837, .001)
near(100 * se_e, .162, .01); near(100 * se_A, 2.3, .03)
print("PASS")
