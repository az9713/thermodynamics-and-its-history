# ponytail: one-shot copy of the chapter 12 step 6 reports into EVIDENCE.md (Part 17), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
# Model: code/ch13/ch13_copy_step6.py and code/ch10/ch10_copy_step6.py. Run once; a second run prints "already copied".
# Everything is computed and asserted first; nothing is written until the end, so a failed assertion leaves the three files unchanged.
import re, pathlib, datetime, math
from fractions import Fraction as F
R = pathlib.Path(".ignore/step6/ch12")

# --- checks by the S6c agent (printed value against computed value; weekdays by Python datetime) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
WK = [((1815, 5, 29), "Mon"), ((1818, 3, 2), "Mon"), ((1818, 3, 16), "Mon"), ((1818, 3, 23), "Mon"), ((1818, 2, 21), "Sat"), ((1818, 7, 27), "Mon"),
      ((1817, 4, 5), "Sat"), ((1791, 10, 2), "Sun"), ((1819, 1, 15), "Fri"), ((1819, 2, 6), "Sat"), ((1819, 3, 1), "Mon"), ((1819, 3, 25), "Thu"),
      ((1819, 4, 12), "Mon"), ((1819, 4, 16), "Fri"), ((1819, 4, 19), "Mon"), ((1819, 5, 2), "Sun"), ((1819, 5, 12), "Wed"), ((1819, 5, 13), "Thu"),
      ((1819, 6, 12), "Sat"), ((1818, 8, 24), "Mon"), ((1818, 10, 19), "Mon"), ((1820, 6, 21), "Wed"), ((1821, 2, 15), "Thu"), ((1822, 12, 2), "Mon"),
      ((1822, 12, 23), "Mon"), ((1823, 1, 20), "Mon"), ((1823, 1, 27), "Mon"), ((1823, 3, 31), "Mon"), ((1823, 9, 15), "Mon"), ((1823, 10, 9), "Thu"),
      ((1828, 5, 18), "Sun"), ((1828, 5, 19), "Mon"), ((1838, 7, 20), "Fri"), ((1838, 7, 23), "Mon"), ((1838, 7, 30), "Mon"), ((1838, 8, 20), "Mon"),
      ((1838, 8, 27), "Mon"), ((1838, 9, 13), "Thu"), ((1838, 9, 17), "Mon"), ((1838, 10, 22), "Mon"), ((1838, 11, 19), "Mon"), ((1838, 12, 3), "Mon"),
      ((1838, 12, 5), "Wed"), ((1829, 12, 7), "Mon"), ((1814, 11, 4), "Fri"), ((1820, 11, 13), "Mon"), ((1820, 12, 4), "Mon"), ((1820, 12, 26), "Tue")]
for (y, m, d), w in WK:
    assert wd(D(y, m, d)) == w, (y, m, d, wd(D(y, m, d)), w)
iv = lambda a, b: (D(*b) - D(*a)).days
assert iv((1818, 8, 24), (1819, 4, 12)) == 231 and iv((1819, 4, 12), (1821, 2, 15)) == 675     # atoms report, section I
assert abs(iv((1814, 11, 4), (1817, 4, 5)) / 30.4375 - 29.0) < 0.05                               # Biot "seize mois" against 29 months (the day of the marriage is MacTutor's, SEC)
assert iv((1818, 3, 2), (1818, 3, 16)) == 14
# the weekday that the lives report gets wrong (it prints "Mon. 12 June 1819" for Berzelius leaving Paris; the date is from OCR of RB p. 198)
assert wd(D(1819, 6, 12)) == "Sat" and wd(D(1823, 10, 29)) == "Wed"
# the table of p. 403 of Petit and Dulong 1819 (printed values; exact fractions)
ROWS = [("Bi", "0.0288", "13.30", "0.3830"), ("Pb", "0.0293", "12.95", "0.3794"), ("Au", "0.0298", "12.43", "0.3704"), ("Pt", "0.0314", "11.16", "0.3740"),
        ("Sn", "0.0514", "7.35", "0.3779"), ("Ag", "0.0557", "6.75", "0.3759"), ("Zn", "0.0927", "4.03", "0.3736"), ("Te", "0.0912", "4.03", "0.3675"),
        ("Cu", "0.0949", "3.957", "0.3755"), ("Ni", "0.1035", "3.69", "0.3819"), ("Fe", "0.1100", "3.392", "0.3731"), ("Co", "0.1498", "2.46", "0.3685"),
        ("S", "0.1880", "2.011", "0.3780")]
