"""ep204_joule.py: dates, algebra and numbers of episode 20.4 (ch20/ep204.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch20/ep204_joule.py   (SymPy 1.x and the standard library).
Section 1: weekdays and day counts.
Section 2: the hand argument of p. 112 (one particle between two faces) and its cross-check.
Section 3: the numbers of pp. 111 to 113: weight, pressure, speed, falls, the quotient.
Section 4: the abstract of 1848 (as reprinted in 1884) and the table of p. 114, with the two readings 1.5157 and 1.5057.
Section 5: the speed beside the number of Clausius (TEST), the scale, and the factor 3 of episode 20.3.
Marks: PRINTED = a number that the page image shows; RECOMPUTED = computed here; TEST = a reading of the book, not printed;
modern = a value from the modern constants of physics, used only as a test."""
import datetime as dt
import math

import sympy as sp

D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
N = 0


def chk(name, cond):
    global N
    N += 1
    if not cond:
        raise SystemExit("FAIL: " + name)


def near(a, b, tol):
    return abs(float(a) - float(b)) < tol


cnt = lambda a, b: (b - a).days

# ---------------------------------------------------------------- 1. dates
joule = D(1848, 10, 3)      # "Read October 3, 1848", p. 107 (page image)
kron = D(1856, 5, 30)       # read at Berlin (section 20.5)
clausius = D(1857, 1, 5)    # Clausius's paper dated Zurich (section 20.1)
letter = D(1857, 8, 22)     # Joule's letter to the editors, Phil. Mag. 14 p. 211 (machine text)
note56a = D(1856, 10, 20)   # Joule's note, Phil. Mag. 12 p. 385 (chapter 18)
note56b = D(1856, 11, 16)   # Clausius's reply, Phil. Mag. 12 pp. 462 to 463 (chapter 18)
for name, d, w in [("joule", joule, "Tue"), ("kron", kron, "Fri"), ("clausius", clausius, "Mon"), ("letter", letter, "Sat"),
                   ("note56a", note56a, "Mon"), ("note56b", note56b, "Sun")]:
    chk("weekday of %s is %s" % (name, w), WD[d.weekday()] == w)
chk("2796 days reading to Kronig's reading", cnt(joule, kron) == 2796)
chk("3016 days reading to Clausius's paper", cnt(joule, clausius) == 3016)
chk("229 days Clausius's paper to Joule's letter", cnt(clausius, letter) == 229)
chk("3245 days reading to Joule's letter", cnt(joule, letter) == 3245)
chk("3016 + 229 = 3245", 3016 + 229 == 3245)
chk("27 days between the notes of 1856", cnt(note56a, note56b) == 27)
# the print: "published in the Society's Memoirs, November 1851" (Joule's note in the Phil. Mag. of 1857, machine text): a month only
chk("reading to November 1851: 1124 to 1153 days", (cnt(joule, D(1851, 11, 1)), cnt(joule, D(1851, 11, 30))) == (1124, 1153))
chk("3 Oct. 1848 to 3 Oct. 1851 is 1095 days (no leap day inside)", cnt(joule, D(1851, 10, 3)) == 1095)
# Clausius's English print is in the number of August 1857 (running foot "No. 91. Aug. 1857"): a month only
chk("5 Jan. 1857 to 1 Aug. 1857 is 208 days and to 31 Aug. 1857 is 238", (cnt(clausius, D(1857, 8, 1)), cnt(clausius, D(1857, 8, 31))) == (208, 238))
chk("Joule's letter is 21 days after 1 Aug. and 9 days before 31 Aug.", (cnt(D(1857, 8, 1), letter), cnt(letter, D(1857, 8, 31))) == (21, 9))
# Joule's reprint is in the number of September 1857 (running foot "No. 92. Sept. 1857")
chk("letter to the number of September: 10 to 39 days", (cnt(letter, D(1857, 9, 1)), cnt(letter, D(1857, 9, 30))) == (10, 39))
chk("by hand: 3 Oct. 1848 to 5 Jan. 1857 is 8 years 94 days: 8 x 365 + 2 leap days (1852, 1856) + 94", 8 * 365 + 2 + 94 == 3016)
chk("by hand: 94 = 28 + 30 + 31 + 5 (Oct. to 31 Oct. is 28, Nov. 30, Dec. 31, 5 Jan.)", 28 + 30 + 31 + 5 == 94)
chk("by hand: 3 Oct. 1848 to 3 Oct. 1855 is 7 x 365 + 1 = 2556 days (one leap day, 29 Feb. 1852)", cnt(joule, D(1855, 10, 3)) == 2556 == 7 * 365 + 1)
chk("by hand: 3 Oct. 1855 to 30 May 1856 is 28 + 30 + 31 + 31 + 29 + 31 + 30 + 30 = 240 days", cnt(D(1855, 10, 3), kron) == 240 == 28 + 30 + 31 + 31 + 29 + 31 + 30 + 30)
chk("by hand: 2556 + 240 = 2796", 2556 + 240 == 2796)
chk("by hand: 3 Oct. 1848 to 3 Oct. 1856 is 8 x 365 + 2 = 2922 days and 3 Oct. 1856 to 5 Jan. 1857 is 94", cnt(joule, D(1856, 10, 3)) == 2922 == 8 * 365 + 2 and cnt(D(1856, 10, 3), clausius) == 94)
chk("weekday of 3 Oct. 1851 is Friday", WD[D(1851, 10, 3).weekday()] == "Fri")
chk("3 Oct. 1848 to 5 Mar. 1846 reading of Waterston: 943 days and from 11 Dec. 1845 1027", (joule - D(1846, 3, 5)).days == 943 and (joule - D(1845, 12, 11)).days == 1027)
chk("1 Aug. 1848 to 3 Oct. 1848 is 63 days and 31 Aug. 1848 to 3 Oct. 1848 is 33 days", (cnt(D(1848, 8, 1), joule), cnt(D(1848, 8, 31), joule)) == (63, 33))

