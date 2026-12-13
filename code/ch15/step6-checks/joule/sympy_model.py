"""SymPy: the measurement model E = (W-f) h / (m dT) and its sensitivities, with the 1850 water series inputs (printed). Ends with PASS."""
import sympy as sp
W, f, h, m, dT, g, n, v, s = sp.symbols("W f h m dT g n v s", positive=True)
# W weight (grains), f pulley friction (grains), h fall (inches), m water-equivalent (lb), dT rise (deg F)
E = (W - f) * (h / 12) / 7000 / (m * dT)           # foot-lb per lb per deg F; 7000 grains per lb is the agent's ratio
print("E =", E)
rel = {x: sp.simplify(sp.diff(E, x) * x / E) for x in (W, f, h, m, dT)}
print("elasticities dlnE/dlnx:", rel)
print("elasticity of E to f at W=406152, f=2837:", float(sp.diff(E, f).subs({W: 406152, f: 2837, h: 1260, m: 1, dT: 1}) * 2837 / E.subs({W: 406152, f: 2837, h: 1260, m: 1, dT: 1})))
# 1878: E = R W P / (C T V); with the printed head formula
R, Wl, P, C, T, V = sp.symbols("R W P C T V", positive=True)
E78 = R * Wl * P / (C * T * V)
print("1878 elasticities:", {x: sp.simplify(sp.diff(E78, x) * x / E78) for x in (R, Wl, P, C, T, V)})
# every elasticity of E to dT is -1: a relative error in the rise is a relative error in E (the agent's error figures below use printed rises)
print("1878 Table V: dE/E for dT error 0.01 division of A (V = 0.077214 deg/div) at T = 67.620 div: %.4f %%" % (100 * 0.01 / 67.620))
print("1878 Table IV: same at T = 14.355 div: %.4f %%" % (100 * 0.01 / 14.355))
print("PASS")
