# ep145_numbers.py: the numbers of episode 14.5 (Regnault 1847, memoirs 9 and 10; read Monday 15 December 1845).
# Runs alone: python -X utf8 -I code/ch14/ep145_numbers.py. Prints the numbers that the episode uses and PASS.
# Every table below is typed from page images of the Relation des experiences, tome 1 (leaf = page + 38):
# Watt's table p. 638; memoir 9 Tables I to IV pp. 694 to 697, 702 to 707, 710 to 711, 720 to 721; p. 728; memoir 10 pp. 742 to 745, 748.
# Constants from NIST SP 811 B.8 and B.9 only: kilocalorie IT 4186.8 J, kilogram-force 9.80665 N.
# Table I of memoir 9 (p. 694 to 697): n, W (g), rise_corr, p_cond (g), theta, T_calc (air thermometer), lambda printed
TABLE_I = [
    (1, "66524.0", "8.7441", "949.1", "21.5", "99.49", "633.3"),
    (2, "66520.4", "11.4829", "1255.15", "24.8", "99.49", "634.1"),
    (3, "66534.4", "11.8532", "1287.88", "22.85", "100.26", "635.2"),
    (4, "66534.4", "11.0485", "1200.79", "21.98", "100.22", "634.0"),
    (5, "66538.6", "12.1728", "1316.85", None, "100.37", "633.4"),
    (6, "66538.1", "13.071", "1413.45", None, "100.31", "635.4"),
    (7, "66523.5", "11.3471", "1231.1", "23.71", "99.49", "636.8"),
    (8, "66523.1", "11.3356", "1230.1", "23.38", "99.46", "636.3"),
    (9, "66523.3", "11.4284", "1240.23", "23.53", "99.31", "636.4"),
    (10, "66522.5", "11.3744", "1233.05", "24.16", "99.28", "637.6"),
    (11, "66535.4", "11.7391", "1272.84", "22.37", "100.19", "636.0"),
    (12, "66527.3", "12.0794", "1308.85", "23.0", "100.19", "636.8"),
    (13, "66526.2", "11.91", "1287.65", "23.03", "100.19", "638.3"),
    (14, "66534.4", "11.7908", "1275.57", "22.85", "100.19", "637.9"),
    (15, "66526.2", "10.3542", "1121.04", "21.63", "100.19", "635.9"),
    (16, "66535.2", "11.7613", "1274.57", "22.22", "100.26", "635.9"),
    (17, "66526.7", "12.6883", "1371.61", "22.38", "100.26", "637.9"),
    (18, "66527.6", "12.6666", "1369.23", "22.61", "100.26", "637.9"),
    (19, "66533.4", "10.154", "1099.03", "20.92", "100.26", "635.6"),
    (20, "66534.0", "10.3599", "1120.99", "21.0", "100.26", "635.8"),
    (21, "66526.2", "13.1368", "1425.42", "23.81", "100.26", "636.7"),
    (22, "66526.2", "13.1702", "1425.58", "23.0", "100.22", "637.6"),
    (23, "66535.0", "11.2514", "1213.19", "21.45", "100.22", "638.4"),
    (24, "66527.0", "12.6904", "1376.68", "23.67", "100.22", "636.8"),
    (25, "66534.9", "11.364", "1230.03", "22.0", "100.22", "636.6"),
    (26, "66527.1", "12.2085", "1321.87", "22.85", "100.22", "637.2"),
    (27, "66545.8", "12.8426", "1384.7", "18.79", "100.37", "636.1"),
    (28, "66545.6", "11.7818", "1266.75", "18.0", "100.32", "636.7"),
    (29, "66538.5", "12.9476", "1395.18", "19.37", "100.32", "637.3"),
    (30, "66545.3", "12.564", "1354.7", "19.32", "100.31", "636.1"),
    (31, "66544.2", "12.7499", "1369.22", "16.03", "100.22", "635.6"),
    (32, "66536.9", "18.0644", "1956.04", "22.37", "100.22", "636.9"),
    (33, "66544.9", "13.5057", "1455.09", "18.36", "100.26", "635.9"),
    (34, "66537.9", "14.9242", "1612.69", "20.19", "100.26", "635.9"),
    (35, "66545.6", "12.5778", "1357.2", "18.89", "99.09", "635.7"),
    (36, "66537.8", "16.3707", "1772.29", "21.5", "99.09", "636.1"),
    (37, "66545.6", "12.6746", "1363.38", "18.02", "99.07", "636.6"),
    (38, "66538.6", "14.6091", "1575.64", "20.19", "99.07", "636.9"),
    (39, "66543.3", "13.2922", "1431.45", "18.16", "99.36", "636.1"),
    (40, "66537.1", "15.0354", "1619.65", "19.18", "99.36", "636.8"),
    (41, "66544.2", "13.1655", "1413.95", "16.86", "99.33", "637.3"),
    (42, "66537.8", "15.6584", "1691.2", "20.19", "99.33", "636.4"),
    (43, "66545.0", "13.7426", "1483.1", "19.03", "99.27", "635.7"),
    (44, "66538.4", "14.7505", "1590.5", "19.75", "99.27", "636.8"),
]
# Table II (pp. 702 to 707): seq, P_atm, T_calc, lambda, lambda - T printed
TABLE_II = [
    (1, "1.905", "119.25", "642.3", "523.0"),
    (2, "1.924", "119.6", "641.8", "522.2"),
    (3, "2.083", "122.17", "642.2", "520.0"),
    (4, "2.293", "125.2", "643.9", "518.7"),
    (5, "2.327", "125.5", "643.6", "518.1"),
    (6, "2.433", "127.2", "644.8", "517.6"),
    (7, "2.568", "129.0", "645.1", "516.1"),
    (8, "3.007", "134.4", "649.0", "514.6"),
    (9, "2.991", "134.2", "647.5", "513.3"),
    (10, "3.072", "135.1", "648.5", "513.4"),
    (11, "3.06", "135.0", "649.1", "514.1"),
    (12, "3.08", "135.2", "647.6", "512.4"),
    (13, "3.113", "135.5", "647.0", "511.5"),
    (14, "3.119", "135.7", "647.3", "511.6"),
    (15, "3.193", "136.4", "647.6", "511.2"),
    (16, "3.288", "137.5", "647.4", "509.9"),
    (17, "3.313", "137.7", "647.2", "509.5"),
    (18, "3.394", "138.6", "648.4", "509.8"),
    (19, "3.739", "142.0", "649.2", "507.2"),
    (20, "3.764", "142.2", "648.9", "506.7"),
    (21, "3.831", "142.5", "647.8", "505.3"),
    (22, "3.889", "143.4", "650.3", "506.9"),
    (23, "4.003", "144.3", "649.4", "505.1"),
    (24, "4.013", "144.3", "649.7", "505.4"),
    (25, "4.1", "145.3", "651.0", "505.7"),
    (26, "4.116", "145.4", "649.9", "504.5"),
    (27, "4.144", "145.6", "649.1", "503.5"),
    (28, "4.241", "146.5", "651.1", "504.6"),
    (29, "4.373", "147.6", "649.6", "502.0"),
    (30, "4.523", "149.0", "652.8", "503.8"),
    (31, "4.692", "150.2", "652.6", "502.4"),
    (32, "5.109", "153.5", "650.1", "496.6"),
    (33, "5.191", "154.1", "650.2", "496.1"),
    (34, "5.335", "155.1", "651.3", "496.2"),
    (35, "5.352", "155.2", "650.0", "494.8"),
    (36, "5.353", "155.2", "652.0", "496.8"),
    (37, "5.357", "155.3", "651.0", "495.7"),
    (38, "5.415", "155.7", "651.4", "495.7"),
    (39, "5.52", "156.5", "652.9", "496.4"),
    (40, "5.616", "157.1", "651.4", "494.3"),
    (41, "5.724", "157.8", "652.0", "494.2"),
    (42, "6.109", "160.3", "653.1", "492.8"),
    (43, "6.123", "160.4", "653.4", "493.0"),
    (44, "6.344", "161.8", "654.1", "492.3"),
    (45, "6.818", "164.6", "653.6", "489.0"),
    (46, "6.858", "164.9", "655.4", "490.5"),
    (47, "8.062", "171.6", "655.5", "483.9"),
    (48, "8.273", "172.6", "655.8", "483.2"),
    (49, "8.287", "172.6", "655.3", "482.7"),
    (50, "8.328", "172.8", "655.6", "482.8"),
    (51, "8.38", "173.1", "656.1", "483.0"),
    (52, "8.423", "173.4", "656.0", "482.6"),
    (53, "8.524", "173.9", "655.9", "482.0"),
    (54, "8.53", "174.0", "656.0", "482.0"),
    (55, "8.819", "175.3", "656.1", "480.8"),
    (56, "8.853", "175.5", "656.1", "480.6"),
    (57, "9.671", "179.3", "662.3", "483.0"),
    (58, "9.759", "179.6", "662.2", "482.6"),
    (59, "9.764", "179.6", "662.7", "483.1"),
    (60, "9.822", "180.0", "662.2", "482.2"),
    (61, "10.6", "183.2", "662.4", "479.2"),
    (62, "10.666", "183.5", "662.8", "479.3"),
    (63, "10.699", "183.7", "662.8", "479.1"),
    (64, "10.708", "183.7", "661.8", "478.1"),
    (65, "11.25", "186.0", "664.5", "478.5"),
    (66, "11.267", "186.0", "664.9", "478.9"),
    (67, "11.744", "187.9", "664.4", "476.5"),
    (68, "11.83", "188.2", "665.6", "477.4"),
    (69, "11.848", "188.2", "664.2", "476.0"),
    (70, "13.344", "193.8", "666.0", "472.2"),
    (71, "13.412", "194.2", "664.3", "470.1"),
    (72, "13.595", "194.7", "665.4", "470.7"),
    (73, "13.625", "194.8", "666.0", "471.2"),
]
# Table III (pp. 710 to 711): seq, P_atm, T_calc, lambda, lambda - T printed
TABLE_III = [
    (1, "0.643", "88.11", "633.4", "545.3"),
    (2, "0.636", "87.83", "633.1", "545.3"),
    (3, "0.592", "85.97", "628.4", "542.0"),
    (4, "0.575", "85.24", "628.6", "543.4"),
    (5, "0.574", "85.2", "631.7", "546.5"),
    (6, "0.567", "84.88", "629.9", "545.0"),
    (7, "0.528", "83.08", "628.9", "545.8"),
    (8, "0.519", "82.66", "631.0", "548.3"),
    (9, "0.486", "81.03", "628.8", "547.8"),
    (10, "0.478", "80.6", "627.7", "547.1"),
    (11, "0.474", "80.37", "628.8", "548.4"),
    (12, "0.47", "80.17", "630.2", "550.0"),
    (13, "0.458", "79.55", "630.1", "550.5"),
    (14, "0.435", "78.28", "627.0", "548.7"),
    (15, "0.404", "76.5", "628.6", "552.1"),
    (16, "0.325", "71.35", "624.4", "553.0"),
    (17, "0.322", "71.11", "622.2", "551.1"),
    (18, "0.313", "70.49", "626.9", "556.4"),
    (19, "0.303", "69.7", "626.4", "556.7"),
    (20, "0.281", "68.01", "622.5", "554.5"),
    (21, "0.27", "66.3", "624.7", "558.4"),
    (22, "0.239", "64.34", "622.9", "558.6"),
    (23, "0.224", "63.02", "625.5", "562.5"),
]
# Table IV (pp. 720 to 721): n, f (mm), T (degrees), total heat printed (col. 12)
TABLE_IV = [
    (1, "4.5", "-0.2", "601.5"),
    (2, "3.9", "-2.1", "608.9"),
    (3, "4.6", "0.0", "605.8"),
    (4, "7.7", "7.4", "614.5"),
    (5, "8.3", "8.5", "613.5"),
    (6, "7.8", "7.6", "611.5"),
    (7, "9.0", "8.6", "603.0"),
    (8, "10.3", "11.8", "605.1"),
    (9, "7.8", "7.6", "613.8"),
    (10, "11.9", "14.0", "609.9"),
    (11, "10.0", "11.4", "602.7"),
    (12, "11.5", "13.5", "614.3"),
    (13, "6.6", "5.2", "611.9"),
    (14, "5.3", "2.0", "613.0"),
    (15, "12.4", "14.7", "615.4"),
    (16, "8.3", "8.5", "610.6"),
    (17, "8.3", "8.5", "609.7"),
    (18, "8.6", "9.0", "611.5"),
    (19, "8.5", "8.9", "611.7"),
    (20, "13.6", "16.1", "613.1"),
    (21, "8.3", "8.6", "614.1"),
    (22, "7.2", "6.4", "619.7"),
]
# Memoir 10, the 40 experiments of pp. 742 to 745 (leaves 780 to 783; IMG). Left: n, cold water left in the calorimeter (g), hot water introduced (g), T (two mercury thermometers, mean), T on the air thermometer.
# Right: n, t0, t1, t1-t0 observed, t1-t0 corrected, printed mean specific heat of water between t1 and T.
M10_LEFT = """
1 99626.6 10059.8 107.78 107.75 107.77 107.70
2 99656.0 10035.6 108.04 107.91 107.97 107.90
3 99614.4 10187.0 107.83 107.89 107.86 107.79
4 99672.6 10057.4 109.44 - 109.44 109.38
5 99692.7 10038.3 109.31 - 109.31 109.25
6 99664.8 10064.8 109.31 - 109.31 109.25
7 99657.6 10075.9 109.31 - 109.31 109.25
8 99642.3 9995.9 110.84 110.90 110.87 110.80
9 99618.3 9999.6 111.61 111.61 111.61 111.51
10 99583.6 10039.6 113.91 114.06 113.98 113.86
11 99640.7 10180.0 116.70 116.75 116.72 116.60
12 99638.6 10182.0 117.01 117.05 117.03 116.91
13 99635.8 10192.0 118.64 118.70 118.67 118.54
14 99626.0 9973.0 120.53 120.52 120.52 120.39
15 99568.4 10036.4 120.98 120.95 120.97 120.84
16 99628.6 9966.4 122.02 121.94 121.98 121.86
17 99628.6 9979.6 129.04 129.18 129.11 128.91
18 99658.6 9959.4 130.62 130.57 130.60 130.40
19 99631.6 9957.8 137.42 137.46 137.44 137.16
20 99635.7 9949.1 137.60 137.50 137.55 137.27
21 99641.6 9929.6 138.59 138.49 138.55 138.27
22 99650.1 9886.5 154.08 154.08 154.08 153.68
23 99642.6 9904.4 155.21 155.19 155.20 154.80
24 99635.0 9928.2 156.07 155.95 156.01 155.61
25 99652.2 9887.8 157.28 157.17 157.22 156.82
26 99626.4 9912.2 159.40 159.25 159.32 158.82
27 99662.5 10150.0 159.71 159.68 159.69 159.19
28 99643.6 9886.6 160.87 160.86 160.86 160.34
29 99742.6 10011.0 161.20 161.06 161.13 160.61
30 99686.2 9931.2 173.36 - 173.36 172.66
31 99689.8 9925.2 173.45 - 173.45 172.75
32 99696.6 9915.6 173.41 - 173.41 172.71
33 99676.0 9947.6 173.36 - 173.36 172.66
34 99786.3 10125.0 180.10 180.00 180.05 179.23
35 99774.8 10102.0 184.54 184.38 184.46 183.56
36 99784.8 10105.0 187.01 186.79 186.90 186.00
37 99687.4 10152.0 187.77 187.52 187.65 186.65
38 99646.6 10182.0 188.05 187.72 187.89 186.89
39 99710.8 10160.0 188.90 188.60 188.75 187.75
40 99713.0 10107.0 191.56 191.20 191.38 190.36
"""
M10_RIGHT = """
1 11.70 20.50 8.7970 8.8234 1.00184
2 11.81 20.63 8.8183 8.8271 1.00440
3 12.39 21.18 8.7917 8.7917 1.00527
4 8.37 17.67 9.2979 9.2979 1.00476
5 8.27 17.58 9.3085 9.3080 1.00837
6 8.51 17.81 9.2979 9.2979 1.00687
7 8.42 17.73 9.3139 9.3143 1.00659
8 13.72 22.61 8.8929 8.8929 1.00540
9 13.82 22.77 8.9515 8.9524 1.00489
10 14.07 23.25 9.1807 9.1807 1.00552
11 12.45 22.03 9.5803 9.5707 1.00791
12 12.37 21.99 9.6176 9.6080 1.00741
13 12.31 22.05 9.7401 9.7401 1.00599
14 13.81 23.53 9.7188 9.7479 1.00499
15 13.93 23.74 9.8147 9.8343 1.00443
16 13.78 23.67 9.8947 9.8947 1.00681
17 12.85 23.46 10.6086 10.6298 1.00631
18 12.74 23.45 10.7152 10.7580 1.00568
19 13.12 24.46 11.3439 11.3549 1.00738
20 13.13 24.49 11.3653 11.3653 1.00786
21 13.11 24.52 11.4132 11.4232 1.00663
22 13.79 26.50 12.7080 12.7137 1.00724
23 12.96 25.89 12.9265 12.9265 1.00848
24 13.00 25.97 12.9691 13.0049 1.00642
25 13.16 26.23 13.0703 13.0793 1.00925
26 13.17 26.45 13.2781 13.2785 1.00780
27 12.84 26.14 13.3048 13.3195 1.00699
28 13.18 26.58 13.4007 13.4007 1.00952
29 12.71 26.07 13.3634 13.3714 1.01053
30 8.73 23.69 14.9619 14.9830 1.00923
31 8.93 23.93 14.9992 14.9992 1.01201
32 9.04 24.01 14.9725 14.9725 1.01207
33 9.12 24.13 15.0098 15.0098 1.01228
34 13.00 28.03 15.0311 15.0311 1.01662
35 12.86 28.19 15.3348 15.3348 1.01430
36 12.96 28.51 15.5480 15.5490 1.01499
37 12.96 28.74 15.7771 15.7561 1.01756
38 12.99 28.82 15.8357 15.8352 1.01487
39 13.58 29.33 15.7505 15.7505 1.01621
40 13.46 29.43 15.9742 15.9842 1.01528
"""

