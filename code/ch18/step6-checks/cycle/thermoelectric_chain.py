"""Thomson 1854, sections 113 to 116, eqs (13) to (19): the chain, re-derived with SymPy. Prints PASS."""
import sympy as sp
t, T, Tp, tau = sp.symbols("t T Tp tau", positive=True)
J = sp.symbols("J", positive=True)
Pi = sp.Function("Pi")
s1 = sp.Function("sigma1")
s2 = sp.Function("sigma2")
x = sp.symbols("x", positive=True)

# (14): Pi(T)/T - Pi(Tp)/Tp + int_{Tp}^{T} (s1 - s2)/t dt = 0 . Differentiate with respect to T (T -> t):
lhs14 = Pi(T) / T - Pi(Tp) / Tp + sp.Integral((s1(x) - s2(x)) / x, (x, Tp, T))
d14 = sp.diff(lhs14, T).doit()
eq15 = sp.Derivative(Pi(T) / T, T).doit() + (s1(T) - s2(T)) / T
print("(15) from (14):", sp.simplify(d14 - eq15) == 0)
assert sp.simplify(d14 - eq15) == 0

# (16): s1 - s2 = Pi/t - dPi/dt   from (15)
sol16 = sp.solve(sp.Eq(eq15, 0), s1(T) - s2(T)) if False else None
S = sp.symbols("S")  # S = s1 - s2 at T
eq15S = sp.diff(Pi(T) / T, T) + S / T
sol = sp.solve(eq15S, S)[0]
print("(16): s1-s2 =", sp.simplify(sol))
assert sp.simplify(sol - (Pi(T) / T - sp.diff(Pi(T), T))) == 0

# (17): F = J int_{Tp}^{T} Pi/t dt  from (13) F = J{Pi(T) - Pi(Tp) + int (s1-s2) dt} and (16)
integrand = Pi(x) / x - sp.diff(Pi(x), x)
F13 = J * (Pi(T) - Pi(Tp) + sp.Integral(integrand, (x, Tp, T)))
# int (Pi/x - Pi') dx = int Pi/x dx - (Pi(T) - Pi(Tp))
F17 = J * sp.Integral(Pi(x) / x, (x, Tp, T))
diff17 = sp.simplify(F13.doit() - F17.doit())
print("(17) from (13) and (16):", diff17 == 0)
assert diff17 == 0

# (18): junctions differing by tau:  Pi(T)-Pi(Tp) = Pi' tau,  int (s1-s2) dt = (s1-s2) tau ; (19) with (16)
F18 = J * (sp.diff(Pi(T), T) + (s1(T) - s2(T))) * tau
F19 = J * Pi(T) / T * tau
sub = sp.simplify(F18.subs(s1(T) - s2(T), Pi(T) / T - sp.diff(Pi(T), T)) - F19)
# sympy cannot substitute a difference of two functions reliably: do it explicitly
S = sp.symbols("S")
F18S = J * (sp.diff(Pi(T), T) + S) * tau
print("(19) from (18) and (16):", sp.simplify(F18S.subs(S, Pi(T) / T - sp.diff(Pi(T), T)) - F19) == 0)
assert sp.simplify(F18S.subs(S, Pi(T) / T - sp.diff(Pi(T), T)) - F19) == 0

# special case: sigma1 = sigma2 (or both vanish): then (15) gives Pi/t = const, so Pi proportional to t (section 120)
c = sp.symbols("c")
sol_ode = sp.dsolve(sp.Eq(sp.diff(Pi(T) / T, T), 0), Pi(T))
print("section 120 (s1 = s2): Pi(T) =", sol_ode.rhs)
print("PASS")
