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
        'root 300': '63.253',
        'k+ 300': '0.0099996',
        'k- 300': '2.4999',
        'root 350': '15.141',
        'k+ 350': '0.31081',
        'k- 350': '4.4338',
        'A forward': '3134.3',
        'A back': '522.6',
        'A difference': '2611.7',
        'q/(R ln10)': '2611.7',
        'K_c325': '0.018695',
        'k+325 1/T': '0.063627',
        'tau325 1/T': '0.5369',
        'k+325 t': '0.055749',
        'tau325 t': '0.6128',
        'tau ratio': '1.141',
    },
    5: {
        'W1': '243.62',
        'W2': '123.42',
        'slope': '-12.020',
        'Ttr const': '320.27',
        'q const': '3850',
        'Ttr linear': '320.00',
        'q0 linear': '4000',
        'bracket300': '-6.384',
        'W330 linear': '-126.6',
        'W330 const': '-117.0',
        'emf330 mV': '-0.656',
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
        'i1': '1.76',
        'i2': '1.7',
        'ln ratio': '3.059',
        'c_A full': '0.213',
        'c_A table': '0.3605',
        'c_A constant': '0.2516',
        'c_A ideal': '0.0625',
        'table/full': '1.692',
        'frozen/full': '1.181',
        'exponent1': '1.72',
        'exponent2': '1.6',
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
    q, K300, c0 = 50000.0, 4.00e-3, 1.0
    K350 = K300 * math.exp(q / R * (1 / 300 - 1 / 350))
    show("K_c350", K350, ".5f")
    kp, km = [], []
    for T, K, tau in ((300, K300, 1.581), (350, K350, 0.2125)):
        root = math.sqrt(1 + 16 * c0 / K)
        kp.append(1 / (tau * root))
        km.append(kp[-1] / K)
        near(math.sqrt(kp[-1] ** 2 + 16 * kp[-1] * km[-1] * c0), 1 / tau)
        show(f"root {T}", root, ".3f")
        show(f"k+ {T}", kp[-1], ".5g")
        show(f"k- {T}", km[-1], ".5g")
    d = 1 / 300 - 1 / 350
    Af, Ab = math.log10(kp[1] / kp[0]) / d, math.log10(km[1] / km[0]) / d
    show("A forward", Af, ".1f")
    show("A back", Ab, ".1f")
    show("A difference", Af - Ab, ".1f")
    show("q/(R ln10)", q / (R * math.log(10)), ".1f")
    inv = kp[0] * 10 ** (Af * (1 / 300 - 1 / 325))
    lin = kp[0] * (kp[1] / kp[0]) ** 0.5
    K325 = K300 * math.exp(q / R * (1 / 300 - 1 / 325))
    show("K_c325", K325, ".6f")
    for name, k in (("1/T", inv), ("t", lin)):
        tau = 1 / (k * math.sqrt(1 + 16 * c0 / K325))
        show(f"k+325 {name}", k, ".5g")
        show(f"tau325 {name}", tau, ".4f")
    show("tau ratio", (inv / lin), ".3f")


def problem5():
    z, b = 2, 10.0
    T1, T2, E1, E2 = 300.0, 310.0, 1.2625e-3, 0.6396e-3
    W1, W2 = z * FARADAY * E1, z * FARADAY * E2
    show("W1", W1, ".2f")
    show("W2", W2, ".2f")
    slope = (W2 - W1) / (T2 - T1)
    Ttr = T2 - W2 / slope
    q = -slope * Ttr
    near(q, z * FARADAY * (E1 - T1 * (E2 - E1) / (T2 - T1)))
    near(q * (1 - T1 / Ttr), W1)
    show("slope", slope, ".3f")
    show("Ttr const", Ttr, ".2f")
    show("q const", q, ".0f")

    def bracket(T, Ttr):
        return b * T * (math.log(Ttr / T) + 1 - Ttr / T)

    def q0_from(Ttr, T, W):
        return (W - bracket(T, Ttr)) / (1 - T / Ttr)

    lo, hi = 315.0, 325.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if (q0_from(lo, T1, W1) - q0_from(lo, T2, W2)) * (q0_from(mid, T1, W1) - q0_from(mid, T2, W2)) <= 0:
            hi = mid
        else:
            lo = mid
    q0 = q0_from(lo, T1, W1)
    show("Ttr linear", lo, ".2f")
    show("q0 linear", q0, ".0f")

    def w(T):
        return q0 * (1 - T / lo) + bracket(T, lo)

    near(w(330), 330 * midpoint(lambda th: (q0 + b * (th - lo)) / th**2, 330, lo))
    show("bracket300", bracket(T1, lo), ".3f")
    show("W330 linear", w(330), ".1f")
    show("W330 const", q * (1 - 330 / Ttr), ".1f")
    show("emf330 mV", 1000 * w(330) / (z * FARADAY), ".3f")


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
    ca1, cb1, cb2 = 0.010, 0.020, 0.050

    def i(c):
        return 1.8 - 2 * c

    def ca_from(dlna):
        return ca1 * math.exp(dlna)

    full = ca_from(2 * (1.8 * math.log(cb2 / cb1) - 4 * (cb2 - cb1)))
    # cycle relation: sum of nu_j times the integral of dPi_j / c_j is zero
    near(math.log(full / ca1), 2 * midpoint(lambda c: (1.8 - 4 * c) / c, cb1, cb2))
    naive = ca_from(2 * (i(cb2) * math.log(cb2) - i(cb1) * math.log(cb1)))
    frozen = ca_from(2 * i(cb1) * math.log(cb2 / cb1))
    ideal = ca_from(2 * math.log(cb2 / cb1))
    for name, value in (("i1", i(cb1)), ("i2", i(cb2)), ("ln ratio", math.log(full / ca1)),
                        ("c_A full", full), ("c_A table", naive), ("c_A constant", frozen),
                        ("c_A ideal", ideal), ("table/full", naive / full),
                        ("frozen/full", frozen / full), ("exponent1", 1.8 - 4 * cb1),
                        ("exponent2", 1.8 - 4 * cb2)):
        show(name, value, ".4g")


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8), 1):
        CURRENT = number
        print(f"Problem 29.{number}")
        problem()
    print("Eight Chapter 29 worked solutions: PASS")
