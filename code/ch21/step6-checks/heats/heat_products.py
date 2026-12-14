"""Arithmetic of the tables of specific heats in Cannizzaro's Sunto (Il Nuovo Cimento 7, 1858, pp. 339 to 346).
For each row: p x c with exact fractions, (p x c)/n, against the printed values; FLAG where the printed value differs by more
than one unit of its last printed digit (BRIEF-paper.md rule B). Then the spread of the products.
usage: python -X utf8 -I heat_products.py   (last line PASS; a FLAG is a finding, not a failure)"""
from fractions import Fraction as F
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I removes the script folder from the path
from heats_data import *

def fr(s):
    return F(s)

def ulp(s):
    """one unit of the last printed digit of s (a decimal string)"""
    return F(1, 10 ** (len(s.split(".")[1]) if "." in s else 0))

def fl(x, d=6):
    return ("%." + str(d) + "f") % float(x)

flags = []
def check_rows(name, rows, note=""):
    print("== %s %s" % (name, note))
    for (lab, p, c, pc, n, pa) in rows:
        if c is None:
            print("  %-10s p=%s (no specific heat printed)" % (lab, p)); continue
        pcx = fr(p) * fr(c)
        line = "  %-10s p=%-6s c=%-9s p*c exact=%s printed=%s" % (lab, p, c, fl(pcx), pc)
        bad = abs(pcx - fr(pc)) > ulp(pc)
        if bad:
            line += "  FLAG(p*c diff %s)" % fl(pcx - fr(pc), 6); flags.append((name, lab, "p*c", pc, fl(pcx)))
        if n:
            pan = pcx / n
            # per atom from the printed p*c (the print divides its own printed product)
            pan_pr = fr(pc) / n
            bad2 = abs(pan_pr - fr(pa)) > ulp(pa)
            line += "\n             (p*c)/n exact=%s ; (printed p*c)/n=%s ; printed=%s" % (fl(pan), fl(pan_pr), pa)
            if bad2:
                line += "  FLAG(per atom vs printed p*c)"; flags.append((name, lab, "per atom", pa, fl(pan_pr)))
            elif abs(pan - fr(pa)) > ulp(pa):
                line += "  (differs from exact (p*c)/n because the printed p*c differs from the exact one)"
        print(line)

check_rows("H1 p.339 elements", H1)
check_rows("H2 p.339 mercury compounds", H2)
check_rows("H3b p.343 copper compounds", H3B)
check_rows("H4 p.344 elements", H4)
check_rows("H5 p.344 halides of K, Na, Ag", H5)
check_rows("H6 p.346 elements", H6)
check_rows("H7 p.346 MCl2 and MI2", H7)

# gold
lab, p, c, pr = GOLD
x = fr(p) * fr(c)
print("== p.345 gold: %s x %s = exact %s ; printed %s%s" % (p, c, fl(x, 7), pr, "  FLAG" if abs(x - fr(pr)) > ulp(pr) else ""))
if abs(x - fr(pr)) > ulp(pr): flags.append(("p345", "Au", "product", pr, fl(x, 7)))

# copper product printed as 6
cu = fr("63") * fr("0.09515")
print("== copper: 63 x 0.09515 = %s ; printed '6' (difference %s)" % (fl(cu, 5), fl(6 - cu, 5)))

# p. 342: the compositions by 100 against the atomic weights
print("== H3a p.342 composition by 100 from the weights")
for lab, cl, cu_, wcl, wcu in H3A:
    tot = fr(wcl) + fr(wcu)
    ccl = 100 * fr(wcl) / tot; ccu = 100 * fr(wcu) / tot
    print("  %-30s Cl %s (printed %s) Cu %s (printed %s) ; printed sum %s" % (lab, fl(ccl, 4), cl, fl(ccu, 4), cu_, fl(fr(cl) + fr(cu_), 2)))
    assert fr(cl) + fr(cu_) == 100

# p. 341: the sums of atomic weights that give the weights of the molecules
print("== p.341 molecular weights as sums")
sums = {"HCl": ["1", "35.5"], "HBr": ["1", "80"], "HI": ["1", "127"], "HgCl": ["200", "35.5"], "HgBr": ["200", "80"],
        "HgI": ["200", "127"], "HgCl2": ["200", "71"], "HgBr2": ["200", "160"], "HgI2": ["200", "254"]}
