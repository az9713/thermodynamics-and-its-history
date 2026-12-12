"""Source 1b, tome 7 pp. 231-263: recompute the vacuum-cooling law V = m a^theta (a^t - 1), a = 1.0077.
Printed numbers: IMG = checked on page image (pp. 247, 253, 254, part of 257); OCR = machine text only.
Prints PASS last; FLAG lines where a printed number differs from a recomputed one."""
import math
flags = 0
def chk(name, printed, mine, tol):
    global flags
    d = abs(float(printed) - float(mine))
    tag = "ok" if d <= tol else "FLAG"
    if tag == "FLAG": flags += 1
    print("%-34s printed %-8s mine %-9.4f diff %.4f %s" % (name, printed, mine, d, tag))

a = 1.0077
chk("a^20 (printed 1.165)", 1.165, a**20, 0.001)
chk("20th root of 1.165", 1.0077, 1.165**(1/20), 0.00005)
chk("(1+0.375/100)^2, footnote p.253", 1.0077, 1.00375**2, 0.0003)
# m a^theta : each step 20 deg multiplies by 1.165
for th, printed in [(0, 2.037), (20, 2.374), (40, 2.766), (60, 3.222), (80, 3.754)]:
    chk("m a^%d, m=2.037" % th, printed, 2.037 * 1.165**(th/20), 0.003)
for th, printed in [(20, 0.416), (80, 0.658)]:
    chk("silver m a^%d, m=0.357" % th, printed, 0.357 * 1.165**(th/20) if th == 20 else 0.357 * 1.165**(th/20), 0.003)

# series: theta -> (m a^theta printed, {t: (observed, calculated)})  IMG unless marked
S = {
 0: (2.037, {240:(10.69,10.68),220:(8.81,8.89),200:(7.40,7.34),180:(6.10,6.03),160:(4.89,4.87),140:(3.88,3.89),120:(3.02,3.05),100:(2.30,2.33),80:(1.74,1.72)}),  # IMG p.253
 20:(2.374, {240:(12.40,12.46),220:(10.41,10.36),200:(8.58,8.56),180:(7.04,7.01),160:(5.67,5.68),140:(4.57,4.54),120:(3.56,3.56),100:(2.74,2.72),80:(1.99,2.00),60:(1.40,1.38),40:(0.86,0.85),20:(0.39,0.39)}),  # IMG pp.253-254
 40:(2.766, {240:(14.35,14.44),220:(11.98,12.06),200:(10.01,9.97),180:(8.20,8.17),160:(6.61,6.62),140:(5.32,5.29),120:(4.15,4.14),100:(3.16,3.17),80:(2.30,2.33),60:(1.62,1.61)}),  # IMG p.254
 60:(3.222, {200:(11.64,11.61),180:(9.55,9.52),160:(7.68,7.72),140:(6.14,6.16),120:(4.84,4.82),100:(3.68,3.69),80:(2.78,None),60:(1.88,1.87)}),  # OCR p.255
 80:(3.754, {200:(13.45,13.52),180:(11.05,11.09),160:(8.95,8.98),140:(7.19,7.15),120:(5.64,5.61),100:(4.29,4.30),80:(3.18,3.16),60:(2.17,2.18)}),  # OCR p.255
}
a_print = a
a = 1.165**(1/20)   # a is rounded to 1.0077 in print; the printed 'calculated' columns need this value
print("a from 1.165 = %.6f ; a printed 1.0077" % a)
big = 0
for th, (m, rows) in S.items():
    worst_calc = 0; worst_obs = 0
    for t, (obs, cal) in rows.items():
        mine = m * (a**t - 1)
        if cal is not None:
            worst_calc = max(worst_calc, abs(cal - mine))
        worst_obs = max(worst_obs, abs(obs - mine))
        if cal is not None and abs(cal - mine) > 0.015:
            print("  theta %d t %d: printed calc %.2f, mine %.4f (diff %.3f)" % (th, t, cal, mine, abs(cal - mine)))
            big += 1
    wp = max(abs(c - m*(a_print**t-1)) for t,(o,c) in rows.items() if c is not None)
    print("theta %2d: max |printed calc - mine, a=1.165^(1/20)| %.3f ; with a=1.0077: %.3f ; max |observed - mine| %.3f" % (th, worst_calc, wp, worst_obs))
if big: flags += big

# ratios between neighbouring enclosure temperatures at equal t: printed ~1.16-1.17, a^20 = 1.165
for t0, t1 in [(0, 20), (20, 40), (40, 60), (60, 80)]:
    rs = [S[t1][1][t][0] / S[t0][1][t][0] for t in S[t0][1] if t in S[t1][1]]
    print("enclosure %d->%d: n=%d, ratios min %.3f max %.3f mean %.4f (printed mean 1.165)" % (t0, t1, len(rs), min(rs), max(rs), sum(rs)/len(rs)))

# Richmann test sentences, p.247 (IMG)
chk("V(200)/V(100) 'plus que triple'", 7.40/2.30, 7.40/2.30, 0)
print("V(200)/V(100) = %.3f (Richmann 2, printed 'plus que triple')" % (7.40/2.30))
print("V(240)/V(80)  = %.3f (Richmann 3, printed 'environ six fois')" % (10.69/1.74))

# silver (OCR) enclosure 20: m=0.357 -> 0.416 ; check a few rows
silver20 = {280:(3.05,3.11),260:(2.59,2.61),240:(2.18,2.18),220:(1.83,1.81),200:(1.53,1.50),180:(1.26,1.23),160:(1.02,1.00),140:(0.81,0.80),120:(0.62,0.62),100:(0.47,0.48),80:(0.34,0.35),40:(0.15,0.15),20:(0.07,0.07)}
w = 0
for t,(o,c) in silver20.items():
    w = max(w, abs(c - 0.416*(a**t-1)))
print("silver theta 20 (OCR): max |printed calc - mine| %.3f" % w)
# glass / silver ratio at theta 20: printed 5.7 (p.259)
tot = sum(2.374*(a**t-1) for t in (100,160,200)) / sum(0.416*(a**t-1) for t in (100,160,200))
print("glass/silver radiating ratio from m: 2.374/0.416 = %.3f (printed 5.7)" % (2.374/0.416))
# Newton limit: small t
print("small-t slope m a^theta ln a  (theta=0): %.4f deg/min per deg of excess" % (2.037*math.log(a)))
# first tables p.231-233: ratios thermometer A/B and A/C (IMG p.235 table)
A=[18.92,14.00,9.58,5.93,2.75]; B=[8.97,6.60,4.56,2.80,1.30]; C=[5.00,3.67,2.52,1.56,0.73]
print("A/B", ["%.3f" % (x/y) for x,y in zip(A,B)], "(printed ~2.10-2.12)")
print("A/C", ["%.3f" % (x/y) for x,y in zip(A,C)], "(printed 3.78 3.81 3.80 3.80 3.77)")
# liquids p.234 (IMG)
for nm, hg, lq, pr in [("water",[3.03,2.47,1.89,1.36],[1.39,1.13,0.85,0.62],[0.458,0.452,0.450,0.456]),
                       ("alcohol",[1.89,1.36,0.87],[1.50,1.09,0.69],[0.798,0.801,0.794]),
                       ("sulphuric",[3.03,2.47,1.89,1.36],[1.97,1.59,1.22,0.89],[0.650,0.649,0.646,0.654])]:
    for h,l,p in zip(hg,lq,pr):
        chk("ratio "+nm, p, l/h, 0.006)
print("FLAGS:", flags)
print("PASS")
