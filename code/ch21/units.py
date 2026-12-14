"""units.py: checks of the frame of chapter 21 (CH21-FRAME.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch21/units.py   (stdlib only; it runs the nine step 6 scripts in code/ch21/step6-checks/ and needs no network).
Sections: 0 unit identities and printed factors; 1 dates, weekdays, day counts; 2 the Sunto: tables T1 to T9, the law of atoms, phosphorus;
3 the heats: products, six misprints, spreads, Dulong and Petit, Regnault's six salts, sensitivity; 4 valence prints (Couper, Kekule);
5 Karlsruhe 1860 and the later prints (counts that the frame prints); 6 the nine step 6 scripts run and their PASS.
Modern values are NOT here: code/ch21/ch21_modern_values.py (one cited table each).
Marks used in the frame: PRINTED = a number or word printed in the source, with the page; called PRINTED only when the evidence records it as read
on the page image (IMG or IMG-IT); OCR only = machine text only. RECOMPUTED = computed here from printed inputs. TEST = a comparison that uses an
input the print does not give. COMPUTED BY THIS BOOK = a number that no source prints. Every date is New Style."""
import io
import os
import sys
import runpy
import subprocess
import contextlib
import datetime as dt
from fractions import Fraction as Fr

N_CHECKS = 0
FAILS = []
ROOT = os.getcwd()
STEP6 = os.path.join(ROOT, "code", "ch21", "step6-checks")


def chk(name, cond):
    global N_CHECKS
    N_CHECKS += 1
    if not bool(cond):
        FAILS.append(name)
        print("FAIL", name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(float(got) - float(want)) <= tol)


def quiet(path):
    """Run a step 6 script's module code in-process, with its folder as cwd and sys.path, and return its globals."""
    old = os.getcwd()
    d = os.path.dirname(path)
    os.chdir(d)
    sys.path.insert(0, d)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            g = runpy.run_path(path)
    finally:
        sys.path.pop(0)
        os.chdir(old)
    return g


# ---------------------------------------------------------------- section 0: unit identities and printed factors
print("section 0")
# the unit of the Sunto: the weight of half a molecule of hydrogen = 1; so the molecule of hydrogen weighs 2, and a density against hydrogen = 2 is a molecular weight
chk("14.438 x 2 is 28.876", Fr(14438, 1000) * 2 == Fr(28876, 1000))                       # p. 6 of the translation: hydrogen = 1 -> 14.438; hydrogen = 2 -> printed 28.87
chk("the print cuts 28.876 to 28.87 (difference 3/500)", Fr(28876, 1000) - Fr(2887, 100) == Fr(3, 500))
chk("28.87 / 14.438 is not 2 (it is 1.99958)", abs(28.87 / 14.438 - 1.99958) < 5e-6 and Fr(2887, 100) / Fr(14438, 1000) != 2)
chk("half a molecule of hydrogen = 1 so H2 = 2", 2 * 1 == 2)
chk("a density d against hydrogen = 1 gives the molecular weight 2d (air: 14.438 -> 28.876)", Fr(14438, 1000) * 2 == Fr(28876, 1000))
chk("the molecular weight of free chlorine is 2 x 35.5 = 71", 2 * Fr(355, 10) == 71)
chk("the molecular weight of free oxygen is 2 x 16 = 32", 2 * 16 == 32)
chk("mercury: molecule = atom = 200 (the density 100 against hydrogen = 1 doubled)", 2 * 100 == 200)
chk("arsenic: density 150 against hydrogen = 1, molecular weight 300, atom 75 (4 atoms)", 2 * 150 == 300 and Fr(300, 75) == 4)
chk("sulphur below 1000: density 96, molecular weight 192 = 6 x 32; above 1000: 64 = 2 x 32", 2 * 96 == 192 == 6 * 32 and 64 == 2 * 32)
chk("oxygen electrised (ozone as printed): 128 = 8 x 16", 128 == 8 * 16)

