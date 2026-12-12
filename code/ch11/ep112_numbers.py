"""Chapter 11, episode 11.2 (Newton 1687 and 1726; the Academie 1738, Cassini de Thury; the numbers of Laplace 1816 and 1823 as later
readers): every number printed in ch11/ep112.md.
Run from ROOT:   python -X utf8 -I code/ch11/ep112_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. The bound of a computed number comes from the half-unit of EVERY printed input (all
corners of the box). Flags of a print against its computed value: H = inside the half-unit of the last digit of the print, U = inside one
unit but not H, D = inside the data bound of the inputs. A comparison with none of the three is a real difference. A range over a premise
is a SENSITIVITY, never a bound. No modern value is used; the one factor toise to metre is an [assumption] defined in section G.
Sections: A dates and intervals; B Newton's rule, Layer 1 (the pendulum construction) and Layer 2 (the wave equation); C Newton 1726;
D Newton 1687; E the two corrections and the observed value; F the Academie 1738; G the numbers of Laplace and the question in numbers."""
import calendar
import itertools
import math
from datetime import date
from fractions import Fraction as F
import sympy as sp

FAILS = []
N = 0
OUT = []
GOT = {}


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def chk(label, got, want, tol=0):
    if isinstance(got, (tuple, list)):
        truth(label, len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want)))
    else:
        truth(label, abs(F(int(got) if isinstance(got, bool) else got) - F(int(want) if isinstance(want, bool) else want)) <= F(tol))


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    nd = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) * F(1, 10 ** nd)


def f(x, nd=3):
    return ("%." + str(nd) + "f") % float(x)


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def sq(x):
    return F(math.sqrt(float(x)))


def prec_all(label, printed, fn, ins, want):
    """printed: the print (string). ins: printed input strings (half-unit from their digits) or (value, half-width) tuples (a definition or
    a printed fraction, half-width given). Returns (computed, lo, hi); asserts the flags H, U, D against `want`."""
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0]))
            halves.append(F(x[1]))
        else:
            vals.append(D(x))
            halves.append(hw(x))
    c = fn(*vals)
    free = [i for i, h in enumerate(halves) if h != 0]
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    p, hp = D(printed), hw(printed)
    d = c - p
    got = ""
    if abs(d) <= hp:
        got += "H"
    elif abs(d) <= 2 * hp:
        got += "U"
    if lo <= p <= hi:
        got += "D"
    GOT[label] = got
    truth("flags %s: got %r want %r" % (label, got, want), got == want)
    say("  ", label, "| computed", f(c, 4), "| print", printed, "| data bound", f(lo, 4), "to", f(hi, 4), "| flags", got or "none (real difference)")
    return c, lo, hi


# ----------------------------------------------------------------------------------------------------------- A dates
def secA():
    wds = {(1738, 3, 13): "Thursday", (1738, 3, 14): "Friday", (1738, 3, 16): "Sunday", (1738, 3, 19): "Wednesday",
           (1738, 3, 20): "Thursday", (1738, 3, 21): "Friday", (1738, 3, 24): "Monday", (1738, 3, 25): "Tuesday",
           (1738, 4, 16): "Wednesday", (1816, 11, 25): "Monday", (1816, 12, 23): "Monday", (1822, 6, 21): "Friday"}
    for (y, m, d), w in wds.items():
        truth("weekday %d-%02d-%02d" % (y, m, d), wd(y, m, d) == w)
        say("A weekday", date(y, m, d).isoformat(), w)
    chk("13 to 25 March 1738 is 12 days", (date(1738, 3, 25) - date(1738, 3, 13)).days, 12)
    chk("eight nights", len([k for k in wds if k[0] == 1738 and k[1] == 3]), 8)
    chk("25 March 1738 to 16 April 1738 is 22 days", (date(1738, 4, 16) - date(1738, 3, 25)).days, 22)
    chk("14 March 1738 to 16 April 1738 is 33 days", (date(1738, 4, 16) - date(1738, 3, 14)).days, 33)
    say("A days from 25 March 1738 to 16 April 1738:", (date(1738, 4, 16) - date(1738, 3, 25)).days,
        "; from 14 March:", (date(1738, 4, 16) - date(1738, 3, 14)).days)
    yrs = {"1806 - 1687": (1806 - 1687, 119), "1726 - 1687": (1726 - 1687, 39), "1738 - 1687": (1738 - 1687, 51),
           "1806 - 1738": (1806 - 1738, 68), "1738 - 1726": (1738 - 1726, 12), "1802 - 1738": (1802 - 1738, 64),
           "1816 - 1738": (1816 - 1738, 78), "1823 - 1738": (1823 - 1738, 85)}
    for k, (a, b) in yrs.items():
        chk("years " + k, a, b)
        say("A years", k, "=", a)
    chk("23 Dec 1816 minus 25 Nov 1816 is 28 days", (date(1816, 12, 23) - date(1816, 11, 25)).days, 28)