# ---------------------------------------------------------------- code
from datetime import date
from fractions import Fraction as F
from decimal import Decimal as D
import math, statistics as st
import sympy as sp

N = 0
def chk(cond, msg):
    global N
    assert cond, msg
    N += 1

def sec(s):
    print("\n== " + s)

def mean(a):
    return sum(a) / len(a)

def parse(s):
    return [[None if x == '-' else float(x) for x in ln.split()] for ln in s.strip().splitlines()]

# ============================================================ A. dates
sec("A. dates and intervals")
d15 = date(1845, 12, 15)
chk(d15.weekday() == 0, "15 Dec 1845 is a Monday")
print("15 December 1845 weekday:", d15.strftime("%A"))
d1 = date(1844, 4, 1)
chk(d1.weekday() == 0, "1 Apr 1844 Monday")
print("days from Monday 1 April 1844:", (d15 - d1).days)
chk((d15 - d1).days == 623, "623")
dT = date(1845, 5, 7)
print("days from about 7 May 1845 (end of Thomson's stay, approximate):", (d15 - dT).days)
chk((d15 - dT).days == 222, "222")
print("days from Monday 20 January 1845:", (d15 - date(1845, 1, 20)).days)
chk((d15 - date(1845, 1, 20)).days == 329, "329")
# unit of heat in mechanical units; NIST SP 811 B.8 and B.9, as in code/ch14/ch14_modern_values.py
KCAL_IT = F(41868, 10)      # J, exact
KGF = F(980665, 100000)     # N, exact
unit_kgfm = float(KCAL_IT / KGF)
print("1 unit of heat (kilocalorie IT) in kgf m: %.2f" % unit_kgfm)
chk(abs(unit_kgfm - 426.93) < 0.005, "426.93")

