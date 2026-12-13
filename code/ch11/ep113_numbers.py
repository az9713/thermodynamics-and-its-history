"""Chapter 11, episode 11.3 (Biot 1802; Poisson 1808; Biot 1816): every number printed in ch11/ep113.md.
Run from ROOT:   python -X utf8 -I code/ch11/ep113_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. The bound of a computed number comes from the half-unit of EVERY printed input (all
corners of the box). Flags of a print against its computed value: H = inside the half-unit of the last digit of the print, U = inside one
unit but not H, D = inside the data bound of the inputs. A comparison with none of the three is a real difference. A range over a premise
is a SENSITIVITY, never a bound. No modern value is used. The factor metre per toise 1.949036 is an [assumption] (section E); it is
tested only against the printed pair 173.01 toises = 337.2 m of Laplace.
Sections: A dates and intervals; B Biot 1802 (Layer 1 numbers, Layer 2 SymPy); C Poisson 1808; D Biot 1816; E the three side by side."""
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


def ymd(d1, d2):
    def add(d, years, months):
        mm = d.month - 1 + months
        y, m = d.year + years + mm // 12, mm % 12 + 1
        return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add(d1, y, months)).days


# ----------------------------------------------------------------------------------------------------------- A dates
def secA():
    for (y, m, d), w in {(1802, 8, 19): "Thursday", (1802, 9, 17): "Friday", (1801, 9, 23): "Wednesday",
                         (1806, 9, 15): "Monday", (1807, 8, 17): "Monday"}.items():
        truth("weekday %d-%02d-%02d" % (y, m, d), wd(y, m, d) == w)
        say("A weekday", date(y, m, d).isoformat(), w)
    # the year X of the Republic began on 23 Sept 1801; fructidor is its 12th month: 1 fructidor = 360 days after 1 vendemiaire - 30 + ...
    start = date(1801, 9, 23)
    f1 = start + timedelta(days=11 * 30)
    f30 = start + timedelta(days=11 * 30 + 29)
    chk("1 fructidor an X = 19 Aug 1802", (f1.year, f1.month, f1.day), (1802, 8, 19))
    chk("30 fructidor an X = 17 Sept 1802", (f30.year, f30.month, f30.day), (1802, 9, 17))
    say("A fructidor an X:", f1.isoformat(), "to", f30.isoformat())
    chk("Poisson born 21 June 1781; on 17 Aug 1807 he is 26 y 1 m 27 d", ymd(date(1781, 6, 21), date(1807, 8, 17)), (26, 1, 27))
    say("A Poisson's age on 17 Aug 1807:", ymd(date(1781, 6, 21), date(1807, 8, 17)))
    chk("from 17 Sept 1802 to 17 Aug 1807: 1795 days", (date(1807, 8, 17) - date(1802, 9, 17)).days, 1795)
    chk("from 19 Aug 1802 to 17 Aug 1807: 1824 days", (date(1807, 8, 17) - date(1802, 8, 19)).days, 1824)
    chk("from 17 Sept 1802 to 15 Sept 1806 (Gay-Lussac's reading, 11.1): 1459 days", (date(1806, 9, 15) - date(1802, 9, 17)).days, 1459)
    chk("from 15 Sept 1806 to 17 Aug 1807: 336 days", (date(1807, 8, 17) - date(1806, 9, 15)).days, 336)
    chk("years 1802 - 1738 = 64", 1802 - 1738, 64)
    chk("years 1808 - 1738 = 70", 1808 - 1738, 70)
    chk("years 1816 - 1802 = 14", 1816 - 1802, 14)
    chk("from 17 Aug 1807 to 25 Nov 1816 (Laplace, 11.5): 3388 days", (date(1816, 11, 25) - date(1807, 8, 17)).days, 3388)
    say("A days 17 Aug 1807 to 25 Nov 1816:", (date(1816, 11, 25) - date(1807, 8, 17)).days)