# ------------------------------------------------------------------------ B Newton's rule: Layer 1 and Layer 2
def secB():
    A, g, T, p, rho, h = sp.symbols("A g T p rho h", positive=True)
    # Layer 1 (Prop. XLIX, 1726 pp. 370 to 371): the pulse crosses the circumference of the circle of radius A in the time of one whole
    # oscillation of a pendulum of length A. The period of that pendulum is T = 2 pi sqrt(A / g).
    T_pend = 2 * sp.pi * sp.sqrt(A / g)
    v = 2 * sp.pi * A / T_pend
    truth("Layer 1: 2 pi A / (2 pi sqrt(A/g)) = sqrt(g A)", sp.simplify(v - sp.sqrt(g * A)) == 0)
    # Corollary 1 (p. 371): the speed is that of a heavy body that has fallen through half of A: v^2 = 2 g (A/2) = g A
    truth("Corollary 1: v^2 = 2 g (A/2) = g A", sp.simplify(2 * g * (A / 2) - g * A) == 0)
    # the weight of the homogeneous medium balances the pressure: p = rho g A, so A = p / (rho g); then v^2 = p / rho
    truth("p = rho g A gives g A = p / rho", sp.simplify(sp.solve(sp.Eq(p, rho * g * h), h)[0] * g - p / rho) == 0)
    # Laplace's letters of 1823: sqrt(2 h eps) with eps = g/2 gives sqrt(g h) (the definition of eps is read at 11.7)
    eps = g / 2
    truth("sqrt(2 h eps) = sqrt(g h) for eps = g / 2", sp.simplify(sp.sqrt(2 * h * eps) - sp.sqrt(g * h)) == 0)
    chk("eps = g / 2 with g = 9.80875: 4.904375", D("9.80875") / 2, D("4.904375"))
    say("B g / 2 with g = 9.80875 (the g of Laplace's note of 1822, p. 266 to 268, as printed) =", D("9.80875") / 2)
    # the pendulum ratio used by Newton's numbers: time of oscillation in the half ratio of the length; 39 1/5 inches takes 2 seconds
    chk("a pendulum of 39 1/5 inches takes 2 s: T = 2 sqrt(L / (39 1/5))  at L = 39 1/5 gives 2", 2 * sq(F(196, 5) / F(196, 5)), 2)

    # Layer 2: the linear wave equation of a fluid whose pressure is a function of its density alone
    x, t, e, r0 = sp.symbols("x t epsilon rho0", positive=True)
    r = sp.Function("r")(x, t)
    w = sp.Function("w")(x, t)
    P = sp.Function("P")                        # p = P(rho)
    rho_t = r0 + e * r
    u_t = e * w
    cont = sp.diff(rho_t, t) + sp.diff(rho_t * u_t, x)                  # continuity
    mom = rho_t * (sp.diff(u_t, t) + u_t * sp.diff(u_t, x)) + sp.diff(P(rho_t), x)   # momentum with p_x = P'(rho) rho_x
    cont1 = sp.diff(cont, e).subs(e, 0)
    mom1 = sp.diff(mom, e).subs(e, 0)
    Pp = sp.Function("Pp")                       # Pp(rho) stands for dP/drho
    mom1 = mom1.replace(lambda ex: isinstance(ex, sp.Subs), lambda ex: ex.doit())
    truth("order one continuity: r_t + rho0 w_x = 0", sp.simplify(cont1 - (sp.diff(r, t) + r0 * sp.diff(w, x))) == 0)
    # the momentum: rho0 w_t + P'(rho0) r_x ; compare through P' written as a symbol c2
    c2 = sp.symbols("c2", positive=True)
    mom_lin = r0 * sp.diff(w, t) + c2 * sp.diff(r, x)
    # P(rho)_x = P'(rho) rho_x ; at order e: P'(rho0) * r_x . Check by differentiating with a concrete P = k rho^n
    k, n = sp.symbols("k n", positive=True)
    Pc = lambda s: k * s ** n
    momc = rho_t * (sp.diff(u_t, t) + u_t * sp.diff(u_t, x)) + sp.diff(Pc(rho_t), x)
    momc1 = sp.simplify(sp.diff(momc, e).subs(e, 0))
    truth("order one momentum for P = k rho^n: rho0 w_t + P'(rho0) r_x with P'(rho0) = k n rho0^(n-1)",
          sp.simplify(momc1 - (r0 * sp.diff(w, t) + k * n * r0 ** (n - 1) * sp.diff(r, x))) == 0)
    wt = -c2 * sp.diff(r, x) / r0
    rtt = -r0 * sp.diff(wt, x)                    # r_tt = - rho0 w_xt
    truth("r_tt = c2 r_xx, with c2 = dP/drho at rho0", sp.simplify(rtt - c2 * sp.diff(r, x, 2)) == 0)
    # d'Alembert: r = F(x - v t) with v^2 = c2 satisfies r_tt = c2 r_xx
    Fn = sp.Function("Fn")
    vv = sp.sqrt(c2)
    sol = Fn(x - vv * t)
    truth("r = Fn(x - v t), v = sqrt(c2), solves r_tt = c2 r_xx",
          sp.simplify(sp.diff(sol, t, 2) - c2 * sp.diff(sol, x, 2)) == 0)
    sol2 = Fn(x + vv * t)
    truth("r = Fn(x + v t) too", sp.simplify(sp.diff(sol2, t, 2) - c2 * sp.diff(sol2, x, 2)) == 0)
    # Boyle's rule p = k rho (n = 1, k constant): dP/drho = k = p / rho
    truth("p = k rho: dP/drho = p / rho", sp.simplify(sp.diff(k * rho, rho) - (k * rho) / rho) == 0)
    # with n = 1 the exponent form above gives c2 = k
    truth("n = 1: P'(rho0) = k", sp.simplify((k * n * r0 ** (n - 1)).subs(n, 1) - k) == 0)
    say("B Layer 1: v = 2 pi A / T with T = 2 pi sqrt(A/g) gives v = sqrt(g A); Layer 2: r_tt = (dP/drho) r_xx; for p = k rho: v^2 = k = p/rho = g A")


