"""Section 25.7: the scandium weighings of 1879 and the beryllium dispute of 1878 to 1884."""
from datetime import date, timedelta
from fractions import Fraction as F
from math import sqrt

checks = 0


def check(test):
    global checks
    assert test
    checks += 1


def close(x, s):
    """x rounds to the decimal string s."""
    places = len(s.split('.')[1]) if '.' in s else 0
    check(abs(float(x) - float(s)) <= 0.5 * 10 ** -places + 1e-12)


def stats(values):
    n = len(values)
    mean = sum(values) / n
    s = sqrt(sum((v - mean) ** 2 for v in values) / (n - 1))
    return mean, s / sqrt(n)


def q_of(x, y):
    x, y = F(x), F(y)
    check(y > x > 0)
    q = 80 * x / (y - x)
    check((q + 80) / q == y / x)
    return q


# Nilson, CR 88 p. 646
nilson = [('1.0238', '1.6656', '127.62'), ('1.0302', '1.6758', '127.66'), ('0.7070', '1.1679', '122.72'),
          ('0.7135', '1.2014', '116.99'), ('0.5129', '0.8765', '112.85'), ('0.3298', '0.5791', '105.83')]
qs = []
for x, y, printed in nilson:
    q = q_of(x, y)
    close(q, printed)
    qs.append(q)
    print('Nilson Q %.6f' % q)
mean, se = stats([float(qs[0]), float(qs[1])])
close(mean, '127.64')
close(se, '0.02')
close(100 * (1 - F(80) / (qs[-1] - 16)), '11')
close(132 - F('105.83'), '26')
q21 = qs[-1]
close(q21 - 16, '89.83')
close(2 * (q21 - 16), '179.66')
check(F(160, 2) == 80 and 80 + 16 == 96)
# the two causes: formula RO, R2O3, RO2 against specimen
cleve_q = q_of('0.5293', '1.451')
close(cleve_q, '45.94')
for q, want in [(q21, ('89.8', '134.7', '179.7')), (cleve_q, ('29.9', '44.9', '59.9'))]:
    for ratio, s in zip((F(1), F(3, 2), F(2)), want):
        close(ratio * (q - 16), s)
        print('A', float(ratio * (q - 16)))

# Cleve, CR 89 pp. 420
a = []
for x, y, s in [('0.5293', '1.451', '44.91'), ('0.4479', '1.2255', '45.12')]:
    A = 120 * F(x) / (F(y) - F(x)) - 24
    check(A == F(3, 2) * (q_of(x, y) - 16))
    check((2 * A + 48) / (2 * A + 288) == F(x) / F(y))
    close(A, s)
    a.append(A)
    print('Cleve A %.6f' % A)
mean, se = stats([float(v) for v in a])
close(mean, '45.016')
close(se, '0.104')
check(2 * 45 + 48 == 138 and 2 * 45 + 288 == 378 and 2 * 44 + 48 == 136)


def bounds(k, shift, x, y, hx, hy):
    f = lambda x, y: k * x / (y - x) - shift
    x, y, hx, hy = map(F, (x, y, hx, hy))
    return f(x - hx, y + hy), f(x + hx, y - hy)


for args, want in [((80, 0, '0.3298', '0.5791', '0.00005', '0.00005'), (105.7738, 105.8909)),
                   ((120, 24, '0.5293', '1.451', '0.00005', '0.0005'), (44.8641, 44.9595)),
                   ((120, 24, '0.4479', '1.2255', '0.00005', '0.00005'), (45.1037, 45.1370))]:
    lo, hi = bounds(*args)
    check(want[0] <= lo < want[0] + 1e-4 and want[1] - 1e-4 < hi <= want[1])
    print('bounds', float(lo), float(hi))

# the salts: one Sc2O3 unit is 3/2 ScO2 units of equal mass, for every equivalent E
for E in (F(1), F(15), F(449, 10)):
    check((6 * E + 48) == F(3, 2) * (4 * E + 32))
salts = {'K': (1, 2), 'Na': (1, 3), 'NH4': (1, 1), 'oxalate': (1, 1), 'selenite': (3, 10)}
want = {'K': (3, 4), 'Na': (1, 2), 'NH4': (3, 2), 'oxalate': (3, 2), 'selenite': (9, 20)}
for name, (s, p) in salts.items():
    r = F(3, 2) * s / p
    check((r.numerator, r.denominator) == want[name])
    print(name, r)
check(F(12) / F(3, 2) == 8 and F(3) / F(3, 2) == 2 and F(4) / (3 * F(3, 2)) == F(8, 9))

