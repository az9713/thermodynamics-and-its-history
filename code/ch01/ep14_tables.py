# code/ch01/ep14_tables.py -- every number of episode 1.4 (ch01/ep14.md) that comes
# from Boyle's two tables: Defence (1662), chap. V, p. 60 (condensation) and p. 64
# (rarefaction). Exact arithmetic with fractions.Fraction.
# Data typed inline from EVIDENCE.md REPORT 6.1, sections 5e and 5f (IMG readings),
# the same values as code/ch01/units.py and code/ch01/step6-checks/cond_check.py,
# rar_check.py. The script prints the Markdown rows of both tables of ep14.md.
# Run:  python -X utf8 code/ch01/ep14_tables.py      (prints PASS at the end)
from fractions import Fraction as F
from math import floor

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def p(s):
    """Parse a printed mixed number such as '29 2/16', '00' or '0 119/128'."""
    v = F(0)
    for t in s.split():
        v += F(t)
    return v


def tex(x, den=None):
    """Mixed number in LaTeX; den forces the printed denominator (e.g. sixteenths)."""
    x = F(x)
    sign = "-" if x < 0 else ""
    x = abs(x)
    w = x.numerator // x.denominator
    r = x - w
    if r == 0:
        return f"{sign}{w}"
    if den is not None and (r * den).denominator == 1:
        num, d = int(r * den), den
    else:
        num, d = r.numerator, r.denominator
    if w == 0:
        return f"{sign}\\tfrac{{{num}}}{{{d}}}"
    return f"{sign}{w}\\tfrac{{{num}}}{{{d}}}"


def printed_tex(s):
    """A printed cell kept in the printed form (denominator as printed)."""
    parts = s.split()
    if len(parts) == 1:
        return parts[0]
    w, fr = parts
    a, b = fr.split("/")
    return f"{w}\\tfrac{{{a}}}{{{b}}}"


# ===========================================================================
print("== A. Condensation table, Defence p. 60 (25 rows) ==")
C = p("29 2/16")  # column C, "Added to 29 1/8 makes"
# AA (quarter-inch spaces), A (inches), B, D, E -- as printed (REPORT 6.1, 5e)
cond = [
    (48, "12", "00", "29 2/16", "29 2/16"), (46, "11 1/2", "01 7/16", "30 9/16", "30 6/16"),
    (44, "11", "02 13/16", "31 15/16", "31 12/16"), (42, "10 1/2", "04 6/16", "33 8/16", "33 1/7"),
    (40, "10", "06 3/16", "35 5/16", "35"), (38, "9 1/2", "07 14/16", "37", "36 15/19"),
    (36, "9", "10 2/16", "39 4/16", "38 7/8"), (34, "8 1/2", "12 8/16", "41 10/16", "41 2/17"),
    (32, "8", "15 1/16", "44 3/16", "43 11/16"), (30, "7 1/2", "17 15/16", "47 1/16", "46 3/5"),
    (28, "7", "21 3/16", "50 5/16", "50"), (26, "6 1/2", "25 3/16", "54 5/16", "53 10/13"),
    (24, "6", "29 11/16", "58 13/16", "58 2/8"), (23, "5 3/4", "32 3/16", "61 5/16", "60 18/23"),
    (22, "5 1/2", "34 15/16", "64 1/16", "63 6/11"), (21, "5 1/4", "37 15/16", "67 1/16", "66 4/7"),
    (20, "5", "41 9/16", "70 11/16", "70"), (19, "4 3/4", "45", "74 2/16", "73 11/19"),
    (18, "4 1/2", "48 12/16", "77 14/16", "77 2/3"), (17, "4 1/4", "53 11/16", "82 12/16", "82 4/17"),
    (16, "4", "58 2/16", "87 14/16", "87 3/8"), (15, "3 3/4", "63 15/16", "93 1/16", "93 1/5"),
    (14, "3 1/2", "71 5/16", "100 7/16", "99 6/7"), (13, "3 1/4", "78 11/16", "107 13/16", "107 7/13"),
    (12, "3", "88 7/16", "117 9/16", "116 4/8"),
]
check(len(cond) == 25, "25 condensation rows")
# readings that REPORT 6.1 fixed by arithmetic, not by the image (frame Part 7, item 13a)
arith_c = {14: "B numerator from D - C", 23: "B denominator damaged", 30: "E: the 3 read by arithmetic"}
V0c = F(12)  # 48 spaces = 12 in
cres = {}
nDBC = 0
nE = 0
for AA, A, B, D, E in cond:
    a, b, d, e = p(A), p(B), p(D), p(E)
    check(a * 4 == AA, f"A = AA/4 at AA={AA}")
    ph = C * F(48, AA)
    check(ph == C * V0c / a, "C x 48/AA = C x 12/A")
    nDBC += (b + C == d)
    nE += (ph == e)
    cres[AA] = dict(a=a, b=b, d=d, e=e, ph=ph, r=d - ph, eps=(d - ph) / ph, bc=b + C)
