"""Recompute the printed numbers of Nernst, Z. phys. Chem. 2 (1888) 613-637.
All inputs are transcribed from the page images (item sim_zeitschrift_physikalische_chemie_1888_2)."""
import math

# constants as printed
P0_0C = 23080.0                      # kg-weight/cm^2, p. 616
assert abs(22350 * 1.033 - P0_0C) < 10
print("K prefactor 23080*8.64e4 =", P0_0C * 8.64e4, "(printed 1.99e9)")
J1 = 1 / (1.063e-5 * 0.1037 * 981000 * 1.037e-4)
print("J*u (eq. 3) =", J1, "(printed 0.8917e4)")
print("1/J1 =", 1 / J1, "(printed 1.121e-4)")
p0_18 = P0_0C * (1 + 0.00367 * 18)
pref = 1.121e-4 * 8.64e4 * 2 * p0_18
print("p0(18) =", p0_18, " prefactor of uv/(u+v), eq.(10):", pref, "(printed 0.04768e7)")
# modern check: D = 2RT/F^2 * l+ l-/(l+ + l-); in Nernst's u, v (mercury units)
R, F, T = 8.314462618, 96485.33212, 291.15
print("eq.(16): R*273/F =", R * 273.15 / F, "V (printed 0.0235); p0 cgs =", 1.037e-4 * 23100 * 981000)

print("\nTab. 1 and 2: K = 1.99e9 (1+0.00367 t)/k")
tab12 = [("Harnstoff", 7.5, .81, 2.5), ("Chloralhydrat", 9, .55, 3.8), ("Mannit", 10, .38, 5.5),
         ("Caramel", 10, .047, 44), ("Albumin", 13, .063, 33), ("Rohrzucker", 9, .312, 6.7),
         ("Gerbsaeure", 10, .101, 20), ("Arab. Gummi", 10, .130, 16)]
for name, t, k, printed in tab12:
    c = 1.99e9 * (1 + .00367 * t) / k / 1e9
    print(f"  {name:14s} t={t:5} k={k:5} printed {printed:5}  computed {c:6.2f}  no-T {1.99/k:6.2f}")

# mobilities x1e7, p. 626
U = dict(K=60, NH4=58, Na=37, Li=28, Ag=49, H=315)
V = dict(Cl=63, I=64, NO3=56, ClO3=49, Ac=30, OH=166, Br=64, COOH=43, BzS=27)


def theor(c, a):
    u, v = U[c], V[a]
    return u * v / (u + v) * 0.04768


