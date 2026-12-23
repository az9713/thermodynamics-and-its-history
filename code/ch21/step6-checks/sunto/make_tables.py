"""Write part 08 (section 5: tables with arithmetic) from the data in law_of_atoms.py and molecular_weights.py.
usage: python -X utf8 -I make_tables.py"""
import io, contextlib, importlib.util
from fractions import Fraction as F
D = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/code/ch21/step6-checks/sunto/")
def load(name):
    spec = importlib.util.spec_from_file_location(name, D + name + ".py")
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m
L = load("law_of_atoms")
def fr(x):
    x = F(str(x))
    return str(x.numerator) if x.denominator == 1 else f"{float(x):g}"
out = []
w = out.append
w("## 5. Tables with arithmetic (typed by me from the page images of the 1910 translation: IMG; the arithmetic is by `law_of_atoms.py` and `molecular_weights.py`, exact fractions; decimal points are written \".\" for the print's raised dot)")
w("")
# T1
T1 = [("Hydrogen","1","2"),("Oxygen, ordinary","16","32"),("Oxygen, electrised","64","128"),("Sulphur below 1000°","96","192"),
      ("Sulphur above 1000°","32","64"),("Chlorine","35.5","71"),("Bromine","80","160"),("Arsenic","150","300"),
      ("Mercury","100","200"),("Water","9","18"),("Hydrochloric Acid","18.25","36.50"),("Acetic Acid","30","60")]
w("### T1 (p. 7, head \"PP. 325-6]\"; IMG; 12 rows): the molecular weights on the two scales")
w("Column heads (IMG): \"Densities or weights of one volume, the volume of Hydrogen being made = 1, i.e., weights of the molecules referred to the weight of a whole molecule of Hydrogen taken as unity\"; \"Densities referred to that of Hydrogen = 2, i.e., weights of the molecules referred to the weight of half a molecule of Hydrogen taken as unity.\" Footnotes: * on \"Sulphur above 1000°\" (Bineau); † on 36.50.")
w("| row | substance | H = 1 (printed) | H = 2 (printed) | H=1 column x 2 | difference |")
w("|---|---|---|---|---|---|")
for i, (n, a, b) in enumerate(T1, 1):
    p = F(a) * 2
    w(f"| {i} | {n} | {a} | {b} | {fr(p)} | {fr(F(b) - p)} |")
w("")
w("Result: 12 of 12 rows have column 2 = 2 x column 1 with difference 0. The factor 2 is the ratio of the two units (whole molecule of hydrogen against half a molecule). Air factors (p. 6): 14.438 x 2 = 28.876 against the printed 28.87 (difference 0.006: the printed number is cut, not rounded: 28.876 would round to 28.88).")
w("")
# T2
w("### T2 (p. 9, head \"P. 327]\"; IMG; 34 rows): the weight of the molecule and the weights of its components (unit: half a molecule of hydrogen = 1)")
w("| row | substance | molecular weight (printed) | components as printed | sum | difference |")
w("|---|---|---|---|---|---|")
for i, (n, mw, comp) in enumerate(L.T2, 1):
    s = sum(F(str(v)) for v in comp.values())
    cs = "; ".join(f"{fr(v)} {k}" for k, v in comp.items())
    w(f"| {i} | {n} | {fr(mw)} | {cs} | {fr(s)} | {fr(F(str(mw)) - s)} |")
w("")
w("Result: 34 of 34 rows: sum of the printed components = printed molecular weight (difference 0 in every row). Rows 1 to 12 are the simple bodies (one element, the component equals the weight); rows 13 to 34 are compounds. (The sulphur row above 1000° has a \"(?)\" in the Italian text, SEC.)")
w("")
# T3
w("### T3 (p. 11, head \"pp. 328-9]\"; IMG; 14 rows): hydrogen in each molecule; unit 1 = the quantity in the molecule of hydrochloric acid")
w("| row | one molecule of ... | contains of hydrogen | multiple of 1 |")
w("|---|---|---|---|")
for i, ((n, q), m) in enumerate(zip(L.T3, L.T3_printed_mult), 1):
    w(f"| {i} | {n} | {q} | {m} |")