check(nDBC == 23, "D = B + C in 23 of 25 rows")
check(nE == 18, "E = C x 48/AA exactly in 18 of 25 rows")
print("D = B + C in", nDBC, "of 25 rows (circular at AA = 14 and 23, where B was read by arithmetic)")
print("printed E = C x 48/AA exactly in", nE, "of 25 rows")

# three faults
e42 = cres[42]["ph"]
check(e42 == 33 + F(2, 7) and e42 - p("33 1/7") == F(1, 7), "AA=42")
print("fault AA=42: 29 2/16 x 48/42 =", tex(e42), "; printed 33 1/7; printed is low by 1/7 =", round(float(F(1, 7)), 4), "in")
check(cres[17]["bc"] == p("82 13/16") and cres[17]["bc"] - cres[17]["d"] == F(1, 16), "AA=17")
print("fault AA=17: B + C =", tex(cres[17]["bc"], 16), "; printed D 82 12/16; difference 1/16 in")
check(cres[16]["bc"] == p("87 4/16") and p("58 12/16") + C == cres[16]["d"], "AA=16")
print("fault AA=16: printed B 58 2/16 gives B + C =", tex(cres[16]["bc"], 16), "; B = 58 12/16 gives the printed D 87 14/16")

# the six cells that differ from C x 48/AA by rounding: unit test
print("rounded E cells: printed - exact, and the units of which the printed value is the nearest multiple")
rounded = [AA for AA in cres if cres[AA]["ph"] != cres[AA]["e"] and AA != 42]
check(sorted(rounded) == [20, 28, 36, 40, 44, 46], "six rounded cells")


def nearest(x, unit):
    k = floor(x / unit + F(1, 2))
    return unit * k


units = {"1/16": F(1, 16), "1/8": F(1, 8), "1/4": F(1, 4), "1": F(1)}
near = {}
for AA in sorted(rounded, reverse=True):
    ph, e = cres[AA]["ph"], cres[AA]["e"]
    ok = [u for u, val in units.items() if nearest(ph, val) == e]
    near[AA] = ok
    print("  AA=%d: exact %s = %.4f, printed %s, printed - exact = %+.4f in; nearest multiple of: %s"
          % (AA, tex(ph), float(ph), tex(e, 16), float(e - ph), ", ".join(ok) if ok else "none"))
check(near[46] == ["1/16", "1/8"] and near[44] == ["1/16", "1/8", "1/4"], "46, 44: nearest sixteenth")
check(near[36] == ["1/8"] and near[40] == ["1/8", "1/4", "1"], "36: eighth; 40: eighth, quarter, whole")
check(near[28] == ["1/4", "1"] and near[20] == ["1/4", "1"], "28, 20: quarter and whole, not eighth")
mxround = max(abs(cres[AA]["e"] - cres[AA]["ph"]) for AA in rounded)
check(mxround == F(1, 10), "largest rounding 1/10 in at AA = 20")
print("largest |printed - exact| among the six:", mxround, "in (AA = 20)")
alt = {36: nearest(cres[36]["ph"], F(1, 16)), 28: nearest(cres[28]["ph"], F(1, 8)), 20: nearest(cres[20]["ph"], F(1, 8))}
check(alt[36] == p("38 13/16") and alt[28] == p("49 7/8") and alt[20] == p("69 7/8"), "nearest-unit alternatives")
print("not printed: nearest sixteenth at AA = 36 is", tex(alt[36], 16), "; nearest eighth at AA = 28 is", tex(alt[28], 8),
      "and at AA = 20 is", tex(alt[20], 8))
