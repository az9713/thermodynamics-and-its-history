"""Bartoli 1884 (Nuovo Cimento) pressure number, p.198. Run: python -X utf8 bartoli.py
p = E*2Q/v; E = mechanical equivalent, Q = heat per m2 per second, v = speed of light."""
E=428.0            # kgf m per kcal
Q=0.293833         # kcal m^-2 s^-1
v=2.98e8           # m/s
p_mg=2*E*Q/v*1e6   # kgf -> mg
print(f"p = {p_mg:.3f} mg/m2 (print 0.84)")
assert abs(p_mg-0.84)<0.006
print("PASS")