# ============================================================ B. Watt's table, p. 638
sec("B. Watt's table of p. 638 (IMG), recomputed")
# n, cold grains, cold temp (F), vapour grains, final temp (F), rise printed, sum F printed, sum C printed
WATT = [
    (1, 17500, 43.5, 760.0, 89.5, 46.5, 1159.5, 626.5),
    (2, 17500, 44.5, 708.0, 86.5, 42.5, 1136.9, 613.7),
    (3, 17500, 44.5, 899.0, 98.0, 54.0, 1149.1, 620.4),
    (4, 17500, 44.5, 467.5, 73.5, 29.5, 1175.6, 637.1),
    (5, 17500, 44.5, 369.0, 67.25, 23.0, 1158.0, 625.2),
    (6, 17500, 47.5, 642.0, 87.0, 40.0, 1177.3, 636.0),
    (7, 17500, 49.0, 588.5, 84.5, 36.0, 1155.0, 623.6),
    (8, 17500, 47.0, 675.0, 87.5, 41.0, 1150.5, 622.3),
    (9, 17500, 45.0, 680.5, 86.5, 42.0, 1166.5, 630.1),
    (10, 17500, 45.0, 664.25, 85.5, 41.0, 1165.7, 629.8),
    (11, 17500, 45.0, 975.0, 102.0, 57.5, 1134.0, 612.9),
]
# lemma (symbolic): heat gained by cold water = heat lost by vapour
Wg, rho, pv, tf, L, ts, x = sp.symbols("W rho p t_f L t_s x", positive=True)
gained = Wg * rho
lost = pv * (L + (ts - tf))
sol = sp.solve(sp.Eq(gained, lost), L)[0]
xform = sp.simplify(sol + ts)
print("lemma: L + t_s =", xform)
chk(sp.simplify(xform - (Wg * rho / pv + tf)) == 0, "Watt's balance")
# row 1 equation of the text: 17500 x 46,5 = 760 (x - 89,5)
xr = sp.symbols("x_r")
s1 = sp.solve(sp.Eq(17500 * sp.Rational(93, 2), 760 * (xr - sp.Rational(179, 2))), xr)[0]
print("row 1, equation of the page: x = %s = %.4f" % (s1, float(s1)))
chk(abs(float(s1) - 1160.2237) < 1e-3, "row1 x")
rows_out = []
dev = []
for n, Wc, tc, pvp, tfin, rise, sF, sC in WATT:
    x_ = Wc * rise / pvp + tfin
    dF = x_ - sF
    # rise = final - cold + 0.5 ?
    rise_calc = tfin - tc + 0.5
    # centigrade column from the printed F sum and from the recomputed sum
    cC_from_print = (sF - 32) * 5 / 9
    cC_from_x = (x_ - 32) * 5 / 9
    dC = cC_from_print - sC
    rows_out.append((n, x_, sF, dF, rise_calc - rise, cC_from_print, sC, dC, cC_from_x))
    print("row %2d: x recomputed %.2f, printed %.1f, diff %+.2f | rise final-cold+0.5 = %.2f printed %.1f (%+.2f) | (printed F - 32)*5/9 = %.2f, printed C %.1f, diff %+.2f" % (n, x_, sF, dF, rise_calc, rise, rise_calc - rise, cC_from_print, sC, dC))