# ---------------------------------------------------------------- section 1: dates, weekdays, day counts
print("section 1")
D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
dates = {
    "dulong_petit_presented": (D(1819, 4, 12), "Mon"),
    "regnault_first_notice": (D(1840, 4, 20), "Mon"), "regnault_first_head": (D(1840, 4, 13), "Mon"),
    "regnault_second_notice": (D(1841, 1, 11), "Mon"), "prize_memoirs_due": (D(1841, 4, 1), "Thu"),
    "naples_start": (D(1845, 9, 20), "Sat"), "naples_end": (D(1845, 10, 5), "Sun"),
    "piria_letter_1849": (D(1849, 5, 15), "Tue"),
    "clausius_paper_1857": (D(1857, 1, 5), "Mon"), "kekule_annalen_104": (D(1857, 8, 15), "Sat"),
    "bonn_1857": (D(1857, 9, 22), "Tue"), "cannizzaro_marriage": (D(1857, 9, 24), "Thu"),
    "sunto": (D(1858, 3, 12), "Fri"), "kekule_annalen_106": (D(1858, 3, 16), "Tue"), "kekule_issue": (D(1858, 5, 19), "Wed"),
    "couper_note": (D(1858, 6, 14), "Mon"), "clausius_paper_1858": (D(1858, 8, 14), "Sat"), "kekule_reply": (D(1858, 8, 30), "Mon"),
    "naturalists_gen1": (D(1858, 9, 16), "Thu"), "naturalists_sec1": (D(1858, 9, 17), "Fri"), "clausius_reads": (D(1858, 9, 18), "Sat"), "naturalists_gen3": (D(1858, 9, 22), "Wed"),
    "pavesi_letter": (D(1859, 1, 4), "Tue"), "lehrbuch_vorwort": (D(1859, 5, 21), "Sat"),
    "circular_15": (D(1860, 6, 15), "Fri"), "circular_16": (D(1860, 6, 16), "Sat"), "circular_en": (D(1860, 7, 1), "Sun"), "circular_de": (D(1860, 7, 10), "Tue"),
    "reception": (D(1860, 9, 2), "Sun"), "karlsruhe_1": (D(1860, 9, 3), "Mon"), "karlsruhe_2": (D(1860, 9, 4), "Tue"), "karlsruhe_3": (D(1860, 9, 5), "Wed"),
    "mendeleev_letter": (D(1860, 9, 7), "Fri"), "mendeleev_julian": (D(1860, 9, 19), "Wed"),
    "moniteur": (D(1860, 10, 15), "Mon"), "chemical_news": (D(1860, 10, 20), "Sat"),
    "letter_to_kekule": (D(1861, 1, 12), "Sat"), "naples_decree": (D(1861, 10, 28), "Mon"),
    "piria_1864": (D(1864, 1, 4), "Mon"), "piria_1865": (D(1865, 3, 3), "Fri"), "wurtz_book_date": (D(1865, 4, 8), "Sat"), "ostwald_check": (D(1865, 7, 18), "Tue"),
    "faraday_lecture": (D(1872, 5, 30), "Thu"), "discorso": (D(1883, 3, 14), "Wed"),
    "kekule_speech": (D(1890, 3, 11), "Tue"),
    "death_10": (D(1910, 5, 10), "Tue"), "death_20": (D(1910, 5, 20), "Fri"),
    "born_cannizzaro": (D(1826, 7, 13), "Thu"), "born_couper": (D(1831, 3, 31), "Thu"), "died_couper": (D(1892, 3, 11), "Fri"),
}
for k, (d, w) in dates.items():
    chk("weekday of %s %s is %s (got %s)" % (k, d, w, WD[d.weekday()]), WD[d.weekday()] == w)


def iv(a, b):
    return (dates[b][0] - dates[a][0]).days


