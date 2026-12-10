"""Episode 17.7: every number that ep177.md prints.

Inputs are the numbers printed in the first printings, as the page maps of
EVIDENCE.md give them:
  Rankine, Trans. RSE XX, Part II, art. X (read 21 April 1851), p. 208-210
    (REPORT 5.3, paper 3); art. IX, p. 200 (REPORT 5.3, note on art. IX).
  Thomson, Trans. RSE XX, Part II, art. XV, p. 279 (supplementary table,
    row 140/30: integral of mu = 439.9, J = 1390) (REPORT 5.2).
  E = 0.00366 is the value that reproduces col. 3 of the table of art. XVI,
    p. 292 (REPORT 5.2, script check_p4.py); it is not printed.
Output is ASCII only. Run: python code/ch17/ep177_numbers.py
"""
import math

checks = []


def check(name, value, target, tol):
    ok = abs(value - target) <= tol
    checks.append((name, ok))
    print("%-66s %12.6f  target %11.6f  tol %g  %s" %
          (name, value, target, tol, "ok" if ok else "FAIL"))
    return value


A_R = 274.6          # Rankine's C (= a), p. 152
J_T = 1390.0         # Thomson's J, ft per thermal unit (art. XV, s. 29)
E_T = 0.00366        # Thomson's E (inferred, REPORT 5.2)
J_R = 1389.6         # Rankine's "Mr JOULE's equivalent", p. 209

print("1. Rankine (66.) with kappa = 0, 140 and 30 C (p. 208)")
t1, t2 = 140.0, 30.0
tau1, tau0 = t1 + A_R, t2 + A_R
check("tau_1 = 140 + 274.6 (printed 414.6)", tau1, 414.6, 1e-9)
check("tau_0 = 30 + 274.6 (printed 304.6)", tau0, 304.6, 1e-9)
r_rank = (tau1 - tau0) / tau1
check("Pi/H_1 = 110/414.6 (printed 0.2653)", r_rank, 0.2653, 5e-5)

print("\n2. Thomson's 0.2713: 1 - exp(-439.9/1390) (supplementary table, p. 279)")
r_thom = 1 - math.exp(-439.9 / J_T)
check("1 - exp(-439.9/1390) (printed .271 and 0.2713)", r_thom, 0.2713, 5e-5)
check("ratio 0.2713/0.2653", 0.2713 / 0.2653, 1.0226, 5e-5)
check("difference 0.2713 - 0.2653", 0.2713 - 0.2653, 0.0060, 1e-9)

print("\n3. Thomson (12) with E = 0.00366, H = 1, S = 140, T = 30")
a_T = 1 / E_T
check("1/E = 1/0.00366", a_T, 273.224, 5e-4)
r_joule_T = (t1 - t2) / (a_T + t1)
check("(S - T)/(1/E + S)", r_joule_T, 0.2662, 5e-5)
r_joule_C = (t1 - t2) / (273.0 + t1)
check("(S - T)/(273 + S), Clausius's a", r_joule_C, 0.2663, 5e-5)
part_a = r_joule_T - r_rank
part_mu = r_thom - r_joule_T
check("part of the difference from the value of a", part_a, 0.0009, 5e-5)
check("part of the difference from mu of steam against J/(a+t)", part_mu,
      0.0051, 5e-5)
check("sum of the two parts = 1 - exp(...) - 110/414.6", part_a + part_mu,
      r_thom - r_rank, 1e-12)

print("\n4. The kappa that would make (66.) give 0.2713 (comparison by this book)")
kappa = tau1 - (tau1 - tau0) / 0.2713
check("kappa = 414.6 - 110/0.2713", kappa, 9.14, 5e-3)