w("")
w("Result: 14 of 14 quantities are whole multiples of 1 (the print's own \"x 1, x 2 ...\" column agrees). Smallest = 1 (HCl, HBr, HI, HCN); the quantities used: 1, 2, 3, 4, 6, 10.")
w("")
# T4 T5
w("### T4 (p. 12; IMG; 5 rows): oxygen, unit 16 (the quantity in the molecule of water)")
w("| row | one molecule of ... | oxygen | multiple of 16 |")
w("|---|---|---|---|")
for i, (n, q, m) in enumerate(L.T4, 1):
    w(f"| {i} | {n} | {q} | {m} (16 x {m} = {16*m}) |")
w("")
w("Result: 5 of 5 rows: whole multiples of 16 (1, 2, 8). The print says: 16 is \"half of that contained in the molecule of free oxygen, and an eighth part of that contained in the molecule of electrised oxygen (ozone)\".")
w("")
w("### T5 (p. 12; IMG; 5 rows): chlorine, unit 35.5 (the quantity in the molecule of hydrochloric acid)")
w("| row | one molecule of ... | chlorine | multiple of 35.5 |")
w("|---|---|---|---|")
for i, (n, q, m) in enumerate(L.T5, 1):
    w(f"| {i} | {n} | {fr(q)} | {m} (35.5 x {m} = {fr(F('35.5')*m)}) |")
w("")
w("Result: 5 of 5 rows: whole multiples of 35.5 (1, 2, 2, 3, 4).")
w("")
# T6
w("### T6 (p. 15, head \"PP. 332-3]\"; IMG; 7 rows): carbon, unit 12")
w("| row | substance | molecular weight | formula (as printed, indices raised) | carbon | multiple of 12 |")
w("|---|---|---|---|---|---|")
for i, (n, mw, comp, fm) in enumerate(L.T6, 1):
    s = sum(F(str(v)) for v in comp.values())
    w(f"| {i} | {n} | {mw} | {fm} | {comp['C']} | {fr(F(comp['C'])/12)} |")
w("")
w("Result: 7 of 7 rows: carbon = 12 x (1, 1, 1, 1, 2, 3, 4); sums of the rows agree with the molecular weights (T6 inside `law_of_atoms.py`). The molecule of free carbon is not in the table (no vapour density; p. 14).")
w("")
# T7
w("### T7 (p. 16, head \"[PP. 333-4\"; IMG; 10 rows): atoms and molecules; symbols of the molecules (a second kind of symbol, glyphs not reproduced) and of the atoms; weights")
w("| row | name | atomic symbol (second column) | weight |")
w("|---|---|---|---|")
for i, (n, wt, comp, fm) in enumerate(L.T7, 1):
    w(f"| {i} | {n} | {fm} | {wt} |")
w("")
w("Result: 10 of 10 rows: weights are the sums of the atomic weights in the symbol (H 1, O 16, S 32): H² = 2, O² = 32, O⁸ = 128, S² = 64, S⁶ = 192, H²O = 18, H²S = 34. The row \"Molecule of Sulphur above 1000° (Bineau)\" carries the print's name Bineau.")
w("")
# T8
w("### T8 (p. 19, head \"P. 336]\"; IMG; 4 rows): atoms of the halogens and of hydrogen = half a molecule = weight of ½ volume")
w("| row | text | symbol | weight |")
w("|---|---|---|---|")
for i, (s, wt) in enumerate([("H", "1"), ("Cl", "35.5"), ("Br", "80"), ("I", "127")], 1):
    w(f"| {i} | Weight of the atom of {dict(H='Hydrogen',Cl='Chlorine',Br='Bromine',I='Iodine')[s]} or half a molecule represented by the weight of ½ volume | {s} | {wt} |")
w("")
w("Result: the molecules (T1) are 2, 71, 160, 254 = 2 x (1, 35.5, 80, 127): 4 of 4 rows.")
w("")
# T9
w("### T9 (p. 20, head \"[P, 337\", set sideways; IMG; 17 rows): the chlorides, bromides, iodides: weight of the molecule, composition, formula (unit: the atom of hydrogen = 1)")
w("| row | substance | molecular weight | components | sum | formula |")
w("|---|---|---|---|---|---|")
for i, (n, mw, comp, fm) in enumerate(L.T9, 1):
    s = sum(F(str(v)) for v in comp.values())
    cs = "; ".join(f"{fr(v)} {k}" for k, v in comp.items())
    w(f"| {i} | {n} | {fr(mw)} | {cs} | {fr(s)} | {fm} |")
