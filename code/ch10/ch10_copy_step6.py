# ponytail: one-shot copy of the chapter 10 step 6 reports into EVIDENCE.md (Part 15), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
# Model: code/ch09/ch09_copy_step6.py. Run once; a second run prints "already copied".
import re, pathlib, datetime, runpy
from fractions import Fraction as F
R = pathlib.Path(".ignore/step6/ch10")

# --- checks by the S6c agent (printed value against computed value; weekdays by Python datetime) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
WK = [((1808, 12, 31), "Sat"), ((1805, 1, 21), "Mon"), ((1809, 2, 27), "Mon"), ((1809, 6, 7), "Wed"), ((1809, 11, 13), "Mon"), ((1809, 12, 11), "Mon"),
      ((1810, 2, 26), "Mon"), ((1810, 8, 1), "Wed"), ((1810, 9, 28), "Fri"), ((1807, 7, 9), "Thu"), ((1806, 12, 8), "Mon"),
      ((1813, 9, 30), "Thu"), ((1813, 11, 4), "Thu"), ((1813, 11, 23), "Tue"), ((1813, 12, 8), "Wed"), ((1814, 3, 11), "Fri"), ((1814, 4, 30), "Sat"),
      ((1814, 9, 3), "Sat"), ((1814, 10, 8), "Sat"), ((1819, 4, 12), "Mon"), ((1819, 9, 18), "Sat"), ((1819, 11, 21), "Sun"), ((1820, 7, 22), "Sat"),
      ((1820, 11, 6), "Mon"), ((1821, 2, 14), "Wed"), ((1821, 12, 9), "Sun"), ((1822, 7, 23), "Tue"), ((1822, 7, 24), "Wed"), ((1822, 7, 31), "Wed"),
      ((1822, 11, 6), "Wed"), ((1826, 11, 30), "Thu"), ((1776, 8, 9), "Fri"), ((1776, 8, 10), "Sat"), ((1809, 10, 7), "Sat"), ((1809, 11, 7), "Tue"),
      ((1821, 3, 8), "Thu"), ((1821, 3, 10), "Sat"), ((1821, 3, 12), "Mon"), ((1821, 4, 8), "Sun"), ((1805, 9, 17), "Tue"), ((1805, 10, 28), "Mon"),
      ((1816, 10, 29), "Tue"), ((1816, 10, 26), "Sat"), ((1811, 2, 21), "Thu"), ((1832, 1, 5), "Thu"), ((1834, 11, 28), "Fri"), ((1856, 7, 9), "Wed"), ((1822, 7, 7), "Sun"), ((1822, 7, 8), "Mon"), ((1822, 7, 14), "Sun"), ((1822, 7, 15), "Mon"), ((1806, 12, 8), "Mon"), ((1807, 7, 9), "Thu"), ((1809, 4, 14), "Fri"), ((1809, 5, 11), "Thu"), ((1820, 7, 22), "Sat")]
for (y, m, d), w in WK:
    assert wd(D(y, m, d)) == w, (y, m, d, wd(D(y, m, d)), w)
# the Republican date of the reading of the memoir of 1805: 1 pluviose an XIII (1 vendemiaire an XIII = 23 Sept. 1804)
assert D(1804, 9, 23) + datetime.timedelta(days=4 * 30) == D(1805, 1, 21)
iv = lambda a, b: (D(*b) - D(*a)).days
INTERVALS = {"21 Jan. 1805 to 31 Dec. 1808": iv((1805, 1, 21), (1808, 12, 31)), "31 Dec. 1808 to 7 June 1809 (list of members)": iv((1808, 12, 31), (1809, 6, 7)),
             "31 Dec. 1808 to 13 Nov. 1809 (Thomson to Dalton)": iv((1808, 12, 31), (1809, 11, 13)), "13 Nov. 1809 to 11 Dec. 1809": iv((1809, 11, 13), (1809, 12, 11)),
             "28 Sept. 1810 (Berthollet to Berzelius) to 1 Aug. 1811 is not computed (July 1811 has no day)": None,
             "12 Apr. 1819 (Dulong and Petit) to 14 Feb. 1821": iv((1819, 4, 12), (1821, 2, 14)), "6 Nov. 1820 (chair founded) to 23 July 1822": iv((1820, 11, 6), (1822, 7, 23))}