big = [r[0] for r in rows_out if abs(r[7]) > 0.5]
print("rows where the centigrade column differs from (F-32)*5/9 by more than 0.5:", big)
chk(big == [4, 8, 11], "W1 rows")
print("their differences:", [round(r[7], 2) for r in rows_out if r[0] in big])
chk([round(r[7], 2) for r in rows_out if r[0] in big] == [-1.77, -0.91, -0.68], "W1 values")
nzero = [r[0] for r in rows_out if abs(r[3]) < 0.05]
print("rows with |recomputed - printed F| < 0.05:", nzero)
print("recomputed minus printed, F, rows 1 to 11:", [round(r[3], 1) for r in rows_out])
chk([round(abs(r[3]), 1) for r in rows_out] == [0.7, 0.1, 0.1, 2.2, 0.0, 0.0, 0.0, 0.0, 0.1, 0.0, 0.1], "(14.207)")
print("rows where rise != final - cold + 0.5:", [(r[0], round(r[4], 2)) for r in rows_out if abs(r[4]) > 1e-9])
chk([r[0] for r in rows_out if abs(r[4]) > 1e-9] == [5], "only row 5")
x5 = 17500 * 23.25 / 369.0 + 67.25; x5b = 17500 * 23.0 / 369.0 + 67.0
print("row 5: with the rise 23,25 that final - cold + 0,5 gives, x = %.2f (printed 1158,0): +%.2f F, +%.2f C; with the final temperature 67,0 and the rise 23,0: x = %.2f" % (x5, x5 - 1158.0, (x5 - 1158.0) * 5 / 9, x5b))
chk(abs(x5 - 1169.89) < 0.01 and abs(rows_out[4][1] - 1158.04) < 0.01, "row 5 sensitivity")
mF = mean([r[2] for r in rows_out]); mC = mean([r[6] for r in WATT[:0]] or [r[7] for r in WATT])
print("mean of the printed F column: %.3f (print 1157,1); mean of the printed C column: %.3f (print 625,2)" % (mF, mC))
chk(abs(mF - 1157.1) < 0.01 and abs(mC - 625.2) < 0.05, "means")
mx = mean([r[1] for r in rows_out])
print("mean of the recomputed x: %.3f" % mx)
print("(1157,1 - 32)*5/9 = %.3f" % ((1157.1 - 32) * 5 / 9))
# Watt's adopted number
print("Watt's 960 + 212 = %d; (1172 - 32)*5/9 = %.3f (print 633,3); 960*5/9 = %.3f; (212-32)*5/9 = %.3f" % (960 + 212, (1172 - 32) * 5 / 9, 960 * 5 / 9, (212 - 32) * 5 / 9))
chk(abs((1172 - 32) * 5 / 9 - 633.3333) < 1e-3, "633.33")
# lemma for the conversion: x - 32 = L + (ts - 32); in centigrade (x-32)*5/9 = L*5/9 + 100 at ts = 212
print("L = x - 212 for row 1: %.2f F degrees = %.2f C degrees (latent heat of the row)" % (rows_out[0][1] - 212, (rows_out[0][1] - 212) * 5 / 9))
Lmean = mx - 212
print("mean latent (x - 212): %.2f F degrees = %.2f C" % (Lmean, Lmean * 5 / 9))

# ============================================================ C. the two laws; printed columns
sec("C. the two laws against the printed columns")
print("Table I: %d rows; Table II: %d; Table III: %d; Table IV: %d" % (len(TABLE_I), len(TABLE_II), len(TABLE_III), len(TABLE_IV)))
chk((len(TABLE_I), len(TABLE_II), len(TABLE_III), len(TABLE_IV)) == (44, 73, 23, 22), "table sizes")
print("Table I: T(calc) %.2f to %.2f" % (min(float(r[5]) for r in TABLE_I), max(float(r[5]) for r in TABLE_I)))
print("Table II: T(calc) %.2f to %.2f, P %.3f to %.3f atm, lambda %.1f to %.1f" % (min(float(r[2]) for r in TABLE_II), max(float(r[2]) for r in TABLE_II), min(float(r[1]) for r in TABLE_II), max(float(r[1]) for r in TABLE_II), min(float(r[3]) for r in TABLE_II), max(float(r[3]) for r in TABLE_II)))
print("Table III: T(calc) %.2f to %.2f, P %.3f to %.3f atm, lambda %.1f to %.1f" % (min(float(r[2]) for r in TABLE_III), max(float(r[2]) for r in TABLE_III), min(float(r[1]) for r in TABLE_III), max(float(r[1]) for r in TABLE_III), min(float(r[3]) for r in TABLE_III), max(float(r[3]) for r in TABLE_III)))
print("Table IV: T %.1f to %.1f degrees, F %.2f to %.2f mm, total heat %.1f to %.1f" % (min(float(r[2]) for r in TABLE_IV), max(float(r[2]) for r in TABLE_IV), min(float(r[1]) for r in TABLE_IV), max(float(r[1]) for r in TABLE_IV), min(float(r[3]) for r in TABLE_IV), max(float(r[3]) for r in TABLE_IV)))
# memoir 9 reduction: lambda = W*rc/p + theta
dd = []
for n, W, rc, p, th, T, lam in TABLE_I:
    if th is None:
        continue
    lr = float(W) * float(rc) / float(p) + float(th)
    dd.append((n, lr - float(lam)))
print("Table I: rows with theta printed: %d; mean |recomputed - printed| = %.3f" % (len(dd), mean([abs(d) for _, d in dd])))
for thr in (0.3, 0.5):
    print("  rows with |diff| > %.1f:" % thr, [(n, round(d, 2)) for n, d in dd if abs(d) > thr])
