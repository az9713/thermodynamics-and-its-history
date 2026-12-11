# code/ch01/ep12_numbers.py -- every number that ch01/ep12.md (episode 1.2,
# Power and Towneley, 1660 to 1661) prints. Exact arithmetic with
# fractions.Fraction; floats only for printing.
# Data typed inline from EVIDENCE.md REPORT 6.2, page map of Power 1664,
# pp. 121 to 130 (IMG), and the table p. 129 (IMG). They agree with
# code/ch01/units.py section 4 and code/ch01/step6-checks/check_power_hooke.py.
# Run:  python -X utf8 code/ch01/ep12_numbers.py      (prints PASS at the end)
from fractions import Fraction as F

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def bar(s):
    """Power's decimal with a bar: '28|4' = 28.4 (REPORT 6.2, flag P-F1)."""
    if "|" not in s:
        return F(int(s))
    a, b = s.split("|")
    return F(int(a)) + F(int(b), 10 ** len(b))


def f2(x):
    return "%.2f" % float(x)


# ---------------------------------------------------------------------------
print("== 1. Exp. 9, 27 April 1661 (pp. 126 to 127): the standard ==")
church, beacon, barlow = bar("28|4"), bar("27|4"), bar("28|4")
check(church - beacon == 1, "fall of a just inch")
print("new church 28.4, beacon 27.4, Barlow 28.4; fall church -> beacon =", church - beacon, "in")
check(bar("50|15") == F("50.15") and bar("14|02") == F("14.02"), "bar notation")

# ---------------------------------------------------------------------------
print("\n== 2. The five runs of the table p. 129, and the text reading of p. 128 ==")
# label, AE (V0), AD (V), BD (h), p_s (barometer where sealed), p_r (where read)
# p_s, p_r: the Exp. 9 values of the same day, carried by inference (frame 2.3).
RUNS = [
    ("10T", "Exp. 10, long tube, top of the hill", "50|15", "84|75", "11|26", "27|4", "27|4"),
    ("10B", "Exp. 10, long tube, Barlow (new air)", "50|15", "83|8", "11|78", "28|4", "28|4"),
    ("11T", "Exp. 11, lesser tube, top of the hill", "9", "17|8", "13|86", "27|4", "27|4"),
    ("11M", "Exp. 11, lesser tube, Barlow, mountain air", "9", "17|35", "14|31", "27|4", "28|4"),
    ("11V", "Exp. 11, lesser tube, Barlow, valley air (table 14|02)", "9", "17|58", "14|02", "28|4", "28|4"),
]
EXTRA = [
    ("11Vt", "Exp. 11, valley air, text p. 128 (14|2)", "9", "17|58", "14|2", "28|4", "28|4"),
    ("10Bh", "Exp. 10, Barlow, if the hilltop air was kept", "50|15", "83|8", "11|78", "27|4", "28|4"),
]
# frame Part 4.2 fixed values: predicted AD and deviation in %
FRAME = {"10T": (85.14, -0.45), "10B": (85.70, -2.21), "11T": (18.21, -2.27),
         "11M": (17.50, -0.87), "11V": (17.77, -1.10), "11Vt": (18.00, -2.33),
         "10Bh": (82.68, +1.36)}

# Uncertainty, frame Part 2.5: method (c) +-1/2 division on AE and AD;
# method (d) +-0.005 in on BD (printed to 0.01 in); +-0.05 in on p_s, p_r (printed to 0.1 in).
dV, dh, dp = F(1, 2), F(5, 1000), F(5, 100)

res = {}
print("%-5s %7s %7s %7s %5s %5s | %8s %8s | %7s %7s | %8s %8s %8s | %6s %6s" % (
    "run", "AE", "AD", "BD", "p_s", "p_r", "AD/AE", "p_s/p", "predAD", "dev%", "p", "phat", "r", "bound", "in?"))
for key, lab, AE, AD, BD, ps, pr in RUNS + EXTRA:
    V0, V, h, ps, pr = map(bar, (AE, AD, BD, ps, pr))
    p = pr - h                       # (M-) at the place of reading: CD = BC - BD
    phat = ps * V0 / V               # (H): pressure the rule gives for the measured volume
    r = p - phat
    eps = r / phat
    pred = V0 * ps / p               # (1.14): AD predicted from AE, p_s, p_r, BD
    dev = (V - pred) / pred
    check(dev == eps, "relative deviation of AD equals epsilon: " + key)
    # Worst-case linear bound on r (derived in ep12_sympy.py, section 5):
    # one place (p_s = p_r = p0, one reading): |dr/dp0| = |1 - V0/V|
    # two places (two readings):              |dr/dp_r| = 1, |dr/dp_s| = V0/V
    if ps == pr and key != "10Bh":
        bp = abs(1 - V0 / V) * dp
    else:
        bp = dp + V0 / V * dp
    bound = bp + dh + phat * (dV / V0 + dV / V)
    inside = abs(r) <= bound
    res[key] = dict(V0=V0, V=V, h=h, ps=ps, pr=pr, p=p, phat=phat, r=r, eps=eps,
                    pred=pred, bound=bound, inside=inside, bp=bp)
    fp, fd = FRAME[key]
    check(abs(float(pred) - fp) < 0.005, "predicted AD as frame: " + key)
    check(abs(float(dev) * 100 - fd) < 0.005, "deviation as frame: " + key)
    print("%-5s %7s %7s %7s %5s %5s | %8.4f %8.4f | %7.2f %+7.2f | %8.3f %8.3f %+8.3f | %6.3f %6s" % (
        key, f2(V0), f2(V), f2(h), float(ps), float(pr), float(V / V0), float(ps / p),
        float(pred), float(dev) * 100, float(p), float(phat), float(r), float(bound), inside))

