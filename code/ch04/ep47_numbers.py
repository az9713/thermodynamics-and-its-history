# code/ch04/ep47_numbers.py -- every number printed in ch04/ep47.md (episode 4.7, the horse). Run from ROOT:
#   python -X utf8 code/ch04/ep47_numbers.py        (prints PASS at the end)
# Data are typed inline from the page images read for the episode: Robison 1822 vol. II p. 145 (leaf 164); Muirhead 1854 vol. 2
# letters 140, 264 (pp. 194-199), 280, 289 (p. 218). Exact fractions where the sources print fractions; float only for pi.
import datetime
import math
from fractions import Fraction as F

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


MILE = 5280            # [assumption] statute mile in feet
BUSHEL_LB = 84         # [assumption] bushel of coal in pounds
RHO_W = F(125, 2)      # [assumption] 62.5 lb per cubic foot of water

print("== A. the note, the letter of 1784 (4.200 to 4.202, 4.212) ==")
v_h = F(5, 2) * MILE / 60
check(v_h == 220 and v_h * 150 == 33000, "(4.200) 2 1/2 mi/h = 220 ft/min; x 150 lb = 33000")
tab = {m: F(5, 2) * m / 60 * 150 for m in (5000, 5280, 5300)}
print("  rating by the length of the mile:", {k: float(v) for k, v in tab.items()})
check(tab == {5000: F(31250), 5280: F(33000), 5300: F(33125)}, "(4.201) mile 5000 / 5280 / 5300 ft")
w84 = F(200) * F(3, 2) * MILE / 60
check(w84 == 26400 and F(26400, 33000) == F(4, 5) and F(33000, 26400) == F(5, 4), "(4.202) 200 lb x 1 1/2 mi/h = 26400 = 0.8 of 33000; 33000 = 1.25 of it")
# (4.212) Watt's own conversion in the letter of 1784: 4 miles an hour "or 6 feet per second"
v4 = F(4) * MILE / 3600
print("  4 mi/h = %.4f ft/s; Watt printed 6: ratio %.4f" % (v4, 6 / float(v4)))
check(close(v4, 5.8667, 0.0001) and close(6 / float(v4), 1.0227, 0.0001), "(4.212) 4 mi/h = 5.8667 ft/s; 6 is 1.0227 of it")
check(F(80) * 6 == 480 and close(F(80) * v4, 469.33, 0.01), "(4.212) 80 lb x 6 ft/s = 480; with 5.8667 ft/s 469.33")
# the rate of the 1784 letter in the unit of the note: 200 lb at 1 1/2 mi/h; 80 lb at 4 mi/h
check(F(80) * 4 * MILE / 60 == 28160, "(4.212) 80 lb at 4 mi/h = 28160 ft lb a minute (the carriage)")

print("== B. the steam carriage in the letter of 1784 (4.213) ==")
A7 = math.pi * 7 ** 2 / 4
V1 = A7 * 12                      # cubic inches in one stroke of 12 inches
V1ft = V1 / 1728
print("  7-inch cylinder: area %.4f in2; volume of 12 in = %.2f in3 = %.5f ft3; double stroke %.5f ft3" % (A7, V1, V1ft, 2 * V1ft))
check(close(A7, 38.4845, 0.0001) and close(V1, 461.81, 0.01) and close(V1ft, 0.26725, 0.00001), "(4.213) 7-inch cylinder, 12-inch stroke")
check(2 * V1ft > 0.5 and close(2 * V1ft / 0.5, 1.0690, 0.0005), "(4.213) a double stroke fills 0.5345 ft3: 'something more than 1/2 a foot'; 1.069 of 1/2")
check(F(1, 2) * 60 == 30 and 30 * 60 == 1800, "(4.213) 1/2 ft3 x 60 = 30 ft3 a minute = 1800 ft3 an hour")
check(F(480, 2) == 240 and close(240 / A7, 6.236, 0.001), "(4.213) 480 / 2 = 240 lb; on 38.48 in2 = 6.236 lb on the square inch (printed 6)")
# the two readings of the 60 'strokes' a minute inside the letter
steam_dbl = 60 * 2 * V1ft            # 60 double strokes
steam_sgl = 60 * V1ft                # 60 single strokes
print("  60 double strokes: steam %.2f ft3/min, force %.3f lb/in2; 60 single strokes: steam %.2f ft3/min, force %.3f lb/in2"
      % (steam_dbl, 240 / A7, steam_sgl, 480 / A7))
