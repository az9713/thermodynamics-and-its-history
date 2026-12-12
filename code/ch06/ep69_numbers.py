"""code/ch06/ep69_numbers.py  --  chapter 6, episode 6.9 (Paris, 1788 to March 1789; the Traite).
Standalone: inline data, exact Fractions. Every number printed in ch06/ep69.md comes from a section of this file.
Data are the printed numbers of the Traite elementaire de chimie (Paris: Cuchet, 1789), tome 1 pp. 100, 101, 143 to 149,
tome 2 Tables II, VII, VIII, as read on the page images (pp. 100, 101, 147, 149 read by the writer of 6.9; pp. 144 and 148 read
by the writer of the frame and checked on the image by the writer of 6.9).
Run:  python -X utf8 -I code/ch06/ep69_numbers.py     (prints the number of checks, then PASS)
"""
import datetime as dt
import calendar
from fractions import Fraction as F

N = 0
FAILS = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    if isinstance(got, (tuple, str)):
        ok = got == want
    else:
        g = F(repr(got)) if isinstance(got, float) else F(got)
        w = F(repr(want)) if isinstance(want, float) else F(want)
        ok = abs(g - w) <= F(tol)
    if not ok:
        FAILS.append(f"{label}: got {got!r}, want {want!r}")


GR_O, GR_G = 576, 72                      # Table II of the Traite: 576 grains to the once, 72 to the gros
GR_L = 16 * GR_O                          # 9216: [assumption] of the book (16 onces to the livre)


def liv(l=0, o=0, g=0, gr=0):
    return F(l) * GR_L + F(o) * GR_O + F(g) * GR_G + F(str(gr))


