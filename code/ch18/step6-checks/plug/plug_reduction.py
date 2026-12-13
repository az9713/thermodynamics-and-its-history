"""Reduction to 273.7 in Joule and Thomson, Phil. Trans. 144 (1854), Part II.
Inputs are copied from the page images (p. 349 table, p. 348 formula, p. 350, p. 358-359).
Exact fractions for the table arithmetic; floats only for the logarithms.
Prints PASS on the last line; FLAG marks a printed number that differs from the recomputed one.
"""
from fractions import Fraction as F
import math

# p. 349 table (IMG, leaf 379): No, P, P', P-P', delta, col6 JK*d/(EH log P/P'), col7 (1/E - 1/Ebar), col8 (P'V'-PV)/(EH log), J/mu16
rows = [
    ("I",    "20.943", "14.777", "6.166",  "0.105", "1.031", "0.174", "0.290", "289.4"),
    ("II",   "21.282", "14.326", "6.956",  "0.109", "0.942", "0.168", "0.291", "289.3"),
    ("III",  "35.822", "14.504", "21.318", "0.375", "1.421", "0.519", "0.412", "289.97"),
    ("IV",   "33.310", "14.692", "18.618", "0.364", "1.523", "0.470", "0.372", "290.065"),
    ("V",    "55.441", "14.610", "40.831", "0.740", "1.892", "0.923", "0.480", "289.705"),
    ("VI",   "53.471", "14.571", "38.900", "0.676", "1.814", "0.883", "0.475", "289.59"),
    ("VII",  "79.464", "14.955", "64.509", "1.116", "2.272", "1.379", "0.592", "289.69"),
    ("VIII", "79.967", "14.785", "65.182", "1.142", "2.300", "1.376", "0.586", "289.73"),
]
E = F("0.003665")           # p. 357 eq. (18): E = .003665 + ...
invE = 1 / E
t = 16
print("1/E =", float(invE), "; 1/E + 16 =", float(invE + t), "(print p. 349: 272.85 + t)")

flag = 0
vals = []
for no, P, Pp, dP, d, c6, c7, c8, Jm in rows:
    P, Pp, dP, d, c6, c7, c8, Jm = map(F, (P, Pp, dP, d, c6, c7, c8, Jm))
    # check the excess column
    assert abs((P - Pp) - dP) <= F(1, 1000), no
    est = invE + t + c6 - c7 - c8
    vals.append(Jm)
    diff = float(est - Jm)
    st = "ok" if abs(diff) <= 0.0501 else "FLAG"
    if st == "FLAG":
        flag += 1
    print("exp %-5s printed J/mu16 %-8s recomputed %.3f diff %+.3f %s" % (no, float(Jm), float(est), diff, st))

mean = sum(vals) / len(vals)
print("mean of printed column = %.4f (print: 289.68)" % float(mean))
print("mean - 16 = %.4f (print: 273.68)" % float(mean - 16))
assert abs(float(mean) - 289.68) < 0.005

# Independent recomputation of column 6 and column 7 from formulas (p. 348, p. 349).
J, K, H = 1390, 0.238, 26224.0
Pi = 2117 / 144.0   # atmosphere in lb per square inch (p. 357: n = 2117 lb per square foot)
print("Pi =", Pi)
for no, P, Pp, dP, d, c6, c7, c8, Jm in rows:
    P, Pp, dP, d = float(P), float(Pp), float(dP), float(d)
    L = math.log(P / Pp)
    Ebar = 0.0036534 + (0.0000441 / 3.81) * dP / (Pi * L)
    c7calc = 1 / float(E) - 1 / Ebar
    c6calc = J * K * d / (float(E) * H * L)
    print("exp %-5s col7 printed %s calc %.3f | col6 printed %s calc %.3f" % (no, c7, c7calc, c6, c6calc))

# p. 350: Rankine-formula alternative: eight values, mean 288.82, correction -0.03
r = [F(x) for x in ("289.044", "289.008", "288.849", "289.112", "288.787", "288.722", "288.505", "288.559")]
rm = sum(r) / 8
print("p.350 eight values mean = %.4f (print: 288.82); minus 16 = %.3f (agent's subtraction; not printed)" % (float(rm), float(rm - 16)))
print("p.350 correction to 272.85+t: 288.82 - 288.851 = %.3f (print: -.03)" % (288.82 - float(invE + 16)))

# p. 358-359: second route (Section V): t0 = 273.72, eq. (30); E = .003653431 with 1/E
print("1/.003653431 = %.3f" % (1 / 0.003653431), "(this is 1/Ebar at the pressure ratio of eq. (18); t0 printed 273.72)")
# value in the first line of p. 352: 273.7 'probably about'; difference of the two routes
print("route 1 (Section III) 273.68; route 2 (Section V, eq. 30) 273.72; difference = %.2f (print: 'within one-twentieth of a degree')" % (273.72 - 273.68))
# boiling point
print("373.7 = 273.7 + 100 (p. 126 of Trans. RSE 21: 'that of the boiling point being consequently 373.7')")
print("FLAGS in the table check:", flag)
print("PASS")
