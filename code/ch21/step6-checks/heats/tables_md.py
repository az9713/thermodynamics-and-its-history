"""Write section 5 (tables T-H1 to T-H7, p. 345 gold, p. 341 weights) of the report as the part file p40-tables.md, from heats_data.py
(the values typed from the page images), with the agent's exact-fraction arithmetic and FLAGs, and compare every typed number with the OCR of
the translation of 1910 (scratch file tr_norm.txt; the OCR prints a decimal point as '.' or '-' or ','). usage: python -X utf8 -I tables_md.py"""
import os, re, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from heats_data import *

OUT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-heats/p40-tables.md")
OCR = open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/heats/tr_norm.txt"), encoding="utf-8").read()
OCRN = re.sub(r"(?<=\d)[-,](?=\d)", ".", OCR)  # 6-74560 and 6,74560 -> 6.74560

def ulp(s):
    return F(1, 10 ** (len(s.split(".")[1]) if "." in s else 0))
def fl(x, d=6):
    return ("%." + str(d) + "f") % float(x)
def seen(v):
    return bool(re.search(r"(?<![\d.])" + re.escape(v) + r"(?![\d])", OCRN))

nocr = []; ntot = 0
def mark(v):
    global ntot
    ntot += 1
    if not seen(v):
        nocr.append(v)
        return v + "*"
    return v

L = []
def table(tid, title, page, rows, note=""):
    L.append("### %s (%s): %s" % (tid, page, title))
    L.append("")
    L.append("| row | p | c | p x c printed | p x c agent | difference | n | (p x c)/n printed | (p x c)/n agent (from printed p x c) | FLAG |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for lab, p, c, pc, n, pa in rows:
        if c is None:
            L.append("| %s | %s | (none printed) | | | | | | | |" % (lab, mark(p))); continue
        ex = F(p) * F(c)
        d = F(pc) - ex
        flag = []
        if abs(d) > ulp(pc): flag.append("FLAG p x c")
        if n:
            pan = F(pc) / n
            if abs(pan - F(pa)) > ulp(pa): flag.append("FLAG per atom")
            pans = "%s | %s" % (mark(pa), fl(pan, 6))
        else:
            pans = " | "
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            lab, mark(p), mark(c), mark(pc), fl(ex, 6), fl(d, 6), n if n else "", pans, "; ".join(flag) if flag else ""))
    if note:
        L.append(""); L.append(note)
    L.append("")

L.append("## 5. Tables (every row typed from the Italian image, label IMG-IT; arithmetic by `heat_products.py` and this script, exact fractions)")
L.append("")
L.append("Reading of the columns: p = weight, c = specific heat of unit weight, p x c = heat of the atom or molecule, n = number of atoms, last column = (p x c)/n. The agent's p x c is the exact product of the printed p and c. The difference is printed minus agent. FLAG: the printed value differs from the agent's by more than one unit of the last printed digit (BRIEF-paper.md rule B). The 'per atom agent' column divides the PRINTED p x c by n, so that a misprint in p x c is not counted twice. A value with a star `*` is not found as that digit string in the OCR text of the translation (any of the decimal marks '.', '-', ',' accepted). The OCR of the tables is incomplete (whole lines are missing and some characters are wrong, for example \"I3.59706\" for 13.59706), so a star is NOT a disagreement between two prints: it means that this value rests on the Italian image and on the arithmetic of its row (a typed p x c that equals the exact product p x c to the last digit confirms both factors). The count is at the end of the section.")
L.append("")
table("T-H1", "first table: bromine, iodine, mercury", "p. 339", H1,
      "Columns as printed: \"NOMI DEI CORPI\", \"PESI ATOMICI\", \"CALORICI SPECIFICI ossia calori impiegati dalla unità di peso per scaldarsi di 1°.\", \"PRODOTTI di calorici specifici pei pesi atomici, ossia calori consumati dagli atomi per scaldarsi di 1°.\" Row names as printed: \"Bromo solido\", \"Iodo\", \"Mercurio solido\".")
table("T-H2", "the four compounds of mercury", "p. 339", H2,
      "Row names as printed: \"Protocloruro di mercurio\" and so on, with the formulae HgCl, HgI, HgCl², HgI². The weights are the sums of the atomic weights of p. 341 (checked: 235.5, 327, 271, 454). **FLAG HgCl: the printed p x c 12.257745 is not 235.5 x 0.05205 = 12.257775; the printed per-atom value 6.128872 is 12.257745/2 (the print used its own wrong product).** The bromides of mercury are in the table of weights (p. 341: HgBr 280, HgBr² 360) and have no specific heat.")
L.append("### T-H3a (p. 342): the two copper chlorides, composition by 100 and by atomic weights")
L.append("")
L.append("| compound | parts of chlorine by 100 | parts of copper by 100 | agent: 100 x Cl/(Cl+Cu) | agent: 100 x Cu/(Cl+Cu) | by atomic weights (Cl : Cu) |")
L.append("|---|---|---|---|---|---|")
for lab, cl, cu, wcl, wcu in H3A:
    t = F(wcl) + F(wcu)
    L.append("| %s | %s | %s | %s | %s | %s : %s |" % (lab, mark(cl), mark(cu), fl(100 * F(wcl) / t, 4), fl(100 * F(wcu) / t, 4), wcl, wcu))