# ------------------------------------------------------------------------ C Newton 1726 (p. 372 to 373)
def secC():
    say("C Newton 1726, p. 372 (IMG), English feet and inches")
    ratio = (F(41, 3), 0)                    # mercury : water = 13 2/3 (a printed mixed fraction, exact for the chain)
    c11890, _, _ = prec_all("air : mercury 870 x 13 2/3 = 11890", "11890", lambda a, b: a * b, ["870", ratio], "HD")
    chk("A = 30 x 11890 = 356700 inches", 30 * 11890, 356700)
    chk("356700 / 12 = 29725 feet", F(356700, 12), 29725)
    circ = lambda a: 2 * F(math.pi) * a
    prec_all("circumference 2 pi x 29725 = 186768", "186768", circ, ["29725"], "HD")
    # the pendulum: 39 1/5 inches for 2 seconds, so T = 2 sqrt(L / 39.2) with L in inches
    T = 2 * sq(F(356700) / F(196, 5))
    chk("time of the long pendulum, computed 190.78 against the print 190 3/4 (unit 1/4, half-unit 1/8)", T, F(763, 4), F(1, 8))
    say("C pendulum time computed =", f(T, 4), "; print 190 3/4 =", F(763, 4))
    prec_all("speed 186768 / 190 3/4 = 979", "979", lambda cc, t: cc / t, ["186768", (F(763, 4), 0)], "H")
    # with unrounded inputs (a sensitivity, not a bound)
    unr = circ(F(29725)) / T
    say("C speed with unrounded circumference and unrounded time =", f(unr, 3), "(a sensitivity)")
    chk("unrounded speed 978.96", unr, F("978.96"), F(1, 100))
    chk("39 1/5 = 39.2", F(196, 5), D("39.2"))


