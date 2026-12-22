"""Independent check of the numbers in the eight Chapter 29 worked solutions.

Closed forms are compared with a second route (numerical integration or a
direct minimization).  Standard library only.
"""

import math

R = 8.31446          # J/(mol K)
FARADAY = 96485.0    # C/mol


EXPECTED = {
    1: {
        'c(0)': '0.100000',
        'c(10)': '0.080000',
        'c(20)': '0.066667',
        'c(40)': '0.050000',
        'first-order quotient at 10': '0.02231',
        'first-order quotient at 20': '0.02027',
        'first-order quotient at 40': '0.01733',
        'c_dil': '0.0333333',
        'v1': '0.00125',
        'v2': '0.000416667',
        'm1': '0.075',
        'm2': '0.0416667',
        'g1': '0.0707107',
        'g2': '0.0408248',
        'n mean': '1.86907',
        'half life 0.1': '40.0',
        'half life 0.05': '80.0',
    },
    2: {
        'lambda': '1.14891',
        'y_e': '0.296535',
        'y_m': '-0.421535',
        'c_A': '0.703465',
        'c_B': '0.59307',
        'K_c': '0.5',
        'his K': '0.125',
        "k''": '1.6',
        'y(1)': '0.16561',
        'c_A(1)': '0.83439',
        'c_B(1)': '0.331221',
        'fraction of y_e': '0.558485',
        'RT factor': '24.9434',
        'K_p': '12.4717',
    },
    3: {
        'ln ratio': '2.8622',
        '1/T diff': '0.00047619',
        'dU': '49975.1',
        'K_p1': '0.0997735',
        'K_p2': '2.03704',
        'ln Kp ratio': '3.01635',
        'dH': '52666.6',
        'Tbar': '323.716',
        'R Tbar': '2691.53',
        'K_c325': '0.0186805',
        'dU in cal': '11944.3',
        'error': '0.0538574',
    },
    4: {
        'K_c350': '0.07010',
        'I 300 k+': '0.01',
        'I 300 k-': '2.5',
        'I 300 y_e': '0.031127',
        'I 300 1/lambda': '1.581',
        'I 350 k+': '0.31073',
        'I 350 k-': '4.4327',
        'I 350 y_e': '0.123909',
        'I 350 1/lambda': '0.2125',
        'II 300 k+': '1',
        'II 300 k-': '250',
        'II 300 y_e': '0.031127',
        'II 300 1/lambda': '0.01581',
        'II 350 k+': '173.21',
        'II 350 k-': '2471',
        'II 350 y_e': '0.123909',
        'II 350 1/lambda': '0.0003813',
        'time ratio 350': '557',
        'h(350)/h(300), B=2': '1.3611',
    },
    5: {
        'W(300)': '243.62',
        'linear(300)': '250.00',
        'q(300)': '3800',
        'emf(300) mV': '1.2625',
        'W(310)': '123.42',
        'linear(310)': '125.00',
        'q(310)': '3900',
        'emf(310) mV': '0.6396',
        'W(330)': '-126.55',
        'linear(330)': '-125.00',
        'q(330)': '4100',
        'emf(330) mV': '-0.6558',
        'q0-dc Ttr': '800',
        'term1': '50.00',
        'term2': '193.62',
        'slope at Ttr': '-12.500',
    },
    6: {
        'n1': '55.5093',
        'x': '0.00892709',
        '-ln(1-x)': '0.00896717',
        'Pi': '1.23017e+06',
        'Pi atm': '12.1409',
        'RTx/V1': '1.22467e+06',
        'volume m3': '0.00110805',
        'c2': '451.242',
        'c2RT': '1.11861e+06',
        'Pi/c2RT': '1.09973',
        'rho': '11.6215',
        'moles total': '56.0093',
        '1+(rho-1/2)x': '1.09928',
        'a1': '0.991073',
        'pressure term': '0.000276789',
    },
    7: {
        'K_f': '4.98868',
        't_R': '49.8868',
        'M2': '110.859',
        'n2': '0.0180409',
        'n1': '1',
        'x': '0.0177212',
        'exact drop': '0.889334',
        'relative': '-0.0118514',
        'W cal': '35.8509',
        '0.02T2/W': '50.208',
        'R in cal': '1.9872',
        'i': '1.78003',
        'ideal drop 111': '0.44943',
        'dH J/mol': '15000',
        'dilute error %': '1.19935',
        '0.02 rule diff %': '0.643938',
    },
    8: {
        'weighted c_C': '0.0200',
        'ordinary c_C': '0.0400',
        'alpha(0.1)': '0.0133',
        'i(0.1)': '1.0133',
        'alpha(0.001)': '0.1255',
        'i(0.001)': '1.1255',
    },
}
CURRENT = 0


def near(a, b, rel=1e-6):
    assert math.isclose(a, b, rel_tol=rel, abs_tol=1e-12), (a, b)