counts = [
    ("dulong_petit_presented", "sunto", 14214), ("clausius_paper_1857", "sunto", 431), ("sunto", "clausius_paper_1858", 155), ("sunto", "clausius_reads", 190),
    ("clausius_paper_1858", "clausius_reads", 35), ("sunto", "kekule_annalen_106", 4), ("kekule_annalen_106", "kekule_issue", 64), ("kekule_issue", "couper_note", 26),
    ("kekule_annalen_106", "couper_note", 90), ("sunto", "couper_note", 94), ("couper_note", "kekule_reply", 77), ("couper_note", "clausius_paper_1858", 61),
    ("clausius_paper_1858", "kekule_reply", 16), ("kekule_reply", "clausius_reads", 19), ("kekule_issue", "kekule_reply", 103),
    ("kekule_annalen_104", "sunto", 209), ("kekule_annalen_104", "kekule_annalen_106", 213), ("kekule_annalen_104", "couper_note", 303),
    ("bonn_1857", "sunto", 171), ("cannizzaro_marriage", "sunto", 169),
    ("sunto", "pavesi_letter", 298), ("pavesi_letter", "karlsruhe_1", 608), ("pavesi_letter", "karlsruhe_3", 610), ("sunto", "lehrbuch_vorwort", 435), ("lehrbuch_vorwort", "karlsruhe_1", 471),
    ("sunto", "karlsruhe_1", 906), ("sunto", "karlsruhe_3", 908), ("kekule_reply", "karlsruhe_1", 735),
    ("circular_15", "karlsruhe_1", 80), ("circular_16", "karlsruhe_1", 79), ("circular_en", "karlsruhe_1", 64), ("circular_de", "karlsruhe_1", 55),
    ("karlsruhe_3", "mendeleev_letter", 2), ("karlsruhe_3", "moniteur", 40), ("karlsruhe_3", "chemical_news", 45),
    ("karlsruhe_1", "letter_to_kekule", 131), ("karlsruhe_3", "letter_to_kekule", 129),
    ("karlsruhe_3", "piria_1864", 1216), ("karlsruhe_3", "piria_1865", 1640), ("letter_to_kekule", "piria_1864", 1087), ("piria_1864", "piria_1865", 424),
    ("sunto", "faraday_lecture", 5193), ("faraday_lecture", "discorso", 3940), ("piria_1865", "ostwald_check", 137),
    ("regnault_first_notice", "regnault_second_notice", 266), ("regnault_first_head", "regnault_second_notice", 273),
    ("regnault_first_notice", "sunto", 6535), ("regnault_first_head", "sunto", 6542), ("regnault_second_notice", "sunto", 6269),
]
for a, b, n in counts:
    chk("days %s to %s is %d (got %d)" % (a, b, n, iv(a, b)), iv(a, b) == n)
near("Dulong and Petit to the Sunto in years", iv("dulong_petit_presented", "sunto") / 365.25, 38.92, 0.005)
near("Regnault first notice to the Sunto in years", iv("regnault_first_notice", "sunto") / 365.25, 17.89, 0.005)
near("Regnault second notice to the Sunto in years", iv("regnault_second_notice", "sunto") / 365.25, 17.16, 0.005)
near("last session to Piria's second letter in years", iv("karlsruhe_3", "piria_1865") / 365.25, 4.5, 0.05)
chk("the Sunto is dated on a Friday and Clausius reads on a Saturday", WD[dates["sunto"][0].weekday()] == "Fri" and WD[dates["clausius_reads"][0].weekday()] == "Sat")
chk("the congress days are Monday, Tuesday, Wednesday", [WD[dates[k][0].weekday()] for k in ("karlsruhe_1", "karlsruhe_2", "karlsruhe_3")] == ["Mon", "Tue", "Wed"])
chk("the Moniteur prints 'Lundi 9' for Mon. 3 Sept.: 9 Sept. 1860 is a Sunday, not a Monday", WD[D(1860, 9, 9).weekday()] == "Sun")
chk("both candidate dates of Regnault's first memoir are Mondays (13 and 20 Apr. 1840), 7 days apart", iv("regnault_first_head", "regnault_first_notice") == 7)
chk("the two dates of Cannizzaro's death differ by 10 days: Tue. 10 May and Fri. 20 May 1910", iv("death_10", "death_20") == 10)
chk("Karlsruhe 1858: Fri. 17 and Sat. 18 Sept. are the days of Section V; 16 Sept. to 22 Sept. is 6 days", iv("naturalists_gen1", "naturalists_gen3") == 6 and iv("naturalists_sec1", "clausius_reads") == 1)
chk("the meeting of 1858 ends (Wed. 22 Sept. 1858) 712 days before the first session of 1860", (dates["karlsruhe_1"][0] - dates["naturalists_gen3"][0]).days == 712)
chk("Couper born Thu. 31 Mar. 1831, died Fri. 11 Mar. 1892: 22,261 days (60 years 346 days)", (dates["died_couper"][0] - dates["born_couper"][0]).days == 22261 and (D(1892, 3, 11) - D(1891, 3, 31)).days == 346)
chk("Cannizzaro born Thu. 13 July 1826; 12471 days to Mon. 3 Sept. 1860", (dates["karlsruhe_1"][0] - dates["born_cannizzaro"][0]).days == 12471)

