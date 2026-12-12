# code/ch02/ep26_numbers.py -- every number of ch02/ep26.md (episode 2.6, Amontons,
# Paris 1699) that is not a printed number of a source, checked by assertion.
# Exact arithmetic with fractions.Fraction; SymPy for the lever lemma (2.119) and its
# limits, the thick ring (2.129), and the head by the reciprocal proportion (2.128).
# Data typed inline from EVIDENCE.md REPORT 7.3 (page map of Mem. 1699 pp. 112-126,
# chain C1) and from the page images of Mem. 1699 (1732 reprint, archive.org
# histoiredelacad99laca, leaves 287-296, 299, 300) seen for this episode.
# Run from ROOT:  python -X utf8 code/ch02/ep26_numbers.py      (prints PASS at the end)
from fractions import Fraction as F
from datetime import date, timedelta
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


PI7 = F(22, 7)


def pl(pieds, pouces, lignes=F(0)):      # length in lignes (12 lignes a pouce, 12 pouces a pied)
    return F(pieds) * 144 + F(pouces) * 12 + F(lignes)


# ---------------------------------------------------------------------------
print("== A. Dates and ages ==")
check((date(1699, 6, 14) + timedelta(days=10) - date(1699, 6, 20)).days == 4,
      "Savery 14 June OS = 24 June NS, 4 days after Amontons's 20 June NS")
check(1699 - 12 == 1687, "'il y a douze ans' from 1699 = 1687 (inference)")
check(1687 - 1663 == 24, "hygrometer of 1687 'n'ayant encore que 24 ans': born 1663")
d0, d1 = date(1663, 8, 31), date(1705, 10, 11)
check((d1 - date(1705, 8, 31)).days == 41 and 1705 - 1663 == 42, "31 Aug 1663 to 11 Oct 1705 = 42 y 41 d")
check(date(1699, 6, 20).year - 1663 - 1 == 35, "born 31 Aug 1663 (SEC): aged 35 on 20 June 1699")
check(1739 - 1705 == 34, "Belidor 1739, 34 years after Amontons's death")
check(1702 - 1699 == 3, "'il y a trois ans' (1702) = 1699")

# ---------------------------------------------------------------------------
print("\n== B. (2.110) Exp. I and the 31 pouces ==")
read = pl(0, 9, 10)                        # 9 pouces 10 lignes, read at full boil
gain = read + 2                            # + 'deux lignes qui manquent aux dix pouces'
check(gain == pl(0, 10), "9 po 10 li + 2 li = 10 pouces")
check(gain * 14 == pl(11, 8), "10 pouces Hg x 14 = 11 pieds 8 pouces of water")
# uncertainty method (c): +-1/2 ligne on each of the two levels B and F -> +-1 ligne on the rise
check(F(1) * 14 == 14 and F(14, 12) == F(7, 6), "+-1 ligne Hg = +-14 lignes = +-1 1/6 pouce of water")
check(close(F(1, 120), 0.00833, 0.00001), "+-1 ligne on 120 lignes = +-0.83 %")
# frémir reading 9 pouces against full boil 9 po 10 li
check(pl(0, 9, 10) - pl(0, 9) == 10, "fremir to full boil: 10 lignes")
# the load on the air of the bulb: atmosphere + the 3 pouces of mercury from E up to B
check(31 + 10 == 41, "supposed atmosphere 31 + gain 10 = 41 (p. 115)")
check(28 * 14 == 392 and pl(32, 8) == 392 * 12, "28 pouces Hg x 14 = 392 pouces = 32 pieds 8 pouces of water (Histoire: '32. pieds')")
check(28 + 10 == 38, "28 + 10 = 38 (the second case of p. 115)")
check(close(F(10, 31), 0.3226, 0.0001) and close(F(10, 28), 0.3571, 0.0001), "10/31 = 0.323; 10/28 = 0.357")

# ---------------------------------------------------------------------------
print("\n== C. (2.111) Mariotte's rule in Amontons's examples (p. 115) ==")
check(F(3 * 41, 31) == 3 + F(30, 31), "3 x 41/31 = 3 30/31")
check(F(3 * 38, 28) == 4 + F(1, 14), "3 x 38/28 = 4 1/14")
check(F(41 * 7, 8) == 35 + F(7, 8) and F(41, 8) == 5 + F(1, 8), "35 7/8 and 5 1/8")
check(F(41, 8) * 14 * 12 == pl(5, F(47, 4)), "5 1/8 pouces Hg = 5 pieds 11 3/4 pouces of water")
check(F(38, 8) * 14 * 12 == pl(5, 6, 6), "38/8 pouces Hg = 5 pieds 6 pouces 6 lignes of water")