def show(label, value, spec):
    """Print the number and assert the decimal that the text prints."""
    text = f"{value:{spec}}"
    print(f"  {label} = {text}")
    assert text == EXPECTED[CURRENT][label], (CURRENT, label, text)


def rk4(f, y, t_end, n=4000):
    h = t_end / n
    for _ in range(n):
        a = f(y)
        b = f(y + h * a / 2)
        c = f(y + h * b / 2)
        d = f(y + h * c)
        y += h * (a + 2 * b + 2 * c + d) / 6
    return y


def midpoint(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (i + 0.5) * h) for i in range(n))


def problem1():
    k = 0.25
    times, conc = (0, 10, 20, 40), []
    for t in times:
        c = 1 / (1 / 0.1 + k * t)
        near(c, rk4(lambda y: -k * y * y, 0.1, t) if t else 0.1)
        conc.append(c)
        show(f"c({t})", c, ".6f")
    for t, c in zip(times[1:], conc[1:]):
        show(f"first-order quotient at {t}", math.log(0.1 / c) / t, ".5f")
        near((1 / c - 10) / t, k)
    c_dil = 1 / (20 + k * 40)
    v1, v2 = (0.1 - conc[3]) / 40, (0.05 - c_dil) / 40
    m1, m2 = (0.1 + conc[3]) / 2, (0.05 + c_dil) / 2
    n_mean = math.log(v1 / v2) / math.log(m1 / m2)
    g1, g2 = math.sqrt(0.1 * conc[3]), math.sqrt(0.05 * c_dil)
    n_geo = math.log(v1 / v2) / math.log(g1 / g2)
    near(n_geo, 2)
    for name, x in (("c_dil", c_dil), ("v1", v1), ("v2", v2), ("m1", m1), ("m2", m2),
                    ("g1", g1), ("g2", g2), ("n mean", n_mean)):
        show(name, x, ".6g")
    show("half life 0.1", 1 / (k * 0.1), ".1f")
    show("half life 0.05", 1 / (k * 0.05), ".1f")


def problem2():
    kp, km, c0 = 0.2, 0.4, 1.0
    lam = math.sqrt(kp * kp + 16 * kp * km * c0)
    ye, ym = (-kp + lam) / (8 * km), (-kp - lam) / (8 * km)

    def y(t):
        s = ye / ym * math.exp(-lam * t)
        return (ye - ym * s) / (1 - s)

    near(y(1.0), rk4(lambda u: kp * (c0 - u) - 4 * km * u * u, 0.0, 1.0))
    ca, cb = c0 - ye, 2 * ye
    kc = cb * cb / ca
    near(kc, kp / km)
    for name, x in (("lambda", lam), ("y_e", ye), ("y_m", ym), ("c_A", ca), ("c_B", cb),
                    ("K_c", kc), ("his K", ye * ye / ca), ("k''", 4 * km), ("y(1)", y(1.0)),
                    ("c_A(1)", c0 - y(1.0)), ("c_B(1)", 2 * y(1.0)),
                    ("fraction of y_e", y(1.0) / ye), ("RT factor", R * 300 * 1000 / 1e5),
                    ("K_p", kc * R * 300 * 1000 / 1e5)):
        show(name, x, ".6g")


def problem3():
    t1, t2, k1, k2 = 300.0, 350.0, 4.00e-3, 7.00e-2
    d = 1 / t1 - 1 / t2
    du = R * math.log(k2 / k1) / d
    kp1, kp2 = k1 * R * t1 * 1000 / 1e5, k2 * R * t2 * 1000 / 1e5
    dh = R * math.log(kp2 / kp1) / d
    tbar = math.log(t2 / t1) / d
    near(dh, du + R * tbar)
    near(math.log(k2 / k1), midpoint(lambda T: du / (R * T * T), t1, t2))
    k325 = k1 * math.exp(du / R * (1 / t1 - 1 / 325))
    for name, x in (("ln ratio", math.log(k2 / k1)), ("1/T diff", d), ("dU", du), ("K_p1", kp1),
                    ("K_p2", kp2), ("ln Kp ratio", math.log(kp2 / kp1)), ("dH", dh),
                    ("Tbar", tbar), ("R Tbar", R * tbar), ("K_c325", k325),
                    ("dU in cal", du / 4.184), ("error", R * tbar / du)):
        show(name, x, ".6g")


def problem4():
    du, k300 = 50000.0, 4.00e-3
    k350 = k300 * math.exp(du / R * (1 / 300 - 1 / 350))
    show("K_c350", k350, ".5f")
    for label, kp300, ep in (("I", 0.01, 60000.0), ("II", 1.0, 90000.0)):
        em, km300 = ep - du, kp300 / k300
        for T in (300, 350):
            f = 1 / 300 - 1 / T
            kp = kp300 * math.exp(ep / R * f)
            km = km300 * math.exp(em / R * f)
            near(kp / km, k300 if T == 300 else k350)
            lam = math.sqrt(kp * kp + 16 * kp * km * 1.0)
            ye = (-kp + lam) / (8 * km)
            show(f"{label} {T} k+", kp, ".5g")
            show(f"{label} {T} k-", km, ".5g")
            show(f"{label} {T} y_e", ye, ".6f")
            show(f"{label} {T} 1/lambda", 1 / lam, ".4g")
    show("time ratio 350", 0.2125 / 0.0003813, ".0f")
    show("h(350)/h(300), B=2", (350 / 300) ** 2, ".4f")