assert INTERVALS["21 Jan. 1805 to 31 Dec. 1808"] == 1440 and INTERVALS["31 Dec. 1808 to 7 June 1809 (list of members)"] == 158
assert INTERVALS["12 Apr. 1819 (Dulong and Petit) to 14 Feb. 1821"] == 674
# arithmetic of the memoir of 1808 and the essay of 1811 (printed against computed)
assert round(1.10359 / 0.07321, 3) == 15.074 and round(0.96913 / 0.07321, 3) == 13.238 and F(15074 + 2000, 2000) == F(8537, 1000)   # (15,074 + 2)/2 = 8,537
assert (13 + 3) / 2 == 8 and (13 + 5) / 2 == 9                                      # the Journal prints "13 + 5": a misprint for "13 + 3"
assert abs(100 * 1.10359 / (2.265 - 1.10359) - 95.0216) < 1e-3 and abs(95.02 + 95.02 / 2 - 142.53) < 1e-9 and abs(138 * 2 / 3 - 92) < 1e-12   # 95,02 (printed "92,02")
assert abs(1.10359 / 0.92 + 1.10359 - 2.30314) < 1e-4                               # density of sulphurous gas if 92 of oxygen per 100 of sulphur
assert abs((3 * 1.278 + 1.10359) / 2 - 2.468795) < 1e-6                             # oxymuriatic gas, p. 226 prints 2,468
o_w = 0.5 * 1.10359 / (0.07321 + 0.5 * 1.10359)
assert abs(o_w - 0.88286) < 1e-5 and abs(o_w / (1 - o_w) - 7.5372) < 1e-3 and abs(86.733 / 13.267 - 6.5375) < 1e-3   # water by weight: densities give O:H 7.537, the table of p. 253 prints 6.538
assert abs((55.95 / 1.10359) / (44.05 / 0.96913) * 100 - 111.54) < 0.01             # Dalton 1810 p. 557: 44.05 N : 55.95 O -> 111.54 against Gay-Lussac's 108.9
assert abs((2 - 1.97) / 2 - 0.015) < 1e-12 and abs((200 - 199.89) / 200 - 0.00055) < 1e-12   # 1.97 is 1.5 per cent below 2; 199.89 is 0.055 per cent below 200
assert round(1 / 0.0624, 3) == 16.026                                               # Avogadro 1821: the molecule of hydrogen 0,0624 (oxygen = 1) gives oxygen 16,026
assert abs(1.10359 * 100 / 8.32 - 13.264) < 1e-3   # Avogadro p. 71: mercury density printed 13,25 against 13.264 computed (FLAG 0.014)
assert abs((13.238 + 3) / 2 - 8.119) < 1e-9 and abs(4.21267 / 2 - 2.106335) < 1e-9          # ammonia 8,119 needs 13 + 3; nitrous acid gas 4,21267 / 2 against the 2.10633 that Gay-Lussac verified
assert all(abs(x / 0.07321 - y) < 0.005 for x, y in ((0.625, 8.537), (1.03636, 14.156), (1.52092, 20.775), (2.470, 33.74))) and round(13.25 / 0.07321) == 181   # pp. 63, 63, 63, 70, 71
assert round(1 / 0.0624, 3) == 16.026 and abs(0.878161 * 16.026 - 14.0734) < 1e-3 and abs(32.603 / 16.026 - 2.0344) < 1e-4   # Avogadro 1821: azote 14.07 and sulphur 2.0344 recomputed (printed 13.9733 and 2.0144)
print("dates, weekdays and arithmetic: asserted")
for k, v in INTERVALS.items():
    if v is not None: print("  interval:", k, "=", v, "days")
runpy.run_path("code/ch10/ch10_modern_masses.py")   # replaces the "modern atomic weights" of the avogadro report (prints PASS)

# --- helpers ---
def heading_level(line):
    m = re.match(r"(#{1,6}) ", line)
    return len(m.group(1)) if m else 0