print("\n5. Rankine's table, p. 209 (columns 6 and 7)")
rows = [  # name, t1, t0, col4, col5, printed col6, printed col7
    ("first ideal example", 144.1, 81.7, 568.7, 83.2, 0.1463, 0.1490),
    ("second ideal example", 170.9, 100.0, 558.6, 86.3, 0.1545, 0.1592),
    ("Wicksteed F, calculation", 135.2, 30.0, 617.7, 71.2, 0.1153, 0.2567),
    ("Wicksteed F, observation", 135.2, 30.0, 617.7, 73.23, 0.1185, 0.2567),
]
for name, a1, a0, c4, c5, p6, p7 in rows:
    T1, T0 = a1 + A_R, a0 + A_R
    c6 = c5 / c4
    c7 = (T1 - T0) / T1
    print("   %-26s tau1 %.1f tau0 %.1f col6 %.5f col7 %.5f" %
          (name, T1, T0, c6, c7))
    check("   col 6 " + name, c6, p6, 1.0e-4)
    check("   col 7 " + name, c7, p7, 1.0e-4)
print("   note: 73.23/617.7 = %.5f, printed 0.1185 (cut, not rounded)"
      % (73.23 / 617.7))
print("   note: 70.9/445.5 = %.5f, printed 0.1592" % (70.9 / 445.5))
check("F: col6/col7 by calculation (less than half)", 0.1153 / 0.2567,
      0.449, 5e-4)
check("F: col6/col7 by observation", 0.1185 / 0.2567, 0.462, 5e-4)

print("\n6. Column 4 of p. 209 reproduced by lambda(t1) - t0, D14.2 "
      "(this book's reconstruction; the rule is not printed)")
for name, a1, a0, c4, c5, p6, p7 in rows[:3]:
    lam = 606.5 + 0.305 * a1 - a0
    check("   606.5 + 0.305 t1 - t0, " + name, lam, c4, 0.06)

print("\n7. Column 5 from the duty of art. IX, p. 200, divided by 1389.6")
check("98940/1389.6 (printed 71.2)", 98940 / J_R, 71.2, 0.005)
check("101756/1389.6 (printed 73.23)", 101756 / J_R, 73.23, 0.005)
check("772 x 1.8 = 1389.6", 772 * 1.8, 1389.6, 1e-9)

print("\n8. p. 210: Carnot's law between 107.26 and 74.66 C")
T1, T0 = 107.26 + A_R, 74.66 + A_R
check("tau_1 = 381.86", T1, 381.86, 1e-9)
check("tau_0 = 349.26", T0, 349.26, 1e-9)
check("(tau1 - tau0)/tau1 (printed 0.08542)", (T1 - T0) / T1, 0.08537, 5e-6)
check("564.5 x 0.08542 (printed 48.22)", 564.5 * 0.08542, 48.22, 5e-3)
check("564.5 x 0.08537", 564.5 * (T1 - T0) / T1, 48.19, 5e-3)
check("48.22 + 23.14 (printed 71.36)", 48.22 + 23.14, 71.36, 1e-9)

print("\n9. mu = J/(a+t) at 100 C in the three forms (17.140)")
check("Thomson (11): J E/(1+E t), J=1390, E=0.00366, t=100",
      J_T * E_T / (1 + E_T * 100), 3.724, 5e-4)
check("Rankine: J/tau, J=1389.6, tau=374.6", J_R / (100 + A_R), 3.7096, 5e-4)
check("Clausius: 1/C with C = A(a+t), 1/A = 1390 ft, a=273",
      J_T / 373.0, 3.7265, 5e-4)

print("\n10. Experiment F inputs (art. IX, p. 200)")
check("9.493 x 94 x 98940 (printed 88,288,000)", 9.493 * 94 * 98940,
      88288000, 500)
check("9.493 x 94 x 101756 (printed 90,801,000)", 9.493 * 94 * 101756,
      90801000, 500)

bad = [n for n, ok in checks if not ok]
print("\n%d checks, %d failed" % (len(checks), len(bad)))
assert not bad, bad
print("PASS")
