"""Chapter 29.3: d ln K / dT, the 1885 proof, the piston cycle, N2O4 from densities and from
calorimetry, rounding interval, averaging of the two-point slope. Prints PASS."""

from itertools import product
from math import exp, isclose, log, sqrt

R = 8.31446261815324             # J/(mol K)
CAL = 4.184                      # J per small calorie
KGFM_PER_KCAL = 423.55           # heat equivalent of the 1885 memoir
G0 = 9.80665


def x_of(D):
    return 3.179 / D - 1


def quotient(D, t, zero=273):
    x = x_of(D)
    return x * x / ((zero + t) * (1 - x * x))


def slope_heat(D1, t1, D2, t2, two_R=2.0, zero=273):
    T1, T2 = zero + t1, zero + t2
    return two_R * log(quotient(D2, t2, zero) / quotient(D1, t1, zero)) / (1 / T1 - 1 / T2)


def densities():
    x1, x2 = x_of(2.65), x_of(1.65)
    assert round(x1, 4) == 0.1996 and round(x2, 4) == 0.9267
    q = slope_heat(2.65, 26.7, 1.65, 111.3)
    assert abs(q - 12900) < 5
    T1, T2 = 299.7, 384.3
    ratio = quotient(1.65, 111.3) / quotient(2.65, 26.7)
    span = 1 / T1 - 1 / T2
    # text: the ratio and both mean heats follow from the unrounded fractions
    assert round(ratio, 1) == 114.2
    kc = [4 * x * x / (1 - x * x) * 101325 / (R * T) / 1000 for x, T in ((x1, T1), (x2, T2))]
    kp = [4 * x * x / (1 - x * x) * 101325 / 1e5 for x in (x1, x2)]
    assert round(R * log(kc[1] / kc[0]) / span / 1000, 2) == 53.63
    assert round(R * log(kp[1] / kp[0]) / span / 1000, 2) == 56.45
    assert round(R * (log(kp[1] / kp[0]) - log(kc[1] / kc[0])) / span / 1000, 2) == 2.81
    print(f"x1={x1:.6f} x2={x2:.6f} Q1={quotient(2.65, 26.7):.6e} Q2={quotient(1.65, 111.3):.6e}")
    print(f"ratio={ratio:.4f} ln={log(ratio):.5f} span={span:.6e} q={q:.1f}")
    two_modern, two_his = 2 * R / CAL, 2 * R / (KGFM_PER_KCAL * G0 / 1000)
    for name, value in (("modern cal", R / CAL), ("423.55", R / (KGFM_PER_KCAL * G0 / 1000))):
        print(f"R in {name}: {value:.5f}  q={q * value / 2:.1f}")
    print(f"2 against modern R: {2 / (R / CAL) - 1:.4%}; 92/3.179 = {92 / 3.179:.2f} g/mol")
    dU = R * log(ratio) / span
    print(f"Delta U = {dU:.0f} J/mol")
    q273 = slope_heat(2.65, 26.7, 1.65, 111.3, zero=273.15)
    print(f"q with 273.15: {q273:.1f}")
    K_p = [4 * x * x / (1 - x * x) * 101325 / 1e5 for x in (x1, x2)]
    dH = R * log(K_p[1] / K_p[0]) / span
    T_bar = log(T2 / T1) / span
    assert isclose(dH, dU + R * T_bar, rel_tol=1e-12)
    print(f"Kp={K_p[0]:.4f}, {K_p[1]:.2f}: mean Delta H = {dH:.0f} J/mol, R Tbar = {R * T_bar:.0f} J/mol")
    print(f"Delta n R T / Delta U at 300 K = {R * 300 / dU:.4f}")
    his = 423.55 * G0 / 1000
    print(f"AR: 845.05/423.55 = {845.05 / KGFM_PER_KCAL:.4f}, 846.05/423.55 = {846.05 / KGFM_PER_KCAL:.4f}; "
          f"2 against R in 423.55 calories: {R / his / 2 - 1:.4%}")
    return q