w("")
w("Result: 17 of 17 rows: sums agree with the molecular weights. Chlorine in the rows is a whole multiple of 35.5: 35.5 x (1, 2, 3, 4, 6) = 35.5, 71, 106.5, 142, 213. The table's own head says the unit is \"the weight of the atom of Hydrogen taken as unity, i.e., the common unit adopted for the weights of atoms and of molecules\". Rows with an element that occurs once in the table (B, Sn, Ti, Si, Zr, Al, Cr, and Hg and Fe, which repeat the same quantity) do not show the law of atoms by themselves: with one quantity the ratio to the printed atom is trivially whole (the table cannot show that the atom is not smaller).")
w("")
# law of atoms summary
w("### Law-of-atoms check over all the rows (`law_of_atoms.py`: 92 rows over T2, T3 to T7, T9 (68 sums, 24 multiples); the ratio of each printed quantity to the base)")
quant = {}
for tab, rows in (("T2", L.T2), ("T6", L.T6), ("T9", L.T9), ("T7", L.T7)):
    for r in rows:
        for el, q in r[2].items():
            quant.setdefault(el, []).append((tab, r[0], F(str(q))))
w("| element | base (printed atom, or smallest quantity: agent) | rows | distinct quantities | ratios not whole |")
w("|---|---|---|---|---|")
for el, lst in quant.items():
    atom = L.PRINTED_ATOM.get(el)
    vals = [q for _, _, q in lst]
    base = atom if atom is not None else min(vals)
    bad = [(t, n, q) for t, n, q in lst if (q / base).denominator != 1]
    dist = sorted(set(vals))
    bs = "; ".join(f"{n} ({t}): {fr(q)} / {fr(base)} = {q/base}" for t, n, q in bad) or "none"
    w(f"| {el} | {fr(base)} ({'printed' if atom is not None else 'smallest, agent'}) | {len(lst)} | {', '.join(fr(v) for v in dist)} | {bs} |")