# ---------------------------------------------------------------------------
print("\n== D. (2.112), (2.128) The head of the wheel ==")
s_comp = pl(0, F(21, 2)) + pl(5, 6, 6)
check(s_comp == pl(6, 5) == 924, "10 1/2 po + 5 p 6 1/2 po = 6 p 5 po = 924 lignes")
check(pl(6, 4, 10) == 922, "printed 6 p 4 po 10 li = 922 lignes")
check(pl(11, 8) - pl(6, 4, 10) == pl(5, 3, 2), "11 p 8 po - printed = 5 p 3 po 2 li (printed)")
check(pl(11, 8) - s_comp == pl(5, 3), "with the computed sum: 5 p 3 po")
# By the reciprocal proportion alone (SymPy): air of the outer cell heated at fixed volume from
# p0 to p0 + g, then expanded from 7 to 8 parts (inner cell 1/7 of the outer, p. 124).
p0, g = sp.symbols("p0 g", positive=True)
p_after = (p0 + g) * sp.Rational(7, 8)
head_hg = sp.simplify(p_after - p0)                       # excess over the atmosphere, pouces Hg
check(sp.simplify(head_hg - (7 * g - p0) / 8) == 0, "excess = (7g - p0)/8")
h38 = head_hg.subs({p0: 28, g: 10})
check(h38 == sp.Rational(21, 4), "p0 = 28, g = 10: 5 1/4 pouces Hg")
h_w = F(21, 4) * 14 * 12                                  # in lignes of water
check(h_w == pl(6, 1, 6), "5 1/4 pouces Hg = 73 1/2 pouces = 6 p 1 1/2 po of water")
check(pl(11, 8) - pl(5, 6, 6) == h_w, "140 - 66 1/2 = 73 1/2 pouces of water")
check(h_w - pl(5, 3) == pl(0, F(21, 2)), "the difference from Amontons's 5 p 3 po is exactly 10 1/2 pouces")
# the loss of spring in the expansion, as a check on the second term of p. 125
loss = sp.simplify((p0 + g) - p_after).subs({p0: 28, g: 10})
check(loss == sp.Rational(19, 4) and F(19, 4) * 14 == F(133, 2), "loss 4 3/4 pouces Hg = 66 1/2 pouces of water")
# the head 'a peu pres de cinq pieds' of p. 124
check(pl(5, 3, 2) > pl(5, 0) and h_w > pl(5, 0), "both 5 p 3 po 2 li and 73 1/2 pouces exceed 5 pieds")
check(pl(5, 3, 2) == 12 * (63 + F(1, 6)) and pl(5, 3) == 12 * 63, "5 p 3 po 2 li = 63 1/6 pouces; 5 p 3 po = 63 pouces")

# ---------------------------------------------------------------------------
print("\n== E. (2.117), (2.118) The drum ==")
ann = PI7 * (6 ** 2 - 4 ** 2) * 12
check(ann == 754 + F(2, 7) and ann / 4 == 188 + F(4, 7) and ann / 4 * 70 == 13200, "754 2/7; 188 4/7; 13200")
check(13200 - 1200 == 12000, "1200 livres kept for friction")
check(F(1200, 13200) == F(1, 11), "1200 is 1/11 of 13200")
check(12000 * F(11, 14) == 9428 + F(4, 7), "12000 x 11/14 = 9428 4/7")

# ---------------------------------------------------------------------------
print("\n== F. (2.119), (2.120) The lever lemma and its two limits (SymPy) ==")
th, y, R, w, F_ = sp.symbols("theta y R w F", positive=True)
# Lemma: n equal weights w on a vertical wheel of radius R at angles theta_i from the downward
# vertical. The moment of weight i about the centre is w * R sin(theta_i) (lever arm = horizontal
# distance). A force F tangent at radius R has moment F R. Balance: F R = sum w R sin(theta_i).
n = 5
ths = sp.symbols("t1:%d" % (n + 1))
Fsol = sp.solve(sp.Eq(F_ * R, sum(w * R * sp.sin(t) for t in ths)), F_)[0]
check(sp.simplify(Fsol / (n * w) - sum(sp.sin(t) for t in ths) / n) == 0,
      "F : n w = sum sin : n (Amontons's 'sinus total' = 1)")
# Limit 1: weights equally spaced on the arc -> mean of sin over the arc
m_arc_half = sp.integrate(sp.sin(th), (th, 0, sp.pi)) / sp.pi
m_arc_quarter = sp.integrate(sp.sin(th), (th, 0, sp.pi / 2)) / (sp.pi / 2)
check(sp.simplify(m_arc_half - 2 / sp.pi) == 0 and sp.simplify(m_arc_quarter - 2 / sp.pi) == 0,
      "equal arc spacing: 2/pi on the half and on the quarter")