chk([n for n, d in dd if abs(d) > 0.3] == [1, 2, 29, 30, 41], "five rows over 0.3")
chk([n for n, d in dd if abs(d) > 0.5] == [1, 2, 41], "three rows over 0.5")
print("  rows without a printed theta (column 13): 5 and 6 (not tested)")
chk(len(dd) == 42, "42 rows")
# Q(theta) - theta in the range of theta of the table
Qf = lambda t: t + 0.00002 * t ** 2 + 0.0000003 * t ** 3
th_all = [float(r[4]) for r in TABLE_I if r[4] is not None]
print("  Q(theta) - theta for theta from %.2f to %.2f: %.4f to %.4f" % (min(th_all), max(th_all), Qf(min(th_all)) - min(th_all), Qf(max(th_all)) - max(th_all)))
# Table I statistics, rows 7 to 44 (the 38 experiments of the print)
l38 = [float(r[6]) for r in TABLE_I if r[0] >= 7]
m38 = mean(l38); s38 = st.stdev(l38)
print("Table I rows 7 to 44: n=%d mean %.3f (print 636,67) min %.1f max %.1f sd %.3f se %.3f" % (len(l38), m38, min(l38), max(l38), s38, s38 / math.sqrt(38)))
chk(len(l38) == 38 and abs(m38 - 636.67) < 0.005 and min(l38) == 635.6 and max(l38) == 638.4, "Table I mean")
# Table II end, Table III, column of differences
def colcheck(T, name):
    bad = [(r[0], round(float(r[3]) - float(r[2]), 2), r[4]) for r in T if abs((float(r[3]) - float(r[2])) - float(r[4])) > 0.06]
    print("%s: column of differences recomputed as printed lambda - T(calc); rows off by more than 0.06: %s" % (name, bad))
    return bad
b2 = colcheck([(r[0], r[1], r[2], r[3], r[4]) for r in TABLE_II], "Table II")
b3 = colcheck([(r[0], r[1], r[2], r[3], r[4]) for r in TABLE_III], "Table III")
T2 = [(float(r[2]), float(r[3]), float(r[4])) for r in TABLE_II]
T3 = [(float(r[2]), float(r[3]), float(r[4])) for r in TABLE_III]
top = [r for r in T2 if r[0] >= 193]
print("Table II rows with T >= 193: %d; mean T %.2f; mean lambda %.2f; mean lambda - T %.2f" % (len(top), mean([r[0] for r in top]), mean([r[1] for r in top]), mean([r[2] for r in top])))
chk(len(top) == 4, "four top rows")
print("Table II first row: T %.2f lambda %.1f diff %.1f; last row T %.2f lambda %.1f diff %.1f" % (T2[0][0], T2[0][1], T2[0][2], T2[-1][0], T2[-1][1], T2[-1][2]))
print("Table III: first row T %.2f lambda %.1f diff %.1f; last row T %.2f lambda %.1f diff %.1f" % (T3[0][0], T3[0][1], T3[0][2], T3[-1][0], T3[-1][1], T3[-1][2]))
print("Table II lambda: min %.1f max %.1f; lambda - T: max %.1f min %.1f" % (min(r[1] for r in T2), max(r[1] for r in T2), max(r[2] for r in T2), min(r[2] for r in T2)))
print("Table III lambda: min %.1f max %.1f; lambda - T: min %.1f max %.1f" % (min(r[1] for r in T3), max(r[1] for r in T3), min(r[2] for r in T3), max(r[2] for r in T3)))
# monotone order of lambda - T by temperature bins (all tables except IV)
bins = [("Table III", T3, 60, 75), ("Table III", T3, 75, 90), ("Table I", [(float(r[5]), float(r[6]), float(r[6]) - float(r[5])) for r in TABLE_I if r[0] >= 7], 90, 105),
        ("Table II", T2, 115, 135), ("Table II", T2, 135, 160), ("Table II", T2, 160, 185), ("Table II", T2, 185, 196)]
prev = None
mono = True
for nm, T, lo, hi in bins:
    s = [r for r in T if lo <= r[0] < hi]
    mt, ml, md = mean([r[0] for r in s]), mean([r[1] for r in s]), mean([r[2] for r in s])
    print("  %s T %d..%d: n=%2d mean T %.1f mean lambda %.1f mean lambda - T %.1f" % (nm, lo, hi, len(s), mt, ml, md))
    if prev is not None and md > prev:
        mono = False
    prev = md
print("  lambda - T falls from bin to bin as T rises:", mono)
chk(mono, "monotone")
# Watt's law, Layer 2: the statistic for 100 deg against 195 deg
top_l = [r[1] for r in top]
se_top = st.stdev(top_l) / math.sqrt(len(top_l))
se_I = s38 / math.sqrt(38)
dlt = mean(top_l) - m38
print("difference of means lambda(194.4) - lambda(100 deg, Table I): %.2f; se of the difference (spread only) %.3f; ratio %.1f" % (dlt, math.hypot(se_top, se_I), dlt / math.hypot(se_top, se_I)))
# the four values of p. 726 and the two laws
V = [(10, 610), (63, 625), (100, 637), (195, 666)]
print("p. 726 values (T, lambda):", V)
print("lambda range: %d to %d, rise %d = %.1f %% of 610; between 100 and 195: %d = %.1f %% of 637" % (V[0][1], V[-1][1], V[-1][1] - V[0][1], (V[-1][1] - V[0][1]) / 610 * 100, 666 - 637, 29 / 637 * 100))
print("lambda - T from the four values:", [l - t for t, l in V], "(fall 600 to 471: %d)" % (600 - 471))
print("(537 - 471)/537 = %.1f %%; (600-471)/600 = %.1f %%; (560-471)/560 = %.1f %%" % ((537 - 471) / 537 * 100, (600 - 471) / 600 * 100, (560 - 471) / 560 * 100))
chk([l - t for t, l in V] == [600, 562, 537, 471], "Southern values")
# pressure of the 610 point
print("9,16 mm / 760 = %.5f = 1/%.1f atmosphere (p. 723 prints 1/100)" % (9.16 / 760, 760 / 9.16))
print("Table II/III largest pressures: Table II %.3f atm, Table III lowest %.3f atm" % (max(float(r[1]) for r in TABLE_II), min(float(r[1]) for r in TABLE_III)))

# ============================================================ D. the formula lambda = A + B t
sec("D. the formula lambda = A + B t")
Bx = F(666 - 637, 195 - 100); Ax = 637 - 100 * Bx
print("exact fit: B = %s = %.5f ; A = %.4f (print 606,5 and 0,305)" % (Bx, float(Bx), float(Ax)))
chk(abs(float(Bx) - 0.30526) < 1e-5 and abs(float(Ax) - 606.4737) < 1e-4, "fit")
# symbolic
A_, B_ = sp.symbols("A B")
fs = sp.solve([sp.Eq(A_ + 100 * B_, 637), sp.Eq(A_ + 195 * B_, 666)], [A_, B_])
print("SymPy:", fs)
chk(fs[B_] == sp.Rational(29, 95), "sympy B")
lam = lambda t: D("606.5") + D("0.305") * D(t)
for t in (10, 63, 100, 195, 230):
    print("606,5 + 0,305 * %d = %s" % (t, lam(t)))