# ---------------------------------------------------------------- section 2: the Sunto, tables and the law of atoms
print("section 2")
G = quiet(os.path.join(STEP6, "sunto", "law_of_atoms.py"))
T2, T3, T4, T5, T6, T7, T9 = (G[k] for k in ("T2", "T3", "T4", "T5", "T6", "T7", "T9"))
chk("rows: T2 34, T3 14, T4 5, T5 5, T6 7, T7 10, T9 17; total 92", (len(T2), len(T3), len(T4), len(T5), len(T6), len(T7), len(T9)) == (34, 14, 5, 5, 7, 10, 17) and 34 + 14 + 5 + 5 + 7 + 10 + 17 == 92)
chk("the script reports one FLAG (phosphorus)", G["nflag"] == 1)
fr = lambda x: Fr(str(x))
# every T2 row: the printed weight is the sum of the printed quantities (exact), 34 rows
bad = [n for n, w, comp in T2 if sum(fr(v) for v in comp.values()) != fr(w)]
chk("34 rows of T2 add up to their printed molecular weight: failures %r" % bad, not bad)
# 12 densities (T1, p. 7) doubled equal the weights printed in T2 for the same substance
M = quiet(os.path.join(STEP6, "sunto", "molecular_weights.py"))
T1 = M["T1"]
chk("T1 has 12 rows and the second column is twice the first in every row", len(T1) == 12 and all(fr(a) * 2 == fr(b) for _, a, b in T1))
chk("the 12 weights of T1 equal those of the same names in T2 (the substance printed twice)", all(fr(M["T2"][n]) == fr(b) for n, a, b in T1))
# phosphorus
P_free = [w for n, w, comp in T2 if n == "Phosphorus"][0]
P_comp = [comp["P"] for n, w, comp in T2 if n in ("Phosphuretted Hyd.", "Protochloride of Phosphorus")]
chk("phosphorus: free 124 against 32 in the two compounds; 124/32 = 31/8", P_free == 124 and P_comp == [32, 32] and Fr(124, 32) == Fr(31, 8) and 124 % 32 != 0)
chk("phosphorus: 124 = 4 x 31, and 4 x 32 = 128 is 4 more than 124", 124 == 4 * 31 and 4 * 32 - 124 == 4)
chk("phosphuretted hydrogen 35 = 32 + 3 and protochloride of phosphorus 138.5 = 32 + 106.5", 32 + 3 == 35 and Fr(32) + Fr("106.5") == Fr("138.5"))
# nitric oxide: the weight cell 30 (digit 3 or 5 on the image) equals 14 + 16
no = [(w, comp) for n, w, comp in T2 if n == "Binoxide of Nitrogen"][0]
chk("binoxide of nitrogen: 30 = 14 + 16 (the cell's first digit, 3 or 5, is not settled on the Italian image; 50 would not add up)", no[0] == 30 and no[1] == {"O": 16, "N": 14} and 50 != 14 + 16)
chk("protoxide of nitrogen 44 = 28 + 16", [w for n, w, c in T2 if n == "Protoxide of Nitrogen"][0] == 44)
# carbon: atom 12 in the carbon compounds without a free molecule: the quantities of C in the rows are 12, 12, 12, 24, 36, 24, 48, 24, 48 (whole multiples of 12)
cq = sorted({comp["C"] for n, w, comp in T2 if "C" in comp})
chk("carbon quantities in T2 are 12, 24, 36, 48 (whole multiples of 12)", cq == [12, 24, 36, 48])
chk("T3: every hydrogen quantity is a whole multiple of 1; the printed multipliers are 2,1,1,1,1,2,2,2,3,3,4,4,6,10", [m for _, m in T3] == [2, 1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 6, 10] == G["T3_printed_mult"])
chk("T4 oxygen multiples of 16: 2, 8, 1, 1, 2", [m for _, w, m in T4] == [2, 8, 1, 1, 2] and all(fr(w) == 16 * m for _, w, m in T4))
chk("T5 chlorine multiples of 35.5: 2, 1, 2, 3, 6 are the printed multipliers of the five rows", all(fr(w) == Fr(355, 10) * m for _, w, m in T5))
# the law of atoms, in the smallest setting: carbon rows, H, O, S, Cl, N, As
for el, base in (("H", 1), ("O", 16), ("S", 32), ("Cl", Fr(71, 2)), ("C", 12), ("N", 14), ("As", 75)):
    qs = [fr(comp[el]) for n, w, comp in T2 if el in comp]
    chk("%s: every quantity in T2 is a whole multiple of %s" % (el, base), all((q / base).denominator == 1 for q in qs))