# (salt, cation, anion, acid_or_base, rows(observer, t, k, k18_printed), mean, theor, diff)
T3 = [
    ("HCl", "H", "Cl", True, [("Sche", 0, 1.39, 2.45), ("Sche", 5, 1.55, 2.25), ("Sche", 11, 1.84, 2.21)], 2.30, 2.49, -.26),
    ("HNO3", "H", "NO3", True, [("Sche", 5.5, 1.53, 2.19), ("Sche", 8.5, 1.74, 2.25), ("Sche", 9, 1.73, 2.21)], 2.22, 2.27, -.03),
    ("KOH", "K", "OH", True, [("Sche", 13.5, 1.66, 1.85)], 1.85, 2.10, -.25),
    ("NaOH", "Na", "OH", True, [("Sche", 8, 1.06, 1.40)], 1.40, 1.45, -.05),
    ("NaCl", "Na", "Cl", False, [("Sche", 6, .76, 1.11), ("deHeen", 18, 1.16, 1.16), ("GrSt", 9.5, .93, 1.19),
                                 ("Wrobl", 8.5, .66, .88), ("Schu", 9.2, .82, 1.07), ("Schu", 14.6, .92, 1.01),
                                 ("Schu", 17.2, 1.02, 1.04)], 1.08, 1.12, -.04),
    ("NaBr", "Na", "Br", False, [("Schu", 10, .87, 1.10), ("Schu", 13, .96, 1.10)], 1.10, 1.13, -.02),
    ("NaI", "Na", "I", False, [("Schu", 8.2, .78, 1.05)], 1.05, 1.12, -.07),
    ("NaNO3", "Na", "NO3", False, [("Sche", 12, .86, 1.03)], 1.03, 1.06, -.03),
    ("Na formate", "Na", "COOH", False, [("Sche", 8.8, .72, .95)], .95, .95, 0.0),
    ("Na acetate", "Na", "Ac", False, [("Sche", 4.5, .52, .80), ("Sche", 14.5, .69, .76)], .78, .79, -.01),
    ("Na benzenesulf.", "Na", "BzS", False, [("Sche", 14.5, .67, .74)], .74, .74, 0.0),
    ("KCl", "K", "Cl", False, [("Schu", 18.8, 1.32, 1.29)], 1.29, 1.47, -.18),
    ("KBr", "K", "Br", False, [("Schu", 10.6, 1.21, 1.50), ("Schu", 20.5, 1.39, 1.31)], 1.40, 1.48, -.08),
    ("KI", "K", "I", False, [("Schu", 15.8, 1.26, 1.34), ("Schu", 13.3, 1.18, 1.34)], 1.34, 1.48, -.14),
    ("KNO3", "K", "NO3", False, [("deHeen", 18, 1.24, 1.24), ("Sche", 7, .92, 1.30), ("Schu", 8, .79, 1.06),
                                 ("Schu", 13.8, .95, 1.07), ("Schu", 21.7, 1.38, 1.26)], 1.22, 1.38, -.16),
    ("NH4Cl", "NH4", "Cl", False, [("Sche", 17.5, 1.31, 1.33), ("Schu", 20.5, 1.34, 1.26)], 1.30, 1.44, -.143),
    ("LiCl", "Li", "Cl", False, [("Schu", 5.4, .65, .93), ("Schu", 8.8, .76, 1.00)], .97, .92, .05),
    ("LiBr", "Li", "Br", False, [("Schu", 8.1, .78, 1.05)], 1.05, .93, .12),
    ("LiI", "Li", "I", False, [("Schu", 9.9, .80, 1.01), ("Schu", 13.2, .77, .88)], .94, .93, .01),
    ("AgNO3", "Ag", "NO3", False, [("Sche", 3.5, .81, 1.31), ("Sche", 7.5, .90, 1.23)], 1.27, 1.25, .02),
]
print("\nTab. 3")
devs = []
for name, c, a, acid, rows, mean, th, diff in T3:
    coef = .024 if acid else .026
    obs = {}
    for o, t, k, k18 in rows:
        calc = k / (1 + coef * (t - 18))
        obs.setdefault(o, []).append(k18)
        if abs(calc - k18) > 0.0105:
            print(f"  {name}: row {o} t={t} k={k}: k18 printed {k18}, computed {calc:.3f}")
    m = sum(sum(x) / len(x) for x in obs.values()) / len(obs)
    tc = theor(c, a)
    flag = []
    if abs(m - mean) > .0105: flag.append(f"mean computed {m:.3f}")
    if abs(tc - th) > .0075: flag.append(f"theor computed {tc:.3f}")
    if abs((mean - th) - diff) > .0105: flag.append(f"diff: mean-theor = {mean-th:+.2f}")
    print(f"  {name:16s} mean {mean:5.2f} theor {th:5.2f} ({tc:.3f}) diff {diff:+.3f} "
          f"rel {(mean/th-1)*100:+5.1f}% " + "; ".join(flag))
    devs.append((name, c, mean - th, mean / th - 1))
n = len(devs)
print(f"salts {n}; mean signed rel dev {100*sum(d[3] for d in devs)/n:+.1f}%; "
      f"mean abs rel dev {100*sum(abs(d[3]) for d in devs)/n:.1f}%; max abs "
      f"{100*max(abs(d[3]) for d in devs):.1f}%; negative {sum(d[2]<0 for d in devs)}")
print("K salts observed minus theory:", [round(d[2], 2) for d in devs if d[1] == "K"])
assert all(d[2] < 0 for d in devs if d[1] == "K")   # p. 629 prose says 'larger'

print("\nTemperature coefficients, pp. 624-625")
print("  KNO3", 2.65 * (1 - .0127 * 42), 2.65 * .0127 / (2.65 * (1 - .0127 * 42)))
print("  NaCl", 2.35 * (1 - .0121 * 42), 2.35 * .0121 / (2.35 * (1 - .0121 * 42)))
print("  Schumeister mean", (.02 + .027 + .03) / 3, " Weber", .0557 / (1 + .0557 * 18))
print("  KCl correction", 1216 / 1047)
for name, c, a, au, av in [("salt", "K", "Cl", .022, .022), ("HCl", "H", "Cl", .015, .022), ("KOH", "K", "OH", .022, .018)]:
    u, v = U[c], V[a]
    al = (u * au + v * av) / (u + v)
    print("  theory", name, au + av - al + .0034)

print("\nTab. 4, 5 and p. 633: ratio of ion velocities")
for a, b, pr in [(V['Cl'], V['NO3'], 1.12), (V['Br'], V['NO3'], 1.14), (V['I'], V['NO3'], 1.14),
                 (U['K'], U['NH4'], 1.03), (U['Ag'], U['Na'], 1.32), (U['K'], U['Na'], 1.62),
                 (U['NH4'], U['Na'], 1.57), (U['H'], U['K'], 5.3)]:
    print(f"  {a}/{b} = {a/b:.3f} printed {pr}")
    assert abs(a / b - pr) < .06
print("PASS")