# ---------------------------------------------------------------- 2. the hand argument of p. 112
gj = 32 + 1 / 6                  # "32 1/6" feet per second per second, as printed
m, v, g, L, W, P = sp.symbols("m v g L W P", positive=True)
# one particle of mass m between two opposite faces of a cube of edge L, speed v, perfectly elastic faces:
# a face is struck every 2L/v seconds, each impact gives the momentum 2 m v: force m v^2/L; in weight units divide by g
force = 2 * m * v / (2 * L / v)
chk("force of one particle on one face is m v^2/L", sp.simplify(force - m * v ** 2 / L) == 0)
# p. 112: at the speed 32 1/6 ft/s in a cube of edge 1 ft the pressure is m x 32 1/6 (in the weight units of the print)
w_wt = (m * v ** 2 / L / g).subs({v: gj, L: 1, g: gj})
chk("at v = 32 1/6 ft/s, L = 1 ft the weight on a face is m x 32 1/6", sp.simplify(w_wt - m * gj) == 0)
# three particles of weight W/3, one along each axis: each face is held by the one particle that moves along its axis
P_cube = (m * v ** 2 / L / g).subs(m, W / 3)
chk("three particles: v^2 = 3 g L P/W", sp.simplify(sp.solve(sp.Eq(P, P_cube), v ** 2)[0] - 3 * g * L * P / W) == 0)
# the claim 'into whatever number of particles': n particles of weight W/n, n/3 along each axis, same speed v
n_ = sp.symbols("n", positive=True)
P_n = (n_ / 3) * (m * v ** 2 / L / g).subs(m, W / n_)
chk("n particles: the pressure does not depend on n", sp.simplify(P_n - P_cube) == 0)