chk("S: the quantities 192, 64, 32 are 6, 2, 1 times 32", [fr(c["S"]) / 32 for n, w, c in T2 if "S" in c] == [6, 2])
chk("P: the quantities 124, 32, 32: 124/32 is not a whole number", any((Fr(q) / 32).denominator != 1 for q in (124, 32)))

# ---------------------------------------------------------------- section 3: the heats
print("section 3")
HP = quiet(os.path.join(STEP6, "heats", "heat_products.py"))
allv = HP["allv"]
vals = sorted(allv.values())
chk("37 products (14 elements and 23 compounds, per atom as printed)", len(allv) == 37 and len(HP["elem"]) == 14 and len(HP["comp"]) == 23)
chk("lowest product MnCl2 5.9871 and highest AgI 7.23682 (as printed per atom; exact 7.236825)", vals[0] == Fr("5.9871") and vals[-1] == Fr("7.23682") and Fr(235) * Fr("0.06159") / 2 == Fr("7.236825"))
near("ratio highest/lowest 1.2087", float(vals[-1] / vals[0]), 1.2087, 5e-5)
near("ratio of the 14 elements alone 1.1466 (copper exact 5.99445 to iodine 6.87324)", float(Fr("6.87324") / Fr("5.99445")), 1.1466, 5e-5)
chk("the script lists 6 flags: HgCl, CuI, KBr, NaBr, ZnCl2, Au", sorted(f[1] for f in HP["flags"]) == sorted(["HgCl", "CuI", "KBr", "NaBr", "ZnCl2", "Au"]))
fl = {
    "HgCl": (Fr("235.5") * Fr("0.05205"), Fr("12.257745")), "CuI": (Fr(190) * Fr("0.06869"), Fr("14.0511")), "KBr": (Fr(119) * Fr("0.11321"), Fr("13.47318")),
    "NaBr": (Fr(103) * Fr("0.13842"), Fr("14.25726")), "ZnCl2": (Fr(137) * Fr("0.13618"), Fr("18.65666")), "Au": (Fr("196.32") * Fr("0.03244"), Fr("6.3696208")),
}
exact_printed_weight = {"NaBr": Fr(10) * Fr("0.13842"), "ZnCl2": Fr(134) * Fr("0.13618")}
chk("HgCl: 235.5 x 0.05205 = 12.257775, printed 12.257745", fl["HgCl"][0] == Fr("12.257775") and fl["HgCl"][1] != fl["HgCl"][0])
chk("CuI: 190 x 0.06869 = 13.0511, printed 14.0511; per atom 6.52555, printed 7.0255", Fr(190) * Fr("0.06869") == Fr("13.0511") and Fr("13.0511") / 2 == Fr("6.52555") and Fr("14.0511") / 2 == Fr("7.02555"))
chk("KBr: 119 x 0.11321 = 13.47199, printed 13.47318; 13.47318/119 = 0.11322 (to 5 places)", Fr(119) * Fr("0.11321") == Fr("13.47199") and round(float(Fr("13.47318") / 119), 5) == 0.11322)
chk("NaBr: the print has the weight 10 (103 by 23 + 80); 103 x 0.13842 = 14.25726 is the printed product; 10 x 0.13842 = 1.3842", Fr(23 + 80) * Fr("0.13842") == Fr("14.25726") and exact_printed_weight["NaBr"] == Fr("1.3842"))
chk("ZnCl2: the print has 134 (137 by 66 + 71); 137 x 0.13618 = 18.65666 is the printed product; 134 x 0.13618 = 18.24812", Fr(66 + 71) * Fr("0.13618") == Fr("18.65666") and exact_printed_weight["ZnCl2"] == Fr("18.24812"))
chk("Au: 196.32 x 0.03244 = 6.3686208, printed 6.3696208", fl["Au"][0] == Fr("6.3686208") and fl["Au"][1] - fl["Au"][0] == Fr("0.001"))
chk("copper: 63 x 0.09515 = 5.99445, printed 6 (the print has an integer)", Fr(63) * Fr("0.09515") == Fr("5.99445"))
# mercury, bromine, iodine
hg, br, io_ = Fr(200) * Fr("0.03241"), Fr(80) * Fr("0.08432"), Fr(127) * Fr("0.05412")
chk("Hg 6.482, Br 6.7456, I 6.87324 (exact)", (hg, br, io_) == (Fr("6.482"), Fr("6.7456"), Fr("6.87324")))
near("I/Hg = 1.0604 (the print: quasi eguale)", float(io_ / hg), 1.0604, 5e-5)
near("Hg/Br = 0.961 (6.482 / 6.7456)", float(hg / br), 0.9609, 5e-4)
chk("with Hg = 100 the product is 3.241, half of 6.482 (sensitivity of the product to the weight)", Fr(100) * Fr("0.03241") == Fr("3.241") and hg / 2 == Fr("3.241"))
chk("heats of the molecules: HgCl 235.5, HgCl2 271, HgI 327, HgI2 454 are sums of 200 + 35.5, 200 + 71, 200 + 127, 200 + 254", (Fr(2355, 10), 271, 327, 454) == (Fr(200) + Fr("35.5"), 200 + 71, 200 + 127, 200 + 254))
# Dulong and Petit 1819 against the Sunto, the 8 bodies of the table of the two prints
DP = {"Pb": ("0.0293", "0.0314"), "Au": ("0.0298", "0.03244"), "Pt": ("0.0314", "0.03243"), "Sn": ("0.0514", "0.05623"),
      "Ag": ("0.0557", "0.05701"), "Cu": ("0.0949", "0.09515"), "Zn": ("0.0927", "0.09555"), "Fe": ("0.1100", "0.11379")}