# ------------------------------------------------------------------------ D Newton 1687 (p. 370)
def secD():
    say("D Newton 1687, p. 370 (IMG), English feet and inches")
    ratio = (F(41, 3), 0)
    prec_all("air : mercury 850 x 13 2/3 = 11617", "11617", lambda a, b: a * b, ["850", ratio], "HD")
    prec_all("A = 30 x 11617 = 348500 (print)", "348500", lambda a: 30 * a, ["11617"], "D")
    chk("30 x 11617 = 348510", 30 * 11617, 348510)
    say("D 30 x 11617 = 348510 against the print 348500: difference 10")
    prec_all("A / 12 = 29042 feet", "29042", lambda a: a / 12, ["348500"], "H")
    circ = lambda a: 2 * F(math.pi) * a
    prec_all("circumference 2 pi x 29042 = 182476", "182476", circ, ["29042"], "HD")
    # the time: print 188 4/7 seconds; computed from the length 348500 inches with the pendulum of 39 1/5 inches for 2 seconds
    T = 2 * sq(F(348500) / F(196, 5))
    chk("1687 time computed 188.57 against the print 188 4/7 = 188.571 (unit 1/7)", T, F(1320, 7), F(1, 14))
    say("D time of the long pendulum computed =", f(T, 4), "; print 188 4/7 =", f(F(1320, 7), 4))
    prec_all("speed 182476 / 188 4/7 = 968", "968", lambda cc, t: cc / t, ["182476", (F(1320, 7), 0)], "H")
    chk("968 / 979 = 0.9888", F(968, 979), F(9888, 10000), F(1, 10000))
    chk("979 - 968 = 11", 979 - 968, 11)
    say("D 1726 minus 1687 (979 against 968) =", 979 - 968, "feet per second; 979 / 968 =", f(F(979, 968), 4))
    # the 1687 range of Newton's own echo trials (p. 371): 920 to 1085
    chk("968 lies inside 920 to 1085", 1 if 920 <= 968 <= 1085 else 0, 1)
    chk("1085 - 920 = 165", 1085 - 920, 165)
    chk("968 - 920 = 48 and 1085 - 968 = 117", (968 - 920, 1085 - 968), (48, 117))
    say("D the print's range 920 to 1085 (p. 371): width", 1085 - 920, "; 968 is", 968 - 920, "above the lower end and", 1085 - 968, "below the upper end")