devs5 = [res[k]["eps"] for k, *_ in RUNS]
check(all(e < 0 for e in devs5), "all five table runs below the rule (new-air reading)")
print("five table runs: epsilon from %+.2f %% to %+.2f %%" % (float(max(devs5)) * 100, float(min(devs5)) * 100))
check(res["10Bh"]["eps"] > 0, "hilltop-air reading of Exp. 10 Barlow is above the rule")

# Inside / outside the bound
ins = [k for k, *_ in RUNS if res[k]["inside"]]
outs = [k for k, *_ in RUNS if not res[k]["inside"]]
print("inside the bound:", ins, "; outside:", outs)
check(outs == ["10B"], "only Exp. 10 Barlow (new air) is outside its bound")
check(res["10Bh"]["inside"] and res["11Vt"]["inside"], "hilltop reading and text reading inside")
for k in ("10B", "10Bh", "11Vt"):
    print("  %s: |r| = %.3f in, bound %.3f in (barometer part %.4f)" % (
        k, abs(float(res[k]["r"])), float(res[k]["bound"]), float(res[k]["bp"])))
# parts of the bound for 10B
q = res["10B"]
part_V = q["phat"] * (dV / q["V0"] + dV / q["V"])
print("  10B parts: volume %.3f, barometer %.4f, mercury %.3f; |r| - bound = %.3f in" % (
    float(part_V), float(q["bp"]), float(dh), float(abs(q["r"]) - q["bound"])))
check(abs(float(abs(q["r"]) - q["bound"]) - 0.080) < 0.0006, "10B: |r| exceeds bound by 0.080 in")
# relative size of the volume term at the lesser tube
for k in ("11T", "11M", "11V"):
    print("  %s: dV0/V0 = %.2f %%, dV/V = %.2f %%" % (k, float(dV / res[k]["V0"]) * 100, float(dV / res[k]["V"]) * 100))
check(abs(float(dV / 9) * 100 - 5.56) < 0.005, "1/2 division in 9 divisions = 5.56 %")
# lesser tube: bound against residual
for k in ("11T", "11M", "11V"):
    print("  %s: bound %.3f in against |r| %.3f in" % (k, float(res[k]["bound"]), abs(float(res[k]["r"]))))
# smallest V against largest V0 in each box (needed for 1 - V0/V > 0 on the box)
gapmin = min(res[k]["V"] - dV - (res[k]["V0"] + dV) for k, *_ in RUNS)
vmin11 = min(res[k]["V"] - dV for k in ("11T", "11M", "11V"))
print("  smallest V in the Exp. 11 boxes = %.2f; largest V0 = %.1f; smallest V - V0 over all boxes = %.2f"
      % (float(vmin11), float(F(9) + dV), float(gapmin)))
check(vmin11 == F("16.85") and gapmin > 0, "V > V0 on every box")

# Exact range of r over the box of readings (not linearized). r is monotone in each
# reading on the box (dr/dV0 < 0, dr/dV > 0, dr/dh = -1; one place: dr/dp0 = 1 - V0/V > 0
# because V > V0; two places: dr/dp_r = 1, dr/dp_s = -V0/V), so the extremes are at corners.
from itertools import product
print("  exact range of r over the box (corners):")
for key, *_ in RUNS + EXTRA:
    q = res[key]
    vals = []
    if q["ps"] == q["pr"] and key != "10Bh":
        for s0, s1, s2, s3 in product((-1, 1), repeat=4):
            V0_, V_, h_, p0_ = q["V0"] + s0 * dV, q["V"] + s1 * dV, q["h"] + s2 * dh, q["ps"] + s3 * dp
            vals.append((p0_ - h_) - p0_ * V0_ / V_)
    else:
        for s0, s1, s2, s3, s4 in product((-1, 1), repeat=5):
            V0_, V_, h_ = q["V0"] + s0 * dV, q["V"] + s1 * dV, q["h"] + s2 * dh
            ps_, pr_ = q["ps"] + s3 * dp, q["pr"] + s4 * dp
            vals.append((pr_ - h_) - ps_ * V0_ / V_)
    lo, hi = min(vals), max(vals)
    q["rlo"], q["rhi"] = lo, hi
    print("   %-5s r from %+.3f to %+.3f in; zero inside: %s" % (key, float(lo), float(hi), lo <= 0 <= hi))
