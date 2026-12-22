# Planck, dissertation 1879: equations recomputed. Offline.
import sympy as sp
Q, T1, T2, c1, c2, k1, k2, V, v1, T, H = sp.symbols('Q T1 T2 c1 c2 k1 k2 V v1 T H', positive=True)

# (3)-(4): S = c log T + k log v is constant on the reversible adiabat 0 = c dT + (k T/v) dv
c, k, v = sp.symbols('c k v', positive=True)
S = c*sp.log(T) + k*sp.log(v)
assert sp.simplify(sp.diff(S, v) + sp.diff(S, T)*(-k*T/(c*v))) == 0

# (24)-(28): heat Q from gas 1 to gas 2 at constant volumes
E = c1*sp.log(1 - Q/(c1*T1)) + c2*sp.log(1 + Q/(c2*T2))
Qm = c1*c2*(T1 - T2)/(c1 + c2)
assert sp.simplify(sp.diff(E, Q).subs(Q, Qm)) == 0
assert sp.simplify((T1 - Qm/c1) - (T2 + Qm/c2)) == 0                      # equal temperatures at the maximum
assert sp.simplify(sp.diff(E, Q).subs(Q, 0) - (1/T2 - 1/T1)) == 0          # small Q
a, b = 400.0, 300.0                                                        # equal capacities: second zero
assert abs(float(E.subs({c1: 2, c2: 2, T1: a, T2: b, Q: 2*(a - b)}))) < 1e-12

# (31): two gases at one T, fixed total volume: maximum at equal pressures
S2 = k1*sp.log(v1) + k2*sp.log(V - v1)
s = sp.solve(sp.diff(S2, v1), v1)[0]
assert sp.simplify(k1*T/s - k2*T/(V - s)) == 0

# (59)-(61): dH/T - H dT/T^2 = 0 gives H = c T (premise of Section II, not true physics)
f = sp.Function('H')
sol = sp.dsolve(f(T).diff(T)/T - f(T)/T**2, f(T))
assert sp.simplify(sol.rhs/T).free_symbols <= {sp.Symbol('C1')}

# (62)-(65): the five "equivalence values" of p. 51 add to zero
dT1, dT2, J1, J2, W1 = sp.symbols('dT1 dT2 J1 J2 W1')
W2 = -(c1*dT1 + J1 + W1 + c2*dT2 + J2)                                     # eq (64)
tot = -(J1+W1)/T1 - c1*dT1/T1 + c2*dT2*(1/T2 - 1/T1) - (J2+W2)/T1 - c2*dT2/T2
assert sp.simplify(tot) == 0
print("PASS")