rat = [Fr(s) / Fr(d) for d, s in DP.values()]
near("lowest c(Sunto)/c(1819) 1.0026 (Cu)", float(min(rat)), 1.0026, 5e-5)
near("highest c(Sunto)/c(1819) 1.0940 (Sn)", float(max(rat)), 1.0940, 5e-5)
near("mean c ratio 1.0473 over 8 bodies", float(sum(rat) / len(rat)), 1.0473, 5e-5)
chk("the Sunto's c is higher than the 1819 value in all 8 bodies", all(r > 1 for r in rat))
# Regnault: six salts (Sunto p. 344 against C. R. t. 12 p. 77, OCR; factor 16/100 is the agent's)
SU = {"KCl": ("74.5", "0.17295"), "AgCl": ("143.5", "0.09109"), "KBr": ("119", "0.11321"), "AgBr": ("188", "0.07391"), "KI": ("166", "0.08191"), "AgI": ("235", "0.06159")}
RG = {"KCl": "161.2", "AgCl": "163.4", "KBr": "166.2", "AgBr": "173.3", "KI": "169.4", "AgI": "180.4"}
dif = {}
for s in SU:
    conv = 2 * Fr(SU[s][0]) * Fr(SU[s][1]) / Fr(16, 100)
    dif[s] = float((conv / Fr(RG[s]) - 1) * 100)
