# Planck 1896: the cycle integral of p dV on a Carnot cycle of an ideal gas is not zero. Offline, numeric.
from math import log
from scipy.integrate import quad
n, R, g = 1.0, 8.314, 1.4
T1, T2, Va, r = 300.0, 500.0, 1.0, 3.0              # cold, hot, start volume, isothermal ratio
Vb = r*Va
Vc = Vb*(T2/T1)**(1/(g - 1)); Vd = Va*(T2/T1)**(1/(g - 1))   # T V^(g-1) constant on adiabats
iso = lambda T: (lambda V: n*R*T/V)
adi = lambda T0, V0: (lambda V: n*R*T0*V0**(g - 1)/V**g)
legs = [quad(iso(T2), Va, Vb)[0], quad(adi(T2, Vb), Vb, Vc)[0],
        quad(iso(T1), Vc, Vd)[0], quad(adi(T1, Vd), Vd, Va)[0]]
tot = sum(legs)
assert abs(tot - n*R*(T2 - T1)*log(r)) < 1e-6 and tot > 0
assert abs(adi(T2, Vb)(Vc) - iso(T1)(Vc)) < 1e-9      # the legs join
print(round(tot, 3), "PASS")
