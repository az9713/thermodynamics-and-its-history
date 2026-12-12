"""Check Watt's expansive-working numbers (1782 specification, pp. 61-63 and Plate VIII) against rule B.
Model of the time: steam admitted to fraction c of the stroke, then pressure p = p0*c/x (pressure inversely as volume).
Run: python -X utf8 -I expansive_check.py"""
from fractions import Fraction as F
from math import log
import sys
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" | " + info if info else ""))
    fails += (not ok)

# 1. Fractions at the three points named in the text (c = 1/4, stroke 8 ft, steam 14 lb/in2)
c = F(1, 4); p0 = 14
for x, text in ((F(1, 2), F(7)), (F(3, 4), F(14, 3)), (F(1), F(7, 2))):
    p = p0 * c / x
    check(f"pressure at x={x} of stroke = {p} lb (text {float(text):.3f})", p == text)
check("1/2, 1/3, 1/4 of 14 lb are 7, 4 2/3, 3 1/2", [14*F(1,2), 14*F(1,3), 14*F(1,4)] == [7, F(14,3), F(7,2)])

# 2. Plate VIII ordinates 5/n, n = 6..20, against the printed values read from the image
printed = {6:.833, 7:.714, 8:.625, 9:.555, 10:.500, 11:.454, 12:.417, 13:.385, 14:.357,
           15:.333, 16:.312, 17:.294, 18:.277, 19:.262, 20:.250}   # n=13 read as .385 (.365 also seen)
worst = max(abs(float(F(5, n)) - v) for n, v in printed.items())
check("15 printed ordinates agree with 5/n within 0.0015", worst <= 0.0015, f"worst difference {worst:.4f} (n=19: exact {5/19:.4f}, printed .262)")
check("rows 1-5 are 1 (steam still admitted up to c = 5/20 = 1/4)", F(5, 20) == c)

# 3. Watt's sum: "greater than fifty-seven hundred parts" i.e. mean of the 20 ordinates > 0.57
ords = [F(1)]*5 + [F(5, n) for n in range(6, 21)]
mean20 = sum(ords) / 20
check("mean of the 20 ordinates > 0.57 (Watt)", mean20 > F(57, 100), f"{float(mean20):.4f}")

# 4. Exact mean pressure fraction m(c) = c(1 + ln(1/c)) and work per unit of steam m/c
print("c      m(c)         m/c      (m = work per stroke / (p0 * stroke volume))")
for cc in (F(1, 4), F(1, 3), F(1, 2)):
    m = float(cc) * (1 + log(1 / float(cc)))
    print(f"{str(cc):5s}  {m:.10f}  {m/float(cc):.4f}")
m4 = 0.25 * (1 + log(4))
check("c=1/4: m = 0.5966 > 0.5 ('more than one-half' with one-fourth of the steam)", abs(m4 - 0.5965735903) < 1e-9 and m4 > 0.5)
check("20-ordinate sum (0.5786) is below the integral (0.5966): right-end rule on a falling curve", float(mean20) < m4)
check("net load: 10 lb x 1/2 = 5 lb (Watt's 'five pounds on every square inch')", 10*F(1, 2) == 5)
check("mean steam pressure c=1/4 is 14*0.5966 = 8.35 lb/in2, above the 5 lb quoted", abs(14*m4 - 8.352) < 0.001)

# 5. Units: 30 inches of mercury, and a back-pressure illustration (my computation, not Watt's)
psi = 0.762 * 13595 * 9.80665 / 6894.757
check("30 in Hg = 14.73 lb/in2 (spec p.61 says 'nearly fourteen pounds': 14 used)", abs(psi - 14.73) < 0.01, f"{psi:.2f}")
b = 1.0
full = (14 - b) / 1; expa = (14 * m4 - b) / 0.25
check("with 1 lb back pressure the gain per unit steam is 2.26, not 2.386", abs(expa / full - 2.26) < 0.01, f"{expa/full:.3f}")
sys.exit(1 if fails else 0)