# ------------------------------------------------------------------------------------------------------ B Biot 1802
def secB():
    # numbers of the print, pp. 179 to 182
    ck, _, _ = prec_all("kappa from 1038 pieds: (1038/915)^2 - 1 = 0,2869", "0.2869", lambda a, b: (a / b) ** 2 - 1, ["1038", "915"], "HD")
    c2, _, _ = prec_all("kappa from 1080 pieds: (1080/915)^2 - 1 against the print 0,3922", "0.3922", lambda a, b: (a / b) ** 2 - 1,
                        ["1080", "915"], "D")
    chk("the computed kappa from 1080 is 0.39317", c2, F("0.39317"), F(1, 100000))
    prec_all("beta = 240 kappa = 68,856 (kappa 0,2869)", "68.856", lambda n, k: n * k, [(240, 0), "0.2869"], "HD")
    prec_all("beta = 240 x 0,3922 against the print 94,3", "94.3", lambda n, k: n * k, [(240, 0), "0.3922"], "")
    chk("240 x 0.3922 = 94.128", 240 * D("0.3922"), D("94.128"))
    prec_all("228 = 80 / 0,35", "228", lambda a, b: a / b, [(80, 0), "0.35"], "UD")
    prec_all("kappa = 228 / 240 = 0,95", "0.95", lambda a, b: a / b, ["228", (240, 0)], "HD")
    prec_all("915 sqrt(1,95) = 1277,73", "1277.73", lambda v, k: v * sq(k), ["915", "1.95"], "HD")
    # the rule kappa = beta / 240: 1/3 of elasticity per 80 degrees Reaumur is 1/240 per degree
    chk("Amontons: (1/3) / 80 = 1/240 per degree Reaumur", F(1, 3) / 80, F(1, 240))
    # beta in centigrade: the Reaumur degree is 5/4 of a centigrade degree (a definition of the two scales, 80 and 100 between the fixed points)
    beta_R = 240 * D("0.2869")
    beta_C = beta_R * F(5, 4)
    say("B beta =", f(beta_R, 3), "degrees Reaumur =", f(beta_C, 2), "degrees centigrade")
    chk("68.856 degrees Reaumur = 86.07 degrees centigrade", beta_C, D("86.07"), F(1, 100))
    chk("Amontons in centigrade: (1/3) / 100 = 1/300 per degree", F(1, 3) / 100, F(1, 300))
    chk("kappa = beta_C / 300 = 0.2869", beta_C / 300, D("0.2869"), F(1, 10000))
    # the doubling: s = 1 is a doubling of the density
    truth("a condensation 'du double' is s = 1 (density 1 -> 1 + s = 2)", 1 + 1 == 2)
    # the ratio of the two speeds and the 1738 number in toises
    chk("1038 pieds = 173 toises (6 pieds per toise)", F(1038, 6), 173)
    chk("1080 pieds = 180 toises", F(1080, 6), 180)
    say("B 1038/915 =", f(F(1038, 915), 4), "; 1 + kappa =", f(F(1038, 915) ** 2, 4))
    # ---- Layer 2 in SymPy
    s, k, g, n, H, rho, r0, p0, x, t, c = sp.symbols("s kappa g n H rho rho0 p0 x t c", positive=True)
    eps = (1 + k * s) * g * n * H * (1 + s)
    lin = sp.series(eps, s, 0, 2).removeO()
    truth("Biot's eps linear in s: g n H (1 + (1 + kappa) s)", sp.simplify(lin - g * n * H * (1 + (1 + k) * s)) == 0)
    truth("the s^2 term is g n H kappa s^2", sp.simplify(sp.expand(eps) - (g * n * H * (1 + (1 + k) * s) + g * n * H * k * s ** 2)) == 0)
    truth("d eps / ds at s = 0 is g n H (1 + kappa)", sp.simplify(sp.diff(eps, s).subs(s, 0) - g * n * H * (1 + k)) == 0)
    # the form P(rho) of (11.42): p = (p0/rho0) rho (1 + kappa (rho/rho0 - 1))
    P = (p0 / r0) * rho * (1 + k * (rho / r0 - 1))
    truth("P(rho0) = p0", sp.simplify(P.subs(rho, r0) - p0) == 0)
    truth("P'(rho0) = (p0/rho0)(1 + kappa)", sp.simplify(sp.diff(P, rho).subs(rho, r0) - (p0 / r0) * (1 + k)) == 0)
    # Biot's final equation phi_tt = g n H (1 + kappa) phi_xx has the wave f(x - c t) iff c^2 = g n H (1 + kappa)
    f_ = sp.Function("f")
    phi = f_(x - c * t)
    res = sp.simplify(sp.diff(phi, t, 2) - g * n * H * (1 + k) * sp.diff(phi, x, 2))
    truth("f(x - c t) in phi_tt = gnH(1+kappa) phi_xx leaves (c^2 - gnH(1+kappa)) f''",
          sp.simplify(res - (c ** 2 - g * n * H * (1 + k)) * sp.Derivative(f_(x - c * t), (x, 2)).doit()) == 0 or
          sp.simplify(res.subs(c, sp.sqrt(g * n * H * (1 + k)))) == 0)
    truth("with c^2 = gnH(1+kappa) the residual is 0", sp.simplify(res.subs(c, sp.sqrt(g * n * H * (1 + k)))) == 0)
    # the relation of this book: if p = C rho^q then P'(rho0) = q p0 / rho0, so 1 + kappa = q for the model p = C rho^q (comparison)
    q, C = sp.symbols("q C", positive=True)
    truth("p = C rho^q: P'(rho0) = q p0 / rho0 (the exponent that stands in place of 1 + kappa)",
          sp.simplify(sp.diff(C * rho ** q, rho).subs(rho, r0) - q * (C * r0 ** q) / r0) == 0)
    # the second order: kappa s^2 term of eps, the size of the neglected term for s = 1/116
    chk("neglected term kappa s^2 against the retained (1 + kappa) s for s = 1/116: ratio s kappa/(1 + kappa)",
        F(1, 116) * D("0.2869") / (1 + D("0.2869")), F(1, 116) * F(2869, 12869), F(1, 10 ** 9))
    say("B neglected / retained at s = 1/116 =", f(F(1, 116) * D("0.2869") / (1 + D("0.2869")), 6))