for k, v in sums.items():
    s = sum(fr(a) for a in v)
    ok = s == fr(P341[k])
    print("  %-6s %s printed %s %s" % (k, "+".join(v), P341[k], "ok" if ok else "FLAG"))
    assert ok
for a, b in (("Cl2", "Cl"), ("Br2", "Br"), ("I2", "I"), ("H2", "H")):
    assert fr(P341[a]) == 2 * fr(P341[b])

# the spread: all per-atom products as the print gives them (elements; compounds once each)
elem = {}
for rows in (H1, H4, H6):
    for (lab, p, c, pc, n, pa) in rows:
        if c is not None:
            elem[lab] = fr(p) * fr(c)
elem["Au"] = fr(GOLD[1]) * fr(GOLD[2])
comp = {}
for rows in (H2, H3B, H5, H7):
    for (lab, p, c, pc, n, pa) in rows:
        comp[lab] = fr(pa)  # as printed
elem_pr = {k: v for k, v in elem.items()}
def spread(name, d):
    vals = sorted(d.items(), key=lambda kv: kv[1])
    lo, hi = vals[0], vals[-1]
    mean = sum(v for _, v in vals) / len(vals)
    print("== spread %s: n=%d mean=%s lowest=%s (%s) highest=%s (%s) ratio highest/lowest=%s" % (
        name, len(vals), fl(mean, 4), lo[0], fl(lo[1], 5), hi[0], fl(hi[1], 5), fl(hi[1] / lo[1], 4)))
    return mean, lo, hi
spread("elements (exact p x c, Cu exact, Au exact)", elem)
spread("compounds, per atom as printed (23 formulae)", comp)
comp2 = dict(comp); comp2["CuI"] = fr("190") * fr("0.06869") / 2; comp2["ZnCl2"] = fr("137") * fr("0.13618") / 3
spread("compounds, with CuI and ZnCl2 recomputed from the sums (agent's)", comp2)
allv = dict(elem); allv.update({"[c]" + k: v for k, v in comp.items()})
spread("elements and compounds together", allv)
# Dulong and Petit 1819 (rows copied from ch12-atoms.md section 4a, lines 60-72; printed c, weight with O = 1, product) against the
# Sunto's rows (Cannizzaro's c and p). AGENT'S TABLE: the Sunto does not say whose c it uses; the DP rows are by reference.
DP = {"Pb": ("0.0293", "12.95", "0.3794"), "Au": ("0.0298", "12.43", "0.3704"), "Pt": ("0.0314", "11.16", "0.3740"),
      "Sn": ("0.0514", "7.35", "0.3779"), "Ag": ("0.0557", "6.75", "0.3759"), "Cu": ("0.0949", "3.957", "0.3755"),
      "Zn": ("0.0927", "4.03", "0.3736"), "Fe": ("0.1100", "3.392", "0.3731")}
SU = {"Pb": ("0.0314", "207"), "Au": ("0.03244", "196.32"), "Pt": ("0.03243", "197"), "Sn": ("0.05623", "117.6"),
      "Ag": ("0.05701", "108"), "Cu": ("0.09515", "63"), "Zn": ("0.09555", "66"), "Fe": ("0.11379", "56")}
print("== D-P 1819 against the Sunto, same bodies (agent's table)")
print("  body  c(DP)    c(Sunto)  c ratio  w(DP,O=1) p(Sunto) p/w   product DP  product Sunto  product ratio")
for k in ("Pb", "Au", "Pt", "Sn", "Ag", "Cu", "Zn", "Fe"):
    cd, wd, pd = DP[k]; cs, ps = SU[k]
    pcs = fr(cs) * fr(ps)
    print("  %-4s %-8s %-9s %-8s %-9s %-8s %-6s %-11s %-14s %s" % (k, cd, cs, fl(fr(cs) / fr(cd), 4), wd, ps, fl(fr(ps) / fr(wd), 3), pd, fl(pcs, 5), fl(pcs / fr(pd), 3)))
    assert fr(cs) > fr(cd)  # every c of the Sunto is above the c of DP (same sense as Regnault's C.R. 1840 note: 'les miens sont generalement plus forts')