prods = [F(p) for _, _, _, p in ROWS]
mean = sum(prods) / len(prods)
assert abs(float(mean) - 0.3752846) < 1e-6 and abs(float((max(prods) - min(prods)) / mean) * 100 - 4.130) < 0.001 and abs(float(max(prods) / min(prods)) - 1.04218) < 1e-5
assert F("0.0314") * F("11.16") == F("0.350424") and abs(0.3740 / 0.350424 - 1.0673) < 1e-4           # platinum: printed product 6.7 per cent above c x w
assert sum(1 for p in prods if abs(float(p / mean) - 1) < 0.01) == 7 and sum(1 for p in prods if abs(float(p / mean) - 1) < 0.02) == 11
# the weights of the Essai of Berzelius (oxygen = 100) against the weights of the memoir (oxygen = 1), with the factors of the atoms report E2
ESSAI = {"S": "201.166", "Bi": "1773.8", "Pb": "2589.00", "Au": "2486.0", "Pt": "1215.226", "Sn": "1470.68", "Ag": "2703.21", "Zn": "806.45",
         "Te": "806.45", "Cu": "791.39", "Ni": "739.51", "Fe": "678.43", "Co": "738.00"}
FAC = {"S": F(1), "Bi": F(3, 4), "Pb": F(1, 2), "Au": F(1, 2), "Sn": F(1, 2), "Ag": F(1, 4), "Zn": F(1, 2), "Te": F(1, 2), "Cu": F(1, 2), "Ni": F(1, 2), "Fe": F(1, 2), "Co": F(1, 3)}
for el, c, w, p in ROWS:
    r = float(F(w) / (F(ESSAI[el]) / 100))
    if el == "Pt": assert abs(r - 0.9183) < 1e-3
    else: assert abs(r / float(FAC[el]) - 1) < 0.0022, (el, r)
ep = [float(F(c) * F(ESSAI[el]) / 100) for el, c, w, p in ROWS]
assert 3.97 < max(ep) / min(ep) < 3.99
# the water paper of 1820 (printed against computed)
h = [12.434, 12.601, 12.418]
assert abs(sum(h) / 3 - 12.4843) < 1e-4 and abs(12.488 - sum(h) / 3 - 0.0037) < 1e-4 and abs((13.27 - 12.488) / 12.488 - 0.0626) < 1e-4 and abs(12.488 / 0.782 - 15.97) < 0.01 and abs(12.488 / 2 - 6.244) < 1e-12
# the prize memoir (printed against computed)
assert abs(1.165 ** (1 / 20) - 1.007665) < 1e-5 and abs(2.374 / 0.416 - 5.707) < 1e-3 and abs(math.log(2.35, 2) - 1.2327) < 1e-4
# Dulong 1829 and Petit 1818
assert abs((1.421 - 1.405) / 0.421 - 0.038) < 5e-4 and abs(72.2 / 17 - 4.25) < 0.01 and abs(0.240 / 0.421 - 0.57) < 0.005 and abs(1 / 0.00375 - 266.667) < 1e-3
print("dates, weekdays and arithmetic: asserted")
for k, v in {"24 Aug. 1818 to 12 Apr. 1819": 231, "12 Apr. 1819 to 15 Feb. 1821": 675, "2 to 16 Mar. 1818": 14}.items(): print("  interval:", k, "=", v, "days")

# --- helpers ---
def heading_level(line):
    m = re.match(r"(#{1,6}) ", line)
    return len(m.group(1)) if m else 0
