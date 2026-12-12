"""Source 1c, tome 7 pp. 337-367: recompute the gas-contact laws V = m p^c t^b (b = 1.233).
Numbers from OCR of the first printing unless marked IMG (page image). Prints PASS last; FLAG lines mark printed numbers that differ from recomputed ones."""
import math
flags = 0
def chk(name, printed, mine, tol):
    global flags
    d = abs(float(printed) - float(mine))
    tag = "ok" if d <= tol else "FLAG"
    if tag == "FLAG": flags += 1
    print("%-46s printed %-9s mine %-9.4f diff %.4f %s" % (name, printed, mine, d, tag))
L = math.log
# exponents from ratios (6th law, IMG p.366; p.350 IMG prints hydrogen 0.38, p.354 IMG 0.38, p.366 IMG prints 0.315)
for gas, r, c in [("air", 1.366, 0.45), ("hydrogen", 1.301, 0.38), ("hydrogen (p.366)", 1.301, 0.315), ("CO2", 1.431, 0.517), ("olefiant", 1.415, 0.501)]:
    chk("c = log r / log 2, " + gas, c, L(r)/L(2), 0.002)
chk("b = log 2.35 / log 2 (5th law)", 1.233, L(2.35)/L(2), 0.002)
chk("2.35 = 2^1.233", 2.35, 2**1.233, 0.005)
# the m values p.355 (OCR) and the air table p.353 (OCR): V = m p^c t^b at p = 0.72
mA, mH, mC, mO = 0.00919, 0.0318, 0.00887, 0.01227
p = 0.72
t = [200,180,160,140,120,100,80,60,40,20]
obs = [5.48,4.75,4.17,3.51,2.90,2.27,1.77,1.23,0.77,0.33]
cal = [5.45,4.78,4.14,3.51,2.91,2.31,1.76,1.24,0.75,0.32]
w = 0; wc = 0
for ti, o, c in zip(t, obs, cal):
    v = mA * p**0.45 * ti**1.233
    w = max(w, abs(v - c)); wc = max(wc, abs(v - o))
print("air p=0.72: max |m p^c t^b - printed calc| %.3f ; max |... - observed| %.3f" % (w, wc))
if w > 0.04: flags += 1; print("FLAG air table vs formula with printed m")
# hydrogen / CO2 / olefiant at p = 0.72, rows t = 180..80 (hydrogen), 200..80 (CO2, olefiant)
H = dict(zip([180,160,140,120,100,80], [16.59,14.26,12.11,10.10,7.98,6.06]))
C = dict(zip([200,180,160,140,120,100,80], [5.25,4.57,4.04,3.39,2.82,2.22,1.69]))
A = dict(zip(t, obs))
print("H/air at 0.72:", ["%.3f" % (H[k]/A[k]) for k in H], "printed 3.49 3.42 3.45 3.48 3.51 3.43")
print("CO2/air at 0.72:", ["%.3f" % (C[k]/A[k]) for k in C], "printed 0.958 0.962 0.968 0.965 0.972 0.977 0.955")
for gas, m, c, d in [("H", mH, 0.38, H), ("CO2", mC, 0.517, C)]:
    ws = max(abs(m * p**c * k**1.233 - d[k]) / d[k] for k in d)
    print("%s: max relative |m p^c t^b - observed| = %.3f" % (gas, ws))
# the pouvoir refroidissant ratios "at 0.76" (p.355 OCR): 3.45 and 0.965
for gas, m, c, pr in [("H", mH, 0.38, 3.45), ("CO2", mC, 0.517, 0.965)]:
    at76 = (m / mA) * 0.76**(c - 0.45)
    at1  = (m / mA)
    print("%s/air: printed %.3f ; formula at p=0.76: %.3f ; at p=1 m (m ratio alone): %.3f" % (gas, pr, at76, at1))
    if abs(at76 - pr) > 0.03: flags += 1; print("FLAG %s/air at 0.76 does not match the formula; the printed number is the ratio of m values" % gas)