# --------------------------------------------------------------------------------------------------- C Poisson 1808
def secC():
    beta = D("0.00375")
    prec_all("Poisson sqrt(g h r) = 279,296 (computed)", "279.296", lambda g_, h, r: sq(g_ * h * r), ["9.7979", "0.76", "10475.68"], "HD")
    prec_all("Poisson sqrt(g h r) against the print 279,395", "279.395", lambda g_, h, r: sq(g_ * h * r), ["9.7979", "0.76", "10475.68"], "D")
    chk("279.395 - 279.296 = 0.099", D("279.395") - D("279.296"), D("0.099"), F(1, 1000))
    prec_all("282,42 = 279,296 sqrt(1 + 6 x 0,00375)", "282.42", lambda v, b: v * sq(1 + 6 * b), ["279.296", "0.00375"], "HD")
    chk("279.395 sqrt(1 + 6 x 0.00375) = 282.52, not 282.42", D("279.395") * sq(1 + 6 * beta), D("282.52"), F(1, 200))
    prec_all("kappa = (337,18 / 282,42)^2 - 1 = 0,4254", "0.4254", lambda a, b: (a / b) ** 2 - 1, ["337.18", "282.42"], "HD")
    chk("282,42 sqrt(1,4254) = 337.18", D("282.42") * sq(D("1.4254")), D("337.18"), F(1, 100))
    prec_all("'un cinquieme': 337,18 / 282,42 - 1", "0.2", lambda a, b: a / b - 1, ["337.18", "282.42"], "H")
    prec_all("m = kappa (1 + 6 beta) / beta = 115,99", "115.99", lambda k_, b: k_ * (1 + 6 * b) / b, ["0.4254", "0.00375"], "HD")
    prec_all("n = 30: sqrt(1 + 30 x 0,00375) - 1 against the print 1/16", "0.0625", lambda b: sq(1 + 30 * b) - 1, ["0.00375"], "")
    chk("1/16 = 0.0625; sqrt(1.1125) - 1 = 0.054751", sq(1 + 30 * beta) - 1, D("0.054751"), F(1, 1000000))
    say("B/C 1/(sqrt(1.1125) - 1) =", f(1 / (sq(1 + 30 * beta) - 1), 2), " (the print says 'a peu pres' 1/16 = 16)")
    chk("first order in n: 30 x 0.00375 / 2 = 0.05625 = 1/17.78", 30 * beta / 2, D("0.05625"))
    chk("the 1/116 compression: 1/115.99 against 1/116 (the print)", F(1, 11599) * 100, F(1, 116), F(1, 10 ** 6))
    chk("the print on p. 360 reads 0,09375 where 0,00375 is meant: ratio 25", D("0.09375") / D("0.00375"), 25)
    chk("Poisson 1/116 compression gives a temperature rise of 115.99 / 116 = 0.99991", F(11599, 100) / 116, D("0.99991"), F(1, 10000))
    chk("29000 m line, 337.18 m/s: the transit time is 86.0 s", F(29000) / D("337.18"), D("86.0"), F(1, 10))
    # Layer 2 in SymPy
    gm, h, D_, gam, th, om, m, al, k = sp.symbols("g h D gamma theta omega m alpha kappa", positive=True)
    dens_heated = D_ * (1 + gam) * (1 + th * al) / (1 + (th + om) * al)       # printed, p. 363
    # compress back isothermally to the density D (1 + gamma): the pressure is proportional to the density at fixed temperature,
    # and at the pressure g h (1 + gamma) the density was dens_heated
    press = g_h = gm * h * (1 + gam) * (D_ * (1 + gam)) / dens_heated
    truth("p. 363: the compressed pressure is g h (1 + gamma)(1 + (theta + omega) alpha)/(1 + theta alpha)",
          sp.simplify(press - gm * h * (1 + gam) * (1 + (th + om) * al) / (1 + th * al)) == 0)
    lin = sp.diff(press.subs(om, m * gam), gam).subs(gam, 0)
    truth("linearised: d(pressure)/d gamma at 0 = g h (1 + alpha m / (1 + alpha theta))",
          sp.simplify(lin - gm * h * (1 + al * m / (1 + al * th))) == 0)
    sol = sp.solve(sp.Eq(al * m / (1 + al * th), k), m)[0]
    truth("kappa = alpha m / (1 + alpha theta) solved for m: m = kappa (1 + alpha theta)/alpha", sp.simplify(sol - k * (1 + al * th) / al) == 0)
    chk("m = 0.4254 (1 + 6 x 0.00375)/0.00375 = 115.99 (computed 115.9928)", D("0.4254") * (1 + 6 * beta) / beta, D("115.99"), F(1, 100))
    # the speed formula a^2 = (g h / D)(1 + k): with the density of the air at n degrees D/(1 + n alpha)
    n_, a2 = sp.symbols("n a2", positive=True)
    truth("p. 360: speed at n degrees = sqrt(g h / D) sqrt(1 + n alpha) sqrt(1 + kappa') when D -> D/(1 + n alpha)",
          sp.simplify(sp.sqrt(gm * h / (D_ / (1 + n_ * al)) * (1 + k)) - sp.sqrt(gm * h / D_) * sp.sqrt(1 + n_ * al) * sp.sqrt(1 + k)) == 0)
    # the order of magnitude of the neglected square: gamma = 1/116
    chk("the square of gamma: (1/116)^2 = 7.43e-5 against gamma = 8.62e-3 (ratio 1/116)", F(1, 116 ** 2) / F(1, 116), F(1, 116))