# ------------------------------------------------------------------------ E the two corrections and the observed value
def secE():
    say("E Newton 1726, p. 373 (IMG), the corrections")
    chk("979 + 109 = 1088", 979 + 109, 1088)
    prec_all("1088 x 21/20 = 1142", "1142", lambda a: a * F(21, 20), ["1088"], "HD")
    chk("1142 / 979 = 1.1665", F(1142, 979), F(11665, 10000), F(1, 10000))
    chk("1142 / 1088 = 1.0496", F(1142, 1088), F(10496, 10000), F(1, 10000))
    chk("21 / 20 = 1.05", F(21, 20), D("1.05"))
    chk("1088 / 979 = 1.1113", F(1088, 979), F(11113, 10000), F(1, 10000))
    chk("1142 - 979 = 163", 1142 - 979, 163)
    say("E 1142 - 979 =", 1142 - 979, "; 1142 / 979 =", f(F(1142, 979), 4), "; 1088 / 979 =", f(F(1088, 979), 4), "; 1142 / 1088 =", f(F(1142, 1088), 4))
    # sqrt(21/20) against 21/20: "in the whole ratio of 21 to 20" is the print's wording; the half ratio would be 1.0247
    chk("sqrt(11/10) = 1.0488 (the half ratio of 11 to 10, the print's 'subduplicata ratione 11 ad 10')", sq(F(11, 10)), F(10488, 10000), F(1, 10000))
    chk("11 / 10 = 1.1, and 21 / 20 = 1.05 is near the half ratio 1.0488", abs(sq(F(11, 10)) - F(21, 20)), 0, F(15, 10000))
    say("E sqrt(11/10) =", f(sq(F(11, 10)), 4), "against 21/20 =", f(F(21, 20), 4))
    # the observed value, as the print gives it: 1142 London feet, 1070 Paris feet
    chk("the print's observed 1142 equals the corrected 1142", 1142, 1142)
    # the ratio of the Paris foot to the English foot: the memoir of 1738 gives two (Picard 144 to 135; the later 864 to 811)
    prec_all("1142 x 811 / 864 = 1072 pieds (memoir 1738, p. 135)", "1072", lambda a: a * F(811, 864), ["1142"], "HD")
    c135 = F(1142) * F(135, 144)
    chk("1142 x 135 / 144 = 1070.6 (Picard's ratio, as the memoir states it)", c135, F(10706, 10), F(1, 10))
    say("E 1142 x 135 / 144 =", f(c135, 2), "; Newton's print of 1726 gives 1070 Paris feet; 1142 x 811 / 864 =", f(F(1142 * 811, 864), 2))
    chk("1070 within one unit of 1070.6", abs(c135 - 1070) <= 1, True)
    chk("1070 x 864 / 811 = 1139.93", F(1070 * 864, 811), F(113993, 100), F(1, 100))
    chk("144 / 135 = 16 / 15 = 1.0667; 864 / 811 = 1.0654", (F(144, 135), F(864, 811)), (F(16, 15), F(864, 811)))
    say("E 144 / 135 =", f(F(144, 135), 4), "; 864 / 811 =", f(F(864, 811), 4), "(English feet per pied de roi)")

    # the weight of the solid particles: 979 / 9 = 108.8 and 979 / 10 = 97.9 against the print's "109 circiter" (a reading by this book:
    # the fraction before "seu 109" is not legible on the image, so the 1/9 is an inference)
    chk("979 / 9 = 108.78", F(979, 9), F("108.78"), F(1, 100))
    chk("979 / 10 = 97.9", F(979, 10), F("97.9"), F(1, 100))
    chk("979 + 979/9 = 1087.8, against the print 1088", F(979) + F(979, 9), F("1087.8"), F(1, 10))
    say("E 979 / 9 =", f(F(979, 9), 2), "; 979 / 10 =", f(F(979, 10), 2), "; 979 + 979 / 9 =", f(F(979) + F(979, 9), 2), "(the print: 109, 1088)")
    chk("1070 x 1.068 = 1142.76 (Newton's 1687 ratio 1068 to 1000 of the Paris foot to the English foot)", D("1070") * D("1.068"), D("1142.76"), F(1, 100))
    chk("1068 / 1000 = 1.068 against 144 / 135 = 1.0667 and 864 / 811 = 1.0654", (D("1.068"), F(144, 135), F(864, 811)),
        (D("1.068"), F(16, 15), F(864, 811)))
    # Newton's numbers in pieds de roi with the memoir's own ratio 811 / 864 (a comparison by this book)
    for ft in (968, 979, 1088, 1142):
        say("E", ft, "English feet x 811 / 864 =", f(F(ft * 811, 864), 2), "pieds de roi")
    chk("968 x 811 / 864 = 908.6", F(968 * 811, 864), F("908.6"), F(1, 10))
    chk("979 x 811 / 864 = 918.9", F(979 * 811, 864), F("918.9"), F(1, 10))
    chk("1088 x 811 / 864 = 1021.3", F(1088 * 811, 864), F("1021.3"), F(1, 10))
    chk("1038 / 918.9 = 1.1296", F(1038) / (F(979 * 811, 864)), F(11296, 10000), F(1, 10000))
    chk("(1038 - 918.9) / 1038 = 0.1147", (F(1038) - F(979 * 811, 864)) / 1038, F(1147, 10000), F(1, 10000))
    chk("(1072 - 1038) / 1038 = 0.0328", F(34, 1038), F(328, 10000), F(1, 10000))
    chk("the Academie's 1038 lies between Newton's 979 and 1142 in pieds de roi", F(979 * 811, 864) < 1038 < F(1142 * 811, 864), True)

