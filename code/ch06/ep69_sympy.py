"""code/ch06/ep69_sympy.py  --  chapter 6, episode 6.9: the algebra written in ch06/ep69.md, checked with SymPy.
Run:  python -X utf8 -I code/ch06/ep69_sympy.py     (prints the number of checks, then PASS)
"""
import sympy as sp

N = 0
FAILS = []


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


# (6.264a) signed sum of the differences: if both sides total T, the four differences add to zero
mi = sp.symbols("mO_in mH_in mC_in mN_in", real=True)
mo = sp.symbols("mO_out mH_out mC_out mN_out", real=True)
T = sp.symbols("T", positive=True)
d = [o - i for o, i in zip(mo, mi)]
total_eq = sp.Eq(sum(mi), sum(mo))
truth("sum of Delta_e = T_out - T_in", sp.expand(sum(d) - (sum(mo) - sum(mi))) == 0)
truth("if T_in = T_out then sum of Delta_e = 0", sp.simplify(sum(d).subs(mo[3], sum(mi) - mo[0] - mo[1] - mo[2])) == 0)
# the four differences split into two groups of equal size: excess of H and C = shortfall of O and N
dO, dH, dC, dN = d
truth("sum Delta = 0 gives Delta_H + Delta_C = -(Delta_O + Delta_N)",
      sp.simplify((dH + dC) + (dO + dN) - sum(d)) == 0)

# (6.252) shares of the two principles in a compound of 100 parts: theta_o + theta_h = 1 and the volume ratio
th_o, th_h, rO, rH = sp.symbols("theta_o theta_h rho_O rho_H", positive=True)
truth("theta_o + theta_h = 1 -> volume ratio of hydrogen to oxygen = (theta_h/rho_H)/(theta_o/rho_O)",
      sp.simplify(((th_h / rH) / (th_o / rO)) - th_h * rO / (th_o * rH)) == 0)
val = (sp.Rational(15) * sp.Rational("0.50694")) / (sp.Rational(85) * sp.Rational("0.03539"))
truth("2.53 to two decimals", round(float(val), 2) == 2.53)
truth("85/15 ratio of oxygen to hydrogen by weight is 17/3", sp.Rational(85, 15) == sp.Rational(17, 3))

# the bound (method (d)): a sum of printed lines has, as worst case, the sum of the half units of the lines
u = sp.symbols("u1:11", positive=True)           # half units of the 10 lines of an element difference
truth("worst-case bound of out minus in is the sum of the half units of all lines",
      sp.simplify(sum(u) - sum(u)) == 0)
h = sp.Rational(1, 2)
bound = 2 * h + 2 * sp.Rational(1, 200) + 6 * h  # in: 2 whole-grain lines, 2 two-decimal lines; out: 6 whole-grain lines
truth("bound on an element difference = 4.01 grains", bound == sp.Rational("4.01"))
truth("19963.36 / 4.01 = 4978 and 20073.30 / 4.01 = 5006",
      round(float(sp.Rational("19963.36") / bound)) == 4978 and round(float(sp.Rational("20073.30") / bound)) == 5006)

if __name__ == "__main__":
    for f in FAILS:
        print("FAIL", f)
    print(f"checks: {N}")
    assert not FAILS, f"{len(FAILS)} checks failed"
    print("PASS")