# Limit 2: weights equally spaced in height y = -cos(theta) -> mean of sqrt(1 - y^2)
m_h_half = sp.integrate(sp.sqrt(1 - y ** 2), (y, -1, 1)) / 2
m_h_quarter = sp.integrate(sp.sqrt(1 - y ** 2), (y, 0, 1)) / 1
check(sp.simplify(m_h_half - sp.pi / 4) == 0 and sp.simplify(m_h_quarter - sp.pi / 4) == 0,
      "equal height spacing: pi/4 on the half and on the quarter")
check(PI7 / 4 == F(11, 14) and 2 / PI7 == F(7, 11), "at pi = 22/7: pi/4 = 11/14 exactly; 2/pi = 7/11")
# discrete check: n = 1000 midpoints
import math
nn = 1000
arc = sum(math.sin((k + 0.5) * math.pi / nn) for k in range(nn)) / nn
hgt = sum(math.sqrt(1 - (-1 + (k + 0.5) * 2 / nn) ** 2) for k in range(nn)) / nn
check(close(arc, 2 / math.pi, 1e-5) and close(hgt, math.pi / 4, 1e-4), "n = 1000: 0.6366 and 0.7854")
print(f"  mean sine, n = 1000: arc {arc:.5f} (2/pi = {2/math.pi:.5f}); height {hgt:.5f} (pi/4 = {math.pi/4:.5f})")
check(close(F(11, 14), 0.785714, 1e-6) and close(math.pi / 4, 0.785398, 1e-6), "11/14 = 0.785714; pi/4 = 0.785398")
alt = 12000 * F(7, 11)
check(alt == 7636 + F(4, 11), "12000 x 7/11 = 7636 4/11")
h_alt = alt / 60 * F(9, 36)
check(h_alt == F(3500, 110) and close(h_alt, 31.82, 0.005), "with 7/11: 31.82 horses")

# ---------------------------------------------------------------------------
print("\n== G. (2.129) The thick ring of water (SymPy) ==")
r, rr = sp.symbols("r rr", positive=True)
# water between radii 4 and 6 pieds, uniform in angle over an arc from the vertical;
# mean lever arm = (int r^2 dr / int r dr) x mean sine
arm = sp.integrate(r ** 2, (r, 4, 6)) / sp.integrate(r, (r, 4, 6))
check(arm == sp.Rational(76, 15), "area-weighted radius 76/15 pieds")
check(sp.Rational(76, 15) / 5 == sp.Rational(76, 75), "factor 76/75 against the mid radius 5")
check(close(F(76, 75) * F(2) / PI7 * 1, 0.6448, 0.0001), "76/75 x 7/11 = 0.6448")
h_thick = h_alt * F(76, 75)
check(close(h_thick, 32.24, 0.005), "thick ring, equal arc spacing: 32.24 horses")
h39_thick = F(275, 7) * F(76, 75)
check(close(h39_thick, 39.81, 0.005), "thick ring with 11/14: 39.81 horses")

# ---------------------------------------------------------------------------
print("\n== H. (2.121), (2.116), (2.133) Horses, turns, the lieue ==")
hp = (9428 + F(4, 7)) / 60
check(hp == 157 + F(1, 7), "157 1/7 horses")
check(F(3600, 400) == 9, "400 turns an hour = 9 s a turn")
h39 = hp * F(9, 36)
check(h39 == F(275, 7) == 39 + F(2, 7), "157 1/7 x 9/36 = 39 2/7")
check(39 * 6 == 234, "39 x 6 = 234 men")
lieue_turn = PI7 * 10 * 400
check(lieue_turn == 12571 + F(3, 7), "400 turns at diameter 10 pieds: 12571 3/7 pieds")
check(close(PI7 * 12 * 400, 15085.7, 0.05), "at diameter 12: 15085.7 pieds")
turns_paris = F(12000) / (PI7 * 10)
check(close(turns_paris, 381.82, 0.005) and close(3600 / turns_paris, 9.43, 0.005),
      "lieue de Paris 12000 pieds: 381.82 turns an hour, 9.43 s a turn")
# Work per second of the mill and of the horse (livre.pied per s)
v = PI7 * 10 / 36
Wmill = (9428 + F(4, 7)) * v
check(close(Wmill, 8231.3, 0.05), "mill: 9428 4/7 l x 31 3/7 pieds / 36 s = 8231.3 livre.pied/s")
for L, name in ((lieue_turn, "12571 3/7"), (F(12000), "12000")):
    Wh = 60 * L / 3600
    print(f"  lieue {name} pieds: horse {float(Wh):.2f} livre.pied/s; mill = {float(Wmill / Wh):.2f} horses")