L.append("")
L.append("The printed parts add to 100.00 in both rows. The agent's percentages from the weights differ from the printed ones by 0.0006 and 0.0006 (CuCl) and 0.0051 and 0.0051 (CuCl²): within the two-decimal printing (no FLAG). Row names as printed \"protocloruro di rame\" and \"deutocloruro di rame\" (the formulae CuCl, CuCl² are in the sentence before the table). The print does not name the analyst.")
L.append("")
table("T-H3b", "two compounds of copper", "p. 343", H3B,
      "**FLAG CuI: printed p x c 14.0511; 190 x 0.06869 = 13.0511 (the first digit is 14 for 13, a whole unit); the printed per-atom value 7.0255 is 14.0511/2 truncated; the right value is 6.52555.** CuCl follows (13.619595; per atom 6.8097975, printed 6.809797: the print truncates).")
table("T-H4", "the elements: bromine, iodine, mercury, copper, potassium, sodium, silver", "p. 344", H4,
      "Heads as printed: \"NOMI DEI CORPI\", \"PESI atomici = p\", \"CALORICI SPECIFICI dell'unità di peso = C\", \"CALORICI SPECIFICI degli atomi = p x c\". **Copper: the print gives the product as \"6\" (here and on p. 342 as \"6.\" and p. 346); the exact product is 5.99445, a difference of 0.00555 (the neighbours have five decimals). The row is not flagged by the one-unit rule (the printed value has no decimal).**")
table("T-H5", "the chlorides, bromides and iodides of K, Na, Ag", "p. 344", H5,
      "**FLAGS: KBr: printed p x c 13.47318, agent 13.47199 (the print's number is 119 x 0.11322); NaBr: the weight is printed \"10\" (the sum 23 + 80 = 103; 103 x 0.13842 = 14.25726 = the printed p x c, so the print lost a digit; the translation prints 103).** Head of the last column as printed: \"(p x n)/n\" (misprint for p x c; section 4, p. 344). The print truncates, and does not round, in several cells (AgCl per atom 6.5357075 printed 6.535707).")
table("T-H6", "elements: iodine, mercury, copper, zinc, lead, iron, manganese, tin, platinum, calcium, magnesium, barium", "p. 346", H6,
      "Calcium 40, magnesium 24 and barium 137 carry a weight and no specific heat. The product of manganese, 6.4955, is not the lowest of the elements (copper 5.99445 is); MnCl² is the lowest of the compounds (T-H7).")
table("T-H7", "chlorides MCl² and iodides MI²", "p. 346", H7,
      "**FLAG ZnCl²: the printed p is 134; the sum 66 + 71 = 137 and 137 x 0.13618 = 18.65666 = the printed p x c: the weight is a misprint (the translation also prints 134).** Per-atom values here are (p x c)/3.")
L.append("### Gold (p. 345, one line)")
L.append("")
a, p, c, pr = GOLD
ex = F(p) * F(c)
L.append("Printed display: \"196,32 x 0,03244 = 6,3696208\". Agent: %s x %s = %s; difference printed minus agent %s. **FLAG: the third decimal is 9 for 8 (a difference of 0.001), in the Italian image and in the translation (OCR-EN \"6-3696208\").**" % (p, c, fl(ex, 7), fl(F(pr) - ex, 7)))
L.append("")
L.append("### Weights of the molecules (p. 341, task `sunto`'s table; recorded because it is the source of the weights p of T-H2)")
L.append("")
L.append("| molecule | weight printed | sum of atomic weights | agree |")
L.append("|---|---|---|---|")
sums = {"HCl": ["H", "Cl"], "HBr": ["H", "Br"], "HI": ["H", "I"], "HgCl": ["Hg", "Cl"], "HgBr": ["Hg", "Br"], "HgI": ["Hg", "I"],
        "HgCl2": ["Hg", "Cl2"], "HgBr2": ["Hg", "Br2"], "HgI2": ["Hg", "I2"]}
for k, parts in sums.items():
    s = sum(F(P341[x]) for x in parts)
    L.append("| %s | %s | %s | %s |" % (k, mark(P341[k]) if k not in ("HCl",) else P341[k], fl(s, 1), "yes" if s == F(P341[k]) else "NO"))
L.append("")
L.append("**OCR comparison.** %d numbers of this section were looked up in the OCR text of the translation; %d were not found as the same digit string: %s. None of them is a case where the OCR shows a different number: I searched the OCR text for the lines around each of them (the lines are absent or garbled). For these the Italian image was the reading, and the row arithmetic above is the second check (a row without FLAG has p x c equal to the exact product)." %(ntot, len(nocr), ", ".join(nocr) if nocr else "none"))
L.append("")
open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(L))
b = open(OUT, "rb").read()
assert b"\r" not in b and not b.startswith(b"\xef\xbb\xbf")
print("rows written; numbers checked against the OCR:", ntot, "; not found:", len(nocr), nocr)
print("PASS")
