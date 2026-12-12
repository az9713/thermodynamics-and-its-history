# ponytail: S6c check for chapter 10. Replaces the "modern atomic weights from memory" comparison of ch10-avogadro.md section 9(c) and flag 8 of its summary.
# Avogadro's printed molecule masses (Journal de physique 73, July 1811; unit: one molecule of hydrogen gas = 1) against modern molecular masses
# computed from the conventional standard atomic weights of IUPAC (abridged table "Atomic Weights of the Elements 2023", CIAAW,
# https://iupac.qmul.ac.uk/AtWt/ ; the table is based on the 2021 table, Prohaska et al., Pure Appl. Chem. 94 (2022) 573). The page was read by the S6c agent on 2026-12-12.
# Label of the comparison: [comparison by this book]. The molecular formulae (H2, O2, N2, Cl2 diatomic) are modern knowledge, not Avogadro's.
# Run from the book root: python -X utf8 code/ch10/ch10_modern_masses.py
AW = {"H": 1.0080, "N": 14.007, "O": 15.999, "Cl": 35.45}   # conventional values of the abridged table (H 1.0080(2), N 14.007(1), O 15.999(1), Cl 35.45(1))
def M(f):  # f = dict element -> count
    return sum(AW[e] * n for e, n in f.items())
H2 = M({"H": 2})
# (name, formula, printed value, page of the Journal; all numbers read on the page image by the S6b agent, p. 59 and p. 65 also by the S6c agent)
rows = [("oxygen, molecule", {"O": 2}, 15.074, 59),
        ("azote, molecule", {"N": 2}, 13.238, 60),
        ("water, molecule after the division", {"H": 2, "O": 1}, 8.537, 63),
        ("ammonia", {"N": 1, "H": 3}, 8.119, 64),
        ("nitrous gas", {"N": 1, "O": 1}, 14.156, 63),
        ("oxide of azote", {"N": 2, "O": 1}, 20.775, 63),
        ("oxymuriatic gas (chlorine)", {"Cl": 2}, 33.74, 70)]
diffs = []
print("body | printed | modern M/M(H2) | printed/modern - 1")
for name, f, printed, page in rows:
    modern = M(f) / H2
    d = printed / modern - 1
    diffs.append(d)
    print(f"{name} (p. {page}) | {printed} | {modern:.3f} | {100 * d:+.2f} %")
lo, hi = min(diffs), max(diffs)
print(f"range of printed/modern - 1: {100 * lo:+.2f} % to {100 * hi:+.2f} % over {len(rows)} bodies")
# the summary of the agent said "4.5 to 5.0 per cent below" (3 bodies only: oxygen, azote, water). The seven bodies give 3.9 to 5.0.
assert all(d < 0 for d in diffs)
assert -0.0505 < lo < -0.0500 and -0.0395 < hi < -0.0385
three = [diffs[0], diffs[1], diffs[2]]
assert -0.0505 < min(three) < -0.0500 and -0.0450 < max(three) < -0.0440
# a common offset: the ratios among the other gases agree much better than the ratios to hydrogen
r_essay = 15.074 / 13.238; r_mod = M({"O": 2}) / M({"N": 2})
print(f"O2/N2: printed {r_essay:.4f}, modern {r_mod:.4f}, difference {100 * (r_essay / r_mod - 1):+.2f} %")
assert abs(r_essay / r_mod - 1) < 0.0035
r2 = 15.074 / 8.537; r2m = M({"O": 2}) / M({"H": 2, "O": 1})
print(f"O2/H2O: printed {r2:.4f}, modern {r2m:.4f}, difference {100 * (r2 / r2m - 1):+.2f} %")
assert abs(r2 / r2m - 1) < 0.006
# Dalton 1808 (Part I, Plate IV; chapter 9): oxygen 7 and azote 5 on hydrogen = 1, as ATOM ratios (O/H and N/H) against the modern atom ratios
ao, an = AW["O"] / AW["H"], AW["N"] / AW["H"]
print(f"Dalton 1808: oxygen 7 against {ao:.3f}: {100 * (7 / ao - 1):+.1f} %; azote 5 against {an:.3f}: {100 * (5 / an - 1):+.1f} %")
assert abs(100 * (7 / ao - 1) + 55.9) < 0.05 and abs(100 * (5 / an - 1) + 64.0) < 0.05
# reading by this book: a single low factor of about 5 per cent on the hydrogen unit would give the pattern (the essay's hydrogen density 0,07321, air = 1, enters every mass).
# The modern density of hydrogen against air is not computed here (the composition of air is not in the IUPAC table); the statement is an inference from the pattern, not a measurement.
print("PASS")