def problem5():
    q0, ttr, dc = 4000.0, 320.0, 10.0

    def w(T):
        return (q0 - dc * ttr) * (1 - T / ttr) + dc * T * math.log(ttr / T)

    for T in (300.0, 310.0, 330.0):
        near(w(T), T * midpoint(lambda th: (q0 + dc * (th - ttr)) / th**2, T, ttr), 1e-6)
        linear = q0 * (ttr - T) / ttr
        show(f"W({T:.0f})", w(T), ".2f")
        show(f"linear({T:.0f})", linear, ".2f")
        show(f"q({T:.0f})", q0 + dc * (T - ttr), ".0f")
        show(f"emf({T:.0f}) mV", 1000 * w(T) / (2 * FARADAY), ".4f")
    show("q0-dc Ttr", q0 - dc * ttr, ".0f")
    show("term1", (q0 - dc * ttr) * (1 - 300 / ttr), ".2f")
    show("term2", dc * 300 * math.log(ttr / 300), ".2f")
    show("slope at Ttr", (w(ttr + 1e-4) - w(ttr - 1e-4)) / 2e-4, ".3f")


def problem6():
    T, v1, v2, m1 = 298.15, 18.07e-6, 210e-6, 18.015
    n1, n2 = 1000 / m1, 0.5
    x = n2 / (n1 + n2)
    pi = -R * T * math.log(1 - x) / v1
    pi_x = R * T * x / v1
    vol = n1 * v1 + n2 * v2
    c2 = n2 / vol
    pi_c = c2 * R * T
    rho = v2 / v1
    for name, val in (("n1", n1), ("x", x), ("-ln(1-x)", -math.log(1 - x)), ("Pi", pi),
                      ("Pi atm", pi / 101325), ("RTx/V1", pi_x), ("volume m3", vol),
                      ("c2", c2), ("c2RT", pi_c), ("Pi/c2RT", pi / pi_c), ("rho", rho),
                      ("moles total", n1 + n2), ("1+(rho-1/2)x", 1 + (rho - 0.5) * x), ("a1", 1 - x),
                      ("pressure term", 0.5 * 4.5e-10 * pi)):
        show(name, val, ".6g")


def problem7():
    Tf, w, m1 = 300.0, 150.0, 100.0
    kf = R * Tf * Tf / (1000 * w)
    tr = 10 * kf
    drop, grams = 0.90, 2.00
    m2 = tr * grams / drop
    x = (grams / m2) / (grams / m2 + 100 / m1)
    dh = w * m1
    exact = Tf - 1 / (1 / Tf - R * math.log(1 - x) / dh)
    vh_w = w / 4.184
    for name, val in (("K_f", kf), ("t_R", tr), ("M2", m2), ("n2", grams / m2),
                      ("n1", 100 / m1), ("x", x), ("exact drop", exact),
                      ("relative", exact / drop - 1), ("W cal", vh_w),
                      ("0.02T2/W", 0.02 * Tf * Tf / vh_w),
                      ("R in cal", R / 4.184),
                      ("i", 0.80 * 111.0 / (tr * 1.00)), ("ideal drop 111", tr / 111),
                      ("dH J/mol", dh), ("dilute error %", 100 * (drop / exact - 1)),
                      ("0.02 rule diff %", 100 * (0.02 * Tf * Tf / vh_w / tr - 1))):
        show(name, val, ".6g")


def problem8():
    a, b, c = 0.010, 0.020, 0.005
    a2, b2 = 0.020, 0.040

    def weighted(i):
        ia, ib, ic = i
        return c * math.exp((ia * math.log(a2 / a) + 2 * ib * math.log(b2 / b)) / ic)

    cw, co = weighted((1.0, 1.5, 2.0)), weighted((1.0, 1.0, 1.0))
    near(cw, 0.020)
    near(co, 0.040)
    show("weighted c_C", cw, ".4f")
    show("ordinary c_C", co, ".4f")
    K = 1.8e-5
    for conc in (0.100, 0.001):
        alpha = (-K + math.sqrt(K * K + 4 * K * conc)) / (2 * conc)
        near(alpha**2 * conc / (1 - alpha), K)
        show(f"alpha({conc})", alpha, ".4f")
        show(f"i({conc})", 1 + alpha, ".4f")


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8), 1):
        CURRENT = number
        print(f"Problem 29.{number}")
        problem()
    print("Eight Chapter 29 worked solutions: PASS")
