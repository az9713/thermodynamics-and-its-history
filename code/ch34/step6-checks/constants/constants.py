"""Recompute Planck's constants: Verh. DPG 2 (1900) pp. 242-245; Ann. Phys. 4 (1901) pp. 562-566;
input check against Kurlbaum, Wied. Ann. 65 (1898) pp. 751-759. Prints PASS only if every check holds."""
from math import pi, exp, sqrt

def near(x, printed, tol):
    assert abs(x / printed - 1) <= tol, (x, printed)
    return x / printed - 1

def show(name, x, printed):
    print(f"{name:34s} computed {x:.6g}  printed {printed:.6g}  computed/printed-1 = {x/printed-1:+.2e}")

c = 3e10; R = 8.31e7; lamT = 0.294; S = 7.31e5
T4 = 373**4 - 273**4
# x = root of (1 - x/5) e^x = 1
lo, hi = 4.0, 4.999999
for _ in range(100):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if (1 - m/5)*exp(m) > 1 else (lo, m)
x = (lo + hi) / 2
show("root x", x, 4.9651); near(x, 4.9651, 1e-5)
z4 = sum(n**-4 for n in range(1, 100000)); show("zeta(4)", z4, 1.0823); near(z4, pi**4/90, 1e-9)
u1 = 4*S/(c*T4); show("u at 1 degree", u1, 7.061e-15); near(u1, 7.061e-15, 2e-4)
X = u1*c**3/(48*pi*z4); show("k^4/h^3 (eq. 14)", X, 1.1682e15); near(X, 1.1682e15, 2e-4)
r = x*lamT/c; show("h/k", r, 4.866e-11); near(r, 4.866e-11, 1e-4)
h = X*r**4; k = X*r**3
show("h (eq. 15)", h, 6.55e-27); near(h, 6.55e-27, 1e-3)
show("k (eq. 16)", k, 1.346e-16); near(k, 1.346e-16, 5e-4)
om = k/R; N = R/k
show("omega = k/R", om, 1.62e-24); show("N = R/k (unrounded k)", N, 6.175e23); near(N, 6.175e23, 1e-4)
print("  N from printed k=1.346e-16:", R/1.346e-16, "; 1/printed omega:", 1/1.62e-24)
show("m_H = 1.01 omega", 1.01*om, 1.64e-24); near(1.01*om, 1.64e-24, 5e-3)
L = 1013200/(R*273*om); show("Loschmidt per cm^3", L, 2.76e19); near(L, 2.76e19, 1e-3)
show("alpha = 3k/2", 1.5*k, 2.02e-16); near(1.5*k, 2.02e-16, 1e-3)
eps = 4.69e-10*N
print("eps implied by e/omega (esu/mol):", eps, " = emu/mol", eps/c)
show("e = eps*omega, eps=9654*c", 9654*c*om, 4.69e-10); near(9654*c*om, 4.69e-10, 1e-3)

print("--- Kurlbaum's internal numbers (pp. 753-759)")
sig = [1.299,1.265,1.278,1.279,1.271,1.284,1.260,1.283]
mean = sum(sig)/8; show("sigma mean (cal) x1e12", mean, 1.277); near(mean, 1.277, 5e-4)
d = 1.277e-12*T4; show("S100-S0 cal (p.754)", d, 0.01763); near(d, 0.01763, 5e-4)
show("sigma watt = 1.277/0.240 (x1e12)", 1.277/0.240, 5.32); near(1.277/0.240, 5.32, 5e-4)
W = 0.01763/0.240
show("S100-S0 watt from p.754 value", W, 0.0731)
print("  5.32e-12 * (373^4-273^4) =", 5.32e-12*T4, "W/cm^2 (printed 0.0731)")
print("  sigma implied by 0.0731:", 0.0731/T4)
assert abs(5.32e-12*T4 - 0.0734) < 5e-5 and abs(W - 0.0735) < 5e-5   # print disagrees with itself
fac = 5.32e-12*T4/0.0731
print("  factor:", fac, "-> k", k*fac, "h", h*fac, "N", N/fac, "e", 4.69e-10*fac)
p = [2928,2979,2959,2966,2956,2980,2950,2814]
print("L&P Table I mean A:", sum(p)/8, "(printed 2940); range", min(p), max(p), "; without 621 K:", sum(p[:7])/7)
assert abs(sum(p)/8 - 2940) < 2

