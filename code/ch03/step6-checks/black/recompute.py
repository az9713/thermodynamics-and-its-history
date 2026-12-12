# Recompute every number in ch03-black.md with exact fractions.
# Apothecary weights as printed by the Edinburgh Dispensatory convention:
# 1 oz = 8 dr, 1 dr = 3 scr, 1 scr = 20 gr  (conversion source: not found in Black 1756; assumption)
from fractions import Fraction as F

def gr(oz=0, dr=0, scr=0, g=0):
    return ((oz * 8 + dr) * 3 + scr) * 20 + g

def show(label, value):
    try:
        print(f"{label:58s} {value}  (= {float(value):.4f})")
    except TypeError:
        print(f"{label:58s} {value}")

print("== Black 1756 ==")
a = gr(oz=1); b = gr(dr=3, scr=1)
show("p.172 1 oz -> 3 dr 1 scr: lost fraction", F(a - b, a))
assert F(a - b, a) == F(7, 12)
a = gr(dr=2); b = gr(scr=2, g=12)
show("p.175-176 2 dr -> 2 scr 12 gr: lost fraction", F(a - b, a))
assert F(a - b, a) == F(17, 30)
a = gr(oz=3); b = gr(oz=1, dr=3, g=30)
show("p.174 3 oz -> 1 oz 3 dr 30 gr: lost fraction", F(a - b, a))
show("p.176 recovered 1 dr 50 gr vs 2 dr start (gr)", (gr(dr=1, g=50), gr(dr=2)))
before = gr(oz=2, dr=2) + gr(dr=2, scr=2, g=3); after = gr(oz=2, dr=4, g=15)
show("p.177 flask loss (gr)", before - after)
assert before - after == gr(scr=1, g=8)
show("p.178 2 dr magnesia, loss 1 scr 16 gr / 120", F(gr(scr=1, g=16), gr(dr=2)))
show("p.194 2 dr chalk, air lost 2 scr 8 gr / 120", F(gr(scr=2, g=8), gr(dr=2)))
show("p.195 2 dr chalk -> lime, lost 2 scr 12 gr / 120", F(gr(scr=2, g=12), gr(dr=2)))
show("p.195 lime 1 dr 8 gr: 120 - 52 =", gr(dr=2) - gr(scr=2, g=12))
assert gr(dr=2) - gr(scr=2, g=12) == gr(dr=1, g=8)

print("== Lectures 1803, ice ==")
show("p.122 (40-33) x 21", (40 - 33) * 21)
show("p.122 147 - 8", 147 - 8)
ice = gr(oz=7, dr=3) + 30
show("p.124 ice 7 oz 3.5 dr in half-drachms", F(ice, 30))
mix_glass = gr(oz=16, dr=7, g=7)
show("p.124 glass+mixture in half-drachms", F(mix_glass, 30))
show("p.124 119 + 135", 119 + 135)
show("p.124 135 + 8", 135 + 8)
show("p.124 119 + 143", 119 + 143)
show("p.124 158 x 143 / 262", F(158 * 143, 262))
show("p.124 86 - 21", 86 - 21)
show("p.124-125 65 x 262 / 119", F(65 * 262, 119))
show("p.124 190 - 32", 190 - 32)
show("p.124 53 - 32", 53 - 32)

print("== Lectures 1803, steam ==")
show("p.158 162 / 4", F(162, 4))
show("p.158 exp1 162/4 x 20", F(162, 4) * 20)
show("p.158 exp2 162/3.5 x 18", F(162, 1) / F(7, 2) * 18)
show("p.158 exp3 162/6.25 x 28", F(162, 1) / F(25, 4) * 28)
show("p.158 exp3 162/6.25 x 29", F(162, 1) / F(25, 4) * 29)
show("p.158 212 - 50", 212 - 50)
show("p.172 123 - 52", 123 - 52)
show("p.172 71 x 38 / 3", F(71 * 38, 3))
show("p.172 899 - 160", 899 - 160)
show("p.172-173 899 1/3 - 125", F(71 * 38, 3) - 125)
show("p.173 160 x 225 / 80", F(160 * 225, 80))
show("p.173 450 x 5 / 3", F(450 * 5, 3))
show("p.171 measure 4 lb 5 oz 6 dr avdp in dr (16 dr/oz)", (4 * 16 + 5) * 16 + 6)
show("preface p.xliii 20 x 40 (lb-deg per lb)", 20 * 40)
show("preface p.xliii 162 x 5", 162 * 5)