def sec(text, start):
    # the section whose heading line matches `start` (regex, applied from the first '#'); ends at the next heading of the same or a higher level
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if heading_level(l) and re.match(start, l.lstrip("#").lstrip())]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]; lv = heading_level(L[i])
    j = next((k for k in range(i + 1, len(L)) if 0 < heading_level(L[k]) <= lv), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
def block_rows(text, prefix, n):
    # "### L-<prefix>-k" blocks; each ends at the next heading of any level; returned in the order of the ids; asserts ids 1..n with no gap (the order in the file may differ)
    L = text.splitlines(); blocks = {}; k = 0
    while k < len(L):
        m = re.match(r"### (L-" + prefix + r"-(\d+))\s*$", L[k])
        if m:
            j = k + 1
            while j < len(L) and not heading_level(L[j]): j += 1
            body = L[k:j]
            while body and body[-1].strip() in ("", "---"): body.pop()
            assert int(m.group(2)) not in blocks; blocks[int(m.group(2))] = body; k = j
        else: k += 1
    assert sorted(blocks) == list(range(1, n + 1)), (prefix, sorted(blocks))
    return "\n\n".join("\n".join(blocks[i]) for i in sorted(blocks)), len(blocks)
def pipe_rows(text, prefix, n):
    L = [l for l in text.splitlines() if re.match(r"L-" + prefix + r"-\d+ \|", l)]
    ids = sorted(int(re.match(r"L-" + prefix + r"-(\d+)", l).group(1)) for l in L)
    assert ids == list(range(1, n + 1)), (prefix, ids)
    return "\n".join(sorted(L, key=lambda l: int(re.match(r"L-" + prefix + r"-(\d+)", l).group(1)))), len(L)

names = ("volumes", "avogadro", "later", "lives")
rep = {n: (R / f"ch10-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
v, a, l, s = (rep[x] for x in names)
titles = {"volumes": "Gay-Lussac, the memoir on the combination of gaseous substances (Mémoires de la Société d'Arcueil, tome 2, 1809, pp. 207 to 234; read 31 Dec. 1808); its abstract in the Nouveau Bulletin (March 1809); Humboldt and Gay-Lussac 1805; Dalton, A New System, Part II (1810), the appendix pp. 555 to 560; Berthollet's Introduction to the French Thomson (1809); the six usual stories",
          "avogadro": "Avogadro, Essai d'une manière de déterminer les masses relatives des molécules élémentaires des corps (Journal de physique 73, July 1811, pp. 58 to 76); Gay-Lussac's tables of densities (Arcueil tome 2, pp. 252 and 253); Guareschi 1911, Alembic Club Reprint 4 (1893) and Ostwald's Klassiker (1889) as cross-checks; five usual stories",
          "later": "Avogadro 1814 (Journal de physique 78, pp. 131 to 156); Ampère, Lettre à M. le comte Berthollet (Annales de chimie 90, 1814, pp. 43 to 86); Berzelius, tables of atomic weights (Annals of Philosophy 1813 to 1814); Davy 1812 and 1826; Thomson; Avogadro 1821 (Memorie, Turin, vol. 26; read 14 Feb. 1821) and the date 1819; Avogadro on Berzelius (30 Sept. 1813); Wollaston 1814; the rival sets of weights",
          "lives": "lives of Avogadro (whole life), Gay-Lussac (new rows 1808 to 1822), Ampère, Berthollet (new rows), Berzelius, Humboldt, Plana, Botto; timeline 1805 to 1822; 24 tie rows; images; usual stories tested"}
words = lambda t: len(t.split())
sum_words = {"volumes": words(sec(v, r"0\. Summary")), "avogadro": words(sec(a, r"1\. Summary for the main agent")), "later": words(sec(l, r"SUMMARY \(for the main agent\)")), "lives": words(sec(s, r"Summary for the main agent"))}
H15 = "# PART 15. Step 6 reports for chapter 10 (seventeenth session, 2026-12-12)"
ev = ["", H15, "",
      "Copied by `code/ch10/ch10_copy_step6.py`, word for word, from `.ignore/step6/ch10/`. Four agents wrote them, one for each file. All four start with `STATUS: COMPLETE`. The ledger prefixes are L-G10 (volumes; 16 rows, as lines with bars), L-A10 (avogadro; 15 rows), L-R10 (later; 40 rows) and L-V10 (lives; 26 rows; the row L-V10-22 stands after L-V10-26 in the report). "
      f"Words in the summaries: volumes {sum_words['volumes']}, avogadro {sum_words['avogadro']}, later {sum_words['later']}, lives {sum_words['lives']}; they are copied as written. "
      "Not reached by any agent: the volumes source 7 (later statements of the law by Gay-Lussac); the Annales de chimie tome 53 (1805) and the Journal de physique of January 1809; Part I of Dalton 1808 beyond pp. 71 and 188; the page images of Berthollet's Introduction and of the Statique chimique (OCR only); Gay-Lussac's reply to Dalton (not found); Berzelius's Essai of 1819 and the later letters of Berthollet and Berzelius (1812 to 1822); Roscoe 1895 pp. 175 to 176; the Proceedings text of Davy 1826; any page image of Wollaston 1814; the sources of the numbers of Fourcroy and Thénard, Hassenfratz, Proust and Rose that Avogadro uses; Avogadro's memoir of tome LXIX; the day of Ampère's election; the marriage dates of Avogadro and Gay-Lussac.", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 15.{k} {titles[n]} (file `ch10-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 10 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-volumes", "TASK-avogadro", "TASK-later", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]
grows, ng = pipe_rows(v, "G10", 16); arows, na = block_rows(a, "A10", 15); rrows, nr = block_rows(l, "R10", 40); vrows, nv = block_rows(s, "V10", 26)
assert (ng, na, nr, nv) == (16, 15, 40, 26)

LH = '# Chapter 10, "Volumes and molecules" (1805 to 1826)'
MARKS = """## Marks of the S6c agent (chapter 10; written by the integration agent, not by a step 6 agent)

1. **What the S6c agent compared on the page image (5 items; all agree with the reports).** Scratch folder `~/AppData/Local/Temp/claude/s/ch10/s6c/`. (a) A number: Avogadro 1811, p. 59 (IA `bub_gb_MxgTAAAAQAAJ`, leaf 64; leaf = page + 5): "les nombres 1,10359 et 0,07321 ... elle sera à celle-ci comme 15,074 à 1" (L-A10, section 5.2 of the avogadro report). (b) A number that is a misprint: p. 65 (leaf 70): the Journal prints "92,02 d'oxigène sur 100 de soufre ... au lieu de 92 (1)" where the computation gives 95,02 (L-A10-15; the S6c agent did not re-read the "13 + 5" of p. 64). (c) A quote: p. 59: "M. Dalton, à la vérité, a proposé une hypothèse directement contraire à cet égard" (L-A10-4). (d) A date: Arcueil tome 2, p. 207 (IA `bub_gb_Nl87AAAAcAAJ_2`, leaf 216; leaf = page + 9): "Lu à la Société Philomatique, le 31 décembre 1808." (L-G10-1). (e) A tie quote: Berthollet to Berzelius, *Jac. Berzelius Bref* 1:1, p. 9 (Commons `Berzelius_Bref_1.djvu`, page 10 of the file; fetched with `thumb.php?f=...&p=10&w=960`; the `page=` parameter of `Special:Redirect` returned the plate): "les deux premiers volumes des mémoires d'une Société qui se réunit chez moi à Arcueil", and the date line "28 7bre 1810" (E52; "7bre" is September; a Friday). Not re-read: the footnote of p. 47 of Ampère's letter (the Commons PDF of 58 MB was not downloaded), the "13 + 5" of p. 64, the plates of Faraday's journal.
2. **The reading date of the memoir (decision).** 31 Dec. 1808 is printed in the first printing (image, mark 1d). The lives report (Part D) labels it SEC (from a dictionary of science) and "date only"; the image reading of the volumes report supersedes that label. The place is the Société philomathique, **not the Institut**. Chapter 9 (mark 11 of its ledger) records that the pattern "Institut readings are Mondays" fails for 31 Dec. 1808, a Saturday; the failure is explained by the body: the pattern was never a claim about the Société philomathique. The habit of the Société (sittings on Saturdays) is **not found** in any page read. The abstract in the Nouveau Bulletin (N°. 18, March 1809) prints "31 décembre 1809", a misprint for 1808 in a number dated March 1809 (L-G10-13).
3. **The modern masses of the avogadro report (decision; the main agent's note).** The report (section 9 (c), flag 8 of its summary, and `numbers6.py`) compared Avogadro's masses with "modern atomic weights" that the agent took from memory (H 1.008, O 15.999, N 14.007). The S6c agent recomputed the comparison from a stated table: the conventional values of the IUPAC abridged table "Atomic Weights of the Elements 2023" (CIAAW; https://iupac.qmul.ac.uk/AtWt/; read on 2026-12-12; H 1.0080(2), N 14.007(1), O 15.999(1), Cl 35.45(1)) in `code/ch10/ch10_modern_masses.py` (prints PASS). Result [comparison by this book]: the seven printed masses of molecules in the unit "one molecule of hydrogen gas = 1" are **3.9 to 5.0 per cent below** the modern molecular masses (oxygen -5.03, azote -4.73, water -4.47, ammonia -3.89, nitrous gas -4.89, oxide of azote -4.84, oxymuriatic gas -4.06 per cent); the report's "4.5 to 5.0" covered three of the seven. The ratios among gases other than hydrogen agree better (O2/N2 -0.31 per cent; O2/H2O -0.59 per cent), which fits one low factor on the hydrogen unit; this is an inference from the pattern, not a measurement, and the modern density of hydrogen against air was **not** recomputed (the report's "about 0.0695" was a recollection and is dropped). The formulae H2, O2, N2, Cl2 are modern knowledge, not Avogadro's. Dalton 1808 (atom ratios): oxygen 7 against 15.872 is -55.9 per cent, azote 5 against 13.896 is -64.0 per cent. Metals (mercury 181, iron 94) are not compared: they rest on assumed numbers of molecules.
4. **"1819" in the chapter entry (decision; the main agent's note).** The paper that the entry means was read at Turin on Wednesday 14 Feb. 1821 (p. 1, image; L-R10-29). "1819" is not found as a date of that paper (L-R10-35); it fits the Dulong and Petit memoir (read on Monday 12 Apr. 1819; chapter 12), a memoir of Berzelius of May 1819 and the Essai of Berzelius that the paper of 1821 cites, and an Avogadro paper in a journal of Pavia (6th bimestre 1819). The entry is changed by a "Corrected by step 6" line. 14 Feb. 1821 is 674 days after 12 Apr. 1819 (asserted by the copy script).
5. **Two dates that the reports state in two forms (kept, none chosen silently).** (a) Avogadro's second memoir: Guareschi says January 1814, Avogadro in 1843 says February 1814. The later report read the head of the memoir (image, p. 131): "Communiqué à M. Delamétherie, en janvier 1814", printed in the number "FÉVRIER an 1814"; both statements are true of different acts (sent in January, printed in February). (b) The essay of 1811 is in the number "JUILLET an 1811" (pp. 1 to 80 of tome LXXIII); the OCR "AOUT an 1811" is the head of the next article (p. 81, Davy). No day of the month is printed for either. The lives report also records: appointment at Vercelli 7 Oct. or 7 Nov. 1809; suppression of the chair 23/24 or 31 July 1822 (the decree, image: 24 July; "ieri" is 23 July, a Tuesday); Plana's birth (three values); Gay-Lussac's chair (14 Apr., 11 May 1809 or 1808); Ampère's chair at the Collège de France (1824 or 1826); Botto's notice (1857 p. 475 or 1858 p. 479); Avogadro's birth: baptism act "natus pridie" of 10 Aug. 1776 = 9 Aug. 1776 (a Friday; image), Avogadro's own "9 June" in Poggendorff.
6. **The tie of Dalton and Gay-Lussac, 1808 to 1810 (lives report E61 "to be taken from the volumes report"; class decision).** Two judgements in print, in two directions, and no act of one man toward the other: Gay-Lussac's memoir names Dalton at pp. 209, 210 and 231 (footnote p. 209: Dalton's researches "n'ont point de rapport avec les miennes"; "ingénieuse" p. 231; "elle n'est pas entièrement exacte" p. 210; volumes report 2.7, names in the memoir; no ledger row of its own); Dalton's Part II (preface Nov. 1810, OCR) calls the 1805 paper of Humboldt and Gay-Lussac "perfectly satisfactory" (pp. 274 to 275, image; L-G10-7) and, in the appendix pp. 555 to 559, names Gay-Lussac and rejects the rule as exact (L-G10-8); 24 places in the OCR name Gay-Lussac, 8 of them on water, densities or volumes (volumes report 5.2). The two men never wrote to each other in the record (chapter 9: the first personal contact found is 8, 14 and 15 July 1822). Between the two prints stands a gift: Berthollet sent the Arcueil volumes to Dalton in autumn 1809 (chapter 9, row D37; Dalton's footnote at Part II p. 353 names the volume and not the giver; L-G10-11). The tie rests on that gift and on Dalton's letter of 11 Dec. 1809 only. The book does not write that Dalton "answered" Gay-Lussac: Part II names the hypothesis of equal measures and Gay-Lussac's numbers (p. 556: "Gay Lussac could not but see (page 188, Part 1. of this work) that a similar hypothesis had been entertained by me", image in the manifest of `ch10/img/`) and cites no page of the memoir.
7. **Gay-Lussac and Berthollet at Arcueil (the visitor tie of the entry; class decision).** Documents of the time: three printed lists of the Society (1807 and 1809 images, 1817 OCR) with both names; Berthollet's own letter of 28 Sept. 1810 that the Society "se réunit chez moi à Arcueil" (mark 1e); the preface of tome 1 (9 July 1807, signed "Arcueil, 9 juillet 1807"): the Society meets "tous les 15 jours". No letter between the two men was found. "They were friends at Arcueil" is type R only (Arago 1852; Cuvier 1824 on the host). The sentence the book may write: "Gay-Lussac and Berthollet met at Arcueil" (type D). Berthollet's own Introduction to the French Thomson (1809, OCR) says "attention circonspecte" and "examen attentif" of Dalton's hypothesis; the memoir says Berthollet "l'a déjà fortement combattue" (pp. 209 to 210): the memoir describes Berthollet as more hostile than the Introduction is (L-G10-14). The "D36" statement (Thomson to Dalton, 13 Nov. 1809: the memoir is "entirely favourable" and "respect for Berthollet induces him to speak cautiously") is half supported: "très-favorables à cette théorie" p. 231 against "n'est pas entièrement exacte" p. 210; the motive is not in the memoir.
8. **Equal numbers of particles (decision).** No sentence of the memoir of 1808 or of its abstract says that equal volumes of gases hold equal numbers of molecules or atoms (pp. 207 to 234 read on the images; "atome" is Dalton's word only; no "particule"). Dalton's Part II p. 556 states the inference as a condition ("if it could be proved that all elastic fluids have the same number of atoms in the same volume"). Avogadro's essay of 1811 states it as "l'hypothèse qui se présente la première ... et qui paroît même la seule admissible" (p. 58; image) and never uses the words "atome" or "particule". The book writes "Gay-Lussac did not draw the inference in print" with the sentence "none printed, in the pages read".
9. **Avogadro's words (decision).** The essay prints no definition of "molécule intégrante", "molécule constituante" or "molécule élémentaire"; the senses are set by use (avogadro report Table B). The editors differ: Ostwald's Klassiker 1889 note 4 equates the "intégrantes" with atoms; the Alembic Club Reprint 1893 equates the "élémentaires" with atoms and the "intégrantes" with molecules, which the sentences of the essay support. The word "partage" (division) is set at pp. 60 to 62, not at p. 76 (one use there). The essay says "notre hypothèse"; the name "Avogadro's hypothesis" is first met in a print as the title of Nernst's book of 1893, second hand through Guareschi (L-A10, section 9 (e)). The book does not write that Avogadro "distinguished the atom from the molecule" in those words: the essay says "molécule" for all of them.
10. **Priority (decision).** No claim of priority is made between Ampère and Avogadro: Ampère's footnote (Annales de chimie 90, p. 47: "Depuis la rédaction de mon Mémoire, j'ai appris que M. Avogrado avait fait de cette dernière idée la base d'un travail", image by the later agent) says he learned of Avogadro's work after he wrote; Avogadro repeats it in 1821 ("ainsi qu'il le dit, avant de connaître mes mémoires", Memorie 26, p. 12). Both rest on Ampère's word; the date of writing is not printed (the letter is undated; the volume is dated 30 Apr. 1814, a Saturday; Ampère wrote to Pictet on 3 Sept. 1814 that the manuscript was in Berthollet's hands). Ampère's letter prints no weight and no density (the only weights are the potash figures, p. 77), so "Ampère's table" does not exist. Avogadro's memoir of 1814 does not name Ampère (OCR of pp. 131 to 156; images of 6 pages); Avogadro's 1814 numbers and Berzelius's table of May 1814 agree to 0.03 to 3.1 per cent after rescaling (phosphorus 26 per cent: FLAG), and Berzelius names neither Avogadro nor Ampère in the instalments read. Whether Berzelius used Avogadro's numbers is not decided by a document.
11. **Avogadro's hypothesis was "ignored" (decision).** Not shown by the essay. In what the agents read, the first citation by another person is Ampère's note of 1814; Avogadro cites himself in 1827, 1832 and 1843 (Guareschi, second hand); Guareschi (1911, type H) says later writers cited Ampère in preference; Cuvier's report after 6 Nov. 1822 names Proust, Dalton, Wollaston and Gay-Lussac and not Avogadro (L-V10-18; OCR). Searches for the name in nine OCR volumes of Thomson (4th and 5th editions), in the Annals of Philosophy 1813 to 1815, in Davy 1812 and 1826 and in Bruhns vol. 1 found none. These are searches in OCR text: they find the name, not a description of the hypothesis without it. The book writes "not noticed in the sources read", not "ignored for fifty years".
12. **Avogadro's chair (decision).** The decree of 24 July 1822 (image) suppresses four chairs (palaeography, archaeology, sublime physics, public economy) and gives no reason; the usual story "he lost the chair because he supported the revolution of 1821" is not supported by any document read (Guareschi 1911, type H: "causa i moti del 1821"; Chiò 1857, type R; no act of Avogadro in the rising is printed). The decree founding the chair of sublime physics at Turin is of 6 Nov. 1820 (a Monday; the lives report, Part D); the rising began on 8 or 10 Mar. 1821 (two values); the pension named in the decree is 600 lire a year against 300 lire in the letter of 18 Sept. 1819 (not reconciled).
13. **Images.** `ch10/img/` holds 13 files and `ch10/img/MANIFEST.md` (commit 07f0238). The manifest supersedes the lives report Part G in three places: the British Museum file `Gay-Lussac (BM 1954,1103.426.30).jpg` (IM16) is **excluded** (its permission field says CC BY-NC-SA 4.0, though the Commons template says "Public domain"); the DPLA portrait of Avogadro (IM3) is excluded until a date is found; the Delpech lithograph is used from Library of Congress (`Gaylussac_2.jpg`). Google Books scans are allowed (PIPELINE W1b rule of 2026-12-12: the note is a request, not a licence; prefer a non-Google scan when one exists). No Gallica or BnF file is used: the Commons PDF of Annales de chimie 90 is a scan of the Gallica copy and is **not** used as an image (page images of Ampère's letter are for reading only); the Commons file `Berzelius_Bref_1.djvu` is from the BnF copy: do not use its pages as images. No archive.org `jstor-*` page scans.
14. **Rows that repeat a row of this chapter, or an earlier chapter.** The S6c agent scanned `LEDGER.md` for Avogadro (1 line: the tie E25 of chapter 9, "no contact"), Ampère, Berzelius, Berthollet, Arcueil, Humboldt and 1808. No row of chapters 3 to 9 repeats a row of chapter 10 by claim. Reuse by reference: Gay-Lussac's life to 1808 (`9:L-V9-16` to `9:L-V9-22`; rows G1 to G29 of `ch09-lives.md`); the Humboldt and Gay-Lussac journey of 1805 (G10, G11); Dalton's table and Plate IV (`ch09-table.md`; the rival-sets table of the later report uses them); Thomson to Dalton, 13 Nov. 1809 (D36) and the gift of the Arcueil volumes (D37); Dalton and Gay-Lussac in Paris, July 1822 (`9:` E13, E16); Davy (`ch08-lives.md`); Berthollet (`ch06-lives.md`). Ties of chapter 9 that this chapter now covers: E14 (Dalton and Gay-Lussac, 1808 to 1810: mark 6), E24 (Dalton and Berzelius: still chapter 12), E25 (Dalton and Avogadro: no contact found in the reports of this chapter either), E33 (Gay-Lussac and Ampère: E46 of the lives report). Inside chapter 10: L-A10-3 and L-G10-1 (the memoir of 1808 as the premise of the essay); L-A10-15 and the avogadro table A (misprints); L-R10-10 and the lives row E3 (Ampère's note naming Avogadro); L-R10-35 and mark 4 (the date 1819).
15. **Not done by the S6c agent.** No page image was read beyond the five items of mark 1. No new search for Gay-Lussac's reply to Dalton, for the Annales de chimie tome 53, for the Berzelius Essai of 1819, for the later letters of Berthollet and Berzelius, for the third volume of Arcueil beyond the reports, or for the civil record of Gay-Lussac. The reports' OCR-only statements are labelled as the agents labelled them. Git Bash refused the first command of this session (the set-up before each command takes up the limit of the shell, as in chapters 8 and 9); PowerShell and Python were used. No result depends on the failure.
"""
led = ["", "---", "", LH, "", "Copied by script (`code/ch10/ch10_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 15). Cite a row of this chapter as `10:L-G10-1`, `10:L-A10-1`, `10:L-R10-1`, `10:L-V10-1`.", "",
       MARKS, "",
       "## Rows from the volumes report (prefix L-G10; lines with bars: no.; item; what the row says; source and page; label)", "", grows, "",
       "## Rows from the avogadro report (prefix L-A10)", "", arows, "",
       "## Rows from the later report (prefix L-R10)", "", rrows, "",
       "## Rows from the lives report (prefix L-V10; L-V10-22 is the last row in the report)", "", vrows, "",
       "## Tie events (lives report, Part E)", "", sec(s, r"PART E\."), "",
       "## Timeline 1805 to 1822 (lives report, Part D)", "", sec(s, r"PART D\."), "",
       "## Usual stories tested (lives report, Part H)", "", sec(s, r"PART H\."), "",
       "## The statement of the law, every general sentence (volumes report 2.2)", "", sec(v, r"2\.2 The statement of the law"), "",
       "## Table of every datum of the memoir of 1808 (volumes report 2.3)", "", sec(v, r"2\.3 Table of every datum"), "",
       "## Recomputation of the densities and compositions (volumes report 2.4)", "", sec(v, r"2\.4 Recomputation of the densities"), "",
       "## The tests of the volumes task (volumes report 2.8)", "", sec(v, r"2\.8 The tests asked"), "",
       "## Abstract against memoir (volumes report 3.3)", "", sec(v, r"3\.3 Differences between the abstract"), "",
       "## Humboldt and Gay-Lussac 1805: the water ratio and the weights (volumes report 4.2, 4.3, 4.4)", "", sec(v, r"4\.2 The measurement"), "", sec(v, r"4\.3 The weight figures"), "", sec(v, r"4\.4 Test of"), "",
       "## Every place where Dalton's Part II names Gay-Lussac (volumes report 5.2)", "", sec(v, r"5\.2 Every place where Part II"), "",
       "## The passage of Dalton, Part II, pp. 555 to 559, with its arithmetic (volumes report 5.3)", "", sec(v, r"5\.3 The passage pp\. 555"), "",
       "## What Dalton rejects, and why (volumes report 5.4)", "", sec(v, r"5\.4 What Dalton rejects"), "",
       "## The six usual stories (volumes report 6.2)", "", sec(v, r"6\.2 Source 6"), "",
       "## The rule of simple ratios in 1805, 1808 and 1810 side by side (volumes report 6.4)", "", sec(v, r"6\.4 Side by side"), "",
       "## Dates of the volumes report (6.5)", "", sec(v, r"6\.5 Dates"), "",
       "## The chains of the three results of the essay of 1811 (avogadro report 5.1 to 5.3)", "", sec(a, r"5\.1 R1"), "", sec(a, r"5\.2 R2"), "", sec(a, r"5\.3 R3"), "",
       "## Every number of the essay of 1811 (avogadro report 6.1, table A)", "", sec(a, r"6\.1 Table A"), "",
       "## Gay-Lussac's tables of densities and proportions, Arcueil tome 2, pp. 252 and 253 (avogadro report 6.2)", "", sec(a, r"6\.2 Gay-Lussac's tables"), "",
       "## The sentences that set the three kinds of molecule (avogadro report 8.1, table B)", "", sec(a, r"8\.1 Table B"), "",
       "## Dates of the avogadro report (8.4) and the tests of the five usual stories (9)", "", sec(a, r"8\.4 Dates"), "", sec(a, r"9\. Tests of the five usual stories"), "",
       "## Avogadro 1814: the densities that the memoir fixes (later report 1.5) and its recomputations (1.9)", "", sec(l, r"1\.5 Table of the densities"), "", sec(l, r"1\.9 Recomputations"), "",
       "## Ampère 1814: the page map and the transcribed data (later report 2.5)", "", sec(l, r"2\.5 Page map and the transcribed data"), "",
       "## Berzelius 1814 against Avogadro 1814 (later report 3.4 and 3.7)", "", sec(l, r"3\.4 The table"), "", sec(l, r"3\.7 Berzelius 1814 against Avogadro 1814"), "",
       "## Avogadro 1821: the numbers (later report 6.6) and the date 1819 (6.7)", "", sec(l, r"6\.6 The numbers of 1821"), "", sec(l, r"6\.7 What \"1819\" means"), "",
       "## The rival sets of weights, nine sources (later report)", "", sec(l, r"RIVAL SETS"), "",
       "## Tests (a) to (e) of the later task", "", sec(l, r"TESTS \(a\) to \(e\)"), "",
       "## Dates and weekdays of the later report", "", sec(l, r"DATES AND WEEKDAYS"), ""]
lv = ["", "---", "", "# Chapter 10 persons (from `EVIDENCE.md` REPORT 15.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 10)", "",
      "- Avogadro: born 9 Aug. 1776 (a Friday) by the baptism act of 10 Aug. 1776 (image, Guareschi p. CXXX); he himself gave 9 June in Poggendorff (original communication). Appointment at Vercelli 7 Oct. or 7 Nov. 1809 (two values). Suppression of the chair: the decree of 24 July 1822 (image; \"ieri\" = 23 July); Guareschi's body says 31 July. Marriage: no date printed. The usual story of the chair and the rising of 1821 is not supported (decree gives no reason). The OCR of Guareschi damages dates (\"4846\" for 1816, \"4894\" for 1821, \"1829\" for 1822): a date of that book is IMG only where the report says so.",
      "- Gay-Lussac: the new rows 1808 to 1822 rest on secondary sources (RH, DSB, RC); no document for the marriage (1808), the explosion (3 June 1808), the chairs of 1809 and 1810. The reading of 31 Dec. 1808 at the Société philomathique is IMG (the volumes report; the S6c agent compared the page).",
      "- Berthollet to Berzelius, 28 Sept. 1810: the Society \"se réunit chez moi à Arcueil\" (page image compared by the S6c agent, E52). Berzelius to Berthollet, early 1811 (the editor's date): thanks for the Arcueil volumes; Gay-Lussac's gas determinations \"m'ont aidé considérablement\" (image, p. 14 to 15). Dalton had the same gift in autumn 1809 (chapter 9, D37).",
      "- Images: see mark 13 of the chapter 10 ledger (BM Gay-Lussac file excluded: CC BY-NC-SA; DPLA Avogadro excluded until dated; the Commons PDF of Annales 90 and the Bref djvu come from BnF copies: not for images).",
      "- Label weakness: only the lives report's page images are IMG (Guareschi pp. II, III, V, CXXX to CXXXII; Faraday pp. 95 and 99; Bref pages; Arcueil lists 1807 and 1809); the other life rows are OCR or SEC. Image-check IM3, IM13, IM15 and IM16 before print (IM16 is now excluded).", "",
      "# Life sheet of Avogadro (whole life; lives report Part A)", "", sec(s, r"PART A\."), "",
      "# Gay-Lussac, new rows 1808 to 1822 (lives report Part B; rows G1 to G29 are in the chapter 9 persons)", "", sec(s, r"PART B\."), "",
      "# Ampère, Berthollet (new rows), Berzelius, Humboldt, Plana, Botto (lives report Part C)", "", sec(s, r"PART C\."), "",
      "# Images, public domain only (lives report Part G; see the marks above)", "", sec(s, r"PART G\."), ""]
for fn, add, key in (("EVIDENCE.md", ev, H15), ("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 10 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
    print(fn, "appended", len("\n".join(add)))
print("PASS")
