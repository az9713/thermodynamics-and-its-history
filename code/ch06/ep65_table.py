"""code/ch06/ep65_table.py -- episode 6.5, Cavendish, Phil. Trans. 74 (read 15 Jan. 1784), pp. 119 to 153.
Standalone. Every number printed in ch06/ep65.md comes from here. Sections (named in the md comments):
  §A dates, weekdays, ages       §B the table of p. 127: the identity 1 + q - d = r (exact, and with SymPy)
  §C the note-book quotients      §D the table of p. 127 against Cavendish's own table of 1783 (p. 131)
  §E the statement of p. 128, the ratios, the standard
  §F the 135 grains: three readings of the printed quantity, the weights of the airs, the sensitivity
  §G the modern end check          §H the acid (p. 139)
Run: python -X utf8 -I code/ch06/ep65_table.py   (prints values, then PASS)
"""
import datetime as dt
from fractions import Fraction as F
import sympy as sp

OUT = []


def say(s):
    OUT.append(s)
    print(s)


def r(x, n):
    return round(float(x), n)


# ---------------------------------------------------------------- §A dates, weekdays, ages
def days(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def ymd(a, b):
    import calendar
    y, m, d = b[0] - a[0], b[1] - a[1], b[2] - a[2]
    if d < 0:
        mb2 = b[1] - 1 or 12
        yb2 = b[0] if b[1] != 1 else b[0] - 1
        d += calendar.monthrange(yb2, mb2)[1]
        m -= 1
    if m < 0:
        m += 12
        y -= 1
    return (y, m, d)


def sec_a():
    assert wd(1784, 1, 15) == "Thursday"
    assert wd(1785, 2, 22) == "Tuesday"
    assert wd(1784, 4, 22) == "Thursday" and wd(1784, 4, 29) == "Thursday" and wd(1784, 5, 6) == "Thursday"
    assert ymd((1731, 10, 10), (1784, 1, 15)) == (52, 3, 5)          # Cavendish on 15 Jan. 1784
    assert days((1783, 6, 24), (1784, 1, 15)) == 205
    assert days((1784, 1, 15), (1784, 4, 29)) == 105
    assert days((1784, 1, 15), (1785, 2, 22)) == 404
    assert days((1784, 1, 15), (1784, 4, 22)) == 98                   # to the reading of the letter to Priestley
    assert days((1784, 1, 15), (1784, 5, 6)) == 112                   # to the reading of the postscript
    assert days((1785, 3, 10), (1785, 6, 2)) == 84
    assert wd(1785, 3, 10) == "Thursday"
    assert [y for y in range(1781, 1787) if wd(y, 3, 10) == "Thursday"] == [1785]
    assert days((1783, 1, 15), (1784, 1, 15)) == 365                  # "January 15, 1783" of the private copies
    say("§A 15 Jan. 1784 Thursday; Cavendish 52 y 3 m 5 d; 205 days after 24 June 1783; 105, 98, 112 days before the readings of "
        "29 Apr., 22 Apr., 6 May 1784; 404 days to 22 Feb. 1785 (Tuesday); 10 Mar. 1785 Thursday only in 1785 of 1781 to 1786")


# ---------------------------------------------------------------- §B the identity
ROWS = [  # q, delta, r, test (first method), standard -- p. 127, read on the page image
    ("1.241", "0.686", "1.555", "0.055", "0"),
    ("1.055", "0.642", "1.413", "0.063", "0"),
    ("0.706", "0.647", "1.059", "0.066", "0"),
    ("0.423", "0.612", "0.811", "0.097", "0.03"),
    ("0.331", "0.476", "0.855", "0.339", "0.27"),
    ("0.206", "0.294", "0.912", "0.048", "0.58"),   # the print has ,048; the note-book (Cavendish agent's reading) .648
]


def sec_b():
    q, d, rr = sp.symbols("q delta r")
    # the common air is 1 (first column); the remaining air is 1 + q - delta  (the model: the diminution is a loss of volume)
    assert sp.simplify((1 + q - d) - rr - (1 + q - d - rr)) == 0
    for i, (qq, dd, r_, t, s) in enumerate(ROWS, 1):
        got = 1 + F(qq) - F(dd)
        assert got == F(r_), (i, got)
        say(f"§B row {i}: 1 + {qq} - {dd} = {got} (printed {r_})")


# ---------------------------------------------------------------- §C the note-book quotients (MS p. 119)
def sec_c():
    assert r(F(13680, 11025), 3) == 1.241
    assert r(F(7564, 11025), 3) == 0.686
    assert r(F(4220, 20485), 3) == 0.206
    assert r(F(6014, 20485), 3) == 0.294
    say("§C MS p. 119: 13680/11025 = %.4f, 7564/11025 = %.4f, 4220/20485 = %.4f, 6014/20485 = %.4f"
        % (13680 / 11025, 7564 / 11025, 4220 / 20485, 6014 / 20485))
    # half of the last printed unit (method d) is .0005; the quotients differ from the printed cells by less than that
    for num, den, printed in ((13680, 11025, "1.241"), (7564, 11025, "0.686"), (4220, 20485, "0.206"), (6014, 20485, "0.294")):
        assert abs(F(num, den) - F(printed)) <= F(5, 10000)


# ---------------------------------------------------------------- §D table of p. 127 against the table of 1783 (p. 131)
# Cavendish 1783, p. 131, read on the page image: standard -> test by first method
T83 = [(F("0"), F("0.07")), (F("0.25"), F("0.32")), (F("0.5"), F("0.57")), (F("0.75"), F("0.81"))]


def interp(s):
    for (s0, t0), (s1, t1) in zip(T83, T83[1:]):
        if s0 <= s <= s1:
            return t0 + (t1 - t0) * (s - s0) / (s1 - s0)
    raise ValueError(s)


def sec_d():
    out = []
    for i, (qq, dd, r_, t, s) in enumerate(ROWS, 1):
        tt = interp(F(s))
        out.append((i, float(tt), t))
        say(f"§D row {i}: standard {s} -> test by first method (1783 table, linear between points) {float(tt):.4f}; printed {t}")
    # rows 4 and 5 agree with the table of 1783 to .003 and .001
    assert abs(interp(F("0.03")) - F("0.097")) == F("0.003")
    assert abs(interp(F("0.27")) - F("0.339")) == F("0.001")
    # row 6: standard .58 needs a test of .6468; .648 is .0012 above it, ,048 is .5988 below it
    t6 = interp(F("0.58"))
    assert r(t6, 4) == 0.6468
    assert r(F("0.648") - t6, 4) == 0.0012
    assert r(t6 - F("0.048"), 4) == 0.5988
    # rows 1 to 3: standard 0 -> .07; printed .055, .063, .066 are .015, .007, .004 below
    for t in ("0.055", "0.063", "0.066"):
        assert F("0.07") - F(t) <= F("0.015")
    # the slope of the table of 1783 between standard 0 and .75 in the first method
    say("§D row 6: needs .6468; .648 - .6468 = .0012; .6468 - .048 = .5988")


# ---------------------------------------------------------------- §E statement of p. 128, ratios, standard
def sec_e():
    q4, d4 = F("0.423"), F("0.612")
    assert F("0.811") - F(4, 5) == F("0.011")
    say("§E row 4 remaining .811, four-fifths .8: difference %s" % (F("0.811") - F(4, 5)))
    r1 = q4 / F(5, 24)                       # .423 : 1/4.8
    r2 = q4 / (d4 - q4)                      # .423 : (.612 - .423)
    assert r(r1, 2) == 2.03 and r(r2, 3) == 2.238
    assert d4 - q4 == F("0.189") and F(1, 5) - (d4 - q4) == F("0.011")
    say("§E .423 : (1/4.8 = %.4f) = %.4f; .423 : .189 = %.4f; .189 against 1/5: difference %s" % (5 / 24, r1, r2, F(1, 5) - (d4 - q4)))
    assert r(F(5, 12), 4) == 0.4167                                  # 1/2.4
    assert r(F(423, 1000) - F(5, 12), 4) == 0.0063
    assert 5 * F(29, 30) == F(145, 30) and r(5 * F(29, 30), 4) == 4.8333
    assert r(5 * F(29, 30) - F("4.8"), 4) == 0.0333
    say("§E 423/1000 against 5/12: %.4f; 5 x 29/30 = %.4f against 4.8: +%.4f" % (423 / 1000 - 5 / 12, 5 * 29 / 30, 5 * 29 / 30 - 4.8))
    # p. 141 (image): 'reduced it to less than 1/30th of its original bulk', standard of this air 4,8, 'very nearly 5'
    assert r(F("4.8") * F(30, 29), 4) == 4.9655
    assert r(F(16, 17), 4) == 0.9412 and r(F(1, 17), 4) == 0.0588           # 'at least 16/17ths of the whole was turned into water'
    # p. 128 and p. 129 (image): inflammable air burnt with about 2 1/2 times that quantity of common air: 1 : 2.5 = .4 per measure of common air
    assert F(1) / F(5, 2) == F(2, 5)
    assert F("0.423") - F(2, 5) == F("0.023")
    say("§E p. 141: 4.8 x 30/29 = %.4f; 16/17 = %.4f; 1/17 = %.4f. p. 128: 1 : 2.5 = %.1f against .423 of the fourth row: difference %s"
        % (4.8 * 30 / 29, 16 / 17, 1 / 17, 0.4, F("0.423") - F(2, 5)))


# ---------------------------------------------------------------- §F the 135 grains
# Monge, Mem. 1783 pp. 80 to 81 (chapter 6.4): weight of a volume of dephlogisticated air against common air
RD_MONGE = (F(4 * 72 + 13) / (12 + F(27, 48))) / (F(3 * 72) + F("56.5")) * (12 + F(38, 48))
GAMMA = F(135)
VI = {"A": F(500000), "B": F(744000) * F(2, 5), "C": F(500000) * F(2, 7)}          # grain measures of inflammable air
VC = {"A": F(500000) * F(5, 2), "B": F(744000), "C": F(500000) * F(5, 7)}          # grain measures of common air


def weights(name, N=F(8410), da=F(800), dv=F(1)):
    mi = VI[name] / N
    md = (VC[name] / 5) / da * dv           # dephlogisticated part of the common air, one-fifth (p. 128), d_v/d_a times its volume in grains
    return mi, md, mi + md, GAMMA / (mi + md)


def sec_f():
    assert r(RD_MONGE, 4) == 1.1247
    # the print of p. 128: 500000 grain measures of inflammable air burnt with about 2 1/2 times that quantity of common air
    assert VI["A"] == 500000 and VC["A"] == 1250000 and VC["A"] / VI["A"] == F(5, 2)
    # B: 744000 grain measures of common air (MS p. 126 '3720 cyl. inc or 744000 gra. meas'), with 2/5 of that of inflammable air
    assert VC["B"] == 744000 and VI["B"] == F(297600) and VI["B"] / VC["B"] == F(2, 5)
    # C: 500000 as the whole mixture, inflammable : common = 2 : 5
    assert VI["C"] + VC["C"] == 500000 and VI["C"] / VC["C"] == F(2, 5)
    want = {"A": (59.45, 312.5, 371.95, 0.363), "B": (35.39, 186.0, 221.39, 0.610), "C": (16.99, 89.29, 106.27, 1.270)}
    for k, (a, b, c, d) in want.items():
        mi, md, s, ra = weights(k)
        assert (r(mi, 2), r(md, 2), r(s, 2), r(ra, 3)) == (a, b, c, d), (k, mi, md, s, ra)
        say(f"§F reading {k}: V_i {float(VI[k]):.0f}, V_c {float(VC[k]):.1f}; M_i {float(mi):.2f}, M_d {float(md):.2f}, sum {float(s):.2f} grains; 135/sum = {float(ra):.3f}")
    # factor between the extremes
    assert r(weights("A")[2] / weights("C")[2], 2) == 3.50
    # sensitivity: three readings, d_a in {800, 850}, d_v in {1, RD_MONGE}
    vals = [weights(k, da=da, dv=dv)[3] for k in "ABC" for da in (F(800), F(850)) for dv in (F(1), RD_MONGE)]
    assert (r(min(vals), 3), r(max(vals), 3)) == (0.329, 1.336)
    cases = {(k, int(da), r(dv, 4)): weights(k, da=da, dv=dv) for k in "ABC" for da in (F(800), F(850)) for dv in (F(1), RD_MONGE)}
    kmin = min(cases, key=lambda c: cases[c][3])
    kmax = max(cases, key=lambda c: cases[c][3])
    assert kmin == ("A", 800, 1.1247) and kmax == ("C", 850, 1.0)
    say("§F the 12 cases (reading, d_a, d_v): sum of the airs and 135/sum")
    for c, v in cases.items():
        say(f"§F   {c}: M_i + M_d = {float(v[2]):.2f} grains, 135/sum = {float(v[3]):.3f}")
    say(f"§F minimum at {kmin}, maximum at {kmax}")
    assert r(weights("A", da=F(850), dv=RD_MONGE)[2], 2) == 390.26
    say("§F over 3 readings x 2 d_a x 2 d_v: ratio from %.3f to %.3f; reading A at d_a 850, d_v 1.1247: sum 390.26" % (min(vals), max(vals)))
    # N: the six values of chapter 5 run 8300 to 9030 (ends only here)
    for N, a, c in ((F(8300), 0.362, 1.268), (F(9030), 0.367, 1.284)):
        assert (r(weights("A", N=N)[3], 3), r(weights("C", N=N)[3], 3)) == (a, c)
    say("§F N = 8300: A 0.362, C 1.268; N = 9030: A 0.367, C 1.284")
    # the spread inside one reading, over N and d_a, against the spread between readings
    inside = [weights("A", N=N, da=da)[3] for N in (F(8300), F(9030)) for da in (F(800), F(850))]
    say("§F reading A alone over N and d_a: %.3f to %.3f (factor %.2f); between readings A and C at the centre: factor %.2f"
        % (min(inside), max(inside), max(inside) / min(inside), weights("C")[3] / weights("A")[3]))
    # the three readings agree on the proportion inflammable : common = 2 : 5 and differ in which number counts which air
    assert VI["A"] / VC["A"] == VI["B"] / VC["B"] == VI["C"] / VC["C"] == F(2, 5)
    # MS p. 126 (the Cavendish agent's reading): 3720 cubic inches = 744000 grain measures, i.e. 200 grain measures to the cubic inch.
    # A cubic inch of water holds 252.458 troy grains at 62 F (modern reference, [assumption]), so 3720 cubic inches would be 939144 grain measures.
    assert F(744000, 3720) == 200
    assert r(3720 * F("252.458"), 0) == 939144
    say("§F MS p. 126: 744000/3720 = 200 grain measures to the cubic inch; with 252.458 (reference) 3720 cubic inches = %.0f" % (3720 * 252.458))
    # Cavendish's own footnote of p. 145 (OCR): dephlogisticated air 800 times lighter than water, so 1/800 grain per grain measure at d_v/d_a = 1
    assert F(1, 800) == F("0.00125")
    # the weight of the common air by the one-fifth: V_c/5 grain measures; hydrogen mass of water by modern masses (reference only)


# ---------------------------------------------------------------- §G modern end check (reference only)
def sec_g():
    H, O = F("1.008"), F("15.999")
    ratio = (2 * H + O) / (2 * H)
    assert r(ratio, 3) == 8.936
    assert r(GAMMA / ratio, 2) == 15.11
    assert r(GAMMA - GAMMA / ratio, 2) == 119.89
    say("§G modern: water/hydrogen = %.3f; 135 grains of water hold %.2f grains of hydrogen and %.2f of oxygen by mass (H 1.008, O 15.999)"
        % (ratio, GAMMA / ratio, GAMMA - GAMMA / ratio))
    # the inflammable air of each reading against the 15.11 grains of hydrogen (reference only; N = 8410 is the 1766 value)
    assert r(weights("C")[0], 2) == 16.99 and r(weights("C")[0] - GAMMA / ratio, 2) == 1.88
    q = [r(weights(k)[0] / (GAMMA / ratio), 2) for k in "ABC"]
    assert q == [3.94, 2.34, 1.12], q
    say("§G M_i / 15.11: A %.2f, B %.2f, C %.2f" % tuple(q))


# ---------------------------------------------------------------- §H the acid
def sec_h():
    assert r(F(119, 37), 3) == 3.216 and r(F(119, 37) - 3, 3) == 0.216
    assert r(F(119, 37), 1) == 3.2
    # method (d) on whole grains: +-.5 on each number
    lo, hi = F(2 * 119 - 1, 2) / F(2 * 37 + 1, 2), F(2 * 119 + 1, 2) / F(2 * 37 - 1, 2)
    assert (r(lo, 3), r(hi, 3)) == (3.16, 3.274) and r(lo - 3, 2) == 0.16
    # inside reading A over d_a and d_v (N = 8410): 0.329 to 0.382
    a_vals = [weights("A", da=da, dv=dv)[3] for da in (F(800), F(850)) for dv in (F(1), RD_MONGE)]
    assert (r(min(a_vals), 3), r(max(a_vals), 3)) == (0.329, 0.382) and r(max(a_vals) / min(a_vals), 2) == 1.16
    say("§H ratio bounds %.3f to %.3f; reading A over d_a, d_v: factor %.2f" % (lo, hi, max(a_vals) / min(a_vals)))
    say("§H 119/37 = %.3f, difference from 3: %.3f" % (119 / 37, 119 / 37 - 3))


def main():
    for f in (sec_a, sec_b, sec_c, sec_d, sec_e, sec_f, sec_g, sec_h):
        f()
    print("PASS")


if __name__ == "__main__":
    main()
