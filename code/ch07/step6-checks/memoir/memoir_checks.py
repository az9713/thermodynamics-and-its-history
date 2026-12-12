"""Checks of the numbers of Lavoisier and Laplace, Memoire sur la chaleur, pp. 355 to 378 (Mem. Acad. 1780, printed 1784).
Units: Paris poids de marc, 1 livre = 16 onces = 128 gros = 9216 grains (Traite 1789, tome 2 p. 242: chapter 6).
A difference between a printed and a computed number is printed as FLAG; it is not a failure. Last line: PASS."""
from fractions import Fraction as F
import datetime

L, O, G = 9216, 576, 72  # grains per livre, once, gros


def grains(livres=0, onces=0, gros=0, grs=0):
    return livres * L + onces * O + gros * G + grs


def to_lb(gr):
    return F(gr, L)


def show(label, printed, computed, tol=None):
    p = F(str(printed)) if not isinstance(printed, F) else printed
    c = computed
    diff = float(c - p)
    flag = ""
    if tol is not None and abs(diff) > tol:
        flag = "  FLAG"
    print(f"{label}: printed {float(p):.9g}  computed {float(c):.9g}  diff {diff:+.3g}{flag}")


print("== 1. unit of heat (p. 373): 60 degrees on an interval of 80 degrees (p. 360)")
print("60/80 =", F(60, 80), "== 3/4:", F(60, 80) == F(3, 4))
print("60 x 100/80 (Celsius, only if the interval is 100 on the other scale; NOT printed in the memoir) =", F(60 * 100, 80))

print("== 2. example of mixture (p. 361 to 362): 1 lb mercury at 0, 1 lb water at 34, final 33")
m, a, b = F(1), F(34), F(33)      # hotter body = water (mass m, temperature a); mixture b
m1, a1 = F(1), F(0)               # cooler body = mercury (mass m1, temperature a1)
q = F(1)                          # water = 1
q1 = m * q * (a - b) / (m1 * (b - a1))   # from m q (a-b) = m' q' (b-a')
print("q' (mercury) =", q1, "= 1/33:", q1 == F(1, 33))
print("ratio q/q' by [p363-a] m'(b-a')/(m(a-b)) =", m1 * (b - a1) / (m * (a - b)))

print("== 3. [p366-a] cold of a mixture  m - (a/a')m' = (a'm - a m')/a'")
for (mm, aa, aa1, mm1) in [(F(10), F(3), F(5), F(40)), (F(7), F(2), F(9), F(30))]:
    lhs = mm - (aa / aa1) * mm1
    rhs = (aa1 * mm - aa * mm1) / aa1
    assert lhs == rhs
print("identity checked on two sets of numbers: equal")

print("== 4. [p367-c] heat of fusion by ice: build the three runs from a model and recover x")
# model: solid specific heat cs (ice per degree), liquid cl, x ice for fusion; m = melting temperature
cs, cl, x_true, mm = F(3, 100), F(5, 100), F(21, 10), F(40)
n, n1, n2 = F(10), F(5), F(20)  # run 1 heated to m-n (solid), run 2 to m+n', run 3 to m+n''
a_ = cs * (mm - n)                         # ice melted, solid cooling m-n -> 0
a1_ = cs * mm + x_true + cl * n1           # m+n'
a2_ = cs * mm + x_true + cl * n2           # m+n''
x_rec = (n2 * a1_ - n1 * a2_) / (n2 - n1) - mm * a_ / (mm - n)
print("x true", x_true, " x by [p367-c]", x_rec, " equal:", x_rec == x_true)
tot = n1 * (a2_ - a1_) / (n2 - n1) + x_rec + mm * a_ / (mm - n)
print("[p367-b] total", tot, "== a'", a1_, tot == a1_)
assert x_rec == x_true and tot == a1_

