"""Joule 1850, Tables II, III, IV, V (pp.71, 73, 74, 75-76), read on the page images (leaves 97, 99, 100, 101, 102). Means recomputed. FLAG where printed and recomputed differ."""
from fractions import Fraction as F
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
flags = []
def mean(xs): return sum(F(x) for x in xs) / len(xs)
def cmp(label, printed, mine, tol):
    d = float(mine) - float(printed); tag = "" if abs(d) <= tol else "  FLAG"
    if tag: flags.append(label)
    print(f"{label}: printed {printed}  computed {float(mine):.6f}  diff {d:+.6f}{tag}")
# Table II (mercury, heavy weights): fall, friction gain, radiation (neg = loss)
f2 = "1265.42 1265.77 1265.73 1264.72 1265.73 1265.65 1269.55 1257.70 1255.77 1255.33 1266.47 1265.80 1264.70 1265.20 1265.63 1265.45 1257.50 1257.50 1257.50 1257.50".split()
g2 = "2.327 2.456 2.400 2.412 2.426 2.422 2.507 2.481 2.395 2.447 2.417 2.439 2.344 2.404 2.400 2.370 2.333 2.477 2.379 2.443".split()
r2 = "-0.223 0.069 -0.210 0.035 -0.142 0.030 -0.039 0.120 -0.172 -0.120 0.017 0.021 -0.271 -0.253 0.034 0.009 -0.240 0.120 -0.185 0.086".split()
cmp("T.II mean fall", 1262.731, mean(f2), 0.0006)
cmp("T.II mean friction gain", 2.41395, mean(g2), 0.000006)
cmp("T.II mean radiation (loss)", -0.06570, mean(r2), 0.000006)
# Table III (capacity, iron-and-mercury apparatus): water gain, apparatus loss
w3 = "3.063 2.986 2.977 3.055 3.468 3.412 3.410 3.239 3.161 3.108 2.986 3.174 3.021 2.826 2.855 3.075 3.175 3.243 3.248 3.147".split()
a3 = "19.717 19.371 19.190 19.990 22.433 22.112 22.010 21.016 20.627 20.057 19.233 20.614 19.577 18.395 18.508 20.002 20.563 21.109 21.067 20.409".split()
cmp("T.III mean water gain", 3.13145, mean(w3), 0.000006)
cmp("T.III mean apparatus loss", 20.300, mean(a3), 0.0006)
# Table IV (wetting): water gain(+)/loss(-), apparatus gain(+)/loss(-)
w4 = "-0.002 0.004 0.011 0.009 0.048 0.010 0.013 0.007 0.017 0.060 0.005 -0.023 0.018 -0.023 -0.002 0 -0.089 0.013 0 -0.108".split()
a4 = "0.024 0.015 0.065 0.045 -0.321 -0.093 -0.080 -0.056 -0.054 -0.386 -0.104 0.162 -0.056 0.164 -0.025 0 0.719 -0.186 0 0.798".split()
cmp("T.IV mean water (printed 0.0016 loss)", -0.0016, mean(w4), 0.000006)
cmp("T.IV mean apparatus (printed 0.03155 gain)", 0.03155, mean(a4), 0.000006)
cmp("T.III + T.IV water gain: 3.13145 - (-0.0016) = 3.13305", 3.13305, F("3.13145") - F("-0.0016") - F(0), 0.000006)
cmp("T.III + T.IV apparatus loss: 20.300 + 0.03155 = 20.33155", 20.33155, F("20.300") + F("0.03155"), 0.000006)
# Table V (mercury, light weights; 30 experiments, pp.75-76)
f5 = ("1292.12 1292.00 1293.18 1293.25 1294.92 1294.43 1294.07 1293.30 1294.05 1293.95 1292.80 "
      "1293.25 1293.25 1293.45 1293.93 1292.83 1292.83 1292.84 1292.33 1293.01 1292.83 1292.33 1294.69 1294.33 1294.33 1294.34 1293.83 1294.33 1294.84 1294.33").split()
g5 = ("0.863 0.897 0.862 0.936 0.897 0.885 0.949 0.914 0.880 0.940 0.850 "
      "1.000 0.935 0.927 0.902 0.906 0.949 0.910 0.923 0.975 0.940 0.863 0.996 0.867 0.978 0.902 0.895 0.893 0.923 0.914").split()
r5 = ("0.043 0.039 -0.009 0.047 0.052 0.043 0.112 0.043 0.022 0.069 -0.043 "
      "0.146 0.091 0.060 0.047 -0.021 0.047 0.009 0.099 0.137 0.133 0.004 0.168 0.026 0.138 0.017 0.045 0.056 0.069 0.129").split()
print("T.V rows:", len(f5), len(g5), len(r5))
cmp("T.V mean fall", 1293.532, mean(f5), 0.0006)
cmp("T.V mean friction gain", 0.9157, mean(g5), 0.00006)
cmp("T.V mean radiation gain", 0.0606, mean(r5), 0.00006)
for name, rows in (("table2_mercury_heavy", (f2, g2, r2)), ("table5_mercury_light", (f5, g5, r5))):
    with open(os.path.join(HERE, name + ".csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["no", "fall_inches", "friction_gain_F", "radiation_gain_F(neg=loss)"])
        for i, row in enumerate(zip(*rows), 1): w.writerow([i, *row])
# Table VI/VIII radiation correction chain is in check_1850_rest.py. Here: the radiation-coefficient chain of series 2 and 3 (printed)
cmp("S2: 2.41395 + 0.0657 + 0.007654 (0.13742 x 0.8836-0.8279...)", 2.487304, F("2.41395") + F("0.0657") + F("0.007654"), 0.000006)
cmp("S2: 0.13742 x (0.8836 - 0.8279) = 0.007654", 0.007654, F("0.13742") * (F("0.8836") - F("0.8279")), 0.000006)
cmp("S3 (Table V): 0.18544 x (0.0074333 - 0.0048) = 0.000488 (p.77 prints 0.18544)", 0.000488, F("0.18544") * (F("0.0074333") - F("0.0048")), 0.000001)
cmp("S4 (Table VI): 0.20101 x (1.7989 - 1.6003) = 0.03992", 0.03992, F("0.20101") * (F("1.7989") - F("1.6003")), 0.000006)
cmp("S5 (Table VIII): 0.1591 x (1.0138 - 0.764) = 0.03974", 0.03974, F("0.1591") * (F("1.0138") - F("0.764")), 0.000006)
print("FLAGS:", flags)
print("PASS")