def rounding():
    corners = [slope_heat(2.65 + a, 26.7, 1.65 + b, 111.3)
               for a, b in product((-0.005, 0.005), repeat=2)]
    only2 = [slope_heat(2.65, 26.7, 1.65 + b, 111.3) for b in (-0.005, 0.005)]
    only1 = [slope_heat(2.65 + a, 26.7, 1.65, 111.3) for a in (-0.005, 0.005)]
    temps = [slope_heat(2.65, 26.7 + a, 1.65, 111.3 + b)
             for a, b in product((-0.05, 0.05), repeat=2)]
    both = [slope_heat(2.65 + a, 26.7 + c, 1.65 + b, 111.3 + d)
            for a, b, c, d in product(*[(-0.005, 0.005)] * 2, *[(-0.05, 0.05)] * 2)]
    for name, v in (("D1", only1), ("D2", only2), ("T", temps), ("D both", corners), ("all", both)):
        print(f"rounding {name}: q from {min(v):.0f} to {max(v):.0f}")
    print(f"1-x2^2 = {1 - x_of(1.65) ** 2:.4f}; x2 from {x_of(1.655):.4f} to {x_of(1.645):.4f}")
    assert min(corners) > 12500


def calorimetry():
    a = 16.86 * (150 - 27)
    x1, x2 = 0.2015, 1.0
    mid = 273 + (27 + 150) / 2
    b_printed = 577
    T_implied = b_printed / (2 * (x2 - x1))
    b_mid = 2 * mid * (x2 - x1)
    assert round(a) == 2074 and abs(b_mid - 577) < 0.5 and abs(T_implied - mid) < 0.5
    q = (12620 - 2074 - 577) / (x2 - x1)
    assert abs(q - 12500) < 20
    b_300 = 2 * 300 * (x2 - x1)
    q_300 = (12620 - 2074 - b_300) / (x2 - x1)
    print(f"a={a:.2f} T implied by b={T_implied:.2f} K, midpoint={mid} K, b(mid)={b_mid:.2f}")
    print(f"c={12620 - 2074 - 577} q={q:.1f}; D at 27 C from x: {3.179 / (1 + x1):.4f}")
    print(f"b at 300 K={b_300:.1f} q={q_300:.1f}")
    print(f"(12900-12500)/12500={400 / 12500:.4f} (12900-12500)/12900={400 / 12900:.4f} "
          f"unrounded {(12900.6 - q) / q:.4f}; with b at 300 K {(12900 - q_300) / q_300:.4f}")


def averaging():
    T1, T2 = 299.7, 384.3
    mean_T = log(T2 / T1) / (1 / T1 - 1 / T2)
    a, b = 60000.0, -20.0        # illustrative heat a + b T
    exact = a * (1 / T1 - 1 / T2) + b * log(T2 / T1)     # integral of dU/T^2
    assert isclose(exact / (1 / T1 - 1 / T2), a + b * mean_T, rel_tol=1e-12)
    print(f"weighted temperature ln(T2/T1)/(1/T1-1/T2) = {mean_T:.2f} K")


def derivatives_and_cycle():
    """Ideal N2O4 = 2 NO2 with heat capacities that differ: the identities."""
    C1, C2 = 70.0, 40.0          # J/(mol K), constant-volume, illustrative
    u0, s0 = 56000.0, 180.0
    T0 = 300.0

    def dU(T):
        return u0 + (2 * C2 - C1) * (T - T0)

    def dS(T):                   # at the standard concentration
        return s0 + (2 * C2 - C1) * log(T / T0)

    def lnK(T):                  # -sum(nu mu)/RT, mu = u - T s + RT
        return -(dU(T) - T * dS(T)) / (R * T) - 1

    def W(T):                    # work of the three strokes
        return R * T * (1 + lnK(T))

    for T in (280.0, 340.0, 420.0):
        h = 1e-3
        assert isclose((lnK(T + h) - lnK(T - h)) / (2 * h), dU(T) / (R * T * T), rel_tol=1e-7)
        lnKp = lambda t: lnK(t) + log(1000 * R * t / 1e5)
        assert isclose((lnKp(T + h) - lnKp(T - h)) / (2 * h),
                       (dU(T) + R * T) / (R * T * T), rel_tol=1e-7)
    # Clausius sum of the four-leg cycle, finite temperature difference
    Ta, Tb = 300.0, 360.0
    Qh, Ql = dU(Tb) + W(Tb), -(dU(Ta) + W(Ta))
    cool = -2 * C2 * log(Tb / Ta)
    heat = C1 * log(Tb / Ta)
    total = Qh / Tb + cool + Ql / Ta + heat
    assert abs(total) < 1e-9
    print(f"cycle: sum of Q/T between {Ta} and {Tb} K = {total:.2e}; W(Ta)={W(Ta):.1f} J, W(Tb)={W(Tb):.1f} J")