# mixture
Q, H, B = map(F, ['105.83', '132', '45.94'])
f = (1 / Q - 1 / H) / (1 / B - 1 / H)
check(f / B + (1 - f) / H == 1 / Q)
close(f, '0.1320')
close(f * F('0.3298'), '0.04353')
close((1 - f) / f, '6.58')
close((F('0.3298') - F('0.043')) / F('0.043'), '6.67')
fr = lambda q, h, b: (1 / q - 1 / h) / (1 / b - 1 / h)
h = F('0.005')
grid = [fr(Q + i * h, H + j * F('0.5'), B + k * h) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
check(0.13018 < min(grid) < 0.13019 and 0.13380 < max(grid) < 0.13381)
# Cleve's footnote: 0.02 and 0.04 of earth 106 hold about 13 per cent scandia
close(0.02 * 0.13, '0.003')
close(0.04 * 0.13, '0.005')

# the equivalent and the products
E = (cleve_q - 16) / 2
close(E, '14.97')
check([z * 15 for z in range(1, 8)] == [15, 30, 45, 60, 75, 90, 105])

# weights, densities, volumes of the oxides
close(F(100, 44), '2.27')
close(F(3, 35) * 100, '8.57')
close((F(138, 136) - 1) * 100, '1.47')
vp, vf = F(136) / F('3.5'), F(138) / F('3.8')
close(vp, '38.9')
close(vf, '36.3')
close((vf / vp - 1) * 100, '-6.5')

# beryllium, CR 86 pp. 824-826
close(F('0.99') + F('2.08') + F('9.99') + F('86.94'), '100.00')
heats = [0.4112, 0.4146, 0.4012, 0.4066]
low = ['3.78', '3.81', '3.61', '3.74']
high = ['5.68', '5.72', '5.54', '5.61']
mean, se = stats(heats)
close(mean, '0.4084')
close(se, '0.0029')
close(se * 13.8, '0.040')
for i, c in enumerate(heats):
    print('9.2c %.4f 13.8c %.4f' % (9.2 * c, 13.8 * c))
    if i != 2:
        close(9.2 * c, low[i])
    # printed 5,68 needs the unrounded specific heat near 0.41125
    check(abs(13.8 * c - float(high[i])) <= 0.005 + 13.8 * 0.00005)
close(9.2 * heats[2], '3.69')
close(sum(map(float, low)) / 4, '3.73')
close(9.2 * mean, '3.76')
close(13.8 * mean, '5.64')
close(5.8 / 13.65, '0.425')
close(0.6206 * 9.03, '5.60')
close(F('9.3') * F(3, 2), '14')

# vapor density, CR 98 pp. 989-990
runs = [(0.0465, 5.340, 490, '6.7'), (0.0279, 5.168, 520, '4.174'), (0.0379, 9.556, 589, '3.067'),
        (0.0382, 9.745, 597, '3.031'), (0.0373, 9.339, 604, '3.090'), (0.0379, 10.272, 686, '2.853'),
        (0.0390, 10.306, 720, '2.926'), (0.0253, 7.118, 745, '2.753'), (0.0409, 11.323, 812, '2.793')]
AIR = 0.0012932  # g per cm3 at 0 degrees and 760 mm
for m, v, t, printed in runs:
    d = m / (v * AIR)
    print('t=%d D=%.3f printed %s' % (t, d, printed))
    check(abs(d - float(printed)) < (0.05 if t == 490 else 0.006))
close(0.02525 / (7.118 * AIR), '2.743')
close(0.02535 / (7.118 * AIR), '2.754')
high_t = [2.853, 2.926, 2.753, 2.793]
mean, se = stats(high_t)
close(mean, '2.831')
close(se, '0.038')
close(28.87 * mean, '81.7')
close(28.87 * se, '1.1')
close(28.87 * 2.770, '80.0')
close(2.831 - 2.770, '0.061')
close(13.8 * heats[0], '5.67')
close((mean - 2.770) / se, '1.6')
close(2 / 0.06927, '28.87')
close(4.55 + 35.45, '40.00')
w = 4.55 / 40
close(w, '0.11375')
for d, s in [(mean, '9.30'), (2.753, '9.04'), (2.926, '9.61'), (4.174, '13.71')]:
    close(28.87 * d * w, s)
for n, D in [(1, '1.385'), (2, '2.770'), (3, '4.155'), (6, '8.310')]:
    check(abs(40 * n / 28.88 - float(D)) < 0.002)
    check(0 <= 40 * n / 28.87 - float(D) < 0.0035)
check(abs(13.65 / w - 120) < 1e-9)
close(4.155 / 1.5, '2.770')  # BeCl3 -> BeCl2 + Cl2/2 would give the same density
check((80 + 160) / 2 == 120)
close(28.87 * 4.174, '120.5')

# the medal address of 1882
left = list(map(F, '7 9.4 11 12 14 16 19'.split()))
right = list(map(F, '23 24 27.4 28 31 32 35.5 39'.split()))
check([y - x for x, y in zip(left, right)] == list(map(F, '16 14.6 16.4 16 17 16 16.5'.split())))

# dates
d0, d1 = date(1879, 3, 24), date(1879, 8, 18)
check((d1 - d0).days == 147)
check(date(1879, 8, 31) + timedelta(days=12) == date(1879, 9, 12))
check(date(1884, 4, 16) + timedelta(days=12) == date(1884, 4, 28))
check([x.weekday() for x in [d0, date(1879, 3, 25), d1, date(1879, 9, 12), date(1879, 3, 11),
                             date(1878, 4, 1), date(1884, 4, 21), date(1882, 11, 30)]]
      == [0, 1, 0, 4, 1, 0, 0, 3])

print(checks, 'checks')
print('PASS')
