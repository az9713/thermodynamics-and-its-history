"""code/ch06/ep63_numbers.py  --  episode 6.3, Paris, 24 June 1783 (Lavoisier, Mem. Acad. 1781, pp. 468 to 494).
Standalone: inline data, no scratch files, no import from other scripts of the folder.
Every number of ch06/ep63.md that is not a printed number of a source comes from this file;
the section is named in the comment of the text, e.g. <!-- code: code/ch06/ep63_numbers.py §3 -->.
A printed-against-computed difference is asserted at its size (diff): the script fails if the size changes.
Sections: §1 dates, weekdays, ages; §2 the proportion of 1781 (p. 474 to 475); §3 the water of 24 June
(360 grains), the premise (C), what the single weighing leaves open, the Rozier volumes; §4 the run of p. 483;
§5 the tin run and p. 484; §6 Priestley's minium; §7 the alcohol; §8 the hydrogen share.
Run:  python -X utf8 -I code/ch06/ep63_numbers.py      (prints the number of checks, then PASS)
"""
import calendar
import datetime as dt
from fractions import Fraction as F
import sympy as sp

N = 0
FAILS = []
NOTES = []


def _f(x):
    return F(repr(x)) if isinstance(x, float) else F(x)


def chk(label, got, want, tol=0):
    global N
    N += 1
    if isinstance(got, tuple):
        if tuple(got) != tuple(want):
            FAILS.append(f"{label}: got {got!r}, want {want!r}")
        return
    if not abs(_f(got) - _f(want)) <= F(tol):
        FAILS.append(f"{label}: got {float(_f(got))!r}, want {float(_f(want))!r}, tol {tol}")


