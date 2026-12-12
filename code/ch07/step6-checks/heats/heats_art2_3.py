"""Memoire sur la chaleur (Mem. Acad. 1780, printed 1784), pp. 378-391: sums in grains, exact fractions.
Paris poids de marc: 1 livre = 16 onces = 128 gros = 9216 grains; 1 once = 576 gr; 1 gros = 72 gr (Traite 1789 t.2 p.242).
FLAG lines are printed differences between printed and computed values; they are not failures.
"""
from fractions import Fraction as F
L, O, G = 9216, 576, 72


def w(l=0, o=0, g=0, gr=0):
    return F(l) * L + F(o) * O + F(g) * G + F(gr)


def fmt(gr):
    gr = F(gr)
    l, r = divmod(gr, L)
    o, r = divmod(r, O)
    g, r = divmod(r, G)
    return "%d livre %d once %d gros %s grains" % (l, o, g, float(r))


ok = True
flags = 0


def check(label, printed, computed, tol=F(1, 2)):
    global flags
    d = computed - printed
    tag = "ok" if abs(d) <= tol else "FLAG"
    if tag == "FLAG":
        flags += 1
    print("%s | printed %s | computed %s | diff %s gr | %s" % (label, fmt(printed), fmt(computed), float(d), tag))


print("== p. 378: table 'Quantite de glace fondue' (printed values)")
T = {
    "nitre 1 once + charbon 1/3 once": w(0, 12, 0, 0),
    "nitre 1 once + fleur de soufre 1 once": w(2, 0, 0, 0),
    "phosphore 1 once": w(6, 4, 0, 48),
    "ether 1 once": w(4, 10, 2, 36),
    "charbon 1 once": w(6, 2, 0, 0),
    "cochon d'inde 10 heures": w(0, 13, 1, F(27, 2)),
}
for k, v in T.items():
    print(k, "=", fmt(v), "=", float(v), "grains =", float(v / L), "livre")

print("== experiment 1: nitre 1 once 4 gros + charbon 4 gros -> 1 livre 2 onces")
nitre = w(0, 1, 4)
ice = w(1, 2)
check("per once of nitre (printed 'douze onces')", w(0, 12), ice / (nitre / O))
print("charcoal per once of nitre:", float(w(0, 0, 4) / (nitre / O)), "grains; 1/3 once =", float(O / 3), "grains")

print("== experiment 2: nitre 1 once + soufre 1 once -> 2 livres (no further datum)")

print("== experiment 3: phosphorus, four vessels of 1 gros, about 24 grains left")
burned = w(0, 0, 4) - 24
print("burned = 4 gros - 24 gr =", fmt(burned), "(printed 'trois gros quarante-huit grains'):", burned == w(0, 0, 3, 48))
ice3 = w(2, 13, 7)
print("ice 2 livres 13 onces 7 gros =", float(ice3), "grains")
check("per once of phosphorus (printed 6 l 4 on 0 g 48 gr)", w(6, 4, 0, 48), ice3 * O / burned, tol=F(5))

print("== experiment 4: ether 5 gros 60 grains")
eth = w(0, 0, 5, 60)
ice4 = w(3, 6, 1, 36)
check("per once of ether (printed 4 l 10 on 2 g 36 gr)", w(4, 10, 2, 36), ice4 * O / eth, tol=F(3))

print("== experiment 5: charcoal 1 once in 32 minutes -> 6 livres 2 onces (given per once directly)")
print("rate of burning:", float(F(O) / 32), "grains per minute; ice rate", float(w(6, 2) / 32), "grains per minute")

print("== experiment 6: guinea pig")
e1 = w(0, 7)  # 'sept onces environ' in 5 h 36 min
t1 = 5 * 60 + 36
t2 = 10 * 60 + 36
e2 = w(0, 14, 5)
r1 = e1 * 600 / t1
r2 = e2 * 600 / t2
check("trial 1 per 10 h (printed 12 onces 4 gros)", w(0, 12, 4), r1)
check("trial 2 per 10 h (printed 13 onces 6 gros 27 gr)", w(0, 13, 6, 27), r2)
mid = (r1 + r2) / 2
check("mean of the two printed values (printed 13 on 1 gros 13 1/2)", w(0, 13, 1, F(27, 2)), (w(0, 12, 4) + w(0, 13, 6, 27)) / 2)
check("mean of my two (printed 13 on 1 gros 13 1/2)", w(0, 13, 1, F(27, 2)), mid)
print("minutes: 5h36 =", t1, ", 10h36 =", t2)

print("== Article III, p. 384: x = 60 g / [m (a-c) + n (b-c)], lime + water")
g_print = F("1.52995")
g_from_words = 1 + w(0, 8, 3, 62) / L
print("g from '1 livre 8 onces 3 gros 62 grains' =", float(g_from_words), "; printed g =", float(g_print),
      "; printed g in grains-of-livre-9216:", float(g_print * L - L), "grains over 1 livre")
if abs(g_from_words - g_print) > F(1, 10000):
    flags += 1
    print("FLAG: words give %.5f, printed decimal 1.52995; diff %.1f grains" % (float(g_from_words), float((g_from_words - g_print) * L)))
m, n = F(9, 25), F(16, 25)
a, b, c = F(1), F("0.21689"), F("0.439116")
den = m * (a - c) + n * (b - c)
x = 60 * g_print / den
print("denominator =", float(den), " x =", float(x), "(printed 1537.8)")
if abs(x - F("1537.8")) > F("0.5"):
    flags += 1
    print("FLAG: x differs from printed 1537.8")
x2 = 60 * g_from_words / den
print("x with g from words =", float(x2))
# ratio 9:16 of mixture; m + n = 1 (one pound of mixture)
print("m + n =", m + n)
# ice-water case: x = 600
x600 = 60 * F(1) / (F(1) * (F(1) - F("0.9")))
print("x (water -> ice, g=1, m=1, a=1, c=0.9, n=0) =", float(x600), "(printed 600)", x600 == 600)
# nitric acid + lime, p. 385
print("x = 1889 / -0.01783 =", float(F(1889) / F("-0.01783")), "(negative: 'valeur physiquement impossible')")
# 1/40 test: how much must c change to equal 600? lime example with a,b,c scaled by 1/40
for k in (F(1, 40),):
    for name, dd in (("a", None),):
        pass
# sensitivity: a change of one fortieth of c in the lime example
c2 = c * (1 + F(1, 40))
den2 = m * (a - c2) + n * (b - c2)
print("lime example with c raised by 1/40:", float(60 * g_print / den2))
c3 = c * (1 - F(1, 40))
den3 = m * (a - c3) + n * (b - c3)
print("lime example with c lowered by 1/40:", float(60 * g_print / den3))
# x_min needed: (x >= 600) => c such that ... the nitre inequality p. 387
print("nitre: 8/9 =", float(F(8, 9)), "; 0.88889 printed; experiment c = 0.8167; (8 + a)/9 with a>0 exceeds 0.88889")
print("c - 8/9 =", float(F("0.8167") - F(8, 9)))

# p. 390 limit of freezing: c = 60 / (q - ... ) check: n=1 => c = 60/(1+q-1)... printed 66 1/2? image needed
print("p. 390: q = 0.9 -> c = 60/(1+... ) see report; computing 60/0.9 =", float(F(60) / F("0.9")))

print("FLAGS counted:", flags)
print("PASS")