def show(x):
    x = F(x)
    s = "-" if x < 0 else ""
    x = abs(x)
    l = int(x // GR_L); r = x - l * GR_L
    o = int(r // GR_O); r -= o * GR_O
    g = int(r // GR_G); r -= g * GR_G
    return f"{s}{l} l {o} o {g} g {float(r):.2f} gr"


# ---- §0 units (6.253) ---------------------------------------------------------------------------
chk("576 = 8 x 72", GR_O, 8 * GR_G)
chk("Table II: 0,1 livre = 1 once 4 gros 57,60 grains", F(GR_L, 10), liv(0, 1, 4, "57.60"))
chk("9216 grains to the livre", GR_L, 9216)
chk("a tenth of the livre = 921.6 grains", F(GR_L, 10), F("921.6"))
chk("70 livres = 645120 grains", 70 * GR_L, 645120)
water_po3 = F(70 * GR_L, 1728)
chk("pouce cube of water = 373.33 grains", round(float(water_po3), 2), F("373.33"))
chk("373 1/3 grains = 5 gros 13 1/3 grains", water_po3, 5 * GR_G + F(40, 3))
H, O, AIR = F("0.03539"), F("0.50694"), F("0.46005")          # Table VII, grains per pouce cube
chk("air / hydrogen gas = 13.00", round(float(AIR / H), 2), F("13.00"))
chk("water / hydrogen gas = 10549", round(float(water_po3 / H)), 10549)
chk("water / air = 811.5", round(float(water_po3 / AIR), 1), F("811.5"))

# ---- §1 the 85 : 15 (6.251, 6.252) --------------------------------------------------------------
chk("85 + 15 = 100", 85 + 15, 100)
chk("85 : 15 = 5.667 : 1", round(85 / 15, 3), F("5.667"))
chk("volume ratio hydrogen : oxygen = 2.53", round(float((F(15) / H) / (F(85) / O)), 2), F("2.53"))
chk("85:15 printed to the unit: +-0.5 in 100 (method (d))", F(1, 2), F("0.5"))
# step 6 reading of pp. 90 to 100 (page images of pp. 96 to 98 not seen by the writer of 6.9)
chk("exp.2: 100 + 13.7 = 113.7", F(100) + F("13.7"), F("113.7"))
chk("exp.2: 85.7 + 28 = 113.7", F("85.7") + 28, F("113.7"))
chk("exp.2: 72 + 13.7 = 85.7", F(72) + F("13.7"), F("85.7"))
chk("exp.2: 144 x 0,68985 = 99.34", round(float(144 * F("0.68985")), 2), F("99.34"))
chk("exp.2: 380 x 0,03539 = 13.45", round(float(380 * F("0.03539")), 2), F("13.45"))
chk("exp.3: 416 x 0,03539 = 14.72", round(float(416 * F("0.03539")), 2), F("14.72"))

# ---- §2 the fermentation table, pp. 143 to 149 (6.254 to 6.259) ---------------------------------
# in (p. 144): 400 l water, 100 l sugar, 10 l yeast paste = 7 l 3 o 6 g 44 gr water + 2 l 12 o 1 g 28 gr dry yeast
mat = {
    "water": liv(400), "sugar": liv(100), "yeast water": liv(7, 3, 6, 44), "dry yeast": liv(2, 12, 1, 28),
}
chk("yeast paste = 10 livres", mat["yeast water"] + mat["dry yeast"], liv(10))
chk("materials = 510 livres", sum(mat.values()), liv(510))
chk("510 livres = 4 700 160 grains", liv(510), 4700160)
parts_in = {   # element parts of each material: (oxygen, hydrogen, carbon, azote)
    "water": (liv(340), liv(60), 0, 0),
    "sugar": (liv(64), liv(8), liv(28), 0),
    "yeast water": (liv(6, 2, 3, "44.60"), liv(1, 1, 2, "71.40"), 0, 0),
    "dry yeast": (liv(1, 10, 2, "28.76"), liv(0, 4, 5, "9.30"), liv(0, 12, 4, 59), liv(0, 0, 5, "2.94")),
}
for k, p in parts_in.items():
    chk(f"in: parts of the {k} add to the material", sum(p), mat[k])
O_in = sum(p[0] for p in parts_in.values()); H_in = sum(p[1] for p in parts_in.values())
C_in = sum(p[2] for p in parts_in.values()); N_in = sum(p[3] for p in parts_in.values())
chk("in: oxygen 411 l 12 o 6 g 1.36 gr", O_in, liv(411, 12, 6, "1.36"))
chk("in: hydrogen 69 l 6 o 0 g 8.70 gr", H_in, liv(69, 6, 0, "8.70"))
chk("in: carbon 28 l 12 o 4 g 59 gr", C_in, liv(28, 12, 4, 59))
chk("in: azote 0 l 0 o 5 g 2.94 gr", N_in, liv(0, 0, 5, "2.94"))
chk("in: four elements add to 510 livres", O_in + H_in + C_in + N_in, liv(510))
# out (pp. 147 to 148): (compound total, [(element, amount)])
out = {
    "acide carbonique": (liv(35, 5, 4, 19), [("O", liv(25, 7, 1, 34)), ("C", liv(9, 14, 2, 57))]),
    "eau": (liv(408, 15, 5, 14), [("O", liv(347, 10, 0, 59)), ("H", liv(61, 5, 4, 27))]),
    "alkool": (liv(57, 11, 1, 58), [("O", liv(31, 6, 1, 64)), ("H", liv(5, 8, 5, 3)), ("H", liv(4, 0, 5, 0)), ("C", liv(16, 11, 5, 63))]),
    "acide acéteux": (liv(2, 8), [("H", liv(0, 2, 4, 0)), ("O", liv(1, 11, 4, 0)), ("C", liv(0, 10, 0, 0))]),
    "résidu de sucre": (liv(4, 1, 4, 3), [("H", liv(0, 5, 1, 67)), ("O", liv(2, 9, 7, 27)), ("C", liv(1, 2, 2, 53))]),
    "levure": (liv(1, 6, 0, 50), [("H", liv(0, 2, 2, 41)), ("O", liv(0, 13, 1, 14)), ("C", liv(0, 6, 2, 30)), ("N", liv(0, 0, 2, 37))]),
}
for k, (tot, ps) in out.items():
    chk(f"out: parts of the {k} add to its total", sum(a for _, a in ps), tot)
chk("out: the six totals add to 510 livres", sum(t for t, _ in out.values()), liv(510))
el = {e: sum(a for _, ps in out.values() for ee, a in ps if ee == e) for e in "OHCN"}
O_out, H_out, C_out, N_out = el["O"], el["H"], el["C"], el["N"]
chk("out: oxygen 409 l 10 o 0 g 54 gr", O_out, liv(409, 10, 0, 54))
chk("out: hydrogen 71 l 8 o 6 g 66 gr", H_out, liv(71, 8, 6, 66))
chk("out: carbon 28 l 12 o 5 g 59 gr", C_out, liv(28, 12, 5, 59))
chk("out: azote 0 l 0 o 2 g 37 gr", N_out, liv(0, 0, 2, 37))
chk("out: four elements add to 510 livres", sum(el.values()), liv(510))
# differences (6.257)
dO, dH, dC, dN = O_out - O_in, H_out - H_in, C_out - C_in, N_out - N_in
chk("oxygen out minus in = -19963.36 grains", dO, F("-19963.36"))
chk("oxygen shortfall = 2 l 2 o 5 g 19.36 gr", -dO, liv(2, 2, 5, "19.36"))
chk("hydrogen out minus in = 20073.30 grains", dH, F("20073.30"))
chk("hydrogen excess = 2 l 2 o 6 g 57.30 gr", dH, liv(2, 2, 6, "57.30"))
chk("carbon out minus in = 72 grains = 1 gros", dC, GR_G)
chk("azote out minus in = -181.94 grains", dN, F("-181.94"))
chk("azote shortfall = 5 g 2.94 gr - 2 g 37 gr", liv(0, 0, 5, "2.94") - liv(0, 0, 2, 37), F("181.94"))
chk("signed sum of the four differences = 0", dO + dH + dC + dN, 0)
chk("hydrogen excess minus oxygen shortfall = 109.94 grains", dH + dO, F("109.94"))
chk("excess of H and C = shortfall of O and N = 20145.30 grains", dH + dC, F("20145.30"))
chk("shortfall of O and N = 20145.30 grains", -dO - dN, F("20145.30"))
# the bound (6.258)
# Method (d): half of the last printed unit of each line. p. 144 prints two decimals of a grain where it prints decimals
# (half unit 0.005) and a bare "»" in the grain column elsewhere (unit 1 grain, half unit 0.5). pp. 147 to 148 print whole grains.
# Oxygen in: 340 l and 64 l (0.5 each), two lines with two decimals (0.005 each). Oxygen out: 6 lines of whole grains.
B_in = 2 * F("0.5") + 2 * F("0.005")
B_out = 6 * F("0.5")
chk("bound on each element in, 4 lines = 1.01 grains", B_in, F("1.01"))
chk("bound on each element out, 6 lines = 3.00 grains", B_out, 3)
BD = B_in + B_out
chk("bound on an element difference (10 lines) = 4.01 grains", BD, F("4.01"))
chk("oxygen shortfall / 4.01 = 4978", round(float(-dO / BD)), 4978)
chk("hydrogen excess / 4.01 = 5006", round(float(dH / BD)), 5006)
chk("the same shortfall in lines of the table: 19963.36 grains = 34.7 onces", round(float(-dO / GR_O), 1), F("34.7"))
chk("oxygen in = 3795121.36 grains", O_in, F("3795121.36"))
chk("oxygen out = 3775158 grains", O_out, 3775158)
chk("hydrogen in = 639368.70 grains", H_in, F("639368.70"))
chk("hydrogen out = 659442 grains", H_out, 659442)
chk("carbon in = 265307 grains", C_in, 265307)
chk("oxygen shortfall = 0.53 per cent of the oxygen in", round(float(-dO / O_in) * 100, 2), F("0.53"))
chk("hydrogen excess = 3.14 per cent of the hydrogen in", round(float(dH / H_in) * 100, 2), F("3.14"))
chk("azote in = 362.94 grains; azote out = 181 grains", (round(float(N_in), 2), float(N_out)), (362.94, 181.0))
B = F("0.005")
chk("oxygen shortfall = 0.42 per cent of 4 700 160 grains", round(float(-dO / liv(510)) * 100, 2), F("0.42"))
chk("hydrogen excess = 0.43 per cent of 4 700 160 grains", round(float(dH / liv(510)) * 100, 2), F("0.43"))
# water (6.259)
w_in, w_out = liv(407, 3, 6, 44), liv(408, 15, 5, 14)
chk("water in = 400 l + 7 l 3 o 6 g 44 gr", w_in, mat["water"] + mat["yeast water"])
chk("water out minus water in = 16026 grains", w_out - w_in, 16026)
chk("water out minus water in = 1 l 11 o 6 g 42 gr", w_out - w_in, liv(1, 11, 6, 42))
h_in_w = liv(60) + liv(1, 1, 2, "71.40")
chk("water in: hydrogen share = 0.1500 (the frame's 0.1498 is wrong)", round(float(h_in_w / w_in), 4), F("0.1500"))
chk("water in: hydrogen share is 15 per cent to within 1e-6", h_in_w / w_in, F(15, 100), F(1, 10**6))
chk("water out: hydrogen share = 0.1500", round(float(liv(61, 5, 4, 27) / w_out), 4), F("0.1500"))
chk("water in: hydrogen 61 l 1 o 2 g 71.40 gr", h_in_w, liv(61, 1, 2, "71.40"))
chk("water in: oxygen 346 l 2 o 3 g 44.60 gr", liv(340) + liv(6, 2, 3, "44.60"), liv(346, 2, 3, "44.60"))
chk("water in = hydrogen + oxygen", liv(61, 1, 2, "71.40") + liv(346, 2, 3, "44.60"), w_in)
# the sugar of p. 149 (6.260)
sug = liv(100) - liv(4, 1, 4, 3)
chk("sugar acted on = 95 l 14 o 3 g 69 gr", sug, liv(95, 14, 3, 69))
chk("64 per cent of it, less 61 l 6 o 0 g = 44.16 grains", round(float(sug * F(64, 100) - liv(61, 6, 0, 0)), 2), F("44.16"))
chk("printed 45 minus computed 44.16 = 0.84 grain", round(float(F(45) - (sug * F(64, 100) - liv(61, 6, 0, 0))), 2), F("0.84"))
chk("p. 149 prints whole grains: half unit 0.5; 0.84 is 1.68 times it", round(float(F("0.84") / F("0.5")), 2), F("1.68"))
parts149 = liv(61, 6, 0, 45) + liv(7, 10, 6, 6) + liv(26, 13, 5, 19)
chk("parts as printed add to 95 l 14 o 3 g 70 gr: 1 grain more than 69", parts149 - sug, 1)
chk("bound on the sum of 3 printed parts and on the total, 4 numbers = 2.0 grains; 1 grain is within it", 4 * F("0.5"), 2)
chk("hydrogen of p. 149: printed 6 grains against computed 5.52 = 0.48, within 0.5", round(float(F(6) - F("5.52")), 2), F("0.48"))
chk("hydrogen 8 per cent of the sugar acted on, less 7 l 10 o 6 g = 5.52 grains (printed 6)", round(float(sug * F(8, 100) - liv(7, 10, 6, 0)), 2), F("5.52"))
chk("carbon 28 per cent of the sugar acted on, less 26 l 13 o 5 g = 19.32 grains", round(float(sug * F(28, 100) - liv(26, 13, 5, 0)), 2), F("19.32"))
chk("sugar: 64 + 8 + 28 = 100 per cent", 64 + 8 + 28, 100)
# alcohol, p. 101 (6.261)
chk("16 onces of alkool: 17 onces of water = 1.0625", F(17, 16), F("1.0625"))
chk("18 onces of water = 1.125", F(18, 16), F("1.125"))

# ---- §3 the four hydrogens (6.263) --------------------------------------------------------------
chk("Mem. 1781 p. 474: 0.13133727 = 13.13 per cent", round(float(F("0.13133727")) * 100, 2), F("13.13"))
chk("Traite p. 100: 15 of 100 = 15 per cent", F(15, 100) * 100, 15)
# Monge (Mem. 1783): 19.8 per cent from the weights of the airs
vi, vd = 145 + F(91, 144), 74 + F(9, 16)
pin_i = (39 + F(1, 64)) / (12 + F(41, 48))
pin_d = (4 * 72 + 13) / (12 + F(27, 48))
Wi, Wd = vi * pin_i, vd * pin_d
chk("Monge: share of the inflammable air = 19.8 per cent", round(float(Wi / (Wi + Wd)) * 100, 1), F("19.8"))
chk("Monge: volume ratio inflammable : dephlogisticated = 1.95", round(float(vi / vd), 2), F("1.95"))
chk("Monge's hydrogen gas 108.86 against 0,03539 x 1728 = 61.15: ratio 1.78", round(float(F("108.86") / (H * 1728)), 2), F("1.78"))
chk("Meusnier 1/6 = 16.7 per cent", round(float(F(100, 6)), 1), F("16.7"))
chk("Meusnier 1/7 = 14.3 per cent", round(float(F(100, 7)), 1), F("14.3"))
chk("modern reference 11.19 per cent", round(float(2 * F("1.008") / (2 * F("1.008") + F("15.999"))) * 100, 2), F("11.19"))
chk("19.8 / 11.19 = 1.77", round(19.8 / 11.19, 2), F("1.77"))
chk("15 minus 13.13 = 1.87 points", F(15) - F("13.13"), F("1.87"))
chk("19.8 minus 15 = 4.8 points", F("19.8") - 15, F("4.8"))
chk("'un deux-centieme' of 100 parts = 0.5 part", F(100, 200), F("0.5"))

# ---- §4 dates, ages, intervals (6.268; join 6.8 to 6.9; hand-on) ---------------------------------
def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def ymd(a, b):
    y, m, d = b[0] - a[0], b[1] - a[1], b[2] - a[2]
    if d < 0:
        mb = b[1] - 1 or 12
        yb = b[0] if b[1] != 1 else b[0] - 1
        d += calendar.monthrange(yb, mb)[1]
        m -= 1
    if m < 0:
        m += 12; y -= 1
    return (y, m, d)


for (y, m, d), want in [((1785, 8, 6), "Saturday"), ((1785, 10, 21), "Friday"), ((1785, 11, 24), "Thursday"),
                        ((1788, 3, 20), "Thursday"), ((1788, 10, 26), "Sunday"), ((1788, 10, 27), "Monday"),
                        ((1788, 11, 7), "Friday"), ((1783, 6, 18), "Wednesday")]:
    chk(f"weekday {y}-{m}-{d}", wd(y, m, d), want)
chk("Lavoisier at 26 Oct. 1788", ymd((1743, 8, 26), (1788, 10, 26)), (45, 2, 0))
chk("Lavoisier at 1 Mar. 1789", ymd((1743, 8, 26), (1789, 3, 1)), (45, 6, 3))
chk("Berthollet at 6 Aug. 1785", ymd((1748, 12, 9), (1785, 8, 6)), (36, 7, 28))
chk("Watt at 21 Oct. 1785", ymd((1736, 1, 19), (1785, 10, 21)), (49, 9, 2))
chk("21 Oct. 1785 to 24 Nov. 1785 = 34 days", days((1785, 10, 21), (1785, 11, 24)), 34)
chk("6 Aug. 1785 to 26 Oct. 1788 = 1177 days", days((1785, 8, 6), (1788, 10, 26)), 1177)
chk("24 Nov. 1785 to 26 Oct. 1788 = 1067 days", days((1785, 11, 24), (1788, 10, 26)), 1067)
chk("26 Oct. 1788 to 1 Mar. 1789 = 126 days", days((1788, 10, 26), (1789, 3, 1)), 126)
chk("pages 101 to 149 = 48 pages", 149 - 101, 48)

if __name__ == "__main__":
    for f in FAILS:
        print("FAIL", f)
    print(f"checks: {N}")
    assert not FAILS, f"{len(FAILS)} checks failed"
    print("PASS")