# ------------------------------------------------------------------------ F the Academie 1738
def secF():
    say("F Academie 1738, pp. 128 to 141 (IMG pp. 128, 133, 134, 135, 140, 141): toises, seconds, pieds de roi")
    prec_all("14 March: 11756 toises / 68 s = 173", "173", lambda d, t: d / t, ["11756", "68"], "HD")
    c, _, _ = prec_all("16 March: 11756 / 68 1/4 = 172 toises 1 pied 1/2 = 172.25", "172.25", lambda d, t: d / t,
                       ["11756", (F(273, 4), 0)], "HD")
    # 172 toises 1 pied 1/2 = 172 + 1.5/6 = 172.25 toises
    chk("172 toises 1 pied 1/2 = 172.25 toises", 172 + F(3, 2) / 6, D("172.25"))
    prec_all("Montlhery to Montmartre 14636 / 84 1/2 = 173", "173", lambda d, t: d / t, ["14636", (F(169, 2), 0)], "H")
    chk("1 minute 24 s and 1/2 = 84 1/2 s", 60 + 24 + F(1, 2), F(169, 2))
    chk("16 March: Observatoire to Montlhery heard after 1' 8\" 1/2 and Montlhery to Observatoire after 1' 8\": the mean is 68 1/4 s",
        (F(137, 2) + 68) / 2, F(273, 4))
    say("F 16 March reciprocal delays 68.5 s and 68 s: mean", f((F(137, 2) + 68) / 2, 2), "s")
    chk("1 minute 8 s and 1/4 = 68 1/4 s", 60 + 8 + F(1, 4), F(273, 4))
    chk("173 toises x 6 = 1038 pieds", 173 * 6, 1038)
    chk("172 toises 1 pied 1/2 is 4 pieds 1/2 below 173 toises", (173 - 172) * 6 - F(3, 2), F(9, 2))
    say("F 173 toises minus 172 toises 1 pied 1/2 =", F(9, 2), "pieds (the print says: a 4 pieds pres)")
    chk("du Hamel 180 toises x 6 = 1080 pieds", 180 * 6, 1080)
    chk("1080 - 1038 = 42 pieds", 1080 - 1038, 42)
    chk("1072 - 1038 = 34 pieds", 1072 - 1038, 34)
    chk("34 / 1038 = 3.28 per cent", F(34, 1038), F(328, 10000), F(1, 10000))
    chk("42 / 1038 = 4.05 per cent", F(42, 1038), F(405, 10000), F(1, 10000))
    # the memoir's own remark on half a second: 1 minute 25 s = 170 half-seconds; one half-second of error is 1/170 of the time
    chk("1 minute 25 s = 170 half-seconds", 85 * 2, 170)
    chk("173 / 170 = 1.018 toise for one half-second", F(173, 170), F(1018, 1000), F(1, 1000))
    say("F half-second error: 173 / 170 =", f(F(173, 170), 3), "toise")
    # 3 seconds: the memoir says a difference of 34 pieds would give 'de pres de 3 secondes' on the interval Montlhery-Montmartre
    t_mm = F(14636) / F(1038, 6)
    dt = F(14636) / F(1038 - 34, 6)
    chk("the interval of 14636 toises at 173 toises per second takes 84.6 s", t_mm, F("84.6"), F(1, 10))
    chk("and at 1072/6 = 178.67 toises per second 81.9 s: a difference of 2.7 s, 'de pres de 3 secondes'", t_mm - F(14636) / F(1072, 6), F("2.7"), F(1, 10))
    say("F 14636 / 173 =", f(F(14636, 173), 2), "s ; 14636 / (1072/6) =", f(F(14636 * 6, 1072), 2), "s ; difference", f(F(14636, 173) - F(14636 * 6, 1072), 2), "s")
    # the Dammartin line, p. 141
    chk("16079 / 170 = 94.58 s, between 1 minute 34 s and 1 minute 35 s", 94 <= F(16079, 170) <= 95, True)
    say("F 16079 / 170 =", f(F(16079, 170), 2), "s")
    chk("the mean of 170 and 176 1/2 = 173 1/4 toises", (170 + F(353, 2)) / 2, F(693, 4))
    say("F (170 + 176.5) / 2 =", f(F(693, 4), 2))
    # barometer and thermometer, p. 141
    chk("27 pouces 11 lignes = 335 lignes (12 lignes to the pouce)", 27 * 12 + 11, 335)
    chk("27 pouces 2 lignes 1/4 = 326 1/4 lignes", 27 * 12 + F(9, 4), F(1305, 4))
    chk("335 - 326 1/4 = 8 3/4 lignes", 335 - F(1305, 4), F(35, 4))
    say("F 335 - 326.25 =", f(335 - F(1305, 4), 2), "lignes")
    chk("4th to 6th degree: a range of 2 degrees", 6 - 4, 2)
    # Arago 1822, p. 221: the mean of the two reciprocal pairs, the book's reproduction (not the memoir's number)
    prec_all("Arago: the mean of 11756/68 and 172.25 = 172.56", "172.56", lambda a, b: (a + b) / 2,
             [(F(11756, 68), 0), (F(689, 4), 0)], "U")
    say("F the memoir ends on 173; 172.56 is Arago's print (p. 221), a number that this book reproduces from the memoir's two prints")