check(res["10B"]["rhi"] < 0, "10B: r < 0 for every reading in the box")
check(all(res[k]["rlo"] <= 0 <= res[k]["rhi"] for k in ("10T", "11T", "11M", "11V", "11Vt", "10Bh")),
      "zero inside the exact range for the other runs")
print("  10B: largest r in the box = %.3f in" % float(res["10B"]["rhi"]))
check(abs(float(res["10B"]["rhi"]) + 0.081) < 0.0006, "10B largest r = -0.081")

# ---------------------------------------------------------------------------
print("\n== 3. Power's four terms, row by row: AD/AE against BC/CD (same-place runs) ==")
for key in ("10T", "10B", "11T", "11V", "11Vt"):
    q = res[key]
    print("  %-5s AD/AE = %.4f ; BC/CD = %.4f ; BC = %.1f, CD = BC - BD = %.2f" % (
        key, float(q["V"] / q["V0"]), float(q["ps"] / q["p"]), float(q["ps"]), float(q["p"])))
q = res["11M"]
print("  11M   AD/AE = %.4f ; p_s/CD = 27.4/%.2f = %.4f (sealed at 27.4, read at 28.4)" % (
    float(q["V"] / q["V0"]), float(q["p"]), float(q["ps"] / q["p"])))

# ---------------------------------------------------------------------------
print("\n== 4. (1.16) barometer implied by a same-place run: BC = AD.BD/ED ==")
FR16 = {"10T": 27.58, "10B": 29.34, "11T": 28.04, "11V": 28.73}
for key in ("10T", "10B", "11T", "11V"):
    q = res[key]
    ED = q["V"] - q["V0"]
    B = q["V"] * q["h"] / ED
    check(abs(float(B) - FR16[key]) < 0.005, "implied barometer " + key)
    print("  %-4s ED = %.2f, BC implied = %.2f against %.1f read in Exp. 9: difference %+.2f in" % (
        key, float(ED), float(B), float(q["ps"]), float(B - q["ps"])))

# ---------------------------------------------------------------------------
print("\n== 5. (1.17) the valley run, 14|2 (p. 128) against 14|02 (p. 129) ==")
a, b = res["11Vt"], res["11V"]
check(a["h"] - b["h"] == F("0.18"), "difference 0.18 in")
print("  14.2: predicted AD %.2f, eps %+.2f %% ; 14.02: predicted AD %.2f, eps %+.2f %%" % (
    float(a["pred"]), float(a["eps"]) * 100, float(b["pred"]), float(b["eps"]) * 100))

# ---------------------------------------------------------------------------
print("\n== 6. Length check of the tubes (REPORT 6.2, flag P-F6) ==")
# Exp. 10: 102 divisions in a tube 'about 42. inches'; if each division were 42/102 in,
# the air AD plus the mercury BD above the outer surface would exceed 42 in.
d10 = F(42, 102)
for key in ("10T", "10B"):
    L = res[key]["V"] * d10 + res[key]["h"]
    print("  %s: AD x 42/102 + BD = %.2f in against 'about 42'" % (key, float(L)))
L10T = res["10T"]["V"] * d10 + res["10T"]["h"]
check(abs(float(L10T) - 46.16) < 0.005, "46.16 in")
# Exp. 11: 31.5 divisions in 'about 26. inches' (measured from the outer mercury surface).
# If the mercury BD fills the divisions from AD to 31.5, one division is BD/(31.5 - AD) in.
for key in ("11T", "11V"):
    q = res[key]
    dd = q["h"] / (F(63, 2) - q["V"])
    print("  %s: division = BD/(31.5 - AD) = %.4f in; 31.5 divisions = %.2f in against 'about 26'" % (
        key, float(dd), float(dd * F(63, 2))))
dd11 = res["11T"]["h"] / (F(63, 2) - res["11T"]["V"])
check(abs(float(dd11 * F(63, 2)) - 31.87) < 0.005, "31.87 in")
check(abs(float(F(26) / F(63, 2)) - 0.8254) < 0.0001, "26/31.5")
print("  26/31.5 = %.4f in per division if the 31.5 divisions span 26 in" % float(F(26) / F(63, 2)))

# ---------------------------------------------------------------------------
print("\n== 7. Dates ==")
# Exp. 9: 27 April 1661; preface 1 Aug 1661; licence 5 Aug 1663; title 1664.
from datetime import date
d1 = (date(1661, 8, 1) - date(1661, 4, 27)).days
d2 = (date(1663, 8, 5) - date(1661, 8, 1)).days
check(d1 == 96, "27 Apr to 1 Aug 1661")
print("  27 April 1661 to 1 August 1661: %d days (same calendar for both dates)" % d1)
print("  1 August 1661 to 5 August 1663: %d days" % d2)
check(d2 == 734, "preface to licence")

print("\nPASS (%d checks)" % N)
