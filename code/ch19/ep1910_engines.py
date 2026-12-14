"""Episode 19.10: the Admiral and the Thetis (Manual, arts 287 to 289), and Hirn's 432.

Printed numbers were read on the page images (Manual pp. 397 to 399, 404 to 407,
237, 300, 386; Hirn 1865 p. 56; Hirn 1862 pp. 50, 226). The steam formulas of art. 287
are recomputed from the pressure formula of art. 206, with the print's own constants.
Where print and arithmetic differ, both are shown and the difference is asserted.
Section numbers match ch19/ep1910.md.
"""
import math
from datetime import date

import sympy as sp

N = 0


def chk(name, cond):
    global N
    N += 1
    assert cond, "FAIL: " + name
    print("ok  ", name)


def close(x, y, tol):
    return abs(x - y) <= tol


# ---- §1 days (19.552) -----------------------------------------------------
preface = date(1859, 9, 22)
zurich = date(1865, 4, 24)
chk("22 Sep 1859 is a Thursday and 24 Apr 1865 a Monday", preface.weekday() == 3 and zurich.weekday() == 0)
chk("2041 days from 22 Sep 1859 to 24 Apr 1865", (zurich - preface).days == 2041)

# ---- §2 constants of art. 206 (p. 237) and art. 287 (p. 398) ----------------
A, B, C = 8.2591, 10 ** 3.43642, 10 ** 5.59873
a, b, J = 1109550, 540.4, 772


def P(t):                      # pounds per square foot, t absolute Fahrenheit (T + 461.2)
    return 10 ** (A - B / t - C / t ** 2)


def dP(t, h=1e-3):
    return (P(t + h) - P(t - h)) / (2 * h)


def tau_of_p(p):               # the inverse formula (2.) of art. 206
    return 1 / (math.sqrt((A - math.log10(p)) / C + B * B / (4 * C * C)) - B / (2 * C))


def v_of_tau(t):               # art. 287: v = (a - b tau)/(tau dp/dtau)
    return (a - b * t) / (t * dP(t))