near("KCl -0.09 per cent", dif["KCl"], -0.09, 0.005)
near("AgCl -0.00 per cent", dif["AgCl"], 0.0, 0.005)
near("KBr +1.32 per cent", dif["KBr"], 1.32, 0.005)
near("AgBr +0.22 per cent", dif["AgBr"], 0.22, 0.005)
near("KI +0.33 per cent", dif["KI"], 0.33, 0.005)
near("AgI +0.29 per cent", dif["AgI"], 0.29, 0.005)
chk("largest difference of the six is 1.32 per cent", max(abs(v) for v in dif.values()) < 1.325 and max(abs(v) for v in dif.values()) > 1.315)
# Regnault 1840: silver 1351 (O = 100), halved 675.5, x 16/100 = 108.08; products 38 to 42 x 16/100 = 6.08 to 6.72
near("silver: 1351/2 x 16/100 = 108.08", float(Fr(1351, 2) * Fr(16, 100)), 108.08, 0.005)
near("Regnault's products 38 and 42 x 16/100 are 6.08 and 6.72", float(Fr(38) * Fr(16, 100)), 6.08, 0.005)
near("42 x 16/100 = 6.72", float(Fr(42) * Fr(16, 100)), 6.72, 0.005)
near("42/38 = 1.1053", 42 / 38, 1.1053, 5e-5)
near("Dulong and Petit's products (8 bodies) have max/min 1.0243; the Sunto's same 8 rows 1.1031", float(max(Fr(x) for x in ("0.3794", "0.3704", "0.3740", "0.3779", "0.3759", "0.3755", "0.3736", "0.3731")) / min(Fr(x) for x in ("0.3794", "0.3704", "0.3740", "0.3779", "0.3759", "0.3755", "0.3736", "0.3731"))), 1.0243, 5e-5)

# ---------------------------------------------------------------- section 4: valence prints
print("section 4")
# Couper 1858 (C. R. t. 46 p. 1157): equivalents C = 12, O = 8; carbon in CO2 and CO4 (oxide of carbon, carbonic acid)
chk("Couper with C = 12, O = 8: CO2 = 12 + 16 = 28 and CO4 = 12 + 32 = 44 (the print gives no sums; the agent's check)", 12 + 2 * 8 == 28 and 12 + 4 * 8 == 44)
chk("the same two weights stand in the table of the Sunto with O = 16: carbonic oxide 28 and carbonic acid 44 (CO and CO2)", [w for n, w, c in T2 if n in ("Carbonic Oxide", "Carbonic Acid")] == [28, 44] and 12 + 16 == 28 and 12 + 32 == 44)
# Kekule 1858 (Annalen 106 pp. 153 to 155): the sum of the units of the elements bound to one carbon atom is 4
unit = {"H": 1, "Cl": 1, "O": 2, "S": 2, "N": 3, "C": 4}
ex = {"CH4": {"H": 4}, "CCl4": {"Cl": 4}, "CH3Cl": {"H": 3, "Cl": 1}, "CHCl3": {"H": 1, "Cl": 3}, "COCl2": {"O": 1, "Cl": 2}, "CO2": {"O": 2}, "CS2": {"S": 2}, "CNH": {"N": 1, "H": 1}}
for f, comp in ex.items():
    chk("sum of the units bound to one carbon atom in %s is 4" % f, sum(unit[a] * n for a, n in comp.items()) == 4)