frac = F(1, 8) / 3
print("at V = 3 in, 1/8 in is %.1f %% of the length of the air" % (float(frac) * 100))
check(abs(float(frac) * 100 - 4.2) < 0.05, "1/8 of 3 in = 4.2 %")

# residuals with printed D and computed phat
mx = max(cres, key=lambda k: abs(cres[k]["r"]))
check(mx == 12 and cres[12]["r"] == F(17, 16), "largest r = 1 1/16 at AA=12")
mxe = max(cres, key=lambda k: cres[k]["eps"])
check(mxe == 34 and abs(float(cres[34]["eps"]) * 100 - 1.234) < 5e-4, "largest eps at AA=34")
neg = sorted(k for k in cres if cres[k]["r"] < 0)
zer = [k for k in cres if cres[k]["r"] == 0]
check(neg == [15] and zer == [48], "printed D: r<0 only at 15, r=0 at 48")
print("largest r = %s = %.4f in at AA = 12 (D = %s, phat = %s)" % (tex(cres[12]["r"]), float(cres[12]["r"]),
      tex(cres[12]["d"], 16), tex(cres[12]["ph"])))
print("largest eps = %+.3f %% at AA = 34; r < 0 only at AA = 15 (%+.4f in, %+.3f %%); r = 0 at AA = 48"
      % (float(cres[34]["eps"]) * 100, float(cres[15]["r"]), float(cres[15]["eps"]) * 100))
pos = [k for k in cres if cres[k]["r"] > 0]
check(len(pos) == 23, "23 positive residuals")
mean_eps = sum(cres[k]["eps"] for k in cres) / 25
print("positive residuals: %d of 25; mean eps over 25 rows = %+.3f %%" % (len(pos), float(mean_eps) * 100))
# a common factor (1 + f) on V0 makes eps' = (1 + eps)/(1 + f) - 1; the mean of eps' is 0 exactly for f = mean eps
f = mean_eps
check(sum((1 + cres[k]["eps"]) / (1 + f) - 1 for k in cres) == 0, "f = mean eps centres eps'")
dV0 = 12 * f
check(dV0 < F(1, 8), "12 f < 1/8 in")
print("V0 larger by the factor 1 + %.5f, that is by %.4f in (< 1/8 in), gives relative residuals with mean 0"
      % (float(f), float(dV0)))
pos_after = sum(1 for k in cres if (1 + cres[k]["eps"]) / (1 + f) - 1 > 0)
print("   with that V0: %d of 25 relative residuals positive" % pos_after)
# other reading of AA = 16 and 17 (B + C instead of the printed D)
r16b = cres[16]["bc"] - cres[16]["ph"]
r17b = cres[17]["bc"] - cres[17]["ph"]
check(r16b == F(-1, 8), "AA=16 with printed B: r = -1/8")
print("AA=16 with the printed B: r = %s = %+.4f in (%+.3f %%); with the printed D: r = %+.4f in"
      % (tex(r16b), float(r16b), float(r16b / cres[16]["ph"]) * 100, float(cres[16]["r"])))
print("AA=17 with B + C: r = %+.4f in (%+.3f %%); with the printed D: r = %+.4f in"
      % (float(r17b), float(r17b / cres[17]["ph"]) * 100, float(cres[17]["r"])))
# p. 62: "four times as strong", "above an hundred Inches"
ratio12 = cres[12]["d"] / C
check(abs(float(ratio12) - 4.0365) < 5e-5, "D/C at AA=12")
check(cres[12]["d"] > 100 and cres[13]["d"] > 100 and cres[14]["d"] > 100 and cres[15]["d"] < 100, "D > 100 at AA=14..12")
print("AA = 12: D/C = %s / %s = %.4f ; V0/V = 48/12 = 4 ; D > 100 in at AA = 14, 13, 12" %
      (tex(cres[12]["d"], 16), tex(C, 16), float(ratio12)))
# first tube p. 58: half the space under 29 in: (H) gives h = p0 at V = V0/2
print("first tube p. 58: (H) at V = V0/2 gives p = 2 p0, so h = p0; printed h = 29 in")

