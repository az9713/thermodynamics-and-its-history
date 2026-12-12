"""code/ch06/ep64_numbers.py  --  episode 6.4, Mezieres, June to Oct. 1783 (Monge, Mem. Acad. 1783, pp. 78 to 88).
Standalone: inline data, no scratch files, no import from other scripts of the folder.
Every number of ch06/ep64.md that is not a printed number of a source comes from this file;
the section is named in the comment of the text, e.g. <!-- code: code/ch06/ep64_numbers.py §3 -->.
Sections: §1 dates and ages; §2 the weighed volumes and the weight of a pinte of each air (p. 81);
§3 the run, the barometer correction, the liquor, the shortfall (pp. 83 to 85); §4 the comparisons with the
Traite (Table VII, VIII) and with the memoir of 1781; §5 what the shortfall would mean (temperature, the
extracted air); §6 the uncertainty bounds.
Run:  python -X utf8 -I code/ch06/ep64_numbers.py      (prints the number of checks, then PASS)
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


def diff(label, printed, computed, size, tol=F(1, 1000)):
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


ONCE, GROS = 576, 72
LIVRE = 16 * ONCE


def og(o, g, gr):
    return ONCE * F(o) + GROS * F(g) + F(str(gr))


# the printed data of Monge (pp. 80, 81, 83, 84, 85); weights in grains of the poids de marc
VOL = {"dephlog": 12 + F(27, 48), "atm": 12 + F(38, 48), "inflam": 12 + F(41, 48)}          # pintes, p. 81
WT = {"dephlog": og(0, 4, 13), "atm": og(0, 3, "56.5"), "inflam": og(0, 0, 0) + 39 + F(1, 64)}  # grains, p. 81
PIED = F("35.865")                                      # pintes to the pied cube of water, p. 81
V_I, V_D = 145 + F(91, 144), 74 + F(9, 16)              # pintes consumed, p. 83
W_RAIN = LIVRE + og(14, 7, 44)                          # 1 l 14 o 7 g 44 gr, p. 80
P0, P1 = 27 * 12 + 5, 26 * 12 + 11                      # lignes: pressure of the weighings, mean pressure of the run, p. 84


def pinte():
    return {k: WT[k] / VOL[k] for k in VOL}


def s1():
    chk("age of Monge at 24 Jun 1783", ymd((1746, 5, 9), (1783, 6, 24)), (37, 1, 15))
    chk("age of Monge at death 28 Jul 1818", ymd((1746, 5, 9), (1818, 7, 28)), (72, 2, 19))
    chk("24 Jun 1783 plus two months: 24 Aug 1783 is 61 days later", days((1783, 6, 24), (1783, 8, 24)), 61)
    chk("Monge's footnote: June to July 1783 repeated in October: 24 Jun to 1 Oct 1783", days((1783, 6, 24), (1783, 10, 1)), 99)
    chk("24 Jun to 31 Jul 1783: 37 days, below the 61 days of Blagden's lower bound", days((1783, 6, 24), (1783, 7, 31)), 37)
    chk("24 Jun 1783 to 15 Jan 1784", days((1783, 6, 24), (1784, 1, 15)), 205)
    chk("12 lignes to the pouce: 27 pouces 5 lignes = 329 lignes, 26 pouces 11 lignes = 323", (P0, P1), (329, 323))


def s2():
    p = pinte()
    chk("weights: dephlogisticated 4 gros 13 grains = 301", WT["dephlog"], 301)
    chk("weights: common air 3 gros 56 1/2 = 272.5", WT["atm"], F("272.5"))
    chk("weights: inflammable air 39 1/64 grains", WT["inflam"], F(39) + F(1, 64))
    chk("pinte of dephlogisticated air = 23 193/201 (23.9602)", round(float(p["dephlog"]), 4), round(float(23 + F(193, 201)), 4))
    chk("pinte of common air = 21 93/307 (21.3029)", round(float(p["atm"]), 4), round(float(21 + F(93, 307)), 4))
    chk("pinte of inflammable air = 3 87/2468 (3.0353)", round(float(p["inflam"]), 4), round(float(3 + F(87, 2468)), 4))
    chk("volume 12 27/48 = 12.5625; 12 38/48 = 12.7917; 12 41/48 = 12.8542", tuple(round(float(VOL[k]), 4) for k in ("dephlog", "atm", "inflam")), (12.5625, 12.7917, 12.8542))
    chk("pinte of rain water 1 l 14 o 7 g 44 gr = 17828 grains", W_RAIN, 17828)
    chk("pied cube of rain water 69 l 6 o 0 g 39 gr = 639399 grains", 69 * LIVRE + og(6, 0, 39), 639399)
    chk("639399 / 35.865 = 17827.9", round(float(F(639399) / PIED), 1), F("17827.9"))
    chk("Monge's pinte = 1728 / 35.865 = 48.18 pouces cubes", round(float(F(1728) / PIED), 2), F("48.18"))
    chk("Traite: 70 livres to the pied cube: 373.33 grains per pouce cube", round(float(F(70 * LIVRE, 1728)), 2), F("373.33"))
    chk("17828 grains = 47.75 pouces cubes of the Traite's water", round(float(F(17828) / F(70 * LIVRE, 1728)), 2), F("47.75"))
    chk("ratio of the two volumes 47.75 / 48.18 = 0.991", round(float(F(17828) / F(70 * LIVRE, 1728) / (F(1728) / PIED)), 3), F("0.991"))
    # SymPy: the weight per pinte is W/V, and the weight of V' pintes is V' W/V
    W, V, V2 = sp.symbols("W V V2", positive=True)
    truth("sympy: (W/V) * V2 = W V2 / V", sp.simplify((W / V) * V2 - W * V2 / V) == 0)


def s3():
    p = pinte()
    wi, wd_ = V_I * p["inflam"], V_D * p["dephlog"]
    chk("V_i/V_d = 145.6319/74.5625 = 1.95", round(float(V_I / V_D), 2), F("1.95"))
    chk("145 91/144 = 145.6319, 74 9/16 = 74.5625", (round(float(V_I), 4), round(float(V_D), 4)), (145.6319, 74.5625))
    chk("inflammable air burnt 0 o 6 g 10.03 = 442.03", round(float(wi), 2), F("442.03"))
    chk("dephlogisticated air burnt 3 o 0 g 58.53 = 1786.53", round(float(wd_), 2), F("1786.53"))
    chk("printed total 3 o 6 g 68.56 = 2228.56", og(3, 6, "68.56"), F("2228.56"))
    chk("442.03 + 1786.53 = 2228.56", F("442.03") + F("1786.53"), F("2228.56"))
    chk("computed total (unrounded) 2228.56", round(float(wi + wd_), 2), F("2228.56"))
    cb = F(P1, P0)
    chk("c_b = 323/329", cb, F(323, 329))
    corr = (wi + wd_) * cb
    chk("computed corrected total 2187.92 = 3 o 6 g 27.92", (round(float(corr), 2), round(float(corr - og(3, 6, 0)), 2)), (2187.92, 27.92))
    chk("printed corrected total 3 o 6 g 27.56 = 2187.56", og(3, 6, "27.56"), F("2187.56"))
    diff("p. 84 corrected total: printed 2187.56, computed", F("2187.56"), corr, F("0.3594"), tol=F(1, 1000))
    bnd = F("0.005") + F("0.01") * cb   # printed total (0.005) and the two printed gas weights, each 0.005, times 323/329
    chk("bound on the difference 0.0148 grain", round(float(bnd), 4), 0.0148)
    chk("the difference 0.36 is 24 times that bound", round(float((corr - F("2187.56")) / bnd)), 24)
    liq, rest = og(3, 2, "45.1"), og(0, 2, "27.91")
    chk("liquor 3 o 2 g 45.1 = 1917.1", liq, F("1917.1"))
    chk("extracted air 0 o 2 g 27.91 = 171.91", rest, F("171.91"))
    chk("liquor + air = 3 o 5 g 1.01 = 2089.01", (liq + rest, og(3, 5, "1.01")), (F("2089.01"), F("2089.01")))
    short = F("2187.56") - F("2089.01")
    chk("shortfall 98.55 grains = 1 gros 26.55", (short, og(0, 1, "26.55")), (F("98.55"), F("98.55")))
    chk("98.55 / 2187.56 = 4.51 per cent", round(float(short / F("2187.56") * 100), 2), F("4.51"))
    chk("98.55 / 0.005 = 19710", round(float(short / F("0.005"))), 19710)
    chk("98.55 grains = 5.234 g at 53.115 mg", round(float(short * F("53.115") / 1000), 3), F("5.234"))
    chk("hydrogen share of the weights: 442.03/2228.56 = 19.8 per cent", round(float(F("442.03") / F("2228.56") * 100), 1), F("19.8"))
    chk("oxygen : hydrogen by weight 1786.53/442.03 = 4.04", round(float(F("1786.53") / F("442.03")), 2), F("4.04"))
    chk("liquor / corrected gases = 87.6 per cent", round(float(liq / F("2187.56") * 100), 1), F("87.6"))
    chk("(liquor + air) / corrected gases = 95.5 per cent", round(float(F("2089.01") / F("2187.56") * 100), 1), F("95.5"))
    chk("p. 1781: hydrogen share 13.13 per cent; Monge's 19.8 is 6.7 points higher", round(float(F("442.03") / F("2228.56") * 100 - F("13.13")), 1), F("6.7"))
    # SymPy: balance and correction
    Wi, Wd, c, Pl, Pa = sp.symbols("W_i W_d c P_l P_a", positive=True)
    D = c * (Wi + Wd) - (Pl + Pa)
    truth("sympy: D = 0 iff P_l + P_a = c (W_i + W_d)", sp.simplify(D.subs(Pl, c * (Wi + Wd) - Pa)) == 0)
    sp_c = sp.Rational(323, 329)
    truth("sympy: c_b < 1", sp_c < 1)
    h = Wi / (Wi + Wd)
    truth("sympy: the share h is unchanged by the common factor c", sp.simplify((c * Wi) / (c * Wi + c * Wd) - h) == 0)


def s4():
    p = pinte()
    pied = {k: p[k] * PIED for k in p}
    chk("pied cube of inflammable air 108.86 (printed 0 o 1 g 36.86)", (round(float(pied["inflam"]), 2), og(0, 1, "36.86")), (108.86, F("108.86")))
    chk("Traite: 0,03539 x 1728 = 61.15 per pied cube", round(float(F("0.03539") * 1728), 2), F("61.15"))
    chk("108.86 / 61.15 = 1.78", round(float(F("108.86") / (F("0.03539") * 1728)), 2), F("1.78"))
    chk("air / inflammable by Monge 7.02", round(float(p["atm"] / p["inflam"]), 2), F("7.02"))
    chk("air / inflammable by the Traite 13.00", round(float(F("0.46005") / F("0.03539")), 2), F("13.00"))
    chk("dephlogisticated / air by Monge 1.1247", round(float(p["dephlog"] / p["atm"]), 4), F("1.1247"))
    chk("oxygen / air by the Traite 1.1019", round(float(F("0.50694") / F("0.46005")), 4), F("1.1019"))
    # per pouce cube, with Monge's pinte of 48.18 po3
    pq = F(1728) / PIED
    dens = {k: p[k] / pq for k in p}
    chk("Monge per pouce cube: inflammable 0.0630, common air 0.4421, dephlogisticated 0.4973",
        tuple(round(float(dens[k]), 4) for k in ("inflam", "atm", "dephlog")), (0.0630, 0.4421, 0.4973))
    chk("Lavoisier 1781 (p. 474): 0,037449 x 1728 = 64.71 per pied cube", round(float(F("0.037449") * 1728), 2), F("64.71"))
    chk("Monge's inflammable air against 1781: 108.86/64.71 = 1.68", round(float(F("108.86") / (F("0.037449") * 1728)), 2), F("1.68"))
    chk("Monge's dephlogisticated air against 1781: 0.4973/0.47317 = 1.05", round(float(dens["dephlog"] / F("0.47317")), 2), F("1.05"))
    # conditions: Monge 27 p 5 l and 15 degrees; the Traite 28 pouces and 10 degrees (scale not named in the Traite table: Reaumur [assumption]);
    # ideal-gas density proportional to p/T, T = 273.15 + 1.25 theta [assumption]
    fac = F(329, 336) * (F("273.15") + F("1.25") * 10) / (F("273.15") + F("1.25") * 15)
    chk("conditions factor 0.9582", round(float(fac), 4), F("0.9582"))
    tr = {"atm": F("0.46005"), "dephlog": F("0.50694"), "inflam": F("0.03539")}
    rat = {k: dens[k] / (tr[k] * fac) for k in tr}
    chk("Monge over the Traite at Monge's conditions: air 1.003, dephlogisticated 1.024, inflammable 1.86",
        tuple(round(float(rat[k]), 3) for k in ("atm", "dephlog", "inflam")), (1.003, 1.024, 1.858))
    chk("without the conditions factor: air 0.961, dephlogisticated 0.981, inflammable 1.78",
        tuple(round(float(dens[k] / tr[k]), 3) for k in ("atm", "dephlog", "inflam")), (0.961, 0.981, 1.78))


def s5():
    short, corrected = F("98.55"), F("2187.56")
    # the shortfall, read as a temperature effect: ideal gas, same pressure, mass in a fixed volume proportional to 1/T [assumption]
    T0 = F("273.15") + F("1.25") * 15          # temperature of the weighings, 15 degrees Reaumur [p. 81]
    dT = T0 * short / (corrected - short)
    chk("T0 = 291.9 K", round(float(T0), 1), F("291.9"))
    chk("temperature rise that would give 98.55 grains: 13.8 K = 11.0 degrees Reaumur", (round(float(dT), 1), round(float(dT / F("1.25")), 1)), (13.8, 11.0))
    Tx, Dx, Wx = sp.symbols("T D W", positive=True)
    T0s = sp.Symbol("T0", positive=True)
    # mass at T1: W T0 / T1; shortfall D = W - W T0/T1 gives T1 = T0 W / (W - D)
    sol = sp.solve(sp.Eq(Dx, Wx - Wx * T0s / Tx), Tx)[0]
    truth("sympy: T1 = T0 W / (W - D)", sp.simplify(sol - T0s * Wx / (Wx - Dx)) == 0)
    # without the extracted air in the products
    chk("liquor alone: 2187.56 - 1917.1 = 270.46 grains", F("2187.56") - F("1917.1"), F("270.46"))
    chk("270.46 / 2187.56 = 12.36 per cent", round(float(F("270.46") / F("2187.56") * 100), 2), F("12.36"))
    chk("the extracted air is 171.91 / 2187.56 = 7.86 per cent of the corrected weight", round(float(F("171.91") / F("2187.56") * 100), 2), F("7.86"))
    # 7 pintes of extracted air against the 220.19 pintes consumed
    chk("7 pintes / (145.6319 + 74.5625) = 3.18 per cent of the volume consumed", round(float(F(7) / (V_I + V_D) * 100), 2), F("3.18"))
    chk("V_i + V_d = 220.19 pintes", round(float(V_I + V_D), 2), F("220.19"))


def s6():
    chk("printed decimals of two places: half unit 0.005 grain on each", F("0.005") * 2, F("0.01"))
    chk("bound on the corrected total from its printed decimals: 0.005", F("0.005"), F(1, 200))
    chk("bound on the shortfall from the printed decimals (corrected total 0.005, liquor 0.05 with one decimal, air 0.005): 0.06 grain",
        F("0.005") + F("0.05") + F("0.005"), F("0.06"))
    chk("shortfall 98.55 / 0.06 = 1642", round(float(F("98.55") / F("0.06"))), 1642)


if __name__ == "__main__":
    for f in (s1, s2, s3, s4, s5, s6):
        f()
    for n in NOTES:
        print(n)
    if FAILS:
        for m in FAILS:
            print("FAIL", m)
        raise SystemExit(f"FAIL ({len(FAILS)} of {N} checks)")
    print(f"{N} checks")
    print("PASS")