print("--- May 1899 -> December 1900: h")
ac = 1.4455; a_m = ac/c; X_m = 0.01763*419e5*c**2/(12*pi*T4); b_m = X_m*a_m**4
f_data = S/(0.01763*419e5); f_law = 1/z4; f_second = (r/a_m)**4
print("b May", b_m, "h Dec", h, "ratio", h/b_m)
print("factor Kurlbaum datum", f_data, "; factor law (1/zeta4)", f_law, "; factor second datum", f_second)
near(f_data*f_law*f_second, h/b_m, 2e-4)
print("c2 May", ac, "c2 Dec", x*lamT, "; b/a of May 1899 (role of k):", 6.885e-27/0.4818e-10)

print("--- bounds (no uncertainty printed by Planck): k ~ S*(lamT)^3, h ~ S*(lamT)^4")
for name, dS, dl in [("S 1 per cent", 0.01, 0), ("lamT 1 per cent", 0, 0.01)]:
    print(name, "k", (1+dS)*(1+dl)**3-1, "h", (1+dS)*(1+dl)**4-1)
spread = [(2814/2940), (2980/2940)]
print("lamT spread of Table I: k factor", [round(s**3, 4) for s in spread], "h factor", [round(s**4, 4) for s in spread])

print("--- modern comparison (modern, SI 2019 exact values; not from the source)")
H, KB, NA, E = 6.62607015e-27, 1.380649e-16, 6.02214076e23, 1.602176634e-19*2997924580
for n, a, b in [("h", 6.55e-27, H), ("k", 1.346e-16, KB), ("N", 6.175e23, NA), ("e", 4.69e-10, E),
                ("lamT cm K", 0.294, 0.2897771955), ("sigma cgs", S/T4, 5.670374419e-5)]:
    print(f"{n:10s} 1900 {a:.6g} modern {b:.6g} diff {100*(a/b-1):+.2f} per cent")
for n, v in [("Meyer N", 6.40e23/NA), ("Drude L", 2.1e19/2.6867801e19), ("Richarz e", 1.29e-10/E), ("Thomson e", 6.5e-10/E), ("Planck L", 2.76e19/2.6867801e19)]:
    print(n, f"{100*(v-1):+.1f} per cent")
print("--- comparison values (Meyer, Richarz, Drude) and the 1912 correction")
per_g = 640e18*1e3; per_mol = per_g*2.016
print("Meyer: per gram of H2", per_g, "; per gram-molecule", per_mol, "; /Planck", per_mol/6.175e23, "; /modern", per_mol/6.02214076e23)
assert abs(per_mol/1.29e24 - 1) < 1e-3 and abs(per_g/640e21 - 1) < 1e-12
print("Meyer N per cm^3 61e18 -> per mole", 61e18*22414)
E_r = 129e-12*1e20; print("Richarz E per cm^3", E_r, "-> with Planck's 2.76e19:", E_r/2.76e19)
print("alpha/e: Drude measured", 4.42e-7, "; Planck", 2.02e-16/4.69e-10, "; modern", 1.5*1.380649e-16/E)
assert abs((2.02e-16/4.69e-10)/4.42e-7 - 1) < 0.03
assert abs((421e5/553e15)/(4/3*291)/(4.42e-7**2) - 1) < 5e-3
se = (sum((v-sum(p)/8)**2 for v in p)/7/8)**0.5; print("standard error of L&P mean", se, se/2940*100, "per cent")
f = 5.45e-12*T4/7.31e-2
k2, h2 = k*f, h*f
print("with 5.45e-12: k", 1.346e-16*f, "h", 6.55e-27*f, "N", 6.175e23/f, "e", 4.69e-10*f)
for n, a, b in [("k", 1.346e-16*f, KB), ("h", 6.55e-27*f, H), ("N", 6.175e23/f, NA), ("e", 4.69e-10*f, E)]:
    print(f"  {n} against modern {100*(a/b-1):+.2f} per cent")
print("PASS")