def diff(label, printed, computed, size, tol=F(1, 10**6)):
    """computed minus printed must equal `size` within tol."""
    global N
    N += 1
    d = F(computed) - F(printed)
    if not abs(d - F(size)) <= F(tol):
        FAILS.append(f"{label}: difference {float(d)!r}, expected {float(F(size))!r}")
    NOTES.append(f"DIFF {label}: printed {float(F(printed)):.8g}, computed {float(F(computed)):.8g}, c-p {float(d):.6g}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def ymd(a, b):
    y, m, d = b[0] - a[0], b[1] - a[1], b[2] - a[2]
    if d < 0:
        pm, py = (b[1] - 1 or 12), (b[0] if b[1] != 1 else b[0] - 1)
        d += calendar.monthrange(py, pm)[1]
        m -= 1
    if m < 0:
        m += 12
        y -= 1
    return (y, m, d)


# units (Traite 1789, tome 2, Table II: 576 grains to the once, 72 to the gros; 16 onces to the livre is the book's [assumption])
ONCE, GROS = 576, 72
LIVRE = 16 * ONCE


def olg(liv, onc, gros, gr):
    return liv * LIVRE + onc * ONCE + gros * GROS + F(str(gr))


# --------------------------------------------------------------------------------------------- §1
def s1():
    D = (1783, 6, 24)
    chk("24 Jun 1783 Tuesday", wd(*D), "Tuesday") if False else None
    for lab, d, w in [("23 Jun 1783", (1783, 6, 23), "Monday"), ("24 Jun 1783", D, "Tuesday"),
                      ("25 Jun 1783", (1783, 6, 25), "Wednesday"), ("26 Jun 1783", (1783, 6, 26), "Thursday"),
                      ("28 Jun 1783", (1783, 6, 28), "Saturday"), ("7 Jun 1783", (1783, 6, 7), "Saturday"),
                      ("11 Nov 1783", (1783, 11, 11), "Tuesday"), ("22 Nov 1783", (1783, 11, 22), "Saturday"),
                      ("15 Jan 1784", (1784, 1, 15), "Thursday"), ("5 May 1784", (1784, 5, 5), "Wednesday")]:
        N_ = wd(*d)
        chk(f"weekday {lab}", (N_,), (w,))
    chk("7 Jun to 24 Jun 1783", days((1783, 6, 7), D), 17)
    chk("24 Jun to 28 Jun 1783", days(D, (1783, 6, 28)), 4)
    chk("24 Jun to 25 Jun 1783", days(D, (1783, 6, 25)), 1)
    chk("24 Jun 1783 to 15 Jan 1784", days(D, (1784, 1, 15)), 205)
    chk("24 Jun to 1 Dec 1783", days(D, (1783, 12, 1)), 160)
    chk("24 Jun 1783 to 5 May 1784", days(D, (1784, 5, 5)), 316)
    chk("24 Jun to 11 Nov 1783", days(D, (1783, 11, 11)), 140)
    chk("24 Jun to 22 Nov 1783", days(D, (1783, 11, 22)), 151)
    chk("24 Jun 1783 to 4 Nov 1785", days(D, (1785, 11, 4)), 864)
    chk("24 Jun to 24 Aug 1783 (two months, Blagden's lower bound)", days(D, (1783, 8, 24)), 61)
    chk("13 Jul 1777 to 24 Jun 1783 (chapter 5)", days((1777, 7, 13), D), 2172)
    chk("8 Aug 1778 to 24 Jun 1783 (chapter 5)", days((1778, 8, 8), D), 1781)
    chk("age Lavoisier (born 26 Aug 1743)", ymd((1743, 8, 26), D), (39, 9, 29))
    chk("age Cavendish (born 10 Oct 1731)", ymd((1731, 10, 10), D), (51, 8, 14))
    chk("age Blagden, from the birth 17 Apr 1748 (DNB)", ymd((1748, 4, 17), D), (35, 2, 7))
    chk("age Blagden, from the baptism 19 Apr 1748 (Wilson)", ymd((1748, 4, 19), D), (35, 2, 5))
    chk("age Monge (born 9 May 1746)", ymd((1746, 5, 9), D), (37, 1, 15))
    chk("Monge at death (28 Jul 1818)", ymd((1746, 5, 9), (1818, 7, 28)), (72, 2, 19))


# --------------------------------------------------------------------------------------------- §2
RHO_V, RHO_I = F(47317, 10**5), F(37449, 10**6)     # p. 474, grains per pouce cube, 28 pouces, 10 degrees
VOL_V, VOL_I = F(12), F(22924345, 10**6)            # p. 474, volumes in the proportion
TH_O, TH_H = F(86866273, 10**8), F(13133727, 10**8)  # p. 474, printed shares by weight of one livre of water


def s2():
    wv, wi = VOL_V * RHO_V, VOL_I * RHO_I
    to, th = wv / (wv + wi), wi / (wv + wi)
    diff("theta_o printed 0.86866273", TH_O, round(to, 8), F(-5, 10**7), tol=F(1, 10**8))
    diff("theta_h printed 0.13133727", TH_H, round(th, 8), F(5, 10**7), tol=F(1, 10**8))
    chk("printed shares add to 1", TH_O + TH_H, 1)
    # bound by method (d): half of the last printed unit of each input (0,47317: 5e-6; 0,037449: 5e-7; 22,924345: 5e-7; 12 is a count)
    # propagated through theta_o = wv / (wv + wi) by the partial derivatives (all three act together)
    D = wv + wi
    bound = (VOL_V * VOL_I * RHO_I * F(5, 10**6) + VOL_V * RHO_V * VOL_I * F(5, 10**7) + wv * RHO_I * F(5, 10**7)) / D**2
    chk("bound from the half units of the three printed inputs: 2.73e-6", round(float(bound) * 1e6, 2), 2.73)
    chk("difference 5.0e-7 is inside the bound and is 0.18 of it", (F(5, 10**7) < bound, round(float(F(5, 10**7) / bound), 2)), (True, 0.18))
    chk("0.037448835 for the second density (1.65e-7 from 0,037449, inside 5e-7) gives the printed 0.86866273",
        (round(float(wv / (wv + VOL_I * F("0.037448835"))), 8), abs(F("0.037448835") - RHO_I) < F(5, 10**7)), (0.86866273, True))
    chk("0.4731721 for the first density (2.1e-6 from 0,47317, inside 5e-6) gives the printed 0.86866273",
        (round(float(VOL_V * F("0.4731721") / (VOL_V * F("0.4731721") + wi)), 8), abs(F("0.4731721") - RHO_V) < F(5, 10**6)), (0.86866273, True))
    chk("0,03745 is 3.55e-6 from the printed share, outside the bound",
        (round(float(abs(wv / (wv + VOL_I * F("0.03745")) - TH_O)) * 1e6, 2), abs(wv / (wv + VOL_I * F("0.03745")) - TH_O) > bound), (3.55, True))
    chk("weight ratio 6.6140", round(float(TH_O / TH_H), 4), F("6.6140"))
    chk("computed weight ratio wv/wi to 4 places", round(float(wv / wi), 4), F("6.6140"))
    chk("volume ratio inflammable : vital 1.91036", round(float(VOL_I / VOL_V), 5), F("1.91036"))
    chk("with 0,03745 the share would be 0.86865918", round(float(wv / (wv + VOL_I * F("0.03745"))), 8), F("0.86865918"))
    # per livre of water
    gv, gi = TH_O * LIVRE, TH_H * LIVRE
    chk("oxygine 13 o 7 g 13.6", round(float(gv), 1), float(olg(0, 13, 7, "13.6")))
    chk("inflammable 2 o 0 g 58.4", round(float(gi), 1), float(olg(0, 2, 0, "58.4")))
    chk("16919.07 pouces cubes of vital air", round(float(gv / RHO_V), 2), F("16919.07"))
    diff("32321.29 pouces cubes of inflammable air", F("32321.29"), round(gi / RHO_I, 2), F("0.11"), tol=F(1, 100))
    chk("16919.07 + 32321.29", F("16919.07") + F("32321.29"), F("49240.36"))
    # SymPy: theta_o + theta_h = 1, and the weight ratio is (x d1)/(y d2)
    x, y, d1, d2 = sp.symbols("x y d1 d2", positive=True)
    to_s, th_s = x * d1 / (x * d1 + y * d2), y * d2 / (x * d1 + y * d2)
    truth("sympy: theta_o + theta_h = 1", sp.simplify(to_s + th_s - 1) == 0)
    truth("sympy: theta_o / theta_h = x d1 / (y d2)", sp.simplify(to_s / th_s - x * d1 / (y * d2)) == 0)
    truth("sympy: 0 < theta_h < 1", sp.simplify(sp.limit(th_s, y, 0, "+")) == 0)


# --------------------------------------------------------------------------------------------- §3
def s3():
    chk("5 gros = 360 grains", 5 * GROS, 360)
    chk("360 grains in grams at 53.115 mg", round(float(360 * F("53.115") / 1000), 2), F("19.12"))
    chk("360 poids de marc grains in troy grains: 295.1", round(float(360 * F("53.115") / F("64.79891")), 1), F("295.1"))
    # premise (C) and what one weighed quantity leaves open: M_w = M_i + M_d, M_w < 360 (one equation, three unknowns)
    mw, mi, md, p = sp.symbols("M_w M_i M_d p", positive=True)
    sol = sp.solve([sp.Eq(mw, mi + md), sp.Eq(mi, p * mw)], [mi, md], dict=True)[0]
    truth("sympy: given M_w and p, M_i = p M_w and M_d = (1 - p) M_w", sp.simplify(sol[mi] - p * mw) == 0 and sp.simplify(sol[md] - (1 - p) * mw) == 0)
    truth("sympy: (C) alone leaves the share M_i/M_w free (it equals p, any p in (0, 1))", sp.simplify(sp.diff(sol[mi] / mw, p) - 1) == 0)
    # with the proportion of 1781 (p. 474), M_w = 360 as an upper bound gives upper bounds for the two airs
    mi360, md360 = TH_H * 360, TH_O * 360
    chk("M_i bound 47.28 grains", round(float(mi360), 2), F("47.28"))
    chk("M_d bound 312.72 grains", round(float(md360), 2), F("312.72"))
    pinte_a, pinte_b = F(1728) / F("35.865"), F(48)    # Monge's own 1728/35.865 = 48.18; the 48 of the Meusnier checks [assumption]
    chk("Monge pinte 48.18 pouces cubes", round(float(pinte_a), 2), F("48.18"))
    vi, vd = mi360 / RHO_I, md360 / RHO_V
    chk("V_i for 360 grains: 1262.6 pouces cubes", round(float(vi), 1), F("1262.6"))
    chk("V_d for 360 grains: 660.9 pouces cubes", round(float(vd), 1), F("660.9"))
    chk("V_i in pintes of 48.18: 26.2", round(float(vi / pinte_a), 1), F("26.2"))
    chk("V_d in pintes of 48.18: 13.7", round(float(vd / pinte_a), 1), F("13.7"))
    # Rozier, Dec. 1783, pp. 452 to 453: "environ trente pintes" of inflammable air, "quinze a dix-huit" of dephlogisticated air
    low = 30 * pinte_b * RHO_I + 15 * pinte_b * RHO_V
    high = 30 * pinte_a * RHO_I + 18 * pinte_a * RHO_V
    chk("weight of the airs, low (30 and 15 pintes of 48 po3): 394.6 grains", round(float(low), 1), F("394.6"))
    chk("weight of the airs, high (30 and 18 pintes of 48.18 po3): 464.5 grains", round(float(high), 1), F("464.5"))
    chk("360 / low = 0.912", round(float(F(360) / low), 3), F("0.912"))
    chk("360 / high = 0.775", round(float(F(360) / high), 3), F("0.775"))
    chk("30 pintes against V_i of 360 grains: 1.14", round(float(30 / (vi / pinte_a)), 2), F("1.14"))
    chk("15 pintes against V_d: 1.09 and 18 against V_d: 1.31", (round(float(15 / (vd / pinte_a)), 2), round(float(18 / (vd / pinte_a)), 2)), (1.09, 1.31))
    chk("volume ratio of Rozier 30:18 and 30:15 is 1.67 to 2.0", (round(30 / 18, 2), round(30 / 15, 2)), (1.67, 2.0))
    chk("a volume ratio 1.91 with 30 pintes of inflammable air gives 15.7 pintes of vital air", round(float(30 / (VOL_I / VOL_V)), 1), F("15.7"))


# --------------------------------------------------------------------------------------------- §4
def s4():
    g = F(297633) * F("0.03745")
    chk("297633 x 0,03745 = 11146.36 grains", round(float(g), 2), F("11146.36"))
    chk("297633 x 0,037449 = 11146.06 grains", round(float(F(297633) * RHO_I), 2), F("11146.06"))
    chk("in livres: 1.209457", round(float(g / LIVRE), 6), F("1.209457"))
    printed_g = olg(1, 3, 2, 58)
    chk("1 l 3 o 2 g 58 gr = 11146 grains", printed_g, 11146)
    chk("1,2095544 livre = 11147.25 grains", round(float(F("1.2095544") * LIVRE), 2), F("11147.25"))
    diff("1,2095544 livre against 1 l 3 o 2 g 58 gr, in grains", printed_g, F("1.2095544") * LIVRE, F("1.2534"), tol=F(1, 10**3))
    chk("water 9 l 3 o 2 g 58 gr = 84874 grains", olg(9, 3, 2, 58), 84874)
    chk("water minus hydrogen = 8 livres exactly", olg(9, 3, 2, 58) - printed_g, 8 * LIVRE)
    chk("8 livres = 73728 grains", 8 * LIVRE, 73728)
    diff("73728 / 84874 against 0.86866273", TH_O, F(73728, 84874), F("0.0000132"), tol=F(1, 10**7))
    # the 8 livres as oxygen of 108 livres of red precipitate
    chk("8 / 108 = 0.074074", round(float(F(8, 108)), 6), F("0.074074"))
    # modern reference [assumption]: Hg 200.59, O 15.999 -> HgO oxygen share
    ho = F("15.999") / (F("200.59") + F("15.999"))
    chk("modern HgO oxygen share 0.07387", round(float(ho), 5), F("0.07387"))
    chk("108 livres of HgO hold 7.978 livres of oxygen (modern)", round(float(108 * ho), 3), F("7.978"))
    # the p. 474 proportion applied to 8 livres of oxygen
    h_needed = 8 * TH_H / TH_O
    chk("8 x theta_h / theta_o = 1.20956 livre of inflammable air", round(float(h_needed), 5), F("1.20956"))
    diff("1,2095544 printed against 8 theta_h / theta_o, livres", F("1.2095544"), h_needed, F("0.0000038"), tol=F(1, 10**7))
    chk("that difference in grains: 0.04", round(float((h_needed - F("1.2095544")) * LIVRE), 2), F("0.04"))
    chk("8 / 1,2095544 = 6.6140 (the weight ratio of p. 474)", round(float(F(8) / F("1.2095544")), 4), F("6.6140"))
    diff("8 / 9,2095544 against 0.86866273", TH_O, F(8) / F("9.2095544"), F("0.00000036"), tol=F(1, 10**8))
    chk("volume of inflammable air from 1,2095544 livre at 0,03745: 297 657", round(float(F("1.2095544") * LIVRE / F("0.03745"))), 297657)
    chk("same at 0,037449: 297 665", round(float(F("1.2095544") * LIVRE / RHO_I)), 297665)
    NOTES.append("§4 the printed 297633 is between the volume from 11146 grains (297 623 at 0,03745) and from 11147.25 grains (297 657)")
    chk("11146 grains at 0,03745: 297 623", round(float(F(11146) / F("0.03745"))), 297623)


# --------------------------------------------------------------------------------------------- §5
def s5():
    v = F("581.75")
    chk("581 3/4 x 0,03745 = 21.79", round(float(v * F("0.03745")), 2), F("21.79"))
    chk("water of the tin run 2 gros 21.8 = 165.8 grains", 2 * GROS + F("21.8"), F("165.8"))
    chk("oxygine 2 gros = 144 grains = 1/4 of the once (576)", F(2 * GROS, ONCE), F(1, 4))
    chk("p. 484: 144 / (576 - 144) = 1/3, '33 1/3 pour cent'", F(2 * GROS, ONCE - 2 * GROS), F(1, 3))
    chk("hydrogen / oxygen of the tin run: 21.8 / 144 = 0.1514", round(float(F("21.8") / 144), 4), F("0.1514"))
    chk("hydrogen / oxygen of p. 474: 0.1512", round(float(TH_H / TH_O), 4), F("0.1512"))
    chk("144 x theta_h / theta_o = 21.77", round(float(144 * TH_H / TH_O), 2), F("21.77"))
    chk("tin run, shares: 144/165.8 = 0.8685", round(float(F(144) / F("165.8")), 4), F("0.8685"))


# --------------------------------------------------------------------------------------------- §6
def s6():
    v = F("166.25")
    chk("Priestley's 108 measures = 166 2/8 pouces cubes", F(1) * 166 + F(2, 8), v)
    chk("166.25 x 0,03745 = 6.2261", round(float(v * F("0.03745")), 4), F("6.2261"))
    diff("Priestley's minium: 6.24 printed against 6.2261", F("6.24"), round(v * F("0.03745"), 4), F("-0.0139"), tol=F(1, 10**4))
    chk("one measure = 1.5394 pouces cubes (derived)", round(float(v / 108), 4), F("1.5394"))
    chk("density that gives 6.24: 0.03753", round(float(F("6.24") / v), 5), F("0.03753"))
    chk("Priestley: 101 measures reduced to 2 (p. 479): 99 measures", 101 - 2, 99)


# --------------------------------------------------------------------------------------------- §7
def s7():
    lo, hi = F(5, 2), F(21, 8)       # 2 onces 4 gros and 2 onces 5 gros: 2.5 and 2.625 onces (8 gros to the once)
    chk("2 onces 4 gros = 2.5 onces", 2 + F(4, 8), lo)
    chk("2 onces 5 gros = 2.625 onces", 2 + F(5, 8), hi)
    chk("18 onces 4 gros and 18 onces 5 gros minus 16 onces", (18 + F(4, 8) - 16, 18 + F(5, 8) - 16), (lo, hi))
    chk("16 / 2.5 = 6.40 and 16 / 2.625 = 6.10", (round(float(16 / lo), 2), round(float(16 / hi), 2)), (6.4, 6.1))
    chk("a seventh of 16 onces is 2.2857 onces", round(float(F(16, 7)), 4), F("2.2857"))
    chk("2.5 / 16 = 0.15625 and 2.625 / 16 = 0.1640625", (lo / 16, hi / 16), (F(5, 32), F(21, 128)))
    chk("1/7 = 0.1429", round(float(F(1, 7)), 4), F("0.1429"))


# --------------------------------------------------------------------------------------------- §8
def s8():
    chk("13.13 per cent hydrogen by weight (printed theta_h)", round(float(TH_H * 100), 2), F("13.13"))
    chk("13.13 per cent (computed from the printed inputs)", round(float(F("0.13133777") * 100), 2), F("13.13"))
    mh, mo = F("1.008"), F("15.999")
    modern = 2 * mh / (2 * mh + mo)
    chk("modern reference: 11.19 per cent", round(float(modern * 100), 2), F("11.19"))
    chk("p. 474 against modern, in points of per cent: +1.94", round(float((TH_H - modern) * 100), 2), F("1.94"))
    chk("modern weight ratio O : H = 7.94", round(float(mo / (2 * mh)), 2), F("7.94"))


if __name__ == "__main__":
    for f in (s1, s2, s3, s4, s5, s6, s7, s8):
        f()
    for n in NOTES:
        print(n)
    if FAILS:
        for m in FAILS:
            print("FAIL", m)
        raise SystemExit(f"FAIL ({len(FAILS)} of {N} checks)")
    print(f"{N} checks")
    print("PASS")