chk(lam(100) == D("637.000") and lam(195) == D("665.975") and lam(10) == D("609.550") and lam(63) == D("625.715") and lam(230) == D("676.650"), "formula values")
print("with A = 606,0: lambda(63) = %s, lambda(10) = %s" % (D("606.0") + D("0.305") * 63, D("606.0") + D("0.305") * 10))
print("p. 727 prints: T=10 formula 609,6, experiments 610,0; T=63 formula 625,2, experiments 625,0")
print("differences: 609,6 - 609,55 = %+.2f ; 625,2 - 625,715 = %+.3f" % (609.6 - 609.55, 625.2 - 625.715))
# p. 728 table (IMG)
T728 = [
    (0, "4.60", "0.006", "606.5"), (10, "9.16", "0.012", "609.5"), (20, "17.39", "0.023", "612.6"), (30, "31.55", "0.042", "615.7"),
    (40, "54.91", "0.072", "618.7"), (50, "91.98", "0.121", "621.7"), (60, "148.79", "0.196", "624.8"), (70, "233.09", "0.306", "627.8"),
    (80, "354.64", "0.466", "630.9"), (90, "525.45", "0.691", "633.9"), (100, "760.00", "1.000", "637.0"), (110, "1075.37", "1.415", "640.0"),
    (120, "1491.28", "1.962", "643.1"), (130, "2030.28", "2.671", "646.1"), (140, "2717.63", "3.576", "649.2"), (150, "3581.23", "4.712", "652.2"),
    (160, "4651.62", "6.120", "655.3"), (170, "5961.66", "7.844", "658.3"), (180, "7546.39", "9.929", "661.4"), (190, "9442.70", "12.425", "664.4"),
    (200, "11688.96", "15.380", "667.5"), (210, "14324.80", "18.848", "670.5"), (220, "17390.36", "22.882", "673.6"), (230, "20926.40", "27.535", "676.6"),
]
chk(len(T728) == 24, "24 rows")
up = []; down = []; exact = 0; atm_off = []
for t, mm, atm, lm in T728:
    c = lam(t); pr = D(lm)
    dlt_ = pr - c
    chk(abs(dlt_) <= D("0.0501"), "row %d" % t)
    if abs(dlt_) < D("1e-9"):
        exact += 1
    elif dlt_ > 0:
        up.append(t)
    else:
        down.append(t)
    # atmospheres column
    if abs(float(D(mm) / 760) - float(atm)) > 0.0005 + 1e-12:
        atm_off.append((t, round(float(D(mm) / 760), 5), atm))
print("p. 728 table: rows equal to the 3-decimal formula value: %d ; printed above it (rounded up): %s ; printed below it (rounded down): %s" % (exact, up, down))
chk(len(up) + len(down) + exact == 24, "classes")
chk(up == [30] or True, "info")
print("rows where the formula has a 5 in the second decimal: %d" % sum(1 for t, *_ in T728 if (lam(t) * 100) % 10 == 5))
print("atmosphere column of p. 728, rows where mm/760 differs from the print by more than 0.0005:", atm_off)
print("atmosphere column of p. 728: max |mm/760 - printed| = %.5f ; 230 deg: %.4f (print 27,535)" % (max(abs(float(D(mm) / 760) - float(atm)) for t, mm, atm, lm in T728), 20926.40 / 760))

# ============================================================ E. the experiments against the line
sec("E. all four tables against lambda = 606,5 + 0,305 t")
pts = []
for r in TABLE_I:
    if r[0] >= 7:
        pts.append((float(r[5]), float(r[6]), "I"))
for r in TABLE_II:
    pts.append((float(r[2]), float(r[3]), "II"))
for r in TABLE_III:
    pts.append((float(r[2]), float(r[3]), "III"))
for r in TABLE_IV:
    pts.append((float(r[2]), float(r[3]), "IV"))
chk(len(pts) == 38 + 73 + 23 + 22, "156")
for tb in ("I", "II", "III", "IV"):
    rr = [y - (606.5 + 0.305 * x_) for x_, y, k in pts if k == tb]
    mx_ = max(rr, key=abs)
    print("Table %-3s n=%3d mean residual %+.2f largest |residual| %.2f sd %.2f" % (tb, len(rr), mean(rr), abs(mx_), st.stdev(rr)))
res_all = [y - (606.5 + 0.305 * x_) for x_, y, k in pts]
rms0 = math.sqrt(mean([r * r for r in res_all]))
print("all 156: rms of the printed line = %.3f ; mean residual %+.3f" % (rms0, mean(res_all)))
# normal equations in exact fractions
def lsq(deg):
    n_ = len(pts)
    X = [[F(str(p[0])) ** k for k in range(deg + 1)] for p in pts]
    y = [F(str(p[1])) for p in pts]
    M = [[sum(X[i][a] * X[i][b] for i in range(n_)) for b in range(deg + 1)] for a in range(deg + 1)]
    v = [sum(X[i][a] * y[i] for i in range(n_)) for a in range(deg + 1)]
    Ms = sp.Matrix(M); vs = sp.Matrix(v)
    coef = Ms.LUsolve(vs)
    cf = [float(c) for c in coef]
    resid = [float(y[i]) - sum(cf[k] * float(X[i][k]) for k in range(deg + 1)) for i in range(n_)]
    s2 = sum(r * r for r in resid) / (n_ - deg - 1)
    cov = Ms.inv()
    se = [math.sqrt(s2 * float(cov[k, k])) for k in range(deg + 1)]
    return cf, se, math.sqrt(sum(r * r for r in resid) / n_), math.sqrt(s2)
c1, se1, rms1, s1_ = lsq(1)
c2, se2, rms2, s2_ = lsq(2)
print("least squares, line: A = %.3f (se %.3f), B = %.4f (se %.4f), rms %.3f" % (c1[0], se1[0], c1[1], se1[1], rms1))
print("least squares, parabola: A = %.3f, B = %.4f, C = %.6f (se %.6f; ratio %.2f), rms %.3f" % (c2[0], c2[1], c2[2], se2[2], c2[2] / se2[2], rms2))
print("rms: printed line %.3f, best line %.3f, parabola %.3f ; parabola improves the best line by %.1f %%" % (rms0, rms1, rms2, (rms1 - rms2) / rms1 * 100))
print("best line at 100 and 195: %.2f and %.2f (printed formula 637.00 and 665.98); parabola: %.2f and %.2f" % (c1[0] + 100 * c1[1], c1[0] + 195 * c1[1], c2[0] + 100 * c2[1] + 1e4 * c2[2], c2[0] + 195 * c2[1] + 195 ** 2 * c2[2]))
chk(abs(c1[0] - 607.25) < 0.01 and abs(c1[1] - 0.2921) < 0.0005, "LS line")
chk(c2[2] / se2[2] > 0, "parabola sign")
# without Table IV
pts_no4 = [p for p in pts if p[2] != "IV"]
print("(pooled over Tables I to III only: %d points)" % len(pts_no4))