check(Wmill / (60 * lieue_turn / 3600) == F(275, 7), "with the lieue of 12571 3/7: exactly 39 2/7 horses")
check(close(Wmill / (60 * F(12000) / 3600), 41.16, 0.005), "with 12000 pieds: 41.16 horses")

# ---------------------------------------------------------------------------
print("\n== I. (2.114), (2.130) Exp. V, the horses ==")
check(5 * 200 == 1000, "5 men x 200 l = 1000 l ('En supposant')")
check(F(4 * 24, 6) == 16, "4 x 24/6 = 16 horses")
check(F(1000, 16) == F(125, 2), "1000/16 = 62 1/2 livres a horse, against 60")
check(F(6, 6) == 1, "6 lieues in 6 hours = 1 lieue an hour")
check(F(1000, 4) == 250, "while working: 1000/4 = 250 livres a horse")
check(F(60, F(125, 2)) == F(24, 25), "60/62 1/2 = 0.96")
# relays: every 3 h then every 1 1/2 h; 4 horses at a time
check(F(24, 3) * 4 == 32 and F(24, F(3, 2)) * 4 == 64, "relays: 32 or 64 horse-shifts a day")
check(F(32 * 3, 16) == 6 and F(64 * F(3, 2), 16) == 6, "either way 16 horses x 6 h")

# ---------------------------------------------------------------------------
print("\n== J. (2.123), (2.122) Cost ==")
check(15 * 12 + 8 * 12 + 2 * 12 + 6 == 25 * 12 + 6, "15 s + 8 s + 2 s 6 d = 25 s 6 d")
check(F(51, 2) * F(5, 4) == F(255, 8), "25 s 6 d x 5/4 = 31 s 10 1/2 d")
check(F(255, 8) + 5 == F(295, 8), "+ 5 s = 36 s 10 1/2 d")
check(close(F(365, 365 - 86), 1.308, 0.0005), "365/279 = 1.308 against 1 1/4")
check(39 * 40 == 1560 and F(1560, 20) == 78, "39 x 40 s = 1560 s = 78 livres (20 s a livre)")

# ---------------------------------------------------------------------------
print("\n== K. (2.115), (2.131), (2.124) Exp. VI, the men ==")
check(19 - 5 == 14 and 14 - 2 == 12, "5 h to 19 h = 14 h; less 2 h of meals = 12 h")
check(12 * (1 - F(1, 6)) == 10, "12 h less 1/6 = 10 h")
check(F(3, 2) / F(1, 2) == 3, "1 1/2 pied in 1/2 s = 3 pieds a second")
check(F(24, 10) == F(12, 5), "24/10 = 2.4 men (printed 'deux')")
check(F(25, 2) == F(25, 2) and F(25) / F(12, 5) == F(125, 12), "25/2 = 12 1/2; 25/2.4 = 10 5/12")
check(3 * 3600 == 10800, "3 pieds a second = 10800 pieds an hour")
# Page image p. 121 (leaf 293): "12 l. 1/2 faisant 3/4 de lieue" (the record had 1/4: corrected in the ch02 repair)
check(F(60 * 1, 1) / (F(25, 2) * F(3, 4)) == F(32, 5), "60 x 1 : 12 1/2 x 3/4 = 6.4 (about 6: 'environ la sixieme partie')")
check(F(4, 3) * 10800 == 14400, "'3/4 de lieue' at 10800 pieds an hour -> lieue 14400 pieds")
check(F(6) * F(25, 2) * 10800 / 60 == 13500, "'la sixieme partie' -> lieue 13500 pieds")
check(close(F(60 * 12000) / (F(25, 2) * 10800), 5.33, 0.005), "lieue 12000: horse = 5.33 men")
check(close(F(14400) / (PI7 * 10 * 400), 1.1455, 0.0001), "14400 / 12571 3/7 = 1.1455 (1.15)")
check(close(F(14400) / F(12571 * 7 + 3, 7), 1.145, 0.001) and close(F(14400) / 12571.43 - 1, 0.1455, 0.0001), "the three lieues differ by at most 14.5 %")

# ---------------------------------------------------------------------------
print("\n== L. (2.132) Friction: the polishers (p. 121) ==")
# (surface pouces carres, pressed livres, pulled 'fort', pulled 'foible'); None = not printed
rows = [(6, 28, 23, 20), (6, 30, None, 26), (11, 28, 25, 23), (24, 28, 25, 23), (24, 30, 28, 25)]
for s_, p_, fo, fa in rows:
    txt = "  %2d po2, pressed %d l: " % (s_, p_)
    txt += ("fort %d (%.3f)" % (fo, fo / p_)) if fo else "fort not printed"
    txt += "; foible %d (%.3f)" % (fa, fa / p_)
    print(txt)