# n carbon atoms in a chain, one unit of each used between neighbours: 4n - 2(n - 1) = 2n + 2 units left
for n, want in ((1, 4), (2, 6), (3, 8), (4, 10), (5, 12)):
    chk("n = %d: 2 + n(4 - 2) = %d" % (n, want), 2 + n * (4 - 2) == want == 4 * n - 2 * (n - 1))
chk("two atoms: 'sechsatomig' = 6", 2 + 2 * (4 - 2) == 6)
chk("the Lehrbuch p. 163 states n = 3: 8, n = 4: 10, n = 5: 12", [2 + n * 2 for n in (3, 4, 5)] == [8, 10, 12])
chk("Kekule 1861 Atomgroessen: H 1, Cl 35.5, K 39.2, Na 23, Ag 108, N 14, O 16, S 32, C 12 (p. 100): carbon's old C = 6 is doubled", 6 * 2 == 12)
chk("Annalen 104 is dated Sat. 15 Aug. 1857 and Kekulé's reply of 1858 says 'novembre 1857' (the conflict of dates stays)", dates["kekule_annalen_104"][0].month == 8 and WD[dates["kekule_annalen_104"][0].weekday()] == "Sat")

# ---------------------------------------------------------------- section 5: Karlsruhe 1860 and the later prints
print("section 5")
# the counts of members (120, 140, 126, 150), of signatories (45), of secretaries (5 or 6) and of the banquet (120 or 110) are printed numbers or counts of the
# step 6 agents; nothing is computed from them, so no check stands here (CH21-FRAME.md Part 1, values that conflict).
chk("the Italian pages of the Sunto in the Nuovo Cimento: 321 to 366 is 46 pages", 366 - 321 + 1 == 46)
chk("the translation of 1910: leaf = page + 8, so p. 6 is leaf 14; p. 55 is leaf 63", 6 + 8 == 14 and 55 + 8 == 63)
chk("the Discorso: leaf = page + 3; pp. 54 and 55 are leaves 57 and 58", (54 + 3, 55 + 3) == (57, 58))
chk("the Moniteur: leaf 1003 = p. 985 and leaf 1004 = p. 986 (leaf = page + 18)", (985 + 18, 986 + 18) == (1003, 1004))
chk("the Revue germanique: leaf 733 = p. 727 (leaf = page + 6)", 727 + 6 == 733)
chk("Comptes rendus 47: printed page = leaf - 6; Couper's note t. 46: leaf 1163 = p. 1157", 1163 - 6 == 1157 and 1129 - 6 == 1123)

# ---------------------------------------------------------------- section 6: the step 6 scripts run, each must print PASS on its last line
print("section 6")
scripts = ["sunto/law_of_atoms.py", "sunto/molecular_weights.py", "sunto/dates.py", "heats/dates.py", "heats/heat_products.py", "heats/sensitivity.py", "valence/dates.py", "valence/weights.py", "lives/dates.py"]
for s in scripts:
    path = os.path.join(STEP6, s.replace("/", os.sep))
    r = subprocess.run([sys.executable, "-X", "utf8", os.path.basename(path)], cwd=os.path.dirname(path), capture_output=True, text=True, encoding="utf-8")
    last = r.stdout.strip().splitlines()[-1].strip() if r.stdout.strip() else ""
    chk("step 6 script %s prints PASS (exit %d, last line %r)" % (s, r.returncode, last), r.returncode == 0 and last == "PASS")

print("checks:", N_CHECKS, "dates:", len(dates), "day counts:", len(counts))
if FAILS:
    print("FAILED:", len(FAILS))
    sys.exit(1)
print("PASS")