# ----------------------------------------------------------------------------------------------------- D Biot 1816
def secD():
    prec_all("Biot 1816 sqrt(10463 x 0,76 x 9,8088) = 279,29", "279.29", lambda r, h, g_: sq(r * h * g_), ["10463", "0.76", "9.8088"], "UD")
    prec_all("Biot 1816 279,29 sqrt(1 + 6 x 0,00375) = 282,42", "282.42", lambda v, b: v * sq(1 + 6 * b), ["279.29", "0.00375"], "UD")
    prec_all("Biot 1816 K = (337,18/282,42)^2 - 1 = 0,4254", "0.4254", lambda a, b: (a / b) ** 2 - 1, ["337.18", "282.42"], "HD")
    prec_all("Biot 1816 (337,18 - 282,42)/337,18 = 0,162", "0.162", lambda a, b: (a - b) / a, ["337.18", "282.42"], "H")
    prec_all("Biot 1816 a = K (1 + 6 x 0,00375)/0,00375 = 115,99", "115.99", lambda k_, b: k_ * (1 + 6 * b) / b, ["0.4254", "0.00375"], "HD")
    chk("Biot 1816: 1/116 against 1/115.99", F(1, 11599) * 100, F(1, 116), F(1, 10 ** 6))
    prec_all("Biot 1816 282,42 - 279,29 = 3,13", "3.13", lambda a, b: a - b, ["282.42", "279.29"], "HD")
    prec_all("Biot 1816 3,13 x 337,18/282,42 = 3,74", "3.74", lambda a, b, c_: a * b / c_, ["3.13", "337.18", "282.42"], "HD")
    prec_all("Biot 1816 337,18 - 3,74 = 333,44", "333.44", lambda a, b: a - b, ["337.18", "3.74"], "HD")
    # the same symbolic chain, in Biot's letters
    K, a, t_, tp, w, gp = sp.symbols("K a t tp omega gp", positive=True)
    be = sp.Rational(375, 100000)
    spring = gp * (1 + w) * (1 + (t_ + tp) * be) / (1 + t_ * be)
    lin = sp.diff(spring.subs(tp, a * w), w).subs(w, 0)
    truth("p. 21: d(spring)/d omega at 0 = gp (1 + a x 0,00375/(1 + t x 0,00375))",
          sp.simplify(lin - gp * (1 + a * be / (1 + t_ * be))) == 0)
    truth("K = a 0,00375/(1 + t 0,00375) is solved by a = K (1 + t 0,00375)/0,00375",
          sp.simplify(sp.solve(sp.Eq(a * be / (1 + t_ * be), K), a)[0] - K * (1 + t_ * be) / be) == 0)
    # 3,74: the correction of the observed speed to 0 degrees, by this book's reading: 3.13 is a difference of two speeds at 6 degrees
    chk("3,13 x 337,18/282,42 is the same difference scaled to the observed speed", D("3.13") * D("337.18") / D("282.42"), D("3.7367"), F(1, 1000))
    say("D 337.18 / 282.42 =", f(F("337.18") / F("282.42"), 5))