# ---------------------------------------------------------------- 3. pp. 111 to 113
w_h = 36.927            # grains in one cubic foot of hydrogen at 60 F and 30 inches (p. 111)
pr = 14831712           # grains on each square side (p. 111)
chk("14.714 lb x 144 x 7000 = 14,831,712 grains (the pressure of the abstract in grains on a square foot)", near(14.714 * 144 * 7000, pr, 1e-6))
chk("a square foot is 144 square inches and a pound is 7000 grains", 12 * 12 == 144)
part = w_h / 3
chk("36.927/3 = 12.309", near(part, 12.309, 5e-4))
chk("12.309 x 32 1/6 = 395.9395, printed 395.938", near(12.309 * gj, 395.9395, 5e-4) and near(395.938, 12.309 * gj, 2e-3))
v_print = math.sqrt(pr / 395.938) * gj
v_prod = math.sqrt(pr / (12.309 * gj)) * gj
chk("v = sqrt(14,831,712/395.938) x 32 1/6 = 6225.70", near(v_print, 6225.70, 0.005))
chk("with the exact product 6225.69", near(v_prod, 6225.69, 0.005))
chk("the integer part 6225 is printed; the quotient rounds to 6226", int(v_prod) == 6225 and round(v_prod) == 6226)
v_direct = math.sqrt(3 * gj * pr / w_h)
chk("v = sqrt(3 g P/W) gives the same speed as the printed route", near(v_direct, v_prod, 0.01))
chk("the printed 6225 is 0.69 below the recomputed value; the abstract's 6225.54 is 0.15 below it", near(v_direct - 6225, 0.69, 0.005) and near(v_direct - 6225.54, 0.15, 0.005))
chk("519 and 491 as printed: 60 F is 28 degrees above freezing and 491 + 28 = 519", 491 + (60 - 32) == 519)
chk("6225 sqrt(491/519) = 6054.75, printed 6055", near(6225 * math.sqrt(491 / 519), 6054.75, 0.005))
fall1 = 6225 ** 2 / (2 * gj)
v61 = 6225 * math.sqrt(520 / 519)
fall2 = v61 ** 2 / (2 * gj)
chk("fall at 6225: 602,341.3 (printed 602,342)", near(fall1, 602341.3, 0.05) and round(fall1) == 602341)
chk("6225 sqrt(520/519) = 6230.99 (printed 6230.93)", near(v61, 6230.99, 0.005))
chk("fall at 6230.99: 603,501.9 (printed 603,502)", near(fall2, 603501.9, 0.05) and round(fall2) == 603502)
fall_p = 6230.93 ** 2 / (2 * gj)
chk("fall at the printed 6230.93 would be 603,489.5, not the printed 603,502: the printed fall agrees with the unrounded 6230.994", near(fall_p, 603489.5, 0.1) and abs(fall_p - 603502) > 10)
chk("the fall at the rounded 6230.99 is 603,501.1 (a unit under the printed 603,502, which comes from 6230.994)", near(6230.99 ** 2 / (2 * gj), 603501.1, 0.1))
chk("603,502 - 602,342 = 1160", 603502 - 602342 == 1160)
chk("1160/770 = 1.5065 (printed 1.506)", near(1160 / 770, 1.50649, 5e-5))
chk("unrounded difference 1160.6; 1160.6/770 = 1.5072", near(fall2 - fall1, 1160.6, 0.05) and near((fall2 - fall1) / 770, 1.5072, 5e-5))
chk("the difference is the fall over 519: 602,341.3/519 = 1160.6", near(fall1 / 519, 1160.58, 0.01))

# ---------------------------------------------------------------- 4. the abstract and the table
chk("781.45/519 = 1.5057 (the abstract prints 1.5157)", near(781.45 / 519, 1.50568, 5e-5))
chk("1.5157 - 1.5057 = 0.0100, 0.66 per cent", near(1.5157 - 1.5057, 0.01, 1e-9) and near(0.01 / 1.5057 * 100, 0.664, 0.001))
chk("the abstract's fall at 6225.54 ft/s is 602,445.8 ft (Layer 2 of 20.190 and (20.189))", near(6225.54 ** 2 / (2 * gj), 602445.8, 0.1))
chk("Layer 2 of 20.190: the fall for one degree is F/519 = 602,341.3/519 = 1160.6; /770 = 1.5072; the two printed rounded falls give 1160", near(fall1 / 519, 1160.58, 0.01) and near(fall1 / 519 / 770, 1.5072, 5e-5) and 603502 - 602342 == 1160 and near(fall1 / 519 - 1160, 0.58, 0.01))
chk("F is linear in T: fall at 520 minus fall at 519 equals F(519)/519", near(fall2 - fall1, fall1 / 519, 1e-6) or near((6225 ** 2 * 520 / 519 - 6225 ** 2) / (2 * gj), fall1 / 519, 1e-6))
e_abs = 6225.54 ** 2 / (2 * gj) / 771
chk("the abstract: 6225.54^2/(2 x 32 1/6)/771 = 781.38 against the printed 781.45 (difference 0.07)", near(e_abs, 781.38, 0.005) and near(781.45 - e_abs, 0.07, 0.005))
chk("with 770 in place of 771 the same gives 782.4; with the memoir's 6225: 781.25 for 771", near(6225.54 ** 2 / (2 * gj) / 770, 782.4, 0.05) and near(6225 ** 2 / (2 * gj) / 771, 781.25, 0.005))
chk("the four printed equivalents: 782, 771, 770, 772; 771 is within 1/200 of 772 (0.13 per cent)", near((772 - 771) / 772 * 100, 0.13, 0.005) and 1 / 200 > (772 - 771) / 772)
chk("memoir 1.506 against abstract 1.5157: difference 0.0097, 0.64 per cent", near(1.5157 - 1.506, 0.0097, 1e-9) and near(0.0097 / 1.506 * 100, 0.644, 0.001))
chk("abstract oxygen 1.5157/16 = 0.09473", near(1.5157 / 16, 0.09473, 5e-6))
rows = {"aqueous vapour": (0.1684, 9), "nitrogen": (0.1074, 14), "oxygen": (0.0947, 16), "carbonic acid": (0.0685, 22)}
chk("abstract rows: 1.5157/9 = 0.1684 and 1.5157/16 = 0.0947 hold; 1.5157/14 = 0.1083 (printed 0.1074) and 1.5157/22 = 0.0689 (printed 0.0685) do not",
    near(1.5157 / 9, 0.1684, 5e-5) and near(1.5157 / 16, 0.0947, 5e-5) and near(1.5157 / 14, 0.1083, 5e-5) and near(1.5157 / 22, 0.0689, 5e-5))