ratios = [fr(SU[k][0]) / fr(DP[k][0]) for k in DP]
print("  c(Sunto)/c(DP): lowest %s, highest %s, mean %s (8 bodies)" % (fl(min(ratios), 4), fl(max(ratios), 4), fl(sum(ratios) / len(ratios), 4)))
dpp = [fr(v[2]) for v in DP.values()]
print("  products DP (8 rows): mean %s, max/min %s ; products Sunto (same 8 rows): mean %s, max/min %s" % (
    fl(sum(dpp) / 8, 5), fl(max(dpp) / min(dpp), 4),
    fl(sum(fr(SU[k][0]) * fr(SU[k][1]) for k in SU) / 8, 5),
    fl(max(fr(SU[k][0]) * fr(SU[k][1]) for k in SU) / min(fr(SU[k][0]) * fr(SU[k][1]) for k in SU), 4)))
# Berzelius's silver weight quoted by Regnault (C.R. t.10 p. 661, O = 100): 1351; halved 675.5; x 0.16 (O = 16) = 108.08
print("== Regnault C.R. t.10 p.661: silver 1351 (O=100, 'admis par M. Berzelius'); /2 = %s ; x 16/100 = %s (agent's conversion; Sunto: Ag = 108)" % (
    fl(F(1351) / 2, 1), fl(F(1351) / 2 * F(16, 100), 2)))
print("   uranium 2711 -> 657.84 (the quarter), x 16/100 = %s ; bismuth 1330 against 887: ratio %s" % (fl(F("657.84") * F(16, 100), 2), fl(F(1330, 887), 4)))
print("   Regnault's own range (C.R. t.10 p.659): products 38 to 42 (O = 100): x 16/100 = %s to %s ; ratio 42/38 = %s" % (
    fl(F(38) * F(16, 100), 2), fl(F(42) * F(16, 100), 2), fl(F(42, 38), 4)))
# how the printed errors resolve (agent's arithmetic)
print("== resolution of the printed errors")
assert fr("23") + fr("80") == 103 and fr("103") * fr("0.13842") == fr("14.25726")
print("  NaBr: 23 + 80 = 103; 103 x 0.13842 = 14.25726 = printed p x c; so the printed weight '10' lost its last digit (the translation prints 103)")
assert fr("66") + fr("71") == 137 and fr("137") * fr("0.13618") == fr("18.65666")
print("  ZnCl2: 66 + 71 = 137; 137 x 0.13618 = 18.65666 = printed p x c; the printed weight 134 is a misprint (the translation prints 134 too)")
assert fr("13.47318") / 119 == fr("0.11322")
print("  KBr: 13.47318 / 119 = 0.11322 exactly; the printed c is 0.11321 (translation 0.11321 too): printed p x c and printed c differ by 1 in the last digit of c")
assert fr("190") * fr("0.06869") == fr("13.0511") and fr("13.0511") / 2 == fr("6.52555")
print("  CuI: 190 x 0.06869 = 13.0511 (printed 14.0511); per atom 6.52555 (printed 7.0255 = 14.0511 / 2 truncated)")
assert fr("196.32") * fr("0.03244") == fr("6.3686208")
print("  Au: 196.32 x 0.03244 = 6.3686208 (printed 6.3696208)")
print("  HgCl: 235.5 x 0.05205 = 12.257775 (printed 12.257745): the print's per atom 6.128872 = 12.257745 / 2 truncated")
# Regnault's 'chaleurs atomiques' of the series R2Cl2 (C.R. t.12 p.77, OCR, O = 100) against the Sunto's p x c of the same salts
# (p. 344, table H5) taken twice (R2Cl2 = two MCl) and divided by the agent's factor 16/100. A test of the agent's reading, not a document.
print("== Regnault C.R. t.12 p.77 (OCR) against the Sunto's H5 (2 x p x c / 0.16)")
RG = {"KCl": "161.2", "AgCl": "163.4", "KBr": "166.2", "AgBr": "173.3", "KI": "169.4", "AgI": "180.4"}
dif = []
for row in H5:
    if row[0] in RG:
        mine = 2 * fr(row[1]) * fr(row[2]) / F(16, 100)
        d = (mine - fr(RG[row[0]])) / fr(RG[row[0]]) * 100
        dif.append(abs(d))
        print("  %-5s Regnault %s ; Sunto 2 x p x c / 0.16 = %s ; difference %s %%" % (row[0], RG[row[0]], fl(mine, 2), fl(d, 2)))
print("  largest |difference| %s %% over 6 salts (agent's conversion 16/100; NaCl, NaBr, NaI are not in the pages of the notice that I read)" % fl(max(dif), 2))
print("flags:", len(flags))
for f in flags:
    print("  FLAG", f)
print("PASS")