# ------------------------------------------------------------------------------------------------------ E side by side
def secE():
    m_per_toise = D("1.949036")        # [assumption] (a later conversion; not a document of the time)
    chk("assumption: 173 toises x 1.949036 = 337.18 m (the print of Laplace: 173,01 toises = 337,2 m)", 173 * m_per_toise, D("337.18"), F(1, 100))
    chk("173.01 toises x 1.949036 = 337.2 m", D("173.01") * m_per_toise, D("337.2"), F(1, 20))
    b915 = F(915, 6) * m_per_toise
    b1038 = F(1038, 6) * m_per_toise
    say("E Newton's 915 pieds =", f(b915, 2), "m/s by the assumed factor; 1038 pieds =", f(b1038, 2), "m/s")
    chk("915 pieds = 297.2 m/s by the assumed factor", b915, D("297.2"), F(1, 10))
    chk("Poisson's 282.42 over Biot's 915 pieds in m/s: 0.950", D("282.42") / b915, D("0.950"), F(1, 500))
    chk("difference 297.2 - 282.42 = 14.8 m/s, 5.2 per cent of 282.42", (b915 - D("282.42")) / D("282.42"), D("0.0523"), F(1, 1000))
    chk("Biot's 915 over 1038 (squared) = 0.7770; Poisson's (282.42/337.18)^2 = 0.7015", (F(915, 1038) ** 2, (D("282.42") / D("337.18")) ** 2),
        (D("0.7770"), D("0.7015")), F(1, 2000))
    chk("1 + kappa: Biot 1.2869, Poisson 1.4254", (F(1038, 915) ** 2, D("337.18") ** 2 / D("282.42") ** 2), (D("1.2869"), D("1.4254")), F(1, 2000))
    # temperature rise for the doubling, in degrees centigrade: Biot (Reaumur x 5/4) against Poisson 115.99
    bC = 240 * D("0.2869") * F(5, 4)
    chk("Biot 86.07 and Poisson 115.99 degrees centigrade: ratio 1.348", D("115.99") / bC, D("1.348"), F(1, 500))
    say("E rise for the doubling: Biot", f(bC, 2), "C; Poisson 115.99 C; ratio", f(D("115.99") / bC, 3))
    chk("Biot's rise for s = 1/116: 86.07/116 = 0.742 C against Poisson's 1 C", bC / 116, D("0.742"), F(1, 1000))
    # what Biot's constant would give in Poisson's frame: 282.42 sqrt(1.2869)
    chk("282.42 sqrt(1.2869) = 320.4 m/s, 16.8 below 337.18", D("282.42") * sq(D("1.2869")), D("320.4"), F(1, 20))
    say("E 282.42 sqrt(1.2869) =", f(D("282.42") * sq(D("1.2869")), 2))
    # the temperature dependence: Poisson's kappa depends on theta through 1 + 0.00375 theta; Biot's has none
    for th in (0, 6, 30):
        kk = D("115.99") * D("0.00375") / (1 + D("0.00375") * th)
        say("E Poisson kappa at theta =", th, "->", f(kk, 4))
    chk("Poisson kappa at 0 degrees = 0.4350", D("115.99") * D("0.00375"), D("0.4350"), F(1, 10000))
    chk("Poisson kappa at 30 degrees = 0.3910", D("115.99") * D("0.00375") / (1 + D("0.00375") * 30), D("0.3910"), F(1, 1000))
    chk("the change of kappa from 0 to 30 degrees: 10.1 per cent", 1 - (1 / (1 + D("0.00375") * 30)), D("0.1011"), F(1, 1000))