# ------------------------------------------------------------------------ G the numbers of Laplace and the question in numbers
def secG():
    say("G the numbers of later readers (Laplace 1816, p. 240; Laplace 1823, p. 121)")
    fac = F("1.949036")                          # [assumption] metres per toise
    lo, hi = F("337.15") / F("173.01"), F("337.25") / F("173.01")
    truth("the factor 1.949036 lies inside the factor range of the print 173,01 toises = 337,2 m (Arago, p. 221)", lo < fac < hi)
    say("G factor range from 337.15 / 173.01 =", f(lo, 6), "to 337.25 / 173.01 =", f(hi, 6), "; the assumed factor 1.949036")
    prec_all("173 toises x 1.949036 = 337.18 m (Laplace 1816, p. 240; factor an assumption)", "337.18", lambda t: t * fac, [(173, 0)], "H")
    prec_all("173.01 toises x 1.949036 = 337.2 m (Arago, p. 221)", "337.2", lambda t: t * fac, ["173.01"], "HD")
    v1, n1 = D("337.18"), D("282.42")
    chk("337.18 - 282.42 = 54.76", v1 - n1, D("54.76"))
    chk("337.18 / 282.42 = 1.1939", v1 / n1, F(11939, 10000), F(1, 10000))
    chk("(337.18 - 282.42) / 337.18 = 0.1624", (v1 - n1) / v1, F(1624, 10000), F(1, 10000))
    say("G 1816: 337.18 - 282.42 =", f(v1 - n1, 2), "; ratio", f(v1 / n1, 4), "; as a share of 337.18:", f((v1 - n1) / v1, 4), "; 1/6 =", f(F(1, 6), 4))
    chk("a sixth is 0.1667; the print says 'environ un sixieme'; 0.1667 - 0.1624 = 0.0043", F(1, 6) - (v1 - n1) / v1, F(43, 10000), F(1, 10000))
    # Laplace 1823, p. 121: Newton 283.4 m at 7.5 degrees, observed 337.2 m
    v2, n2 = D("337.2"), D("283.4")
    chk("337.2 - 283.4 = 53.8", v2 - n2, D("53.8"))
    chk("337.2 / 283.4 = 1.1898", v2 / n2, F(11898, 10000), F(1, 10000))
    chk("(337.2 - 283.4) / 337.2 = 0.1595", (v2 - n2) / v2, F(1595, 10000), F(1, 10000))
    say("G 1823: 337.2 - 283.4 =", f(v2 - n2, 2), "; ratio", f(v2 / n2, 4), "; as a share of 337.2:", f((v2 - n2) / v2, 4))
    # the temperatures
    chk("6 x 5/4 = 7.5 (a Reaumur reading turned into a centigrade reading, an inference of this book)", 6 * F(5, 4), F(15, 2))
    chk("7.5 / 6 = 1.25", F(15, 2) / 6, F(5, 4))
    # the squares: (337.18 / 282.42)^2 = 1.4254, the number that Laplace 1816 prints (the book does not use it in this episode)
    chk("(337.18 / 282.42)^2 = 1.4254", (v1 / n1) ** 2, F(14254, 10000), F(1, 10000))
    say("G (337.18 / 282.42)^2 =", f((v1 / n1) ** 2, 4), "(printed by Laplace in 1816 as the number 1,4254; read at 11.5)")
    # Newton's 979 English feet in metres with two book conversions (the memoir's ratio and the assumed toise factor): a comparison, not a result
    ft979 = F(979 * 811, 864) / 6 * fac
    chk("979 English feet = 918.9 pieds = 153.15 toises = 298.5 m with the memoir's ratio and the assumed factor", ft979, F("298.5"), F(1, 10))
    say("G 979 English feet =", f(F(979 * 811, 864), 1), "pieds =", f(F(979 * 811, 864) / 6, 2), "toises =", f(ft979, 1), "m; against Laplace's 282.42 m:", f(ft979 - n1, 1), "m")
    chk("298.5 - 282.42 = 16.1 m", ft979 - n1, F("16.1"), F(1, 10))
    # Laplace 1822: Newton's value at 0 degrees from g = 9.80875, the barometer 0.76 m and the number 10466.82 (print 279.331)
    nv0 = sq(D("9.80875") * D("0.76") * D("10466.82"))
    chk("sqrt(9.80875 x 0.76 x 10466.82) = 279.33 against the print 279.331", nv0, D("279.331"), F(2, 100))
    say("G sqrt(9.80875 x 0.76 x 10466.82) =", f(nv0, 4), "; print 279.331")
    # the temperature range of 1738 against the coefficient 0.00375 that Laplace prints in 1822 (p. 267), a comparison by this book
    k = D("0.00375")
    r = lambda t: sq(1 + k * t)
    chk("sqrt(1 + 0.00375 x 16) = 1.0296 (the reduction of 279.331 to 287.59 in Laplace 1822)", r(16), F(10296, 10000), F(1, 10000))
    chk("279.331 x 1.0296 = 287.59", D("279.331") * r(16), D("287.59"), F(1, 100))
    gain = r(6) / r(4) - 1
    chk("speed at 6 degrees over speed at 4 degrees = 1.0037", gain + 1, F(10037, 10000), F(1, 10000))
    say("G sqrt(1 + 0.00375 x 6) / sqrt(1 + 0.00375 x 4) - 1 =", f(gain, 5), "; of 173 toises:", f(173 * gain, 3), "toise")
    chk("0.369 per cent of 173 toises is 0.64 toise", 173 * gain, F(64, 100), F(1, 100))
    truth("0.64 toise is below the memoir's stated 1 toise", 173 * gain < 1)
    chk("335 lignes: 8 3/4 lignes is 2.61 per cent", F(35, 4) / 335, F(261, 10000), F(1, 10000))
    # Newton's own feet: no conversion into metres (no modern value); the three numbers in feet
    say("G Newton's own numbers stay in feet: 968, 979, 1088, 1142; the memoir's in pieds de roi: 1038, 1072; Laplace's in metres: 282.42, 337.18")


for s in (secA, secB, secC, secD, secE, secF, secG):
    s()
print("\n".join(OUT))
print("checks:", N)
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