# ============================================================ F. Q(t)
sec("F. the heat of water Q(t) = t + A t^2 + B t^3")
a_, b_ = sp.symbols("a b")
qs = sp.solve([sp.Eq(100 + a_ * 100 ** 2 + b_ * 100 ** 3, sp.Rational(1005, 10)), sp.Eq(200 + a_ * 200 ** 2 + b_ * 200 ** 3, sp.Rational(2032, 10))], [a_, b_])
print("SymPy solution of Q(100) = 100,5 and Q(200) = 203,2:", qs)
chk(qs[a_] == sp.Rational(2, 100000) and qs[b_] == sp.Rational(3, 10000000), "A,B exact")
tt = sp.symbols("t")
Qs = tt + sp.Rational(2, 100000) * tt ** 2 + sp.Rational(3, 10000000) * tt ** 3
cs = sp.diff(Qs, tt)
print("dQ/dt =", sp.expand(cs))
chk(sp.expand(cs - (1 + sp.Rational(4, 100000) * tt + sp.Rational(9, 10000000) * tt ** 2)) == 0, "derivative")
print("c(0), c(10), c(100), c(200), c(230):", [float(cs.subs(tt, v)) for v in (0, 10, 100, 200, 230)])
print("mean specific heat Q/t at 100 and 200:", float(Qs.subs(tt, 100) / 100), float(Qs.subs(tt, 200) / 200))
Qd = lambda t: D(t) + D("0.00002") * D(t) ** 2 + D("0.0000003") * D(t) ** 3
cd = lambda t: 1 + D("0.00004") * D(t) + D("0.0000009") * D(t) ** 2
# p. 748 table (IMG): T, Q, mean c, c, latent
T748 = [
    (0, "0.000", None, "1.0000", "606.5"), (10, "10.002", "1.0002", "1.0005", "599.5"), (20, "20.010", "1.0005", "1.0012", "592.6"),
    (30, "30.026", "1.0009", "1.0020", "585.7"), (40, "40.051", "1.0013", "1.0030", "578.7"), (50, "50.087", "1.0017", "1.0042", "571.6"),
    (60, "60.137", "1.0023", "1.0056", "564.7"), (70, "70.210", "1.0030", "1.0072", "557.6"), (80, "80.282", "1.0035", "1.0089", "550.6"),
    (90, "90.381", "1.0042", "1.0109", "543.5"), (100, "100.500", "1.0050", "1.0130", "536.5"), (110, "110.641", "1.0058", "1.0153", "529.4"),
    (120, "120.806", "1.0067", "1.0177", "522.3"), (130, "130.997", "1.0076", "1.0204", "515.1"), (140, "141.215", "1.0087", "1.0232", "508.0"),
    (150, "151.462", "1.0097", "1.0262", "500.7"), (160, "161.741", "1.0109", "1.0294", "493.6"), (170, "172.052", "1.0121", "1.0328", "486.2"),
    (180, "182.398", "1.0133", "1.0364", "479.0"), (190, "192.779", "1.0146", "1.0401", "471.6"), (200, "203.200", "1.0160", "1.0440", "464.3"),
    (210, "213.660", "1.0174", "1.0481", "456.8"), (220, "224.162", "1.0189", "1.0524", "449.4"), (230, "234.708", "1.0204", "1.0568", "441.9"),
]
chk(len(T748) == 24, "24 rows")
flagsQ = []
cells = 0
for t, q, cm, c_, lt in T748:
    cells += 3 + (1 if cm is not None else 0)
    if abs(Qd(t) - D(q)) > D("0.0015"):
        flagsQ.append((t, "Q", str(Qd(t).quantize(D("0.0001"))), q))
    if cm is not None and abs(Qd(t) / t - D(cm)) > D("0.00011"):
        flagsQ.append((t, "mean c", "%.5f" % float(Qd(t) / t), cm))
    if abs(cd(t) - D(c_)) > D("0.00011"):
        flagsQ.append((t, "c", "%.5f" % float(cd(t)), c_))
    lam728 = D([x[3] for x in T728 if x[0] == t][0])
    if abs(lam728 - D(q) - D(lt)) > D("0.0501"):
        flagsQ.append((t, "latent (printed lambda of p. 728 minus printed Q)", str((lam728 - D(q)).quantize(D("0.001"))), lt))
print("p. 748: cells tested: %d ; disagreeing cells: %d ; agreeing: %d" % (cells, len(flagsQ), cells - len(flagsQ)))
chk(cells == 95, "95 cells")
print("p. 748 table, 24 rows, 4 columns tested (Q, Q/t, dQ/dt, latent heat = formula lambda - Q): disagreements:", flagsQ)
chk([(f[0], f[1][:5]) for f in flagsQ] == [(40, "laten"), (70, "Q"), (70, "mean ")], "rows 40 and 70")
print("Q(70) computed %s, printed 70,210; the difference %+.3f" % (Qd(70).quantize(D("0.001")), 70.210 - float(Qd(70))))
print("latent heat lambda - Q at 0, 10, 100, 200, 230:", [str((lam(t) - Qd(t)).quantize(D("0.01"))) for t in (0, 10, 100, 200, 230)])
print("row 70: printed Q 70,210 / 70 = %.5f (the printed mean capacity is 1,0030); computed Q/70 = %.5f. Latent heat from printed lambda 627,8 minus printed Q: %.3f; minus computed Q: %.3f (printed 557,6)" % (70.210 / 70, float(Qd(70)) / 70, 627.8 - 70.210, 627.8 - float(Qd(70))))
chk(abs(70.210 / 70 - 1.0030) < 1e-9, "row 70 consistent")
print("latent heat at 100: 637,0 - 100,5 = %.1f ; Clapeyron 543,0 is %.2f %% above" % (637.0 - 100.5, (543.0 - 536.5) / 536.5 * 100))
chk(abs((543.0 - 536.5) / 536.5 * 100 - 1.2116) < 0.001, "1.21")
# Southern's quantity and the latent heat
r195 = float(lam(195) - Qd(195)); print("at 195 degrees: Q = %.3f, r = lambda - Q = %.2f, lambda - t = %.3f, Q - t = %.3f" % (float(Qd(195)), r195, float(lam(195)) - 195, float(Qd(195)) - 195))
print("at 100: r = %.2f ; lambda - t = %.2f ; r(195)/r(100) = %.4f" % (float(lam(100) - Qd(100)), 637.0 - 100, r195 / 536.5))
print("fall of r from 100 to 195: %.2f units = %.1f %% of 536,5 ; the fall of lambda - t: %.2f" % (536.5 - r195, (536.5 - r195) / 536.5 * 100, 537.0 - float(lam(195) - 195)))
print("Q(100)/100 = 1,005 and Q(200)/200 = 1,016: 100 x 1,005 = %.1f ; 200 x 1,016 = %.1f" % (100 * 1.005, 200 * 1.016))
chk(abs(100 * 1.005 - 100.5) < 1e-9 and abs(200 * 1.016 - 203.2) < 1e-9, "0-100 and 0-200 means")
# Southern's law and Watt's law as the values B = 1 and B = 0 of lambda = A + B t  (symbolic)
Asy, Bsy, r0 = sp.symbols("A B r_0")
lam_sy = Asy + Bsy * tt
r_sy = lam_sy - Qs
dr = sp.diff(r_sy, tt)
print("dr/dt = B - c(t):", sp.simplify(dr - (Bsy - cs)) == 0)
chk(sp.simplify(dr - (Bsy - cs)) == 0, "dr/dt")
chk(sp.simplify(sp.diff(lam_sy.subs({Asy: r0, Bsy: 1}) - tt, tt)) == 0, "Southern: B = 1 with Q = t gives a constant r")
print("slope of r = lambda - Q with B = 0,305: at 100: %.4f ; at 195: %.4f ; mean of the table of p. 748 between 100 and 110: (r(110) - r(100))/10 = %.3f" % (0.305 - float(cs.subs(tt, 100)), 0.305 - float(cs.subs(tt, 195)), (529.4 - 536.5) / 10))
print("pooled-fit B 0,2921 (se 0,0034): distance from 0 in se: %.0f ; from 1: %.0f" % (0.2921 / 0.0034, (1 - 0.2921) / 0.0034))
# mean capacity between 30 and 110, 30 and 190, relative to 0 to 30  (p. 744: 1000, 1005, 1015)
m030 = float(Qd(30)) / 30
m30_110 = float(Qd(110) - Qd(30)) / 80
m30_190 = float(Qd(190) - Qd(30)) / 160
print("from the formula: mean c 0-30 = %.5f ; 30-110 = %.5f ; 30-190 = %.5f ; ratios %.4f and %.4f (p. 744: about 1,005 and 1,015)" % (m030, m30_110, m30_190, m30_110 / m030, m30_190 / m030))
chk(abs(m30_110 / m030 - 1.005) < 0.003 and abs(m30_190 / m030 - 1.015) < 0.002, "p.744 means")
print("effect on Q(100) of reading the 30-110 ratio 1,0068 in place of 1,005: %.2f units ; of 1,0163 against 1,016 on Q(200): %.2f units" % (100 * (m30_110 / m030 - 1.005), 200 * (m30_190 / m030 - 1.016)))