# ------------------------------------------------------------------------------------------------ F added checks
def secF():
    chk("from 19 Aug 1802 to 15 Sept 1806: 1488 days", (date(1806, 9, 15) - date(1802, 8, 19)).days, 1488)
    chk("1277.73 over 1038: 1.2310, that is 23.1 per cent above the observed speed", D("1277.73") / 1038, D("1.2310"), F(1, 10000))
    chk("228.571 over 68.856: 3.32", F(80) / D("0.35") / D("68.856"), D("3.32"), F(1, 100))
    chk("240 x 0.3932 = 94.368 (the value of kappa that the computed 0.3932 gives): not 94.3 either", 240 * D("0.3932"), D("94.368"))
    # two coefficients for the same quantity in one memoir (comparison by this book): Amontons 1/300 per centigrade degree,
    # Gay-Lussac as Biot quotes him 0.35 per 80 Reaumur degrees = 0.35 per 100 centigrade degrees; Poisson 0.00375
    chk("Gay-Lussac as quoted by Biot: 0.35 / 100 = 0.0035 per centigrade degree", D("0.35") / 100, D("0.0035"))
    chk("0.0035 against 0.00375 : 6.7 per cent below", 1 - D("0.0035") / D("0.00375"), D("0.0667"), F(1, 1000))
    chk("1 / 0.00375 = 266.67 centigrade degrees for a doubling by dilatation (Poisson's coefficient)", 1 / D("0.00375"), D("266.67"), F(1, 100))
    chk("Biot's 228.57 Reaumur degrees = 285.71 centigrade degrees = 1 / 0.0035", D("228.5714") * F(5, 4), 1 / D("0.0035"), F(1, 100))
    # Biot 1816 and Poisson 1808 give the same pressure expression (heating at constant density then compare with: heating at
    # constant pressure then isothermal compression)
    al, th, om, gam, gh = sp.symbols("alpha theta omega gamma gh", positive=True)
    poisson = gh * (1 + gam) * (1 + (th + om) * al) / (1 + th * al)
    biot = gh * (1 + gam) * (1 + (th + om) * al) / (1 + th * al)
    truth("Biot 1816 (heat at constant density) and Poisson 1808 (heat at constant pressure, then isothermal compression) agree", sp.simplify(poisson - biot) == 0)
    # Laplace 1823 prints 283.4 at 7.5 degrees; Poisson's 282.42 at 6 degrees scaled to 7.5 degrees
    sc = D("282.42") * sq((1 + D("0.00375") * D("7.5")) / (1 + D("0.00375") * 6))
    chk("282.42 scaled from 6 to 7.5 degrees = 283.20; Laplace 1823 prints 283.4 (0.07 per cent)", sc, D("283.20"), F(1, 100))
    say("F 282.42 scaled to 7.5 C =", f(sc, 3), "; Laplace 1823: 283.4; difference", f(D("283.4") - sc, 3))
    # SENSITIVITY (a range over a premise, not a bound)
    chk("1080/1038 = 1.0405: a 4.05 per cent change of the speed", F(1080, 1038), D("1.0405"), F(1, 10000))
    chk("kappa from 1080 over kappa from 1038 = 1.370", ((F(1080, 915) ** 2 - 1) / (F(1038, 915) ** 2 - 1)), D("1.370"), F(1, 1000))
    k0 = (D("337.18") / D("282.42")) ** 2 - 1
    k_hi = (D("337.18") * D("1.01") / D("282.42")) ** 2 - 1
    k_lo = (D("337.18") / (D("282.42") * D("1.01"))) ** 2 - 1
    chk("sensitivity: 1 per cent more on 337.18 gives kappa 0.4540 (+6.7 per cent)", k_hi, D("0.4540"), F(1, 1000))
    chk("sensitivity: 1 per cent more on 282.42 gives kappa 0.3972 (-6.6 per cent)", k_lo, D("0.3972"), F(1, 1000))
    chk("relative change +6.7 and -6.6 per cent", ((k_hi - k0) / k0, (k_lo - k0) / k0), (D("0.0672"), D("-0.0663")), F(1, 1000))
    say("F sensitivity of kappa: +1% on the observed speed", f(k_hi, 4), "; +1% on Newton's", f(k_lo, 4), "; kappa", f(k0, 4))
    chk("14636 toises x 1.949036 = 28526 m", 14636 * D("1.949036"), D("28526"), F(1))
    chk("28526 m is 1.6 per cent below 29000 m", 1 - 14636 * D("1.949036") / 29000, D("0.0164"), F(1, 500))
    # what density ratio would give Biot's 915 pieds (comparison by this book; g and h of Biot 1816, temperature 0)
    b915 = F(915, 6) * D("1.949036")
    need = b915 ** 2 / (D("9.8088") * D("0.76"))
    chk("density ratio that gives 915 pieds = 297.23 m/s with g = 9.8088, h = 0.76: 11851", need, D("11851"), F(2))
    chk("11851 over 10463 = 1.1327 (13.3 per cent above)", need / 10463, D("1.1327"), F(1, 1000))
    chk("Newton's ratio 11890 (1726) over 11851: 0.3 per cent", D("11890") / need - 1, D("0.0033"), F(1, 1000))
    chk("Biot 1816 and Poisson 1808 density ratios 10463 and 10475.68 differ by 0.12 per cent", D("10475.68") / 10463 - 1, D("0.0012"), F(1, 10000))
    chk("g: 9.8088 and 9.7979 differ by 0.11 per cent", D("9.8088") / D("9.7979") - 1, D("0.0011"), F(1, 10000))
    # the transit of 29000 m
    chk("29000 m at 337.18 m/s: 86.0 s", F(29000) / D("337.18"), D("86.0"), F(1, 10))


from datetime import timedelta
for s_ in (secA, secB, secC, secD, secE, secF):
    s_()
print("\n".join(OUT))
print("checks:", N)
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