def sec(text, start):
    # the section whose heading line matches `start` (regex, applied after the '#'); ends at the next heading of the same or a higher level
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if heading_level(l) and re.match(start, l.lstrip("#").lstrip())]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]; lv = heading_level(L[i])
    j = next((k for k in range(i + 1, len(L)) if 0 < heading_level(L[k]) <= lv), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
def block_rows(text, prefix, n):
    # "### L-<prefix>-k" blocks; each ends at the next heading of any level; asserts ids 1..n with no gap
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
def table_rows(text, prefix, n):
    # rows "| <prefix>-k | ..." of a table; asserts ids 1..n
    L = [l for l in text.splitlines() if re.match(r"\| " + prefix + r"-\d+ \|", l)]
    ids = sorted(int(re.match(r"\| " + prefix + r"-(\d+)", l).group(1)) for l in L)
    assert ids == list(range(1, n + 1)), (prefix, ids)
    return len(L)

names = ("atoms", "cooling", "gases", "lives")
rep = {n: (R / f"ch12-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
a, c, g, s = (rep[x] for x in names)
titles = {"atoms": "Petit and Dulong, Recherches sur quelques points importans de la théorie de la chaleur (Annales de chimie et de physique 10, 1819, pp. 395 to 413; presented 12 April 1819); the weights of Berzelius's Essai sur la théorie des proportions chimiques (1819); Berzelius and Dulong on the composition of water (Annales 15, 1820, pp. 386 to 395); first judgements in print 1819 to 1821; seven usual stories",
          "cooling": "Dulong and Petit, Recherches sur la mesure des températures et sur les lois de la communication de la chaleur (the prize memoir; Annales de chimie et de physique 7, 1818, pp. 113 to 154, 225 to 264, 337 to 367); the paper on expansion of 1815 (Bulletin des sciences, June 1815; German translation); the reprint in the Journal de l'École polytechnique 11; the Académie notices of 2 and 16 March 1818; six usual stories",
          "gases": "Dulong, Recherches sur la chaleur spécifique des fluides élastiques (Annales 41, 1829, pp. 113 to 158); Arago and Dulong, Exposé des recherches faites par ordre de l'Académie royale des Sciences, pour déterminer les forces élastiques de la vapeur d'eau à de hautes températures (Annales 43, 1830, pp. 74 to 110); Petit, Sur l'emploi du principe des forces vives dans le calcul de l'effet des machines (Annales 8, 1818, pp. 287 to 305); Arago on the combustion table of Dulong (Comptes rendus 7, 1838, pp. 871 to 877)",
          "lives": "lives of Dulong (whole life) and Petit (whole life); new rows for Berzelius (1818 to 1819) and Arago; the visitor tie (Berzelius and Dulong, letter of 1 March 1819); other ties; timeline 1815 to 1838; 23 rows V12; images not reached; usual stories tested"}
words = lambda t: len(t.split())
sum_words = {"atoms": words(sec(a, r"1\. SUMMARY")), "cooling": words(sec(c, r"Summary \(for the main agent\)")), "gases": words(sec(g, r"Summary \(under 300")), "lives": words(sec(s, r"1\. Summary"))}
# ledger rows
arows, na = block_rows(a, "A12", 19); crows, nc = block_rows(c, "C12", 15)
ng = table_rows(g, "G12", 31); nv = table_rows(s, "V12", 23)
assert (na, nc, ng, nv) == (19, 15, 31, 23)
H17 = "# PART 17. Step 6 reports for chapter 12 (seventeenth session, 2026-12-12)"
ev = ["", H17, "",
      "Copied by `code/ch12/ch12_copy_step6.py`, word for word, from `.ignore/step6/ch12/`. Four agents wrote them, one for each file. All four start with `STATUS: COMPLETE`. The ledger prefixes are L-A12 (atoms; 19 rows as `###` blocks), L-C12 (cooling; 15 rows as `###` blocks), G12 (gases; 31 rows as lines of a table, ids without the letter L) and V12 (lives; 23 rows as lines of a table, ids without the letter L). "
      f"Words in the summaries: atoms {sum_words['atoms']}, cooling {sum_words['cooling']}, gases {sum_words['gases']}, lives {sum_words['lives']}; they are copied as written. "
      "Not reached by any agent: the first printing of the expansion paper (Annales tome 2, 1816); the programme of the prize, Fourier's report and the other members of the commission; the plates of the prize memoir; a word-for-word comparison of the prize memoir with its reprint in the Journal de l'École polytechnique; a printed table of Berzelius's weights of 1818 and the day of issue of the Essai; Berzelius's own judgement on the law; the pages 110 and 111 of Annales tome 43 (the steam table to 50 atmospheres and the signatures); the 30-observation table (19 rows) and the Boyle series I and II of the report of 1830; 16 of 19 pages of Petit 1818 and all pages of the Comptes rendus of 1838 on the image; the steam commission of 1823 (members and day); the day of birth of Dulong and the day of his death; the second part of Dulong 1829; the division of the work between Dulong and Petit; images of any person or place (the lives agent made no search); Dalton and Berzelius after the print of March 1814.", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 17.{k} {titles[n]} (file `ch12-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 12 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-atoms", "TASK-cooling", "TASK-gases", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]

LH = '# Chapter 12, "Dulong and Petit: the heat of atoms" (1815 to 1838)'
MARKS = """## Marks of the S6c agent (chapter 12; written by the integration agent, not by a step 6 agent)

1. **What the S6c agent compared on the page image (4 items, and one more; all agree with the reports).** Scratch folder `~/AppData/Local/Temp/claude/s/ch12/s6c/`. (a) A number: Petit and Dulong 1819, p. 403 (IA `s3id13207780`, leaf 407; leaf = page + 4): the row "Platine, 0,0314 | 11,16 | 0,3740"; 0.0314 x 11.16 = 0.350424 (asserted), so the printed product is 6.7 per cent above c x w (atoms report, section 4a, the FLAG). The other 12 rows are as the report copies them (the ink spot on the gold weight and the stain on the copper product do not hide a digit). (b) A quote: p. 405 (leaf 409): "on est autorisé à en conclure la loi suivante :" and, on its own line, "Les atomes de tous les corps simples ont exactement la même capacité pour la chaleur."; also p. 405 "nous avons dû nous décider en faveur de celle qui établissait la relation la plus simple entre les élémens que nous comparions". (c) A date: Dulong 1829, Annales tome 41, p. 113 (IA `s3id13208100`, leaf 117; leaf = page + 4): "(Académie des Sciences; séance du 18 mai 1828.)", running head "T. XLI."; 18 May 1828 was a Sunday (asserted; the gases report, section 1.1, flags it; the S6c agent decides nothing about the cause). (d) A tie quote: Berzelius, Reseanteckningar, printed p. 185 (Runeberg `jbreseant`, page 0207, image `https://runeberg.org/img/jbreseant/0207.1.jpg`; running head "MARS 1819."): "Jämte dessa är jag sysselsatt att i sällskap med Dulong närmare bestämma vattnets sammansättning, än hittills skett ... som yttrade, att han funnit vätgasens egentliga vikt ringare, än Biot uppger. Detta gaf oss anledning att företaga en series af försök, som ännu ej är fullt slutad. Vi finna vattnet sammansatt af 88,94 d. syre mot 11,06 d. väte ... Vätgasens egentliga vikt är 0,0695, och vikten af en partikel väte är 6,25 eller något ringare." The dateline "Paris den 1 mars 1819" is on the page before (p. 184); the S6c agent did not compare it. (e) One more: Biot's notice on Petit, Annales tome 16, p. 335 (IA `s3id13207840`, leaf 339; leaf = page + 4): "communauté de travail qui s'était établie entre lui et M. Dulong" (the sentence begins on p. 334), "Seize mois après son mariage, sa femme tomba malade, et elle mourut le 5 avril 1817" and "le 21 juin 1820, à l'âge de vingt-neuf ans, Petit fut enlevé à l'amitié et aux sciences" (as in the lives report, rows V12-12 and V12-13). Not re-read: every other page; the Comptes rendus of 1838; the Procès-verbaux.
2. **Weekdays (script).** 48 dates of the reports were computed by Python and agree with the printed weekdays, **except one**: the lives report (timeline, and the row for Berzelius leaving Paris with Brongniart) prints "Mon. 12 June 1819"; 12 June 1819 was a **Saturday** (asserted). The date rests on OCR of RB p. 198; the S6c agent did not read the page image. Use "12 June 1819 (a Saturday)" or leave the weekday out. The weekdays that the reports flag stand: 18 May 1828 a Sunday; 13 Sept. 1838 a Thursday against the sitting of Monday 17 Sept. 1838; the header "5 Dec. 1838" is a Wednesday and the sitting is Monday 3 Dec. 1838 (inference; page image not opened). Computed intervals: 24 Aug. 1818 to 12 Apr. 1819 = 231 days; 12 Apr. 1819 to 15 Feb. 1821 = 675 days; Nov. 1814 (4 Nov. is MacTutor's, SEC) to 5 Apr. 1817 = 29.0 months, against Biot's "seize mois".
3. **Reports that disagree, and what the S6c agent decides.** (i) The Annales de chimie et de physique tome 15 (1820): the lives report says that it is not on the Internet Archive and lists the joint paper on water as "not obtained"; the atoms report found it (IA item `annales-de-chimie-et-de-physique-vol-15`, leaf = page + 17) and read pp. 386, 389, 393, 394 and 395 on the image. **The atoms report holds**; the rows of the lives report (section 5(b), timeline row "1820", section 10) are superseded. (ii) The year of tome 7: the title of the Internet Archive item and the title page (OCR) read 1817; the cahiers are February to April 1818 and the footnote of p. 113 names the sitting of 16 March 1818 (cooling 7.2; lives part 2). Both reports agree that the printing is of 1818. (iii) The atoms report says that the cooling report was PARTIAL when it was written; it is COMPLETE now; its story (f) (specific heats rise with temperature) is answered in decision 7. (iv) The lives report flag 3 (the letter of 2 May 1819 says "all simple gases" and "a few days ago") is not resolved by the atoms report. It stays a flag.
4. **The year of the prize memoir (decision).** Three dates, none on the title page: the first paper on expansion read at the Institut on Mon. 29 May 1815 (translation, OCR; Biot's report June 1815, IMG); the commission's report (Fourier) on Mon. 2 Mar. 1818 and the award on Mon. 16 Mar. 1818 (Annales 7, pp. 322 to 324, IMG for p. 323); the printing in the cahiers of February to April 1818 (the cahier of February carries the footnote of 16 March and a "Note ajoutée" on p. 154). The date of reading or of deposit of the prize memoir: not found. The chapter dates it by the award and the cahiers. The entry's "1817" has no document of that year for this memoir.
5. **"Dulong and Petit announced the law on 12 April 1819" (decision).** Supported with two limits (atoms test (a)): the head says "Présentées", the sitting (p. 429) says "M. Dulong lit"; the month of the number is not printed; the first print of the law by another person is Annals of Philosophy XIII, June 1819, pp. 463 to 464 (OCR). The chapter writes "the memoir, whose head says it was presented on 12 April 1819 and whose reading the minutes give to Dulong".
6. **"A heat measurement corrected the chemists' atomic weights" (decision).** The memoir prints no correction of a named weight and names no source for any weight (atoms L-A12-5). The test of the atoms report (E4; script `weights_essai.py`; asserted again here): 12 of the 13 weights equal the weight of Berzelius's Essai (oxygen = 100; title page 1819) divided by 100 and multiplied by 1, 3/4, 1/2, 1/3 or 1/4 within 0.22 per cent; with the Essai weights the 13 products span a ratio 3.98, with the memoir's weights 1.04218; platinum does not fit (0.9183). The memoir says (p. 405, image) that the choice went to the hypothesis "qui établissait la relation la plus simple". The chapter writes that a heat measurement **chose among multiples** of Berzelius's weights; it does not write "corrected", and it names no element as corrected. Whether Berzelius changed a weight after the memoir: not found.
7. **"The law used Berzelius's weights of 1818" and "specific heats rise with temperature" (decisions).** "Of 1818": not supported, not decided (no printed table of 1818 found; the Essai has the title-page date 1819; Berzelius was in Paris from Mon. 24 Aug. 1818 to June 1819 and gave Dulong "ett halft exemplar af tabellerna" before Fri. 15 Jan. 1819, RB p. 181, IMG, which tables is not named). The chapter says "the weights of the Essai of 1819". The rise with temperature is **not in the memoir of 1819** (atoms 4b: no table at two temperatures); it is in the prize memoir (iron 0.1098, 0.1150, 0.1218, 0.1255 at 0 to 100, 200, 300, 350 degrees, p. 148, IMG; platinum 0.0355 at both ends, so platinum does not rise; cooling 7.3(c)). Thomson (Annals of Philosophy XIII, 1819, OCR) says so of the prize memoir, "unless platinum be an exception".
8. **Words that the record does not support.** Do not write: "the law of Dulong and Petit" as a phrase of 1819 to 1822 (not found in any print read; the authors write "la loi", "notre loi"); "Dulong and Petit corrected Berzelius's weights"; "exactly the same" as a measured result (the printed spread is 4.13 per cent, on weights chosen by the authors); "tellurium and cobalt were wrong" (no document found); "the memoir shows that specific heats rise with temperature" (for 1819); "Arago and Dulong" as the printed authors of the report of 1830 (the head page prints no name; the text says "la commission" and "nous"; the attribution is the convention); "Dulong's 1,410" (Rankine's reduction; Dulong prints 1,421); "Dulong lost an eye and fingers in an explosion of nitrogen chloride in 1811" (the speech names neither the substance nor a year; Wikipedia fr says Oct. 1812, SEC); "Dulong was left out of the Académie for lack of money" and similar motives (none documented); "Berzelius visited Dalton in 1818" (not in his journal, OCR); "Dalton and Berzelius quarrelled" (one courteous print of March 1814, no answer found); "Petit died of tuberculosis" (Biot: "maladie de poitrine"); "Petit taught at a lycée" (École centrale of Besançon); "Dulong and Petit divided the work" (no document of the time says who proposed, measured or wrote).
9. **The division of the work and the order of names (decision).** No document of the time divides the work. The order of the names changes between documents and twice on one page of Biot (p. 333): Dulong-Petit on the heads of the prize memoir (Annales 7, pp. 113, 225, 337) and in the notice of 16 March 1818; Petit-Dulong in the notice of 2 March 1818 (p. 323), in the head of 1819 (tome 10) and in the body of the Bulletin report of June 1815 (the title of that report reads Dulong-Petit). The chapter keeps the order of each document and states none as a rule.
10. **The visitor tie (decision).** Berzelius and Dulong, March 1819: a tie (each acts on the other: Berzelius's cobalt-oxide result and Dulong's lower weight of hydrogen; "Detta gaf oss anledning"), type D, IMG (mark 1d). Not decided: the place (Arcueil by inference from p. 184 and the letter of 25 March 1819); the addressee (C. Palmstedt, by the heading of the section). The joint paper (Annales 15, pp. 386 to 395; 12.488 parts of hydrogen per 100 of oxygen; hydrogen atom 6.244) names Berthollet's laboratory at Arcueil (p. 387, OCR). The water work does **not** enter any of the 13 weights of the table of 1819 (atoms F5).
11. **Dates in two forms or not found.** Dulong born "au commencement de 1785" (Arago's speech, IMG p. 582); the day, 12 or 13 Feb., is Wikipedia's (SEC). Dulong's death: the funeral Fri. 20 July 1838 (CR7, OCR); the day of death, 18 or 19 July, not found. Petit died Wed. 21 June 1820 (Biot, IMG p. 335) against 29 June (Jamin 1855, SEC). Petit's marriage Nov. 1814 (Biot, "je cite cette date précise"); 4 Nov. is MacTutor's. Petit entered the École polytechnique in 1807 by computation (no year in Biot). The memoir of 1829 is dated 18 May 1828, a Sunday.
12. **Numbers that conflict or are flagged** (each is shown with its print in the text; none is corrected silently). Atoms: the platinum product 0,3740 against c x w = 0.350424; the weight of gold 12,43 (last digit partly covered by an ink spot); the printed mean 12.488 against 12.4843 (0.0037); "presque un douzième" against 1/16.0 (6.26 per cent); the hydrogen density 0,0695 (letter) against 0,0687 or 0,0688 (paper; Thomson 1820 "0·0688, or 0·0689"). Cooling: mercury minus air at 300 degrees 8 1/3 (1815), 8.23 (1816), 7.30 (1817), at 250 degrees 5.83 then 4.95; a = 1.0077 from 1.165 per 20 degrees (1.007665); the sixth law prints 0,315 for hydrogen where the text has 0,38; the ratios 3,45 and 0,965 "at 0m,76" are ratios at 1 m (3.53 and 0.948 at 0.76 m); the second law says "décroissent" where p. 252 says "croît"; the time law p. 263. Gases: k = 1,421 for air, oxygen 1,413 to 1,417, hydrogen 1,405 to 1,409 (spread 0.016, 3.8 per cent of k - 1); the "0,00575" of the OCR for 0,00375; 233,4 for 223,3 (p. 108); "0°,4" against 0.73; 39 Boyle experiments printed against 42 rows counted; 17 kg m (steam) against 72.2 kg m (air), 4.25 times (72.19 recomputed); the ordinance 9 Oct. 1823 (IMG) against the OCR's "7 octobre 1828". Lives: Biot's "seize mois" against 29 months; "vingt-neuf ans" (28 completed years); Biot's "1814" for the paper of Arago and Petit (the Annales began in 1816).
13. **Images (decision).** The lives agent made no search for images (lives report section 8: "Not reached"). Chapter 12 therefore has **no image list**; the W1b agent starts from nothing. Persons and places to look for: Dulong, Petit, Berzelius (Paris 1818 to 1819), Arago, Berthollet's house at Arcueil, the École polytechnique, the Société philomathique, Hachette, Biot, Gay-Lussac, Thénard, Magendie, the apparatus plates of the prize memoir (planche 2, figures 1 to 4), plates 1 and 2 of the report of 1830 (the tower of mercury; Internet Archive leaves 115 and 117 of tome 43 are named in the gases report, section 10), the title pages. Rules as in `PIPELINE.md` W1b (public domain only; no US-only file; no Gallica or BnF file; no `jstor-*` scan; Google scans allowed). The Wellcome scans (`s3id...`) carry a Wellcome notice: W1b must read it before use.
14. **Modern values (decision).** None is used by this S6c agent. The atoms report compared no modern atomic weight (no cited table in its task). Step 8 may add one: it must come from a cited table (read in that step), and the comparison is labelled [comparison by this book]. The modern value of the ratio of the specific heats of air (and of hydrogen) is likewise not given here.
15. **Chapters 9, 10 and 11 (reliance).** Chapters 9 and 10 are integrated: `9:L-T9-9` (Dalton 1808, Plate IV: the weights of 20 elements; hydrogen 1, oxygen 7), `9:L-T9-11` (the word "atom"; p. 72 "inversely as the weights of their atoms"), `10:L-R10-14` (Berzelius's table of 47 elementary bodies, oxygen = 100, May 1814), `10:L-R10-34` and `10:L-R10-35` (Avogadro 1821 takes the water weights of Berzelius and Dulong; quotes "MM. Petit et Dulong" and the date of 1819), `LIVES.md` rows BZ10 (Berzelius at Paris from 24 Aug. 1818) and BT12 (Berthollet receives him), and the lines of `LEDGER.md` for chapter 10 that leave "Dulong and Petit, 12 Apr. 1819" and "Berzelius and Dulong, Berzelius and Dalton" to chapter 12 (date only). Chapter 11 is not integrated: its four reports (all COMPLETE now) are in `.ignore/step6/ch11/`; the plan cites them by file and section (`ch11-heats.md`, `ch11-sound.md`) and gives no row ids.
16. **Rows that repeat a row of this chapter or an earlier chapter.** Reuse by reference: Berzelius at Paris and Berthollet (`LIVES.md` BZ10, BT12); Berzelius's 1814 table (`10:L-R10-14`); Dalton 1808 (`9:L-T9-9`); Laplace, Clément and Desormes, Gay-Lussac and Welter, Delaroche and Bérard (chapter 11, raw reports); Carnot's citations of Petit and of Dulong and Petit (`13:L-N13-...`, `CH13-PLAN.md` section 2). The ledger of chapter 13 cites chapter 12 only by file and section; when this chapter is written, replace those pointers by `12:` row ids.
17. **Not done by the S6c agent.** No page image beyond mark 1. No new search of any source. The Comptes rendus of 1838, the Procès-verbaux and the Journal de l'École polytechnique reprint were not opened. The reports' OCR-only statements are labelled as the agents labelled them. Git Bash failed for the four step 6 agents (the shell set-up takes up the limit of the shell); in this session Git Bash, PowerShell and Python worked.
"""
led = ["", "---", "", LH, "", "Copied by script (`code/ch12/ch12_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 17). Cite a row of this chapter as `12:L-A12-1`, `12:L-C12-1`, `12:G12-1` (the rows of the gases report have no letter L) and `12:V12-1` (likewise).", "",
       MARKS, "",
       "## Rows from the atoms report (prefix L-A12; 19 rows)", "", arows, "",
       "## Rows from the cooling report (prefix L-C12; 15 rows)", "", crows, "",
       "## Rows from the gases report (prefix G12; 31 rows; a table with the columns id, source and page, label, quote, translation by the agent)", "", sec(g, r"7\. Ledger rows"), "",
       "## Rows from the lives report (prefix V12; 23 rows; a table with the columns row, claim, source, type, label, status)", "", sec(s, r"7\. Ledger rows"), "",
       "## Ties (lives report, section 5: the visitor tie and the other ties)", "", sec(s, r"5\. The visitor tie"), "",
       "## Timeline 1815 to 1838 (lives report, section 6; the weekday of 12 June 1819 is wrong: see mark 2)", "", sec(s, r"6\. Timeline"), "",
       "## Usual stories tested (lives report, section 9)", "", sec(s, r"9\. Usual stories"), "",
       "## Not found (lives report, section 10)", "", sec(s, r"10\. Not found"), "",
       "## Petit and Dulong 1819: symbol table (atoms report 3)", "", sec(a, r"3\. Symbol table"), "",
       "## The table of p. 403, as printed and recomputed (atoms report 4a)", "", sec(a, r"4a\. The table"), "",
       "## Tables that the memoir of 1819 does not print (atoms report 4b)", "", sec(a, r"4b\. Tables that"), "",
       "## Chain of the result of 1819 and of the weights and the water (atoms report 5)", "", sec(a, r"5\. Chain of the result"), "",
       "## Inputs from other persons, memoir of 1819 (atoms report 6)", "", sec(a, r"6\. Inputs from other persons"), "",
       "## Words: atome, molécule, particule, capacité, loi, chaleur (atoms report, appendix A)", "", sec(a, r"A\. Words"), "",
       "## Uncertainty in the memoir of 1819 (atoms report, appendix C)", "", sec(a, r"C\. Uncertainty"), "",
       "## The weights of the memoir against the Essai of Berzelius (atoms report, appendix E)", "", sec(a, r"E\. Source 3"), "",
       "## Berzelius and Dulong on the composition of water, 1820 (atoms report, appendix F)", "", sec(a, r"F\. Source 4"), "",
       "## First judgements in print, 1819 to 1826 (atoms report, appendix G)", "", sec(a, r"G\. Source 5"), "",
       "## Tests of the usual stories, memoir of 1819 (atoms report, appendix H)", "", sec(a, r"H\. Source 6"), "",
       "## Table of dates (atoms report, appendix I)", "", sec(a, r"I\. Table of dates"), "",
       "## Not found, atoms report (section 9)", "", sec(a, r"9\. Not found"), "",
       "## The prize memoir: head, dates and symbol table (cooling report 2 and 3)", "", sec(c, r"2\. Head of the memoir"), "", sec(c, r"3\. Symbol table"), "",
       "## The law in vacuum, pp. 246 to 259 (cooling report, part 3)", "", sec(c, r"THE LAW IN VACUUM"), "",
       "## The seven laws as printed, pp. 364 to 366 (cooling report, part 4)", "", sec(c, r"THE SEVEN LAWS"), "",
       "## The three printings of the table of mercury against air (cooling report 2d)", "", sec(c, r"2d\. The three printings"), "",
       "## The Académie notices of 2 and 16 March 1818 (cooling report 7.1)", "", sec(c, r"7\.1 The Academy notice"), "",
       "## The cahiers of the volume (cooling report 7.2)", "", sec(c, r"7\.2 The cahiers"), "",
       "## Tests of the usual stories, prize memoir (cooling report 7.3)", "", sec(c, r"7\.3 Tests"), "",
       "## Side by side: the laws of cooling (cooling report 7.4)", "", sec(c, r"7\.4 Side-by-side"), "",
       "## Index of the data of the prize memoir (cooling report 7.5)", "", sec(c, r"7\.5 Index"), "",
       "## Not found, cooling report (7.8)", "", sec(c, r"7\.8 Not found"), "",
       "## Dulong 1829: the three tables and the recomputation (gases report 1.6 and 1.7)", "", sec(g, r"1\.6 The three tables"), "", sec(g, r"1\.7 Recomputation"), "",
       "## Dulong 1829: results and tests (gases report 1.8)", "", sec(g, r"1\.8 Results"), "",
       "## Dulong 1829: inputs from other persons (gases report 1.9)", "", sec(g, r"1\.9 Inputs"), "",
       "## Dulong 1829: chain of the result and side by side with later quotations (gases report 1.12 and 1.13)", "", sec(g, r"1\.12 Chain"), "", sec(g, r"1\.13 Side by side"), "",
       "## The report of 1830: occasion, tables and chain (gases report 2.3, 2.5, 2.9)", "", sec(g, r"2\.3 Occasion"), "", sec(g, r"2\.5 Tables"), "", sec(g, r"2\.9 Chain of the result"), "",
       "## Petit 1818: the argument and the heat passage (gases report 3.3 and 3.4)", "", sec(g, r"3\.3 The argument"), "", sec(g, r"3\.4 What the paper says"), "",
       "## The note of 1838: the table (gases report 4.3)", "", sec(g, r"4\.3 The table"), "",
       "## Tests of the usual stories, gases (gases report 5 and 5b)", "", sec(g, r"5\. The tests"), "", sec(g, r"5b\. Test"), "",
       "## Dates with weekdays (gases report 8)", "", sec(g, r"8\. Dates with weekdays"), "",
       "## Not found and not done, gases report (section 9)", "", sec(g, r"9\. Not found"), ""]
lv = ["", "---", "", "# Chapter 12 persons (from `EVIDENCE.md` REPORT 17.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 12)", "",
      "- Dulong: born at Rouen \"au commencement de 1785\" (Arago's speech, IMG; the day is SEC); orphan at 4; entered the École polytechnique at 16 and left for illness; medicine among the poor; lost an eye and two fingers (undated; no cause named); professor at Alfort (Mar. 1818); prize 16 Mar. 1818; elected to the Académie Mon. 27 Jan. 1823 (36 votes against 20 for Fresnel; OCR); director of the studies at the École polytechnique at his death; funeral Fri. 20 July 1838; left his family \"que le souvenir de ses glorieux travaux\" (IMG p. 583). Day of death, birth day, marriage, the steam commission of 1823: not found.",
      "- Petit: born Sun. 2 Oct. 1791 at Vesoul; École centrale of Besançon; professor of physics at the École polytechnique 1815; Société philomathique Sat. 21 Feb. 1818; wife died Sat. 5 Apr. 1817; died Wed. 21 June 1820 (Biot, IMG p. 335: compared by the S6c agent, mark 1e of the chapter 12 ledger). The lives report has no rows on Petit's life from a document other than Biot's notice and MacTutor (SEC).",
      "- Berzelius: the new rows 1818 to 1819 are from his letters (Reseanteckningar; Runeberg; printed page = Runeberg page - 22); page 185 compared with the image (mark 1d). **The weekday of 12 June 1819 in the lives report is wrong: a Saturday (mark 2).** Berzelius's journal has no \"Dalton\" (OCR search).",
      "- Label weakness: most rows of Dulong's later life are OCR (Annales tomes 7, 8, 22 to 25 and Comptes rendus 7); the rows of Arago are mostly OCR; the rows marked SEC (MacTutor, Wikipedia fr, Jamin 1855) are not documents of the time.",
      "- Images: none were searched (lives report section 8); see mark 13 of the chapter 12 ledger.", "",
      "# Dulong, whole life, first part: Arago's speech of 1838 (lives report 2)", "", sec(s, r"2\. Dulong: whole life"), "",
      "# Dulong, documents of the time 1818 to 1838 (lives report 2, continued)", "", sec(s, r"2 \(continued\)\. Dulong: documents"), "",
      "# Dulong, the Académie 1822 to 1823, and the four marks (lives report 2, continued, part 3)", "", sec(s, r"2 \(continued, part 3\)"), "",
      "# Petit, whole life and the division of the work (lives report 3)", "", sec(s, r"3\. Petit: whole life"), "",
      "# Berzelius, new rows 1818 to 1819, and Arago (lives report 4)", "", sec(s, r"4\. Berzelius"), "",
      "# Images (lives report 8)", "", sec(s, r"8\. Images"), ""]
chk = {"EVIDENCE.md": (ev, H17), "LEDGER.md": (led, LH), "LIVES.md": (lv, "# Chapter 12 persons")}
status = {}
for fn, (add, key) in chk.items():
    x = pathlib.Path(fn).read_text(encoding="utf-8"); status[fn] = key in x
assert len(set(status.values())) == 1, status      # all copied or none copied
if all(status.values()):
    print("EVIDENCE.md, LEDGER.md, LIVES.md already copied")
else:
    for fn, (add, key) in chk.items():
        f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
        f.write_bytes((x.rstrip("\n") + "\n" + "\n".join(add) + "\n").encode("utf-8"))
        print(fn, "appended", len("\n".join(add)))
    e = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
    assert all(rep[n] in e for n in names)
    print("PART 17 holds the four reports word for word; bytes:", {n: len(rep[n].encode("utf-8")) for n in names})
print("PASS")