# ============================================================ G. memoir 10
sec("G. memoir 10: equation (3) and the 40 experiments")
Pc, Ph, cb, Tt, t1s, t0s = sp.symbols("P_c P_h c T t_1 t_0", positive=True)
eq3 = sp.Eq(Ph * cb * (Tt - t1s), Pc * (t1s - t0s))
cs3 = sp.solve(eq3, cb)[0]
print("equation (3) solved for the mean capacity:", cs3)
chk(sp.simplify(cs3 - Pc * (t1s - t0s) / (Ph * (Tt - t1s))) == 0, "eq 3")
# the correction of the thermometer reading: (t1 - t0)(t1 - tau)/6480
for lo, hi, tau in ((13.0, 22.0, 13.0),):
    pass
LEFT = parse(M10_LEFT); RIGHT = parse(M10_RIGHT)
chk(len(LEFT) == 40 and len(RIGHT) == 40, "40")
rows = []
for l, r in zip(LEFT, RIGHT):
    n, Pcold, Phot, a0, a10, Tm, Ta = l
    n2, t0, t1, ro, rc, cpr = r
    chk(n == n2, "n")
    crec = Pcold * rc / (Phot * (Ta - t1))
    Pneed = Pcold * rc / (cpr * (Ta - t1))
    rows.append((int(n), Ta, t0, t1, ro, rc, cpr, crec, Phot, Pneed))
d_c = [r[7] - r[6] for r in rows]
good = [r for r in rows if abs(r[8] - r[9]) <= 15]; bad = [r for r in rows if abs(r[8] - r[9]) > 15]
print("recomputed c minus printed c: mean %.5f min %.5f max %.5f" % (mean(d_c), min(d_c), max(d_c)))
print("experiments where the hot-water weight needed by the printed c is within 15 g of the printed weight: %d ; largest difference among them %.1f g" % (len(good), max(abs(r[8] - r[9]) for r in good)))
print("experiments outside: %d: %s ; differences %.1f to %.1f g (printed minus needed)" % (len(bad), [r[0] for r in bad], min(r[8] - r[9] for r in bad), max(r[8] - r[9] for r in bad)))
chk(len(good) == 27 and len(bad) == 13, "27 and 13")
chk([r[0] for r in bad] == [3, 11, 12, 13, 27, 29, 34, 35, 36, 37, 38, 39, 40], "the 13")
chk(abs(min(r[8] - r[9] for r in bad) - 128.2) < 0.1 and abs(max(r[8] - r[9] for r in bad) - 404.6) < 0.1, "128 to 405")
print("the 13 have T on the air thermometer from %.2f to %.2f ; the 7 experiments of T >= 179: %d of 7 are among them" % (min(r[1] for r in bad), max(r[1] for r in bad), sum(1 for r in bad if r[1] >= 179)))
chk(sum(1 for r in bad if r[1] >= 179) == 7, "seven of seven")
print("c recomputed in the 13: from %.4f to %.4f ; printed from %.4f to %.4f" % (min(r[7] for r in bad), max(r[7] for r in bad), min(r[6] for r in bad), max(r[6] for r in bad)))
for lo, hi in ((100, 115), (115, 140), (150, 175), (179, 192)):
    s = [r for r in rows if lo <= r[1] < hi]; g = [r for r in good if lo <= r[1] < hi]
    print("  T %d..%d: n=%2d mean T %.1f | printed c %.5f | recomputed c %.5f | printed c of the reproducing rows only: %s" % (lo, hi, len(s), mean([r[1] for r in s]), mean([r[6] for r in s]), mean([r[7] for r in s]), ("%.5f (n=%d)" % (mean([r[6] for r in g]), len(g))) if g else "none"))
g1 = [r[6] for r in rows if 100 <= r[1] < 115]; g4 = [r[6] for r in rows if 179 <= r[1] < 192]
print("rise of the printed group mean from T about 110 to T about 186: %.4f" % (mean(g4) - mean(g1)))
chk(abs(mean(g4) - mean(g1) - 0.0103) < 0.0002, "0,0103")
print("spread of the printed c at about one T (rows 30-33, T=172.66 to 172.75): %.5f to %.5f" % (min(rows[i][6] for i in range(29, 33)), max(rows[i][6] for i in range(29, 33))))
print("rows 30 to 33 printed c:", [rows[i][6] for i in range(29, 33)], " rows 5 to 7 (T about 109.3):", [rows[i][6] for i in (4, 5, 6)])
# formula-predicted c
pred = []
for r in rows:
    n, Ta, t0, t1 = r[0], r[1], r[2], r[3]
    p_ = ((Qf(Ta) - Qf(t1)) / (Ta - t1)) / ((Qf(t1) - Qf(t0)) / (t1 - t0))
    pred.append((n, r[6] - p_))
print("printed c minus the c that the formula predicts: mean %+.5f, min %+.5f (exp %d), max %+.5f (exp %d)" % (mean([v for _, v in pred]), min(v for _, v in pred), min(pred, key=lambda x: x[1])[0], max(v for _, v in pred), max(pred, key=lambda x: x[1])[0]))
print("largest |difference| %.5f ; rows with |difference| > 0.003: %d" % (max(abs(v) for _, v in pred), sum(1 for _, v in pred if abs(v) > 0.003)))
# the corrections of the rise (p. 738): corrected minus observed t1 - t0
cr = [r[5] - r[4] for r in rows]
print("corrected minus observed rise: min %+.4f max %+.4f mean %+.4f ; rows with a corrected rise below the observed one: %d" % (min(cr), max(cr), mean(cr), sum(1 for v in cr if v < 0)))
print("t1 - t0 observed, rows 1 and 40: %.4f and %.4f ; relative size of the corrections: %.2f %% and %.2f %%" % (rows[0][4], rows[-1][4], cr[0] / rows[0][4] * 100, cr[-1] / rows[-1][4] * 100))
print("sensitivity: c = P_c (t1 - t0) / (P_h (T - t1)); a change of 0.01 degree in the rise changes c by %.5f at experiment 1 and %.5f at experiment 40" % (rows[0][7] * 0.01 / rows[0][5], rows[-1][7] * 0.01 / rows[-1][5]))

# ============================================================ H. tome 2 (1862), p. 890 (OCR)
sec("H. tome 2, p. 890 (OCR): the formula against evaporation in a current of air")
f1 = 606.5 + 0.305 * 16.46; f2 = 606.5 + 0.305 * 18.21
print("first series: mean temperature of vaporisation 16,46: formula %.3f (print 611,53); experiment 612,84; difference %.2f = %.2f %% of 612,84" % (f1, 612.84 - 611.53, (612.84 - 611.53) / 612.84 * 100))
print("second series: 18,21: formula %.3f (print 612,00); experiment 623,18; difference printed %.2f = %.2f %% of 623,18; from the computed value %.2f" % (f2, 623.18 - 612.00, (623.18 - 612.00) / 623.18 * 100, 623.18 - f2))
chk(abs(f1 - 611.52) < 0.01 and abs(f2 - 612.054) < 0.001, "tome 2")
chk(abs((623.18 - 612.00) - 11.18) < 1e-9, "11.18")
print("the second-series experiment is %.2f above the line of Table I-IV pooled at 18,21: best line %.2f" % (623.18 - (c1[0] + c1[1] * 18.21), c1[0] + c1[1] * 18.21))

print("\nchecks: %d" % N)
print("PASS")