# Markdown rows of the condensation table
MD = []
print("\n--- Markdown rows, condensation (paste into ep14.md) ---")
for AA, A, B, D, E in cond:
    c = cres[AA]
    mark = ""
    if AA in arith_c:
        mark = " (a)"
    note = {42: "fault 1", 17: "fault 2", 16: "fault 3"}.get(AA, "")
    if AA in rounded:
        note = "E rounded"
    if AA in (14, 23):
        note = (note + "; " if note else "") + "B by arithmetic (a)"
    if AA == 30:
        note = "E: 3 by arithmetic (a)"
    MD.append(f"| {AA} | ${printed_tex(A)}$ | ${printed_tex(B)}$ | ${printed_tex(D)}$ | "
              f"${printed_tex(E)}$ | ${tex(c['bc'], 16)}$ | ${tex(c['ph'])}$ | {float(c['r']):+.4f} | {float(c['eps'])*100:+.3f} | {note} |")
    print(MD[-1])

# ===========================================================================
print("\n== B. Rarefaction table, Defence p. 64 (19 rows) ==")
Cr = p("29 3/4")  # "Subtracted from 29 3/4 leaves"
NR = None
# A, B printed, D printed, E printed (None = not resolved; '?' kept in the string = digit not resolved)
rar = [
    ("1", "00", "29 3/4", "29 3/4"), ("1 1/2", NR, NR, "19 ?/6"), ("2", "15 3/8", "14 3/8", "14 7/8"),
    ("3", "20 2/8", "9 4/8", "9 11/12"), ("4", "22 5/8", "7 1/8", "7 7/16"), ("5", "24 1/8", "5 5/8", "5 19/20"),
    ("6", "24 7/8", "4 7/8", "4 23/24"), ("7", "25 4/8", "4 2/8", "4 1/4"), ("8", "26", "3 6/8", "3 23/32"),
    ("9", "26 3/8", "3 3/8", "3 11/36"), ("10", "26 6/8", "3", "2 ??/40"), ("12", "27 1/8", "2 5/8", "2 ?1/48"),
    ("14", NR, NR, "2 1/8"), ("16", NR, "2", "1 ??/64"), ("18", "27 7/8", "1 7/8", "1 4?/72"),
    ("20", "28", "1 6/8", "1 ?9/80"), ("24", "28 2/8", "1 4/8", "1 2?/96"), ("28", "28 3/8", "1 3/8", "1 1/16"),
    ("32", "28 4/8", "1 2/8", "0 119/128"),
]
check(len(rar) == 19, "19 rarefaction rows")
arith_r = {"2": "B by arithmetic", "3": "B by arithmetic"}  # REPORT 6.1, 5f; rar_check.py has B None at A=3
rres = {}
nDCB = 0
nEr = 0
nEleg = 0
for A, B, D, E in rar:
    a = p(A)
    ph = Cr / a
    if B is not None and D is not None:
        check(Cr - p(B) == p(D), f"D = C - B at A={A}")
        nDCB += 1
    if E is not None and "?" not in E:
        nEleg += 1
        check(p(E) == ph, f"E = C/A at A={A}")
        nEr += 1
    if D is not None:
        d = p(D)
        rres[a] = dict(d=d, ph=ph, r=d - ph, eps=(d - ph) / ph)
check(nDCB == 16 and nEr == 12 and nEleg == 12, "16 rows with B and D; 12 legible E all = C/A")
print("D = C - B in all", nDCB, "rows where both are resolved (circular at A = 2, 3); E = C/A in all", nEr, "fully legible E cells")
check(len(rres) == 17, "17 rows with a resolved D")
lo = min(rres, key=lambda k: rres[k]["eps"])
hi = max(rres, key=lambda k: rres[k]["eps"])
check(lo == 5 and abs(float(rres[lo]["eps"]) * 100 + 5.46) < 0.005, "min eps -5.46 at A=5")
check(hi == 32 and abs(float(rres[hi]["eps"]) * 100 - 34.45) < 0.005, "max eps +34.45 at A=32")
check(rres[F(2)]["r"] == F(-1, 2) and rres[F(32)]["r"] == F(41, 128), "r from -1/2 to 41/128")
negs = sorted(k for k in rres if rres[k]["r"] < 0)
check(negs == [2, 3, 4, 5, 6], "r < 0 at A = 2..6")
zs = sorted(k for k in rres if rres[k]["r"] == 0)
check(zs == [1, 7], "r = 0 at A = 1, 7")
print("eps from %+.2f %% (A = 5) to %+.2f %% (A = 32); r from %s in (A = 2) to %s = %.4f in (A = 32)"
      % (float(rres[lo]["eps"]) * 100, float(rres[hi]["eps"]) * 100, tex(rres[F(2)]["r"]), tex(rres[F(32)]["r"]),
         float(rres[F(32)]["r"])))