check(close(steam_dbl, 32.07, 0.01) and close(steam_sgl, 16.03, 0.01) and close(480 / A7, 12.472, 0.001),
      "(4.213) steam 32.07 against 16.03 ft3 a minute; force 6.24 against 12.47 lb on the square inch")
check(abs(steam_dbl - 30) < abs(steam_sgl - 30), "(4.213) the printed 30 ft3 a minute is nearer 60 double strokes than 60 single strokes")
check(F(60, 60) == 1, "(4.213) 60 strokes a minute = one a second")
circ = math.pi * 4
print("  wheel of 4 ft: circumference %.3f ft; at 6 ft/s one turn in %.3f s (printed 2 s)" % (circ, circ / 6))
check(close(circ / 6, 2.094, 0.001), "(4.213) 4 ft wheel at 6 ft/s: 2.094 s a turn (printed 'in 2 seconds')")

print("== C. the three engines (4.203 to 4.205) ==")


def hp(d, L, Nn, p=7, k=1):
    A = math.pi * d ** 2 / 4
    return A, p * A * L * Nn * k / 33000


HP = {}
for name, d, L, Nn, pr in (("40", 31.5, 7, 17.5, 40), ("20", 23.75, 5, 21.5, 20), ("10", 17.5, 4, 25, 10)):
    A, h1 = hp(d, L, Nn)
    _, h2 = hp(d, L, Nn, k=2)
    HP[name] = (A, h1, h2)
    print("  engine %s: area %.2f in2, k=1 %.2f hp, k=2 %.2f hp; k=2 / printed = %.4f" % (name, A, h1, h2, h2 / pr))
    check(abs(h2 - pr) / pr < 0.03 and abs(h1 / pr - 0.5) < 0.03, "(4.203) %s: within 3 per cent for k=2, half for k=1" % name)
check(close(HP["40"][1], 20.25, 0.005) and close(HP["40"][2], 40.50, 0.005) and close(HP["20"][1], 10.10, 0.005) and close(HP["20"][2], 20.20, 0.005)
      and close(HP["10"][1], 5.10, 0.005) and close(HP["10"][2], 10.20, 0.005), "(4.204) 20.25/40.50; 10.10/20.20; 5.10/10.20")
print("  area 40: %.3f; 20: %.3f; 10: %.3f" % (HP["40"][0], HP["20"][0], HP["10"][0]))
_, h10 = hp(31.5, 7, 17.5, p=10, k=2)
check(close(h10, 57.86, 0.005) and close(F(10, 7), 1.4286, 0.0001), "(4.205) 40-horse engine at 10 lb: 57.86 hp; 10/7 = 1.43")
print("  at 10 lb: %.2f hp; per printed 40: %.4f" % (h10, h10 / 40))

print("== D. the coal (4.206 to 4.210, 4.214, 4.215) ==")
check(F(66) / F(8, 10) == F(165, 2) and F(66, 30) == F(11, 5), "(4.206) 66 lb for 0.8 bushel = 82.5 lb a bushel; 66/30 = 2.2")
check(F(10) / F(11, 5) == F(50, 11) and close(F(50, 11), 4.545, 0.001), "(4.207) 10 against 2.2: 4.55")
check(F(4 * BUSHEL_LB, 40) == F(42, 5), "(4.208) 4 bushels an hour, 40 horses: 8.4 lb of coal per horse's power an hour")
dut40 = F(40 * 33000 * 60, 4)
check(dut40 == 19800000, "(4.209) 40 x 33000 x 60 / 4 = 19.8 million per bushel")
check(3 * 40 == 120, "(4.210) 3 relays of 40 = 120 horses")
check((datetime.date(1809, 8, 22) - datetime.date(1809, 8, 17)).days == 5, "(4.211) Boulton died 17 Aug. 1809; Watt wrote 22 Aug.: 5 days")
# (4.214) the letter of 23 Sept. 1786: 10 lb of coal and 1 cubic foot of water per horse's power an hour
wlb = RHO_W * 1
print("  1786: 1 ft3 of water = %s lb; per lb of coal %.2f lb of water" % (wlb, float(wlb / 10)))
check(wlb == F(125, 2) and wlb / 10 == F(25, 4), "(4.214) 62.5 lb of water with 10 lb of coal: 6.25 lb of water per lb of coal [assumption 62.5]")
hh = F(33000 * 60)
check(hh == 1980000 and hh / 10 == 198000, "(4.215) a horse-hour at 33000 = 1,980,000 ft lb; per lb of coal 198,000")
bush1786 = hh / 10 * BUSHEL_LB
print("  1786 statement with 33,000 and the 84 lb bushel: %.3f million per bushel (4.209: 19.8)" % (float(bush1786) / 1e6))
check(bush1786 == 16632000 and close(float(bush1786) / float(dut40), 0.84, 1e-9), "(4.215) 16.632 million per bushel; 0.84 of 19.8 million [assumptions 33000, 84 lb]")
# 1787 Whitbread, per horse kept, expressed in horse-hours: 30 horses kept, 66 lb an hour
check(F(66, 30) == F(11, 5), "(4.206) 2.2 lb per horse kept")