chk("1.5057/9 = 0.1673, 1.5057/14 = 0.1076, 1.5057/16 = 0.0941, 1.5057/22 = 0.0684", near(1.5057 / 9, 0.1673, 5e-5) and near(1.5057 / 14, 0.1076, 1e-4) and near(1.5057 / 16, 0.0941, 5e-5) and near(1.5057 / 22, 0.0684, 5e-5))
chk("1.5157 over the printed 0.1684 is 9.00 and over the printed 0.09473 is 16.00", near(1.5157 / 0.1684, 9.00, 0.005) and near(1.5157 / 0.09473, 16.00, 0.005))
chk("nitrogen: 1.5157/0.1074 = 14.11 and 1.5057/0.1074 = 14.02", near(1.5157 / 0.1074, 14.11, 0.005) and near(1.5057 / 0.1074, 14.02, 0.005))
chk("carbonic acid: 1.5157/0.0685 = 22.13 and 1.5057/0.0685 = 21.98", near(1.5157 / 0.0685, 22.13, 0.005) and near(1.5057 / 0.0685, 21.98, 0.005))
chk("with 1.5057: oxygen 0.0941 and aqueous vapour 0.1673 (the printed 0.0947 and 0.1684 do not agree)", near(1.5057 / 16, 0.0941, 5e-5) and near(1.5057 / 9, 0.1673, 5e-5))
chk("abstract: 2.3520/1.5157 = 1.552 and memoir 2.352/1.506 = 1.562", near(2.3520 / 1.5157, 1.552, 5e-4) and near(2.352 / 1.506, 1.5618, 5e-4))
# the table of p. 114
chk("p. 114: 1.506/16 = 0.0941 (printed 0.094)", near(1.506 / 16, 0.0941, 5e-5))
chk("p. 114: 1.506/14 = 0.1076 (printed 0.107)", near(1.506 / 14, 0.1076, 5e-5))
chk("p. 114: 1.506/22 = 0.0685 (printed 0.068 for 'Carbonic oxide')", near(1.506 / 22, 0.0685, 5e-5))
chk("the three printed values are the quotients cut at the third decimal", [int(q * 1000) / 1000 for q in (1.506 / 16, 1.506 / 14, 1.506 / 22)] == [0.094, 0.107, 0.068])
chk("the value for gravity 14 would be 0.107 (cut) and for 22 is 0.068: the third row has the number of gravity 22", near(1.506 / 14, 0.1076, 5e-5) and near(1.506 / 22, 0.0685, 5e-5))
chk("memoir against abstract, the same row: 0.158 is 0.1579 rounded and 0.068 is 0.0685 cut at the third decimal", round(0.1579, 3) == 0.158 and int(0.0685 * 1000) / 1000 == 0.068)
chk("the second table doubles the first: 2 x 1.506 = 3.012", near(2 * 1.506, 3.012, 1e-9))
chk("2 x 0.094 = 0.188, 2 x 0.107 = 0.214, 2 x 0.068 = 0.136", near(2 * 0.094, 0.188, 1e-9) and near(2 * 0.107, 0.214, 1e-9) and near(2 * 0.068, 0.136, 1e-9))
chk("a maximum speed sqrt(2) times the uniform speed doubles the vis viva: (sqrt 2)^2 = 2", near(math.sqrt(2) ** 2, 2, 1e-12))
chk("the experimental values are above the first table: 2.352, 0.168, 0.195, 0.158 against 1.506, 0.094, 0.107, 0.068",
    all(e > t for e, t in [(2.352, 1.506), (0.168, 0.094), (0.195, 0.107), (0.158, 0.068)]))