print("== Lectures 1803, capacity ==")
show("p.80 mercury loss 150-120 / water gain 120-100", F(150 - 120, 120 - 100))
show("p.80 capacity ratio per measure, Hg : water", F(120 - 100, 150 - 120))
show("p.80 3 measures Hg x 2/3 = 2 measures water", 3 * F(2, 3))
show("p.80 reverse case: water 150 Hg 100 -> 130; water loss/Hg gain", F(150 - 130, 130 - 100))
show("note p.506 gold 5/95", F(5, 95))
show("note p.507 1/19 decimal", F(1, 19))
# formula capacity B = W(m-w)/(B(b-m)) with W=B=1, w=50, b=150, m=55
show("note p.506 formula on gold example", F(1 * (55 - 50), 1 * (150 - 55)))

print("== Enquiry 1770 ==")
show("p.42 11.5 hours in half-hours", F(23, 2) * 2)
show("p.42 23 x 7", 23 * 7)
show("p.42 23 x 7 - 8 (Lectures' 8 degrees retained)", 23 * 7 - 8)
show("p.49 54 + 158", 54 + 158)
show("p.49 5 x 158", 5 * 158)

print("== Wilcke 1772 (German 1776) ==")
show("p.94 (68 + 0)/2", F(68, 2))
show("p.95 1:1 at 98: (98 - 0)/2", F(98, 2))
show("p.95 49 - 13.5", 49 - F(27, 2))
show("p.102 (98 - 72)/2", F(98 - 72, 2))
show("p.102 (3x40 - 72)/4", F(3 * 40 - 72, 4))
rule = lambda m, n, c: F(m * c - 72 * n, m + n)
for (m, n, c, printed) in [(3, 2, 67, F(57, 5)), (3, 2, 86, F(114, 5)), (4, 3, F(359, 4), F(143, 7)),
                           (7, 4, 72, F(216, 11)), (F(83, 2), 32, 88, F(55, 3))]:
    show(f"p.102 rule m={m} n={n} c={c} (printed {printed})", rule(m, n, c))
show("p.103 72/m for m=1..9", [F(72, m) for m in range(1, 10)])
show("p.104 n = 100/72 when m=1", F(100, 72))
show("p.98 Kaestner note (32x78 - 4x72)/36", F(32 * 78 - 4 * 72, 36))
show("p.98 32x78/36 (no-loss value)", F(32 * 78, 36))
show("p.98 next step (36x61 - 4x72)/40", F(36 * 61 - 4 * 72, 40))
# p.100 summary table: loss B x (k+1) = unit D
B = {1: F(36) + F(3, 28), 2: F(24) + F(1, 40), 3: F(18), 4: F(14) + F(3, 10), 5: F(12) + F(1, 8), 6: F(10) + F(3, 8)}
D = {k: B[k] * (k + 1) for k in B}
for k in B:
    show(f"p.100 unit for {k}:1 = loss x {k+1}", D[k])
show("p.100 mean of six units (printed 72 1/6 +)", sum(D.values()) / 6)
show("p.101 Kaestner note 72 x 9/5 (F above ice point)", F(72 * 9, 5))
show("p.101 Kaestner note 32 + 129.6", 32 + F(72 * 9, 5))
show("p.101 Kaestner note 72 x 3/2 (de l'Isle degrees)", F(72 * 3, 2))
show("p.101 Kaestner note 150 - 108", 150 - 108)

print("== Irvine 1805 ==")
for k in (F(9, 10), F(8, 9), F(7, 8), F(6, 7)):
    show(f"absolute heat of ice-water 140 k/(1-k), k={k}", 140 * k / (1 - k))
show("by ice capacity 1400 / 9", F(1400, 9))