w("")
w("**FLAG: phosphorus.** The free molecule has 124 (T2, \"Phosphorus 124\") and the compounds have 32 (phosphuretted hydrogen 35 = 32 + 3; protochloride 138.5 = 106.5 + 32). 124 / 32 = 31/8 = 3.875: not a whole number. With 31 the molecule would be 4 x 31 = 124 and the compounds 32 would not be whole multiples of 31. The print's own footnote † (p. 7) says that the densities are \"approximate\" and are \"brought into harmony\" with the chemical data; the footnote is on 36.50, not on 124. The print does not remark on the phosphorus row. The Italian text (SEC) has the same 124. So the table as printed does not show the law for phosphorus; the print does not say so.")
w("")
w("**Other limits of the table (agent's reading, from the rows):** (1) the quantities are those of the table; the analyses behind them are not cited (p. 8). (2) For Hg, Fe, B, Sn, Ti, Si, Zr, Al, Cr only one quantity appears, so the table does not test whether the atom is smaller. (3) For N the quantities are 14 and 28; for As 75 and 300; both whole. (4) For carbon the whole set is 12, 24, 36, 48 (T2, T6): whole multiples of 12. (5) For S the set is 32, 64, 192: whole multiples of 32. (6) Carbon is never shown free in a table (no vapour density).")
w("")
# T10-T14
w("### T10 (p. 43, head \"p. 356]\"; IMG): \"DIRECT COMBINATION\", transcribed in full (the one survey table in full)")
w("Left column head: \"Of the Monatomic Metallic Radicals with the Halogens.\" Right column head: \"Of the Biatomic Metallic Radicals with the Halogens.\"")
w("| left (monatomic) | right (biatomic) |")
w("|---|---|")
w("| \\*H² + Cl² = 2 HCl; 1 molecule of hydrogen, 1 molecule of chlorine, 2 molecules of hydrochloric acid | Hg + Cl² = HgCl²; 1 molecule of mercury, 1 molecule of chlorine, 1 molecule of bichloride of mercury |")
w("| K² + Cl² = 2 KCl; 1 molecule of potassium, 1 of chlorine, 2 molecules of chloride of potassium | Zn + Cl² = ZnCl²; 1 molecule of zinc, 1 of chlorine, 1 molecule of chloride of zinc |")
w("| †(CH³)² + Cl² = 2 CH³Cl; 1 molecule of methyl, 1 of chlorine, 2 molecules of chloride of methyl | C²H⁴ + Cl² = C²H⁴Cl²; 1 molecule of ethylene, 1 of chlorine, 1 molecule of chloride of ethylene |")
w("| (Rⁱ_m)² + Cl² = 2 RⁱmCl | Rⁱⁱ_m + Cl² = Rⁱⁱ_mCl² |")
w("| \"Apparent direct combination, in reality molecular double decomposition, in virtue of which two molecules of different kinds give two of the same kind.\" | \"True direct combination or union of two different entire molecules into a single molecule.\" |")
w("Footnotes are in the page map (p. 43). Arithmetic: left, 1 + 1 = 2 molecules out of 2 in; right, 1 + 1 = 1 (two molecules in, one out): the table's point is that a monatomic radical gives 2 molecules and a biatomic radical gives 1.")
w("")
w("### T11 to T14 (listed by title and page; IMG for the pages read)")
w("| table | page | title as printed | rows |")
w("|---|---|---|---|")
w("| T11 | 44 (head \"[p. 357\", sideways) | \"SUBSTITUTIONS IN CHLORIDES, BROMIDES, AND IODIDES\": \"Of one Monatomic Metallic Radical for another\" / \"Of one Biatomic Metallic Radical for a Monatomic\" | 3 reactions and the general line on each side (K² + 2 HCl = H² + 2 KCl; H² + 2 AgCl = Ag² + 2 HCl; Ag² + 2 HI = H² + 2 AgI; Zn + 2 HCl = H² + ZnCl²; Zn + 2 AgCl = Ag² + ZnCl²; Hg + 2 HI = H² + HgI²) |")
w("| T12 | 46 (head \"[p. 359\", sideways) | \"SUBSTITUTION IN THE ACIDS HX, AND IN GENERAL IN THE SALTS RⁱmX\": monatomic for monatomic / biatomic for monatomic | 2 reactions and the general line on each side (K² + 2 HAzO³; Na² + 2 HC²H³O²; Zn + 2 HAzO³; Zn + 2 HC²H³O²) |")
w("| T13 | 48 (head \"[P. 361\", sideways) | \"MUTUAL SUBSTITUTION OF THE COMPOUNDS CONTAINING A MONATOMIC RADICAL, RⁱmX\": with the chlorides of the monatomic radicals / of the biatomic radicals | 3 reactions and the general line on each side (see the page map) |")
w("| T14 | 53 (head \"pp. 365-6]\") | \"DOUBLE DECOMPOSITIONS OF HYDRATED SULPHURIC ACID, H²SO⁴\": with the monochlorides RⁱmCl / with the bichlorides RⁱⁱmCl² | 3 reactions on each side: 2 NaCl + H²SO⁴ = 2 HCl + Na²SO⁴; 2 NaCl + Ag²SO⁴ = 2 AgCl + Na²SO⁴; 2 C²H⁵Cl + Ag²SO⁴ = 2 AgCl + (C²H⁵)²SO⁴; HgCl² + H²SO⁴ = 2 HCl + HgSO⁴; HgCl² + Ag²SO⁴ = 2 AgCl + HgSO⁴; C²H⁴Cl² + Ag²SO⁴ = 2 AgCl + C²H⁴SO⁴ |")
w("The tables on pp. 22, 28 to 30 (specific heats) are task `heats`'s: p. 22 has 3 rows (bromine, iodine, mercury: 80 x 0.08432 = 6.7456 against the printed 6.74560; 127 x 0.05412 = 6.87324; 200 x 0.03241 = 6.482); the others are listed by page in the page map (section 4, pp. 22 to 31).")
open((__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/08-tables.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("written", len(out), "lines")
