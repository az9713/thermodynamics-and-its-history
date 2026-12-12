# code/ch04/ep43_numbers.py -- every printed number of episode 4.3 (the patent of 1769; Roebuck, Small, Boulton, Oct. 1768 to Nov. 1769).
# Run from ROOT:  python -X utf8 code/ch04/ep43_numbers.py      (prints PASS at the end)
# Data are typed inline from: Muirhead, Origin and Progress of the Mechanical Inventions of James Watt (1854), vol. 1 p. 7 (the
# summary of 2 Oct. 1765), vol. 3 pp. 9 to 16 (Letters Patent, specification); Muirhead, Life of James Watt (1858), pp. 179, 190,
# 194, 195 (page images read in this stage); EVIDENCE.md REPORT 9.3 (sections B, C, E, H) and REPORT 9.4. It does not import units.py.
# Exact arithmetic with fractions.Fraction where a source prints fractions; SymPy for the algebra; modern values are labelled [assumption].
import datetime
import math
import re
from fractions import Fraction as F

import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


def ymd(a, b):
    y, m, d = b.year - a.year, b.month - a.month, b.day - a.day
    if d < 0:
        m -= 1
        d += (b.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return (y, m, d)


def plus_months(d, k):
    m = d.month + k
    return datetime.date(d.year + (m - 1) // 12, (m - 1) % 12 + 1, d.day)


D = datetime.date
# ------------------------------------------------------------------------------------------------
section("A. Dates of 1768 to 1769, weekdays, spans (Gregorian = New Style; all dates are after 1752)")
d_letter = D(1768, 10, 20)      # Watt to Boulton, Glasgow (Muirhead 1858 p. 179, image)
d_grant = D(1769, 1, 5)         # Letters Patent (vol. 3 p. 9; heading p. 1)
d_sign = D(1769, 4, 25)         # specification signed (vol. 3 p. 15)
d_enrol = D(1769, 4, 29)        # "Inrolled the twenty-ninth day of April" (p. 16)
d_limit = plus_months(d_grant, 4)
d_kinneil = D(1769, 7, 5)       # Muirhead 1858 p. 190 (image)
d_small_w = D(1769, 10, 10)     # letter dated 10 Oct. 1769 (p. 195 footnote)
d_watt_small = D(1769, 10, 21)  # Watt to Small (p. 194 footnote *)
d_small_r = D(1769, 11, 5)      # Small's reply (p. 194 footnote dagger)
d_offer = D(1769, 11, 28)       # Roebuck to Small and Boulton (p. 195)
for nm, d, wd in ((d_letter, d_letter, "Thursday"), ("grant", d_grant, "Thursday"), ("sign", d_sign, "Tuesday"), ("enrol", d_enrol, "Saturday"),
                  ("limit", d_limit, "Friday"), ("kinneil", d_kinneil, "Wednesday"), ("10 Oct", d_small_w, "Tuesday"),
                  ("21 Oct", d_watt_small, "Saturday"), ("5 Nov", d_small_r, "Sunday"), ("offer", d_offer, "Tuesday")):
    check(d.strftime("%A") == wd, "A1: weekday of %s %s is %s" % (nm, d, wd))
check(d_limit == D(1769, 5, 5) and d_enrol <= d_limit, "A2: four calendar months from 5 Jan. 1769 end on 5 May 1769; enrolment of 29 Apr. falls inside")
check((d_limit - d_enrol).days == 6, "A3: enrolment was 6 days before the limit")
check((d_grant - d_letter).days == 77, "A4: 20 Oct. 1768 to 5 Jan. 1769: 77 days")
check((d_sign - d_grant).days == 110 and (d_enrol - d_sign).days == 4 and (d_enrol - d_grant).days == 114, "A5: grant to signing 110 days, signing to enrolment 4 days, grant to enrolment 114 days")
check((d_limit - d_grant).days == 120, "A6: the four calendar months are 120 days")
check((d_kinneil - d_enrol).days == 67, "A7: enrolment to 5 July 1769: 67 days")
check((d_offer - d_kinneil).days == 146, "A8: 5 July to 28 Nov. 1769: 146 days")
check((d_offer - d_small_w).days == 49 and (d_small_r - d_small_w).days == 26 and (d_offer - d_small_r).days == 23, "A9: 10 Oct. to 28 Nov. 49 days; 10 Oct. to 5 Nov. 26; 5 Nov. to 28 Nov. 23")
check(D(1769 + 14, 1, 5) == D(1783, 1, 5), "A10: fourteen years from 5 Jan. 1769 end on 5 Jan. 1783")
check(ymd(D(1775, 1, 31), D(1783, 1, 5)) == (7, 11, 5), "A11: from 31 Jan. 1775 (date of letter 140 by the report) to 5 Jan. 1783: 7 y 11 m 5 d; Watt wrote 'eight years still to run'")
check(ymd(D(1736, 1, 19), d_sign) == (33, 3, 6), "A12: Watt at the signing, 25 Apr. 1769: 33 y 3 m 6 d")
check(ymd(D(1728, 9, 3), d_letter) == (40, 1, 17), "A13: Boulton at 20 Oct. 1768: 40 y 1 m 17 d")
print("A: grant %s (%s), signed %s (%s), enrolled %s (%s), limit %s (%s)" % (d_grant, d_grant.strftime("%A"), d_sign, d_sign.strftime("%A"), d_enrol, d_enrol.strftime("%A"), d_limit, d_limit.strftime("%A")))

# ------------------------------------------------------------------------------------------------
section("B. The seven articles: no number, no drawing; length (Muirhead 1854, vol. 3, pp. 13 to 15, as typed from REPORT 9.3 section C)")
ART = [
    "First, that vessel in which the powers of steam are to be employed to work the engine, which is called the Cylinder in common fire engines, and which I call the Steam Vessel, must, during the whole time the engine is at work, be kept as hot as the steam that enters it; first, by inclosing it in a case of wood, or any other materials that transmit heat slowly; secondly, by surrounding it with steam or other heated bodies; and, thirdly, by suffering neither water nor any other substance colder than the steam to enter or touch it during that time.",
    "Secondly, in Engines that are to be worked wholly or partially by condensation of steam, the steam is to be condensed in vessels distinct from the steam vessels or cylinders, although occasionally communicating with them: these vessels I call Condensers; and, whilst the engines are working, these condensers ought at least to be kept as cold as the air in the neighbourhood of the engines, by application of water, or other cold bodies.",
    "Thirdly, whatever air, or other elastic vapour, is not condensed by the cold of the condenser, and may impede the working of the engine, is to be drawn out of the steam vessels or condensers by means of pumps, wrought by the engines themselves, or otherwise.",
    "Fourthly, I intend in many cases to employ the expansive force of steam to press on the pistons, or whatever may be used instead of them, in the same manner as the pressure of the atmosphere is now employed in common fire engines: in cases where cold water cannot be had in plenty, the engines may be wrought by this force of steam only, by discharging the steam into the open air after it has done its office.",
    "Fifthly, where motions round an axis are required, I make the steam vessels in form of hollow rings, or circular channels, with proper inlets and outlets for the steam, mounted on horizontal axles, like the wheels of a water-mill; within them are placed a number of valves, that suffer any body to go round the channel in one direction only: in these steam vessels are placed weights, so fitted to them as entirely to fill up a part or portion of their channels, yet rendered capable of moving freely in them by the means hereinafter mentioned or specified. When the steam is admitted in these engines, between these weights and the valves, it acts equally on both, so as to raise the weight to one side of the wheel, and by the re-action on the valves successively, to give a circular motion to the wheel, the valves opening in the direction in which the weights are pressed, but not in the contrary: as the steam vessel moves round, it is supplied with steam from the boiler, and that which has performed its office may either be discharged by means of condensers, or into the open air.",
    "Sixthly, I intend, in some cases, to apply a degree of cold not capable of reducing the steam to water, but of contracting it considerably, so that the engines shall be worked by the alternate expansion and contraction of the steam.",
    "Lastly, instead of using water to render the piston, or other parts of the engines, air and steam-tight, I employ oils, wax, resinous bodies, fat of animals, quicksilver, and other metals, in their fluid state.",
]
MEMO = "Be it remembered, that the said James Watt doth not intend that anything in the Fourth Article shall be understood to extend to any engine where the water to be raised enters the steam vessel itself, or any vessel having an open communication with it."
check(len(ART) == 7, "B1: seven articles")
nw = [len(a.split()) for a in ART]
tot = sum(nw)
print("B: words per article", nw, "total", tot, "; memorandum", len(MEMO.split()))
check(all(not re.search(r"[0-9]", a) for a in ART) and not re.search(r"[0-9]", MEMO), "B2: no digit in any article or in the memorandum (no number)")
check(nw == [102, 73, 46, 78, 196, 41, 35] and tot == 571 and len(MEMO.split()) == 45, "B3: words per article 102, 73, 46, 78, 196, 41, 35; total 571; memorandum 45")
ARTWORDS = {i + 1: nw[i] for i in range(7)}
check(ARTWORDS[5] == max(nw), "B4: article 5 (hollow rings) is the longest article")
check(close(sum(nw[:3]) / tot, 0.387, 0.0005) and close(nw[4] / tot, 0.343, 0.0005), "B5: articles 1 to 3 are 221 of 571 words (0.387); article 5 is 196 (0.343)")
print("B: share of articles 1 to 3 in the words of the articles: %.3f; of article 5: %.3f" % (sum(nw[:3]) / tot, nw[4] / tot))
# the specification cites "cylinder" only to name the common engine: article 1 contains the word 'cylinder' once, as a name
check(ART[0].count("Cylinder") == 1 and ART[0].count("Steam Vessel") == 1, "B7: article 1 names the Cylinder of common engines once and the Steam Vessel once")

# ------------------------------------------------------------------------------------------------
section("C. The least steam of a stroke with the cylinder kept at the heat of the steam [reconstruction by this book]; data of 2 Oct. 1765 (vol. 1 p. 7)")
# Data (Muirhead 1854, vol. 1, p. 7): cylinder 32 in., stroke 5 1/5 ft, steam used each stroke 125 4/5 solid feet.
d_ft = F(32, 12)
ell = F(26, 5)
Vst = F(629, 5)
Vcyl = math.pi * float(d_ft) ** 2 / 4 * float(ell)
ns = float(Vst) / Vcyl
check(close(Vcyl, 29.0423, 0.0005) and close(ns, 4.3318, 0.0005), "C1: cylinder 29.04 cubic feet; steam of one stroke 125.8: 4.332 cylinder volumes")
RHO_W = 62.5   # lb per cubic foot [assumption]
for R, L in ((1800, 825), (1800, 810), (1601.6, 825), (1601.6, 810)):
    m_cyl = RHO_W * Vcyl / R           # lb of water as steam in one cylinder-full
    M_s = ns * m_cyl                   # lb of water for the steam of one stroke of the common engine
    Q_cyl = L * m_cyl                  # degrees x lb of water
    Q_stroke = L * M_s
    print("C: R=%s L=%s: m_cyl=%.4f lb; M_s=%.3f lb; Q_cyl=%.1f; Q_stroke=%.1f; share=%.4f" % (R, L, m_cyl, M_s, Q_cyl, Q_stroke, Q_cyl / Q_stroke))
    check(close(Q_cyl / Q_stroke, 1 / ns, 1e-12), "C2: Q_cyl/Q_stroke = 1/n_s for R=%s, L=%s" % (R, L))
m18 = RHO_W * Vcyl / 1800
m16 = RHO_W * Vcyl / 1601.6
check(close(m18, 1.0084, 0.0005) and close(m16, 1.1334, 0.0005), "C3: one cylinder-full is 1.008 lb of water as steam (R=1800) or 1.133 lb (R=1601.6)")
check(close(825 * m18, 831.9, 0.1) and close(810 * m18, 816.8, 0.1), "C4: heat of one cylinder-full, R=1800: 831.9 (L=825) or 816.8 (L=810)")
check(close(825 * m16, 935.0, 0.1) and close(810 * m16, 918.0, 0.1), "C5: heat of one cylinder-full, R=1601.6: 935.0 (L=825) or 918.0 (L=810)")
check(close(1 / ns, 0.2309, 0.0005) and close(1 - 1 / ns, 0.7691, 0.0005), "C6: one cylinder-full is 0.231 of the steam of the stroke; 0.769 is beyond it")
# SymPy: the share does not depend on L, R, rho
rho, Rr, Ls, A_, l_, Vs = sp.symbols("rho R L A ell V_st", positive=True)
Vc = A_ * l_
m_c = rho * Vc / Rr
Ms = rho * Vs / Rr
share = sp.simplify((Ls * m_c) / (Ls * Ms))
check(sp.simplify(share - Vc / Vs) == 0, "C7 (SymPy): (L m_cyl)/(L M_s) = V_cyl/V_st = 1/n_s, free of L, R and rho")
check(sp.simplify(Ls * Ms - Ls * m_c - Ls * (Ms - m_c)) == 0 and sp.simplify((Ms - m_c) / Ms - (1 - Vc / Vs)) == 0, "C8 (SymPy): the excess (M_s - m_cyl) is the fraction 1 - V_cyl/V_st of the steam of the stroke")
# a cut-off at c of the stroke at the same pressure admits c of a cylinder-full of steam: below one cylinder-full (the bound needs admission over the whole stroke)
c = sp.symbols("c", positive=True)
check(sp.simplify(rho * (c * Vc) / Rr - c * m_c) == 0, "C9 (SymPy): steam admitted up to the fraction c of the stroke at the density of the supply is c cylinder-fulls, below one when c < 1 (the bound of (4.62) needs c = 1; see section 4.5)")
check(close(F(1, 4) * 831.9, 207.98, 0.01), "C10: at c = 1/4 the steam admitted is 1/4 of a cylinder-full: 208.0 degrees x lb (R=1800, L=825) [the model of section 4.5]")
# Lind, 29 Apr. 1765: 44 feet against 32 for the same steam (OCR): an expectation of a ratio, a different quantity
check(F(44, 32) == F(11, 8) and close(F(32, 44), 0.7273, 0.0001), "C11: Lind letter: 44/32 = 1.375; 32/44 = 0.727 (expectation, not the bound of C6)")

# ------------------------------------------------------------------------------------------------
section("D. The three thirds and the sums of 1768 to 1769 (printed amounts only)")
check(F(1, 2) * F(2, 3) == F(1, 3), "D1: Roebuck's offer of one-half of his two-thirds is one-third of the whole patent")
check(F(2, 3) - F(1, 3) == F(1, 3) and F(1, 3) + F(1, 3) + F(1, 3) == 1, "D2: after the offer Roebuck, Small and Boulton, Watt would hold thirds: Roebuck 1/3 (two-thirds less 1/3), the offer's 1/3, Watt 1/3 [if accepted; it was not signed in the pages read]")
check(1200 - 1000 == 200, "D3: the debts and expenses of about 1200 pounds (20 Oct. 1768) less the 1000 pounds of Roebuck's discharge (1773): 200 pounds are not accounted in the record [comparison by this book]")
check(F(1000, 1200) == F(5, 6), "D4: 1000 of 1200 is 5/6")
check(F(130 - 110) == 20 and F(110, 130) < 1, "D5: a patent cost 130 pounds and an Act 110 pounds (letter 140, Jan. 1775, image): the Act cost 20 pounds less")
print("\nPASS  ep43_numbers.py  (%d checks)" % N)