def bisect(f, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


def engine(p1_in, p3_in, r, feed_F):
    """p1, p3 in pounds per square inch. Returns the recomputed quantities of art. 287."""
    p1, p3 = p1_in * 144, p3_in * 144
    t1 = tau_of_p(p1)
    v1 = v_of_tau(t1)
    v2 = r * v1
    t2 = bisect(lambda t: v_of_tau(t) - v2, 450.0, t1)
    p2 = P(t2)
    I = a * math.log(t1 / t2) - b * (t1 - t2)               # integral of v dp, (2.) p. 398
    Up = I + v2 * (p2 - p3)                                 # (3.) p. 398
    t4 = feed_F + 461.2
    h = J * (t2 - t4) + a * (1 + math.log(t1 / t2)) - b * t1    # (5.) p. 399
    return dict(t1=t1, t2=t2, v1=v1, v2=v2, p2=p2 / 144, I=I, U=Up, mep=Up / 144 / v2, h=h, ph=h / v2 / 144,
                eff=Up / h)


# ---- §3 proofs: identities of Layer 2 (19.545, 19.546) ---------------------
# (a) integration by parts for the diagram: net work = int v dp + v2 (p2 - p3)
v1s, v2s, p1s, p2s, p3s, n = sp.symbols("v1 v2 p1 p2 p3 n", positive=True)
vv = sp.symbols("vv", positive=True)
K0 = sp.symbols("K0", positive=True)
# p v^n = K0 on the expansion; check the identity for this family (n != 1)
pe = K0 * vv ** (-n)
lhs = p1s * v1s + sp.integrate(pe, (vv, v1s, v2s)) - p3s * v2s
# int v dp from p2 to p1, with v = (K0/p)^(1/n)
pp = sp.symbols("pp", positive=True)
Ivdp = sp.integrate((K0 / pp) ** (1 / n), (pp, K0 * v2s ** (-n), K0 * v1s ** (-n)))
rhs = Ivdp + v2s * (K0 * v2s ** (-n) - p3s)
sub = {p1s: K0 * v1s ** (-n)}
chk("net work p1 v1 + int p dv - p3 v2 = int v dp + v2 (p2 - p3), checked for p v^n = const (symbolic)",
    sp.simplify((lhs.subs(sub) - rhs).subs({n: sp.Rational(17, 16)})) == 0)
# (b) first-law accounting: heat expended = J(tau2 - tau4) + H2 + int v dp
J_, t1s, t2s, t4s, H1s, H2s, Is = sp.symbols("J tau1 tau2 tau4 H1 H2 I")
p1v1, p2v2 = sp.symbols("p1v1 p2v2")
E_B = J_ * (t1s - t4s) + H1s - p1v1            # energy of saturated steam at B (water heated + latent - p v)
E_C = J_ * (t2s - t4s) + H2s - p2v2
W_BC = p2v2 - p1v1 + Is                        # integral of p dv from B to C, by parts
Q_jacket = E_C - E_B + W_BC                    # first law between B and C
total = J_ * (t1s - t4s) + H1s + Q_jacket      # heat for the water + latent at tau1 + jacket
chk("heat expended = J(tau2-tau4) + H'2 + int v dp (second line of (5.), p. 399) from the first law",
    sp.simplify(total - (J_ * (t2s - t4s) + H2s + Is)) == 0)
# (c) the printed closed form
tt1, tt2, aa, bb = sp.symbols("tt1 tt2 aa bb", positive=True)
chk("a - b tau2 + a ln(tau1/tau2) - b(tau1 - tau2) = a(1 + ln(tau1/tau2)) - b tau1",
    sp.simplify((aa - bb * tt2 + aa * sp.log(tt1 / tt2) - bb * (tt1 - tt2)) - (aa * (1 + sp.log(tt1 / tt2)) - bb * tt1)) == 0)
# (d) Clapeyron form and the integral
tau = sp.symbols("tau", positive=True)
chk("int v dp = int (a/tau - b) dtau = a ln(tau1/tau2) - b (tau1 - tau2)",
    sp.simplify(sp.integrate(aa / tau - bb, (tau, tt2, tt1)) - (aa * sp.log(tt1 / tt2) - bb * (tt1 - tt2))) == 0)

# (e) the print's p_m/p1 = 17/r - 16 r^(-17/16) is the mean pressure for p v^(17/16) = const
rr = sp.symbols("r", positive=True)
pm = (p1s * v1s + sp.integrate(pe, (vv, v1s, rr * v1s))) / (rr * v1s)
chk("mean pressure of p v^(17/16) = const: p_m/p1 = 17/r - 16 r^(-17/16) (symbolic)",
    sp.simplify((pm.subs(sub).subs({n: sp.Rational(17, 16)}) / p1s.subs(sub).subs({n: sp.Rational(17, 16)}))
                - (17 / rr - 16 * rr ** sp.Rational(-17, 16))) == 0)

# ---- §4 the latent heat at 212 F, p. 300 and p. 386 (19.542) ---------------
t212 = 212 + 461.2
Hprime = a - b * t212
chk("H' = a - b tau at 673.2 is 745,752.7 (recomputed)", close(Hprime, 745752.72, 0.01))
chk("772 x 966 = 745,752", J * 966 == 745752)
chk("FLAG: printed 745,812 (p. 300) differs from 745,753 by 59 and from 772 x 966 by 60", 745812 - round(Hprime) == 59
    and 745812 - 745752 == 60)
chk("745,812 / 772 = 966.08", close(745812 / 772, 966.08, 0.005))
chk("a/J = 1437.2 (printed p. 386: 1437.2 = 461.2 + 976)", close(a / J, 1437.24, 0.005) and close(461.2 + 976, 1437.2, 1e-9))

chk("log approximation: ln(673.2/600) = 0.1151 and 2(t1-t2)/(t1+t2) = 0.1150 (art. 287 uses the exact logarithm)",
    round(math.log(673.2 / 600), 4) == 0.1151 and round(2 * 73.2 / 1273.2, 4) == 0.1150)

# ---- §5 the Admiral: recomputation against the print (19.544, 19.545) -------
adm_b = engine(33.7, 4.0, 25 / 6, 104)
adm_t = engine(34.3, 4.0, 6.25, 104)
print("Admiral bottom", {k: round(x, 3) for k, x in adm_b.items()})
print("Admiral top   ", {k: round(x, 3) for k, x in adm_t.items()})
chk("Admiral bottom: v2 50.353 against printed 50.375 (0.04 per cent)", close(adm_b["v2"], 50.375, 0.05))
chk("Admiral top: v2 74.288 against printed 74.4 (0.15 per cent)", close(adm_t["v2"], 74.4, 0.15))
chk("Admiral bottom: U' 109,576 against printed 109,552 (0.02 per cent)", close(adm_b["U"], 109552, 50))
chk("Admiral top: U' 117,364 against printed 117,338 (0.02 per cent)", close(adm_t["U"], 117338, 50))
chk("Admiral: h 906,649 and 925,374 against printed 906,989 and 925,678 (0.04 and 0.03 per cent)",
    close(adm_b["h"], 906989, 400) and close(adm_t["h"], 925678, 400))
chk("Admiral: final pressures 7.375 and 4.876 against printed 7.367 and 4.867",
    close(adm_b["p2"], 7.367, 0.01) and close(adm_t["p2"], 4.867, 0.01))
# the print's own arithmetic
chk("Admiral: U'/(144 v2) = 15.1 and 10.95", round(109552 / (144 * 50.375), 1) == 15.1
    and round(117338 / (144 * 74.4), 2) == 10.95)
chk("Admiral: mean of the two = 13.025 (printed 13.03)", close((15.1 + 10.95) / 2, 13.025, 1e-9))
chk("Admiral: 13.03 - 13.10 = -0.07; 0.07/13.10 = 0.53 per cent", round(13.03 - 13.10, 2) == -0.07
    and round(0.07 / 13.10 * 100, 2) == 0.53)
chk("Admiral: h/(144 v2) = 125.0 and 86.4; mean 105.7",
    round(906989 / (144 * 50.375), 1) == 125.0 and round(925678 / (144 * 74.4), 1) == 86.4
    and close((125 + 86.4) / 2, 105.7, 1e-9))
chk("Admiral: efficiencies 15.1/125 = 0.121, 10.95/86.4 = 0.127, 13.03/105.7 = 0.123 (printed)",
    round(15.1 / 125, 3) == 0.121 and round(10.95 / 86.4, 3) == 0.127 and round(13.03 / 105.7, 3) == 0.123)
chk("Admiral: U'/h = 109552/906989 = 0.1208 and 117338/925678 = 0.1268",
    round(109552 / 906989, 4) == 0.1208 and round(117338 / 925678, 4) == 0.1268)
chk("Admiral: 744 indicated horse-power, one horse-power = 33,000 x 60 = 1,980,000 foot-pounds per hour",
    33000 * 60 == 1980000)
chk("Admiral: 1,980,000/0.123 = 16.1 million; /2.97 = 5.42 million; /10 million = 0.542",
    round(1980000 / 0.123, -5) == 16100000 and round(16100000 / 2.97, -4) == 5420000
    and round(5420000 / 10e6, 3) == 0.542)
chk("Admiral: the feed-water and injection lines of p. 406 (0.0199, 0.0134 mean 0.0167)",
    close((0.0199 + 0.0134) / 2, 0.0167, 5e-5))
chk("Admiral: heat rejected per cubic foot swept: 15,830 and 10,865 have mean 13,347.5 (printed 13,347)",
    close((15830 + 10865) / 2, 13347.5, 0.51))
# approximate formulae, p. 406
chk("Admiral approximate: mean cut-off (0.24 + 0.16)/2 = 0.2, r = 5", close((0.24 + 0.16) / 2, 0.2, 1e-12))
chk("Admiral approximate: 34 x 0.505 = 17.17 and 17.17 - 4 = 13.17 (printed)", round(34 * 0.505, 2) == 17.17
    and round(17.17 - 4, 2) == 13.17)
pm_over_p1 = 17 / 5 - 16 * 5 ** (-17 / 16)
chk("FLAG: 17/r - 16 r^(-17/16) at r = 5 is %.4f; the print has 0.505 (17.17 against %.2f)" % (pm_over_p1, 34 * pm_over_p1),
    close(pm_over_p1, 0.5062, 5e-5) and close(34 * pm_over_p1, 17.21, 0.005))
chk("Admiral approximate: 13.17 - 13.10 = +0.07 ; 13.17/105.4 = 0.125", round(13.17 - 13.10, 2) == 0.07
    and round(13.17 / 105.4, 3) == 0.125)
chk("the indicator limit: half a pound per square inch is 72 pounds per square foot",
    0.5 * 144 == 72 and 0.07 < 0.5 and 0.15 < 0.5)
chk("limit / difference: 0.5/0.07 = 7.1 and 0.5/0.15 = 3.3", close(0.5 / 0.07, 7.14, 0.01) and close(0.5 / 0.15, 3.33, 0.01))

# ---- §6 the Thetis (19.547) -----------------------------------------------
th_b = engine(108.5, 3.3, 16, 122)
th_t = engine(104.0, 4.0, 14, 122)
print("Thetis bottom", {k: round(x, 3) for k, x in th_b.items()})
print("Thetis top   ", {k: round(x, 3) for k, x in th_t.items()})
chk("Thetis: U1 - U2 + v2 (p2 - p3) = 170151 + 21286 = 191437 and 162726 + 19382 = 182108 (printed)",
    170151 + 21286 == 191437 and 162726 + 19382 == 182108)
chk("Thetis: U'/(144 v2) = 20.68 and 21.61 (printed 20.7 and 21.6)",
    close(191437 / (144 * 64.27), 20.7, 0.02) and close(182108 / (144 * 58.52), 21.6, 0.02))
chk("Thetis: mean (20.7 + 21.6)/2 = 21.15 ; 21.15 - 21.00 = 0.15 ; 0.15/21.00 = 0.71 per cent",
    close((20.7 + 21.6) / 2, 21.15, 1e-9) and round(0.15 / 21.00 * 100, 2) == 0.71)
chk("Thetis: h/(144 v2) = 105.4 and 114.7 (printed 105 and 115); mean of printed 110",
    close(975301 / (144 * 64.27), 105.38, 0.01) and close(966524 / (144 * 58.52), 114.7, 0.01)
    and (105 + 115) / 2 == 110)
chk("Thetis: U'/h = 0.1963 and 0.1884 (printed 0.196 and 0.188); mean 0.192; 21.15/110 = 0.192",
    round(191437 / 975301, 4) == 0.1963 and round(182108 / 966524, 4) == 0.1884
    and round(21.15 / 110, 3) == 0.192)
chk("FLAG: 20.7/105 = 0.197 against the printed 0.196 (the printed 105 is rounded from 105.38)",
    round(20.7 / 105, 3) == 0.197 and round(20.7 / 105.38, 3) == 0.196)
chk("Thetis recomputed from the printed inputs: v2 64.44 and 58.68 (printed 64.27 and 58.52)",
    close(th_b["v2"], 64.44, 0.01) and close(th_t["v2"], 58.68, 0.01))
chk("Thetis recomputed: U' 192,100 and 181,316 (printed 191,437 and 182,108: +0.35 and -0.43 per cent)",
    close(th_b["U"], 192100, 100) and close(th_t["U"], 181316, 100))
chk("Thetis recomputed: mean effective pressure 20.70 and 21.46 (printed 20.7 and 21.6)",
    close(th_b["mep"], 20.70, 0.01) and close(th_t["mep"], 21.46, 0.01))
# how much of the difference the rounding of the printed inputs can carry
lo = hi = th_t["mep"]
for dp in (-0.5, 0.5):
    for dr in (-0.5, 0.5):
        e = engine(104.0 + dp, 4.0, 14 + dr, 122)
        lo, hi = min(lo, e["mep"]), max(hi, e["mep"])
print("Thetis top: mean effective pressure over the rounding box of the inputs: %.2f to %.2f" % (lo, hi))
chk("the printed 21.6 lies inside the range of the rounding of the printed inputs of the top end", lo <= 21.6 <= hi)

# sensitivity of the mean effective pressure (recomputed) to the inputs, for the tolerance of p. 404
sens = []
for args in ((33.7, 4.0, 25 / 6, 104), (34.3, 4.0, 6.25, 104), (108.5, 3.3, 16, 122), (104.0, 4.0, 14, 122)):
    p1_, p3_, r_, tf_ = args
    m0 = engine(*args)["mep"]
    sens.append((engine(p1_ + 0.25, p3_, r_, tf_)["mep"] - m0, engine(p1_, p3_, r_ * 1.01, tf_)["mep"] - m0,
                 engine(p1_, p3_ + 0.25, r_, tf_)["mep"] - m0))
chk("a change of 0.25 lb per sq in in p1 changes the mean effective pressure by 0.05 to 0.15 lb (computed)",
    all(0.05 < s[0] < 0.15 for s in sens))
chk("a change of 1 per cent in r changes it by 0.10 to 0.19 lb (computed)", all(0.09 < -s[1] < 0.20 for s in sens))
chk("a change of 0.25 lb in p3 changes it by 0.25 lb (computed)", all(close(-s[2], 0.25, 0.001) for s in sens))
# Admiral: the weight of steam per cubic foot swept, the heat rejected, the injection water (p. 406)
chk("Admiral: 1/v2 = 0.0199 and 0.0134 (the printed 'D1/r'); their mean is 0.01665, printed 0.0167",
    round(1 / 50.375, 4) == 0.0199 and round(1 / 74.4, 4) == 0.0134 and close((0.0199 + 0.0134) / 2, 0.01665, 1e-9)
    and close((1 / 50.375 + 1 / 74.4) / 2, 0.01665, 1e-4))
chk("Admiral: h - U' = 906989 - 109552 = 797,437 and 925678 - 117338 = 808,340 (the printed heat rejected)",
    906989 - 109552 == 797437 and 925678 - 117338 == 808340)
chk("Admiral: heat rejected per cubic foot swept 797437/50.375 = 15,830 and 808340/74.4 = 10,865; mean 13,347",
    round(797437 / 50.375) == 15830 and round(808340 / 74.4) == 10865 and close((15830 + 10865) / 2, 13347.5, 0.51))
chk("Admiral: 13,347 / (772 x 45) = 0.384 (the printed injection water, for the supposed 45 degrees)",
    round(13347 / (772 * 45), 3) == 0.384)

# ---- §7 Hirn, 1865 p. 56, 1862 pp. 50 and 226 (19.550, 19.551) ------------
chk("432/424 = 1.0189 ; 424/423.55 = 1.0011 ; 432/423.55 = 1.0200",
    round(432 / 424, 4) == 1.0189 and round(424 / 423.55, 4) == 1.0011 and round(432 / 423.55, 4) == 1.0200)
chk("772 ft lb per lb per F, as kgm per kg per C: 423.55 (Manual p. 300; the foot 0.3048 m is the book's input)",
    close(772 * 0.3048 * 9 / 5, 423.55, 0.005))
chk("Hirn's 432 is %.1f per cent above 423.55 and Joule's 424 is %.2f per cent above" % ((432 / 423.55 - 1) * 100, (424 / 423.55 - 1) * 100),
    close((432 / 423.55 - 1) * 100, 2.0, 0.01) and close((424 / 423.55 - 1) * 100, 0.11, 0.005))
chk("Hirn 1862 p. 226: Q = 1.0209 (144 - 100) = 44.92 (printed 44.92)", close(1.0209 * (144 - 100), 44.92, 0.005))

# ---- §8 further computed comparisons used in the episode -------------------
chk("Admiral: overall 0.123 x 0.542 = 0.0667 and 1,980,000/(2.97 x 10 million) = 0.0667",
    round(0.123 * 0.542, 4) == 0.0667 and round(1980000 / (2.97 * 10e6), 4) == 0.0667)
chk("p. 300: 10 million against 11,194,000 for carbon is the ratio 0.893", round(10e6 / 11194000, 3) == 0.893)
chk("Admiral approximate: the printed p_h 105.4 needs the coefficient 15.5 before p1/r: 15.5 x 34 x 0.2 = 105.4",
    close(15.5 * 34 * 0.2, 105.4, 1e-9))
chk("Thetis: printed v2(p2-p3) / v2 = 331.2 = 2.30 x 144 at both ends (21286/64.27 and 19382/58.52)",
    close(21286 / 64.27, 331.2, 0.05) and close(19382 / 58.52, 331.2, 0.05) and close(331.2 / 144, 2.30, 0.001))
chk("Thetis recomputed p2 - p3 = %.3f and %.3f against the printed 2.300 at both ends" % (th_b["p2"] - 3.3, th_t["p2"] - 4.0),
    close(th_b["p2"] - 3.3, 2.373, 0.002) and close(th_t["p2"] - 4.0, 2.267, 0.002))
chk("Thetis recomputed int v dp: 170,084 and 162,162 against the printed U1 - U2 of 170,151 and 162,726",
    close(th_b["I"], 170084, 2) and close(th_t["I"], 162162, 2))
chk("Thetis recomputed v2(p2-p3) = U' - int v dp = 22,016 and 19,155",
    close(th_b["U"] - th_b["I"], 22016, 3) and close(th_t["U"] - th_t["I"], 19155, 0.5))
sb, st = engine(108.5 + 0.3, 3.3, 16, 122), engine(104.0 + 0.3, 4.0, 14, 122)
chk("Thetis: a rise of 0.3 lb per sq in in p1 reproduces the printed v2 64.27 and 58.52 (computed)",
    close(sb["v2"], 64.27, 0.01) and close(st["v2"], 58.52, 0.01))
chk("Thetis: that shift raises U' at both ends (192,216 and 181,445) while the printed U' is 0.35 per cent below and 0.43 per cent above the unshifted",
    sb["U"] > th_b["U"] and st["U"] > th_t["U"] and close((191437 / th_b["U"] - 1) * 100, -0.345, 0.01)
    and close((182108 / th_t["U"] - 1) * 100, 0.437, 0.01))
chk("Thetis: printed h is 0.02 per cent above the recomputed value at the bottom and 0.17 per cent below at the top",
    close((975301 / th_b["h"] - 1) * 100, 0.025, 0.005) and close((966524 / th_t["h"] - 1) * 100, -0.167, 0.005))
chk("Thetis: printed v2/16 = 4.017 and v2/14 = 4.180 against recomputed v1 4.027 and 4.191 (0.25 per cent)",
    close(64.27 / 16, 4.017, 0.001) and close(58.52 / 14, 4.180, 0.001))
# the heat that keeps expanding steam dry, from tau dphi with phi = H'/tau + J ln tau (episode, Hirn 1862 p. 226)
def q_dry(t1, t2):
    return (a / J) * math.log(t1 / t2) - (t1 - t2)      # heat units per pound, tau in F degrees
q = q_dry(144 * 9 / 5 + 32 + 461.2, 100 * 9 / 5 + 32 + 461.2)
chk("heat to keep steam dry between 144 and 100 C: %.2f British units per lb = %.2f cal per kg (Hirn 1862 p. 226 prints 44.92)"
    % (q, q * 5 / 9), close(q * 5 / 9, 44.82, 0.01) and close((q * 5 / 9) / 44.92 - 1, -0.0022, 0.0003))
dq = (b + (a - b * 673.2) / 673.2 - J) / J
chk("heat to keep steam dry per degree of fall at 212 F: 1.135 (Hirn: 'un peu une calorie')", round(dq, 3) == 1.135)
chk("Hirn 1862: 1.0209 x 44 = 44.92 and 44.92/44 = 1.0209", round(44.92 / 44, 4) == 1.0209)

print("PASS", N)