def memoir_proof():
    """Steps of the 1885 proof (pp. 19-20), checked on ideal N2O4 = 2 NO2.
    SI units, so J = 1. P and S come from x(T, V); q is never read off the result."""
    C1, C2 = 70.0, 40.0          # J/(mol K), constant volume, illustrative
    T0, u1, u2, s1, s2 = 300.0, 10000.0, 33000.0, 300.0, 240.0
    n1, n2 = 1, 2                # molecules in the two systems

    def u(T):                    # molar energies of N2O4 and NO2
        return u1 + C1 * (T - T0), u2 + C2 * (T - T0)

    def s0(T):                   # molar entropies at c0 = 1000 mol/m3
        return s1 + C1 * log(T / T0), s2 + C2 * log(T / T0)

    def lnK(T):                  # K = (x/V)^2 / ((1-x)/V), V in m3, = Kc c0 / 4
        (a, b), (sa, sb) = u(T), s0(T)
        return -((2 * b - a) - T * (2 * sb - sa)) / (R * T) - 1 + log(1000 / 4)

    def x(T, V):                 # root of x^2 = K V (1 - x)
        y = exp(lnK(T)) * V
        return (sqrt(y * y + 4 * y) - y) / 2

    def P(T, V):
        return R * T * (n1 * (1 - x(T, V)) + n2 * x(T, V)) / V

    def S(T, V):
        z, (sa, sb) = x(T, V), s0(T)
        N1, N2 = 1 - z, 2 * z
        return N1 * (sa - R * log(N1 / V / 1000)) + N2 * (sb - R * log(N2 / V / 1000))

    for T, V in ((300.0, 0.03), (340.0, 0.06), (380.0, 0.2)):
        hT, hV = 1e-3, V * 1e-5
        dT = lambda f: (f(T + hT, V) - f(T - hT, V)) / (2 * hT)
        dV = lambda f: (f(T, V + hV) - f(T, V - hV)) / (2 * hV)
        z = x(T, V)
        q = 2 * u(T)[1] - u(T)[0]                    # heat of 1 unit -> 2 NO2
        dQdV = T * dV(S)
        dlnK = (lnK(T + hT) - lnK(T - hT)) / (2 * hT)
        lam = n2 / z + n1 / (1 - z)
        assert isclose(dQdV, T * dT(P), rel_tol=1e-6)                     # relation (5)
        assert isclose(q * dV(x), dQdV - P(T, V), rel_tol=1e-6)           # heat step
        assert isclose(q * dV(x), T * T * dT(lambda t, v: P(t, v) / t), rel_tol=1e-6)
        assert isclose(dV(x), (n2 - n1) / (V * lam), rel_tol=1e-6)        # partials
        assert isclose(dT(x), dlnK / lam, rel_tol=1e-6)
        assert isclose(dlnK, q / (R * T * T), rel_tol=1e-6)               # result
        print(f"memoir proof at T={T}, V={V}: x={z:.4f}, q={q:.0f} J, dlnK/dT={dlnK:.6f}")


if __name__ == "__main__":
    densities()
    rounding()
    calorimetry()
    averaging()
    derivatives_and_cycle()
    memoir_proof()
    print("PASS")