chk("and are 'higher than' the second table only for hydrogen? no: 2.352 < 3.012, 0.168 < 0.188, 0.195 < 0.214, 0.158 > 0.136",
    [e > t for e, t in [(2.352, 3.012), (0.168, 0.188), (0.195, 0.214), (0.158, 0.136)]] == [False, False, False, True])

# ---------------------------------------------------------------- 5. beside Clausius, the scale, the factor 3
FT = 0.3048
chk("6055 ft/s is 1845.56 m/s", near(6055 * FT, 1845.56, 0.005))
chk("1845.56/1844 = 1.0008", near(6055 * FT / 1844, 1.00085, 5e-5))
chk("6225 ft/s is 1897.38 m/s and 1897.38/1844 = 1.0289", near(6225 * FT, 1897.38, 0.005) and near(6225 * FT / 1844, 1.0289, 5e-5))
R, Mh, T0 = 8.314462618, 2.016e-3, 273.15   # [modern] gas constant, molar mass of H2 (2.016 g/mol), 0 C
v_modern = math.sqrt(3 * R * T0 / Mh)
chk("[modern] root mean square speed of H2 at 273.15 K is 1838.37 m/s", near(v_modern, 1838.37, 0.05))
chk("[modern] 6054.75 ft/s is 1845.5 m/s, 1.0039 of the modern value", near(6054.75 * FT / v_modern, 1.0039, 5e-4))
chk("Joule's 32 F is 273.15 K", near((32 - 32) * 5 / 9 + 273.15, 273.15, 1e-9))
chk("491 degrees F below freezing is 272.78 on the scale of 100; Clausius takes 273", near(491 * 5 / 9, 272.78, 0.005))
# the factor 3 of episode 20.3 with Joule's own inputs
h_unif = pr / w_h
chk("(20.188) 1160.6/771 = 1.5053", near(1160.6 / 771, 1.5053, 5e-5))
chk("Clausius prints 1844 m/s for hydrogen at 0 C (p. 377): 1844/0.3048 = 6049.9 ft/s", near(1844 / FT, 6049.9, 0.05))
chk("22 Aug. 1857 is 43 days after Friday 10 July 1857", WD[D(1857, 7, 10).weekday()] == "Fri" and cnt(D(1857, 7, 10), letter) == 43)
T60 = (60 - 32) * 5 / 9 + 273.15
v_mod60 = math.sqrt(3 * R * T60 / Mh)
chk("[modern] H2 at 60 F (288.71 K): 1889.99 m/s; 6225 ft/s is 1.0039 of it", near(T60, 288.71, 0.005) and near(v_mod60, 1889.99, 0.01) and near(6225 * FT / v_mod60, 1.0039, 5e-5))
chk("height of a uniform atmosphere of hydrogen with Joule's inputs: 14,831,712/36.927 = 401,650 ft", near(h_unif, 401650, 0.5))
chk("sqrt(3 g h) with that height is 6225.69 ft/s (the factor 3 of p. 21 of the memoir of 20.3)", near(math.sqrt(3 * gj * h_unif), 6225.69, 0.005))
chk("the factor 6 of p. 29 of that memoir would give 8804.5 ft/s", near(math.sqrt(6 * gj * h_unif), 8804.5, 0.05))
chk("14.714 against 14.722 lb on a square inch: ratio 1.00054", near(14.722 / 14.714, 1.00054, 5e-5))
chk("print: 14,831,712 grains on a square foot is 14.714 lb on a square inch", near(pr / 7000 / 144, 14.714, 1e-6))
chk("6000: 6055 and 6225 are 0.9 and 3.8 per cent above 6000... as ratios 1.0092 and 1.0375", near(6055 / 6000, 1.0092, 5e-5) and near(6225 / 6000, 1.0375, 5e-5))
print("%d checks" % N)
print("PASS")