print("r < 0 at A = 2 to 6; r = 0 at A = 1 and 7; r > 0 at A = 8 to 32")
# p. 67: "differ'd not a quarter of an Inch"
E4 = Cr / 4
gap = p("22 5/8") - (Cr - E4)
check(E4 == p("7 7/16") and Cr - E4 == p("22 5/16") and gap == F(5, 16), "p. 67 5/16")
check(gap - F(1, 4) == F(1, 16), "5/16 exceeds 1/4 by 1/16")
check(rres[F(4)]["r"] == -gap, "r at A=4 = -5/16")
print("p. 67: at A = 4, C - E = %s; printed B = 22 5/8; difference %s in = %.4f in; exceeds 1/4 in by 1/16 in"
      % (tex(Cr - E4, 16), gap, float(gap)))
# leak, p. 66: air gained "about half an eighth" = 1/16 in; separate line
for A in (F(28), F(32)):
    ph2 = Cr * F(17, 16) / A
    e2 = (rres[A]["d"] - ph2) / ph2
    print("leak line: A = %s with V0 = 17/16 in: eps = %+.2f %% (with V0 = 1: %+.2f %%)"
          % (A, float(e2) * 100, float(rres[A]["eps"]) * 100))
e32b = (rres[F(32)]["d"] - Cr * F(17, 16) / 32) / (Cr * F(17, 16) / 32)
check(abs(float(e32b) * 100 - 26.54) < 0.005, "leak line A=32")
check(F(1, 16) / 1 == F(625, 10000), "dV0/V0 = 1/16 = 6.25 %")
print("rarefaction: dV0/V0 = (1/16 in)/(1 in) = %.2f %%" % (100 * float(F(1, 16))))
grow = [k for k in sorted(rres) if k >= 10]
check(all(rres[a]["eps"] < rres[b]["eps"] for a, b in zip(grow, grow[1:])), "eps grows from A = 10")
check(rres[F(9)]["eps"] > rres[F(10)]["eps"], "eps falls from A = 9 to A = 10")
check(max(abs(rres[k]["r"]) for k in rres) == F(1, 2), "max |r| = 1/2 (A = 2)")
print("eps grows at each row from A = 10 (%+.2f %%) to A = 32; it falls from A = 9 (%+.2f %%) to A = 10; max |r| = 1/2 in"
      % (float(rres[F(10)]["eps"]) * 100, float(rres[F(9)]["eps"]) * 100))

print("\n--- Markdown rows, rarefaction (paste into ep14.md) ---")


def cell(s):
    if s is None:
        return "n.r."
    if "?" in s:
        w, fr = s.split()
        return f"{w} {fr} (n.r.)"
    return "$" + printed_tex(s) + "$"


for A, B, D, E in rar:
    a = p(A)
    cb = f"${tex(Cr - p(B), 8)}$" if B is not None else "—"
    if a in rres:
        rr = rres[a]
        rs, es = f"{float(rr['r']):+.4f}", f"{float(rr['eps'])*100:+.2f}"
    else:
        rs, es = "—", "—"
    note = "B by arithmetic (a)" if A in arith_r else ""
    Aout = printed_tex(A) if " " in A else A
    MD.append(f"| ${Aout}$ | {cell(B)} | {cell(D)} | {cell(E)} | {cb} | ${tex(Cr / a)}$ | {rs} | {es} | {note} |")
    print(MD[-1])

# every Markdown row printed above is in ch01/ep14.md word for word
import os
md_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "ch01", "ep14.md")
text = open(md_path, encoding="utf-8").read()
check(len(MD) == 44, "44 table rows")
for row in MD:
    check(row in text, "row in ep14.md: " + row[:30])
print("all 44 Markdown rows are in ch01/ep14.md word for word")

print("\n%d checks" % N)
print("PASS")