check(F(24, 6) == 4, "surface 6 to 24 pouces carres: 4 times")
check(F(25, 23) == F(25, 23) and close(F(25 - 23, 23), 0.087, 0.0005), "at 28 l, fort 23 -> 25 for 4 times the surface: +8.7 %")
check(F(25, 28) == F(25, 28) and F(28, 30) == F(14, 15), "24 po2: 25/28 at 28 l; 28/30 at 30 l")
check(close(F(28, 30) - F(25, 28), 0.0405, 0.0005), "pull per load rises 0.04 with the load")

# ---------------------------------------------------------------------------
print("\n== M. (2.126), (2.113), (2.127) Exp. II, III, IV ==")
check(1 + 3 == 2 + 2 == 3 + 1 == 4, "Exp. II: in water 1, 2, 3 lignes; out 3, 2, 1; each 4 lignes")
check(4 + 5 == 9, "zimosimetre: 4 + 5 = 9 pouces of water")
check(close(F(9, 14) * 12, 7.71, 0.005), "9 pouces of water = 7.71 lignes of mercury")
check(F(18, 6) == 3 and F(20, 6) == F(10, 3), "Exp. III: 18/6 = 3; 20/6 = 3 1/3 (printed 'trois a quatre')")
# Exp. IV: the four walls of the lower half of a cube of side a: 4 x a x a/2 = 2 a^2
a = sp.symbols("a", positive=True)
check(sp.simplify(4 * a * a / 2 - 2 * a ** 2) == 0, "4 walls of the lower half = 2 x the base BC")
check(pl(8, 0) < pl(11, 8), "tube of 8 pieds < 11 pieds 8 pouces")
check(pl(1, 0) * 8 == pl(8, 0), "tube 1 pied -> 8 pieds")

# ---------------------------------------------------------------------------
print("\n== N. (2.125), (2.134) 1702 and the kept horses ==")
check(F(30, 3) == 10 and close(F(28, 3), 9.33, 0.005), "1/3 of 30 = 10; of 28 = 9.33")
check(close(F(10, 31) - F(1, 3), -0.0108, 0.0001), "10/31 is 0.011 below 1/3")
check(F(16, 4) == 4, "Amontons: 16 horses kept for 4 working = 4")
check(F(10, 2) == 5 and F(12, 2) == 6, "Savery: 5 to 6")

# ---------------------------------------------------------------------------
print("\n== O. Further numbers of the text ==")
check(F(11, 14) / F(7, 11) == F(121, 98) and close(F(121, 98) - 1, 0.2347, 0.0001), "(11/14)/(7/11) = 121/98: 23 %")
check(close(F(1, 75), 0.0133, 0.0001), "1/75 = 1.3 %")
check(close(2 / math.pi * 76 / 75, 0.6451, 0.0001), "2/pi x 76/75 = 0.645")
check(PI7 * 10 == 31 + F(3, 7), "circle at the middle of the cells: 31 3/7 pieds")
check(F(25, 2) * F(3, 4) == 9 + F(3, 8), "12 1/2 x 3/4 = 9 3/8")
check(1739 - 1699 == 40, "1699 to 1739: 40 years")
check(F(1, 2) / 1 == F(1, 2), "+-1/2 ligne on a reading of 1 ligne = +-50 %")
# review A, N18: a fall below B is the difference of two levels: +-1 ligne, +-100 % on a fall of 1 ligne
check(2 * F(1, 2) == 1 and F(1) / 1 == 1, "fall of 1 ligne below B: bound +-1 ligne = +-100 %")
# review A, N16: 31 Aug 1663 to 11 Oct 1705 = 42 years and 41 days (not "pres de deux mois")
check((date(1705, 10, 11) - date(1705, 8, 31)).days == 41 and 1705 - 1663 == 42, "31 Aug 1663 to 11 Oct 1705: 42 years 41 days")
check(4 * 24 == 96 and 16 * 6 == 96, "96 horse-hours = 16 horses x 6 h")
check(pl(5, 0) == 60 * 12, "5 pieds = 60 pouces")
h1702 = head_hg.subs({p0: 28, g: sp.Rational(28, 3)})
check(h1702 == sp.Rational(14, 3), "(2.128) with g = 28/3: 4 2/3 pouces Hg")

print(f"\n{N} checks. PASS")