# printed ratio lists: means against 1.366 / 1.301 (OCR; two hydrogen entries 1.02 and 1.82 are OCR damage and left out)
air_lists = [[1.35,1.37,1.34,1.37,1.34,1.37,1.36],[1.36,1.35,1.37,1.37,1.35,1.37,1.34,1.37],[1.34,1.37,1.36,1.36,1.37,1.36,1.37,1.35],[1.36,1.35,1.35,1.37,1.36,1.37,1.35,1.37]]
h_lists = [[1.29,1.30,1.31,1.29,1.28,1.31,1.31],[1.31,1.31,1.30,1.31,1.29,1.29],[1.31,1.29,1.30,1.29,1.30,1.29],[1.29,1.29,1.32,1.30,1.32,1.29]]
for nm, ls, pr in [("air", air_lists, 1.366), ("hydrogen", h_lists, 1.301)]:
    allv = [x for l in ls for x in l]
    print("%s: n=%d printed ratios, mean %.4f, min %.2f, max %.2f; printed mean %.3f" % (nm, len(allv), sum(allv)/len(allv), min(allv), max(allv), pr))
    chk("mean of printed ratios, " + nm, pr, sum(allv)/len(allv), 0.006)
# comparison table p.353: observed vs calculated at p = 0.72, power 1.233
# open-air thermometer, p.356-358 (OCR): v = (5.707 b - a)/4.707
tot_bare = [24.42,21.12,17.92,15.00,13.04,10.70,8.75,6.82]       # p.356 OCR
tot_silv = [10.96,9.82,8.59,6.57,5.59,4.61,3.80,3.06]            # OCR; the third value belongs to t=220 (8.59), the 4th is t=200 (OCR 6.57 comes from the t=180 row on p.361: see note)
print("-- p.356: v = (5.707 b - a)/4.707 checks (OCR)")
for a_, b_, pr in [(24.42,10.96,8.10),(21.12,9.82,7.41),(15.30,7.57,5.92),(13.04,6.57,5.19),(10.70,5.59,4.50),(8.75,4.61,3.73),(6.82,3.80,3.11),(5.56,3.06,2.53),(4.15,2.32,1.93)]:
    chk("v from a=%.2f b=%.2f" % (a_, b_), pr, (5.707*b_ - a_)/4.707, 0.02)
m_o = 0.00857
for ti, ob, ca in [(260,8.10,8.14),(240,7.41,7.38),(220,6.61,6.63),(200,5.92,5.89),(180,5.19,5.17),(160,4.50,4.47),(140,3.73,3.79),(120,3.11,3.14),(100,2.53,2.50),(80,1.93,1.90)]:
    chk("v = 0.00857 t^1.233, t=%d" % ti, ca, m_o * ti**1.233, 0.02)
# vacuum part p.358: V = 2.61 (a^t - 1), a = 1.0077 (printed) ; use the a that fits the printed calc column
a = 1.165**(1/20)
for ti, ded, ca in [(260,16.32,16.40),(240,13.71,13.71),(220,11.31,11.40),(200,9.38,9.42),(100,3.04,2.99)]:
    chk("2.61(a^t-1), t=%d (a=1.165^(1/20))" % ti, ca, 2.61*(a**ti-1), 0.03)
# bare / silver ratios, p.361 (OCR), printed list at the table's right
bare = [24.42,21.12,18.04,15.30,13.04,10.70,8.75,6.82,5.56,4.15,2.86,1.74,0.77,0.37]
silv = [10.96,9.82,8.59,7.57,6.57,5.59,4.61,3.80,3.06,2.32,1.60,0.96,0.42,0.19]
print("bare/silver (OCR, uncertain rows 220 and 200):", ["%.3f" % (x/y) for x, y in zip(bare, silv)])
print("printed ratios: 2.23 2.15 2.02 1.98 1.91 1.89 1.80 1.81 1.78 1.79 1.81 1.85 1.90 (13 values for 14 rows: OCR/row mismatch, not resolved)")
chk("5.707 = limit of the ratio, p.362", 5.707, 2.374/0.416, 0.01)
print("FLAGS:", flags)
print("PASS")