# (4.217) p. 145: the 40-horse engine "consumed about 4 bushels of good Newcastle coal per hour, or 400 weight of good Wednesbury coal"
check(F(400, 40) == 10, "(4.217) 400 weight of Wednesbury coal an hour for 40 horses' power: 10 lb per horse's power an hour (the 1786 figure is 10 lb)")
check(F(4 * BUSHEL_LB, 400) == F(21, 25) and close(F(4 * BUSHEL_LB, 400), 0.84, 1e-12), "(4.217) 4 bushels at 84 lb = 336 lb = 0.84 of 400 lb [assumption 84 lb; the two coals differ]")

check(close(30 / steam_dbl, 0.935, 0.0005) and close(30 / steam_sgl, 1.870, 0.001), "(4.213) printed 30 is 0.935 of 60 double strokes' steam, 1.870 of 60 single strokes'")
check(close(19.8 / 24, 0.825, 1e-9) and close(19.8 / 32, 0.61875, 1e-9), "(4.209) 19.8 million is 0.825 of 24 and 0.619 of 32")
check(close(h10 / 40, 1.4464, 0.0001) and close(40.5 / 40, 1.0125, 1e-9), "(4.205) 57.86/40 = 1.446; 40.50/40 = 1.0125")
check(close(F(84 * 4, 40) / 10, 0.84, 1e-12) and close(bush1786 / dut40, 0.84, 1e-12), "(4.215) 8.4/10 = 0.84 = 16.632/19.8")
check(max(HP[n_][2] / p_ for n_, p_ in (("40", 40), ("20", 20), ("10", 10))) < 1.0205, "(4.204) double-stroke values within 2.1 per cent of the printed")

print("== E. the dates (join 4.6 to 4.7 and 4.7 to 4.8: two dates only) ==")
d1775, d1784, d1786, d1787 = datetime.date(1775, 1, 31), datetime.date(1784, 8, 27), datetime.date(1786, 9, 23), datetime.date(1787, 7, 1)
print("  days 1775->1784 %d, 1784->1786 %d, 1786->1787 %d" % ((d1784 - d1775).days, (d1786 - d1784).days, (d1787 - d1786).days))
check((d1784 - d1775).days == 3496 and (d1786 - d1784).days == 757 and (d1787 - d1786).days == 281, "intervals between the letters")
dj = (d1784 - datetime.date(1783, 2, 13)).days
print("  join 4.6 to 4.7: 13 Feb. 1783 to 27 Aug. 1784 = %d days" % dj)
check(dj == 561 and datetime.date(1783, 2, 13).weekday() == 3, "join 4.6 to 4.7: 561 days; 13 Feb. 1783 a Thursday")
check(1814 - 1784 == 30 and 1822 - 1814 == 8 and 1814 - 1775 == 39, "years: 1784 to the note about 1814 = 30; 1775 to 1814 = 39")
check(datetime.date(1784, 8, 27).weekday() == 4, "27 Aug. 1784 (Gregorian) was a Friday")
# (4.216) the ratings of the table, in foot-pounds a minute, only where the text gives pounds and feet
check(F(150) * F(5, 2) * MILE / 60 == 33000 and F(200) * F(3, 2) * MILE / 60 == 26400, "(4.216) two ratings in pounds and feet before 1822: 26400 (1784) and 33000 (the note)")
print("PASS ep47_numbers.py (%d checks)" % N)