print("== 5. p. 375: sheet iron (tole)")
body = grains(5, 15, 4, 33)
vessel = grains(1, 4, 4, 60)
lid = grains(0, 7, 1, 15)
tot_gr = body + vessel + lid
print("body", body, "vessel", vessel, "lid", lid, "total grains", tot_gr)
print("total as livres/onces/gros/grains:", divmod(tot_gr, L), "-> in lb exact", to_lb(tot_gr), float(to_lb(tot_gr)))
rem = tot_gr - 7 * L
print("7 lb +", rem // O, "onces +", (rem % O) // G, "gros +", (rem % O) % G, "grains  (printed 7 lb 11 oz 2 gros 36 grains)")
show("p. 375 total in lb", "7.7070319", to_lb(tot_gr), tol=1e-7)
ice = grains(0, 17, 5, 4)
print("ice 17 oz 5 gros 4 grains =", ice, "grains =", float(to_lb(ice)), "lb")
show("p. 375 ice in lb (printed 1,109795)", "1.109795", to_lb(ice), tol=1e-6)
# the weight that would match the printed decimal
print("printed decimal 1,109795 lb in grains:", float(F('1.109795') * L), "-> 17 oz 6 gros 4 grains =", grains(0, 17, 6, 4), "grains =", float(to_lb(grains(0, 17, 6, 4))), "lb")
c_w = to_lb(ice) / (to_lb(tot_gr) * 78) * 60
c_p = F('1.109795') / (F('7.7070319') * 78) * 60
c_p2 = to_lb(ice) / (F('7.7070319') * 78) * 60
show("specific heat of tole from the weights (grains)", "0.109985", c_w, tol=2e-6)
show("specific heat of tole with printed decimals 1,109795 and 7,7070319", "0.109985", c_p, tol=2e-6)
show("specific heat of tole with ice from weight, mass printed decimal", "0.109985", c_p2, tol=2e-6)
print("second trial 'a un quatre-vingt-dixieme pres': 1/90 =", float(F(1, 90)), "of the value ->", float(F('0.109985') / 90))

print("== 6. p. 375 to 376: nitrous acid in a glass flask")
flask = grains(0, 8, 4, 0)
print("flask 8 oz 4 gros =", flask, "grains =", float(to_lb(flask)), "lb")
ice2 = grains(3, 10, 5, 0)
show("ice 3 lb 10 oz 5 gros", "3.6640625", to_lb(ice2), tol=1e-9)
flask_ice = to_lb(flask) * F('0.1929') * F(80, 60)
show("ice melted by the flask (0,1929 x 80/60 x weight)", "0.136642", flask_ice, tol=1e-7)
acid_ice_printed = F('3.6640625') - F('0.136642')
show("ice melted by the acid (3,6640625 - 0,136642)", "3.5274205", acid_ice_printed, tol=1e-9)
c_acid = F('3.5274205') / (4 * 80) * 60
show("specific heat of the acid = ice/(4 x 80) x 60", "0.661391", c_acid, tol=1e-6)

print("== 7. p. 376: water in a sheet iron vessel (79 1/2 degrees)")
v = F('1.7347'); w = F('2.74349')
ice_tot = F('3.966797'); ice_v_printed = F('0.252219')
ice_v_calc = v * F('0.109985') * F('79.5') / 60
show("ice melted by the vessel = 1,7347 x 0,109985 x 79,5/60", "0.252219", ice_v_calc, tol=1e-6)
v_needed = ice_v_printed / (F('0.109985') * F('79.5') / 60)
print("vessel weight that gives 0,252219:", float(v_needed), "lb (printed 1,7347)")
show("ice melted by the water (3,966797 - 0,252219)", "3.714578", ice_tot - ice_v_printed, tol=1e-9)
deg = w * F('79.5') / F('3.714578')
show("degrees for the water = 2,74349 x 79,5 / 3,714578", "58.716", deg, tol=1e-3)

print("== 8. p. 376 to 377: 4 lb 8 oz of water at 70 degrees melt 5 lb 4 oz of ice (9 lb 12 oz drawn off)")
w70 = grains(4, 8); ice70 = grains(5, 4); out = grains(9, 12)
print("4 lb 8 oz + 5 lb 4 oz =", to_lb(w70 + ice70), "lb; drawn off 9 lb 12 oz =", to_lb(out), "lb; equal:", w70 + ice70 == out)
d60 = F(w70, ice70) * 70
print("degrees of the water to melt an equal weight of ice =", d60, "(printed 60)")
vals = [F('58.716'), F(60), F('60.856')]
print("mean of the three printed values 58,716; 60; 60,856 =", float(sum(vals) / 3), "; the memoir fixes 60 'en prenant un milieu entre ces resultats & quelques autres semblables'")

print("== 9. p. 377: heat of combination, 2 lb oil of vitriol + 1 1/2 lb water melt 3 lb 2 oz 2 gros of ice")
melt = grains(3, 2, 2)
per_lb = F(melt) / F('3.5')
print("grains melted", melt, "per livre of mixture", float(per_lb), "grains")
print("as lb/oz/gros/grains:", per_lb // L, (per_lb % L) // O, ((per_lb % L) % O) // G, float(((per_lb % L) % O) % G), " printed 0 lb 14 oz 2 gros 62 grains")
print("printed row 1 in grains:", grains(0, 14, 2, 62), " computed rounded:", round(per_lb))
for name, gr in [("oil 4:3", grains(0, 14, 2, 62)), ("oil 4:5", grains(0, 12, 6, 48)), ("water+quicklime 9:16", grains(1, 8, 3, 60)), ("acid+quicklime 9 1/3:1", grains(1, 0, 2, 0))]:
    print(f"row {name}: {gr} grains = {float(to_lb(gr)):.6f} lb of ice per lb of mixture")

print("== 10. table of specific heats (p. 374): the mixture rows against a mass average (agent's computation; the memoir does not claim additivity)")
water, oil, quick, acid = F(1), F('0.334597'), F('0.21689'), F('0.661391')
rows = [
    ("water + quicklime 9:16", F('0.439116'), (9 * water + 16 * quick) / 25),
    ("oil + water 4:3", F('0.603162'), (4 * oil + 3 * water) / 7),
    ("oil + water 4:5", F('0.663102'), (4 * oil + 5 * water) / 9),
    ("acid + quicklime 9 1/3:1", F('0.61895'), (F(28, 3) * acid + quick) / (F(28, 3) + 1)),
    ("nitre 1 + water 8 (nitre not in table)", F('0.8167'), None),
]
for name, pr, avg in rows:
    if avg is None:
        print(name, "printed", float(pr), "(no value of nitre alone in the table)")
    else:
        print(f"{name}: printed {float(pr):.6f}  mass average {float(avg):.6f}  ratio {float(pr / avg):.4f}")
print("mercury: 1/0.029 =", float(1 / F('0.029')), "(p. 362 example: 33; table value 0,029 is 34,5 times less than water)")
print("iron 0,109985: 1/0.109985 =", float(1 / F('0.109985')))

print("== 11. dates")
d = datetime.date(1783, 6, 18)
print("18 June 1783 is a", d.strftime("%A"), "(Gregorian)")
print("24 June 1783 is a", datetime.date(1783, 6, 24).strftime("%A"), "(cross-reference: ch06-lavoisier.md B.5)")
print("PASS")
