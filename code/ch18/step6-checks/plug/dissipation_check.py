"""Thomson 1852 'Dissipation' (Proc. RSE 3 p. 141; Phil. Mag. S.4 vol. 4 pp. 305-306; reprint Math. Phys. Papers 1 p. 513).
Checks (agent's symbols; the print writes mu for Carnot's function and J for the equivalent):
 1. R = exp(-(1/J) int_T^S mu dt) with mu = J/(t+a) gives 1-R = (S-T)/(S+a).
 2. The printed T (weights exp(-(1/J) int_0^t mu dt) c) with mu = J/(t+a) reduces to the printed second form
    T = (int c)/(int c/(t+a)) - a.
 3. Two-element test: is the printed T the final temperature of perfect engines? Condition used (agent's):
    sum c * int_t^T dt/(t+a) = 0  (no net heat reversibly returned). Printed form and condition differ.
Prints PASS last; FLAG for a printed expression that differs from the recomputed one."""
import sympy as sp

t, S, T, a, J, c, tau = sp.symbols("t S T a J c tau", positive=True)
mu = J / (t + a)
R = sp.exp(-sp.integrate(mu.subs(t, tau), (tau, T, S)) / J)
print("R =", sp.simplify(R), "; 1-R =", sp.simplify(1 - R))
assert sp.simplify(R - (T + a) / (S + a)) == 0
# best steam engines: 1-R about 1/4 (print p. 305: 'not more than about 1/4'); example S=160 C, T=40 C, a=273.7
print("Example (S=160, T=40, a=273.7): 1-R = %.3f" % float(((160 - 40) / (160 + 273.7))))

w = sp.exp(-sp.integrate(mu.subs(t, tau), (tau, 0, t)) / J)
print("weight exp(-(1/J) int_0^t mu) =", sp.simplify(w))
assert sp.simplify(w - a / (t + a)) == 0
# two elements, equal c, t+a = 1 and 4 (a = 1 so t = 0 and 3)
av = 1
tt = [0, 3]
num = sum(av / (x + av) * x for x in tt)
den = sum(av / (x + av) for x in tt)
T1 = num / den
T2 = 2 / sum(1 / (x + av) for x in tt) - av
print("printed first form T = %.4f ; printed second form T = %.4f" % (T1, T2))
assert abs(T1 - T2) < 1e-12
# condition of perfect engines: sum ln((T+a)/(t+a)) = 0  ->  T+a = geometric mean
Tg = (1 * 4) ** 0.5 - av
print("engine condition (agent's): T = %.4f ; printed T = %.4f ; difference %.4f" % (Tg, T1, T1 - Tg))
print("FLAG printed T differs from engine-condition T in the two-element test; the print's own note of Jan. 14, 1853 (reprint vol. 1 p. 554, note to art. LXIII) says the formulae 'require Corrections'")
print("PASS")
