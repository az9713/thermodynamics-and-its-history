# ponytail: one-shot copy of the chapter 19 step 6 reports into EVIDENCE.md (Part 23), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
# Model: code/ch18/ch18_copy_step6.py. Run once; a second run prints "already copied". `--dry` builds everything and writes nothing.
# Differences from chapter 18: (1) the four ledgers are blocks `### L-<prefix>-n`: K19 (Clausius, 21), R19 (Rankine, 28; rows 18 to 28 stand under a sub-heading 8.1), T19 (engines, 16), V19 (lives, 12);
# (2) the reports have no "0. SUMMARY" section; the sections of the three paper reports are copied by their own level-2 headings (the ledger blocks are copied once, by block_rows);
# (3) the lives report prints A2, A3, A5 and A6 as level-3 headings under part B; they are taken by heading, not by position;
# (4) files are appended to in mode "ab" (no earlier byte is rewritten); each report is decoded with utf-8-sig and CR is removed, so the appended text has LF line ends and no BOM.
import re, pathlib, datetime, sys, math
DRY = "--dry" in sys.argv
R = pathlib.Path(".ignore/step6/ch19")

# --- checks by the S6c agent (weekday by Python datetime; day counts; printed value against computed value) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
WK = [((1853, 6, 2), "Thu"), ((1853, 6, 9), "Thu"), ((1853, 12, 5), "Mon"), ((1854, 1, 19), "Thu"), ((1854, 10, 21), "Sat"), ((1854, 12, 2), "Sat"), ((1854, 12, 5), "Tue"),
      ((1855, 2, 23), "Fri"), ((1855, 4, 25), "Wed"), ((1855, 8, 29), "Wed"), ((1855, 11, 7), "Wed"), ((1855, 12, 10), "Mon"), ((1856, 3, 20), "Thu"), ((1856, 5, 12), "Mon"),
      ((1856, 10, 20), "Mon"), ((1856, 11, 16), "Sun"), ((1857, 3, 22), "Sun"), ((1857, 5, 1), "Fri"), ((1857, 7, 10), "Fri"), ((1857, 7, 13), "Mon"), ((1857, 10, 28), "Wed"),
      ((1857, 12, 23), "Wed"), ((1858, 3, 31), "Wed"), ((1858, 4, 14), "Wed"), ((1859, 9, 22), "Thu"), ((1859, 11, 13), "Sun"), ((1865, 4, 24), "Mon"), ((1872, 12, 24), "Tue"),
      ((1879, 12, 13), "Sat"), ((1890, 1, 14), "Tue"), ((1821, 9, 12), "Wed"), ((1815, 8, 21), "Mon"), ((1828, 11, 30), "Sun"), ((1851, 12, 15), "Mon"), ((1852, 12, 11), "Sat"),
      ((1865, 8, 22), "Tue")]
for (y, m, d), w in WK:
    assert wd(D(y, m, d)) == w, (y, m, d, wd(D(y, m, d)), w)
iv = lambda a, b: (D(*b) - D(*a)).days
assert iv((1853, 6, 9), (1854, 1, 19)) == 224 and iv((1854, 1, 19), (1856, 3, 20)) == 791 and iv((1855, 4, 25), (1856, 3, 20)) == 330
assert iv((1856, 3, 20), (1857, 3, 22)) == 367 and iv((1857, 3, 22), (1857, 7, 10)) == 110 and iv((1857, 3, 22), (1858, 3, 31)) == 374
assert iv((1858, 3, 31), (1859, 9, 22)) == 540 and iv((1854, 1, 19), (1865, 4, 24)) == 4113 and iv((1856, 3, 20), (1865, 4, 24)) == 3322
assert iv((1859, 9, 22), (1865, 4, 24)) == 2041 and iv((1855, 4, 25), (1857, 3, 22)) == 697 and iv((1853, 6, 9), (1854, 12, 2)) == 541
assert iv((1854, 12, 5), (1855, 2, 23)) == 80 and iv((1857, 12, 23), (1858, 3, 31)) == 98 and iv((1858, 3, 31), (1858, 4, 14)) == 14
assert iv((1855, 11, 7), (1857, 5, 1)) == 541 and iv((1857, 5, 1), (1857, 10, 28)) == 180 and iv((1856, 3, 20), (1856, 10, 20)) == 214
assert iv((1856, 3, 20), (1856, 5, 12)) == 53 and iv((1856, 10, 20), (1856, 11, 16)) == 27 and iv((1851, 12, 15), (1859, 9, 22)) == 2838
# the printed numbers that the plan uses
assert round(100 / 412.5, 4) == .2424 and round(math.log(412.5 / 312.5), 4) == .2776 and round(100 / 414, 4) == .2415          # Rankine 1854 art. 41, 43; Manual 274
for t1, p in ((110, .157), (150, .236), (180, .287)): assert round((t1 - 50) / (273 + t1), 3) == p                               # Clausius p. 474 (page image, S6c agent)
assert round(950 / 1273, 3) == .746
assert round(.428 / 9.235 * 100, 2) == 4.63 and round(9.663 - 9.235, 3) == .428                                                  # Pambour 1848 p. 324, Old Ford
assert round(13.10 - 13.03, 2) == .07 and round((13.10 - 13.03) / 13.10 * 100, 2) == .53                                         # Manual art. 289, Admiral
assert round(6277560 / 5865781.25, 4) == 1.0702
print("dates, weekdays and arithmetic: asserted")

# --- helpers (as chapter 18) ---
def heading_level(line):
    m = re.match(r"(#{1,6}) ", line)
    return len(m.group(1)) if m else 0
def sec(text, start):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if heading_level(l) and re.match(start, l.lstrip("#").lstrip())]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]; lv = heading_level(L[i])
    j = next((k for k in range(i + 1, len(L)) if 0 < heading_level(L[k]) <= lv), len(L))
    return L[i].lstrip("#").strip(), "\n".join(L[i + 1:j]).strip("\n")
def block_rows(text, prefix, n):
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
def nolr(t):
    """strip the ledger blocks `### L-X19-n` (they are copied once, by block_rows)"""
    L = t.splitlines(); out = []; k = 0
    while k < len(L):
        if re.match(r"### L-[A-Z]+19-\d+\s*$", L[k]):
            k += 1
            while k < len(L) and not heading_level(L[k]): k += 1
        else: out.append(L[k]); k += 1
    return "\n".join(out).strip("\n")
def level2(text):
    """[(heading, body)] for each level-2 section, in file order; the text before the first level-2 heading is returned under heading None"""
    L = text.splitlines(); idx = [k for k, l in enumerate(L) if heading_level(l) == 2]
    out = [(None, "\n".join(L[:idx[0]]).strip("\n"))]
    for a, b in zip(idx, idx[1:] + [len(L)]): out.append((L[a][3:].strip(), "\n".join(L[a + 1:b]).strip("\n")))
    return out
def paper_sections(rep, label):
    """every level-2 section of a paper report, ledger blocks stripped, under the heading `## <label>: <heading>`"""
    out = []
    for h, body in level2(rep):
        body = nolr(body)
        if h is None: h = "head of the report (marks)"; body = "\n".join(l for l in body.splitlines() if not l.startswith("STATUS:") and heading_level(l) != 1).strip("\n")
        if body.strip(): out += [f"## {label}: {h}", "", body, ""]
    return out

names = ("clausius", "rankine", "engines", "lives")
raw = {n: (R / f"ch19-{n}.md").read_bytes() for n in names}
rep = {n: raw[n].decode("utf-8-sig").replace("\r\n", "\n") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
cl, rk, en, li = (rep[x] for x in names)
titles = {"clausius": "Clausius 1856, Annalen 97 Nos. 3 and 4 (pp. 441 to 476 and 513 to 558), on the steam engine: the work of the engine, the vollkommene Maschine, Pambour's theory in Clausius's symbols, the g table; the printings of 1856, 1864, 1867 and 1876",
          "rankine": "Rankine, Manual of the Steam Engine and Other Prime Movers (1859, first printing), the thermodynamic chapter, the engine articles 283 to 289 and Table IV; the engine part of Phil. Trans. 144 (1854); art. 57 of Trans. RSE 20; Tait's memoir; the phrase Rankine cycle",
          "engines": "Pambour (1839, 1848), Wicksteed's Old Ford engine as Rankine uses it (Trans. RSE 20 pp. 180 to 204), Hirn (1855 Bulletin 133, 1858, 1862, 1865); answer to the chapter 17 item D4/13.1",
          "lives": "new years 1853 to 1866 of Rankine, Clausius, Thomson; first sheets of Hirn and Zeuner; Napier (identity decided: James Robert Napier); ties and printed exchanges (Rankine and Thomson, Rankine and Napier, Clausius and Thomson, Clausius and Rankine, Clausius and Hirn, Rankine and Hirn, Clausius and Zeuner); timeline; images; stories tested"}

# --- the number of the new part: last book part by the pattern ---
ev_old = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
parts = [int(m.group(1)) for m in re.finditer(r"^# PART (\d+)\. Step 6 reports", ev_old, re.M)]
H23 = "# PART 23. Step 6 reports for chapter 19 (2026-12-13)"
assert parts[-1] == 22 or H23 in ev_old, parts[-3:]
ev = ["", H23, "",
      "Copied by `code/ch19/ch19_copy_step6.py`, word for word, from `.ignore/step6/ch19/`. Four agents wrote them, one for each file. All four start with `STATUS: COMPLETE`. The ledger ids are `L-K19-n` (Clausius; 21 blocks headed `### L-K19-n`), `L-R19-n` (Rankine; 28 blocks; rows 18 to 28 stand under the sub-heading `### 8.1`), `L-T19-n` (engines; 16 blocks) and `L-V19-n` (lives; 12 blocks). "
      "**Headings inside the reports.** The reports carry their own headings (`## 1. Summary`, `## 4. Page map`, ...). Only the line `# PART 23. Step 6 reports for chapter 19` is a part of the book; find the last book part by the pattern `^# PART [0-9]+\\. Step 6 reports`. "
      "**Shapes of the reports.** The reports do not have the sections of the brief in one order. The Rankine report has two ledger runs (rows 1 to 17 in section 8 and rows 18 to 28 in section 8.1). The lives report prints A1 and A4 under part A, then A2, A3, A5 and A6 under part B, then B3 to B8 under `B. TIES AND DOCUMENTS (continued)`. The Clausius and engines reports have no section for the ties; the lives report holds them. "
      "**Plain ASCII quotes.** The French and German quotations of the lives report (parts A2 to B8 and the quote bank) are typed without accents (the report says so); the S6c agent checked two of them letter by letter on the page image (Hirn 1858 pp. 132 and 138; see `LEDGER.md` chapter 19, mark 1). Check each other quote on the image before an episode prints it. "
      "**Licence items.** The Annalen 97 heads are `sim_*` scans of a print of 1856 with no rights field: public domain by age (decision of 2026-12-13, `HANDOFF.md`). The Phil. Mag. vol. 11 (`londonedinburghp11maga`) is CC BY-NC (text only); vol. 12 (`londonedinburghd12lond`) shows no label and was read as text. Google scans carry Google's request note (decision of chapter 10: used). "
      "Not reached by any agent: Wicksteed's book of 1841 (not found on archive.org); the Paris printing of 1844 of Pambour that Clausius cites; Helmholtz's report in the Fortschritte der Physik 1850 and 1851 (p. 582); the Fortschritte volumes for 1855 and 1856; a French version of Clausius's paper; the Silliman's Journal printings; the first printing of Zeuner's Grundzuege (1859 or 1860); the folded Table D of Hirn 1858 (illegible in the scan); the pages of the Manual that the Rankine report lists as unread (section 10 of that report); the second edition of the Manual; the commission of Rankine's chair; the text and the day of patent No. 2547 of 1854; any letter of Clausius to Rankine, Hirn or Zeuner and any letter of Thomson to Napier; the obituaries of Hirn of 1890 and 1901; the plates of Phil. Trans. 144 and of Hirn's book of 1862.", ""]
for k_, n in enumerate(names, 1):
    ev += [f"## REPORT 23.{k_} {titles[n]} (file `ch19-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 19 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-clausius", "TASK-rankine", "TASK-engines", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_bytes().decode("utf-8-sig").replace("\r\n", "\n"), ""]
krows, nk = block_rows(cl, "K19", 21); rrows, nr = block_rows(rk, "R19", 28); trows, nt = block_rows(en, "T19", 16); vrows, nv = block_rows(li, "V19", 12)
assert (nk, nr, nt, nv) == (21, 28, 16, 12)

LH = '# Chapter 19, "The theory goes back to the engine" (1853 to 1859)'
MARKS = """## Marks of the S6c agent (chapter 19; written by the integration agent, not by a step 6 agent)

1. **What the S6c agent compared on the page image (4 items asked for, and 5 more: 9 page images; all agree with the reports; the accents of the French quotes and the position of one speech are recorded below).** Scratch folder `~/AppData/Local/Temp/claude/s/ch19/s6c/`; images `https://archive.org/download/ID/page/leafN_w1500.jpg`. (a) **A number.** Clausius, Annalen 97 No. 3 (`sim_annalen-der-physik_1856_97_3`, leaf 137 = page - 337), p. 474: the table "t\u2081 110\u00b0, 150\u00b0, 180\u00b0" with "(T\u2081 \u2212 T\u2080)/T\u2081 = 0,157; 0,236; 0,287", and "der entsprechende Werth f\u00fcr die Temperatur t' des Feuers, wenn wir diese nur zu 1000\u00b0 C. annehmen, 0,746 ist"; the same page: "was schon S. Carnot, und nach ihm viele andere Autoren ausgesprochen haben". The values recompute to 0.1567, 0.2364, 0.2870 and 0.7463 (asserted in the copy script). (b) **A quote.** Rankine, Manual (1859, first printing, no edition line; `amanualsteameng03rankgoog`, leaf 9 = page + 3 for roman pages), preface p. vi: "this is the first systematic treatise on that science which has ever appeared; the only previous sources of information regarding it being detached memoirs in the transactions of learned societies, and in scientific journals". (c) **A date.** Same leaf, last line: "GLASGOW, 22d September, 1859. W. J. M. R." (a Thursday, asserted); the thanks list reads "PROFESSOR WEISBACH; M. DU TREMBLEY; MR. JAMES R. NAPIER; MR. FAIRBAIRN; DR. JOULE; DR. WILLIAM THOMSON; PROFESSOR JAMES THOMSON; MESSRS. NEILSON & CO.; ... MESSRS. R. NAPIER & SONS; ..." (the two Napier entries are separate). Hirn, Recherches (1858; `recherchessurlq00hirngoog`, leaf = page + 11), p. 138 (leaf 149): "Sign\u00e9 : R. CLAUSIUS." and "Zurich, le 22 mars 1857." (the digits of the day are blurred in the scan; read 22; a Sunday, asserted) and, **read on the image for the first time (the Lives report had OCR for it): "MM. DU BOIS-REYMOND, CLAUSIUS, WILHELMY." and "Berlin, le 10 juillet 1857." (a Friday, asserted; 110 days after the report of Clausius)**. (d) **A tie, read on the image: the patent of Napier and Rankine.** Abridgments of Specifications relating to Air, Gas, and other Motive-power Engines (London 1873; `patentsforinven92offigoog`, leaf = page + 58), p. 182 (leaf 240): "A.D. 1853, June 9.—N° 1416. NAPIER, JAMES ROBERT, and RANKINE, WILLIAM JOHN MACQUORN.—“Developing mechanical power by the action of heat on air.”", then "The upper and lower ends of a working cylinder respectively communicate with air-tight receivers. ... The upper tubes are kept cold by a stream of water and the lower heated by the flue of a furnace. A plunger is to be made to fit the body of the receiver ...". The text goes on to p. 183 (not opened by the S6c agent). The entry above it on the page (No. 1408, Ponçon) carries "[Printed, 8d. Drawing.]". (d2) **A printed judgement (a printed act, not a tie: decision (iv) of mark 2).** Rankine on Clausius, Transactions of the Institution of Engineers in Scotland vol. 1 (`transactionsins25scotgoog`, leaf = page + 17), p. 115 (leaf 132), under the head "The following discussion took place on Mr. Lawrie's paper, and on Mr. Morton's, read at the preceding meeting": "the name of Professor Clausius of Zurich had been omitted. The researches of Professor Clausius were contemporaneous with those made in this country, and he arrived at the same results, but by a process differing from that adopted here. ... Professor Clausius' paper on the same subject was being published in Germany, the authors being at the time unaware of each other's proceedings. It was right that Professor Clausius should have the share of credit due to him." The speaker is printed as "The PRESIDENT" (the report of a speech, not Rankine's own text). **The day of the speech is fixed by position, not by a statement on p. 115.** The S6c agent read p. 105 (leaf 122): "THE SEVENTH MEETING of the Session was held in the Philosophical Society's Hall, on Wednesday, 31st March, 1858, the PRESIDENT in the chair. The following paper was read:— On the Expansion of Steam in Steam Engines. By Mr. J. G. LAWRIE." and p. 114 (leaf 131), which ends Lawrie's paper with a footnote that names "both Professors Thomson and Rankine" and "negative specific heat"; pp. 114 and 115 have no new meeting head, so the discussion stands in the print under the Seventh Meeting, Wed. 31 Mar. 1858. **The head of p. 115 says "Mr. Lawrie's paper, and ... Mr. Morton's, read at the preceding meeting"; that wording leaves open that the discussion belongs to a later meeting.** The chapter writes "in the discussion printed under the Seventh Meeting of Wed. 31 Mar. 1858" and does not write that Rankine spoke on that day without this limit. Rankine's chair at that meeting is the head of p. 105 ("the PRESIDENT in the chair"; the name is not printed there). (e) **A French printed judgement, with its accents (the lives report types it without accents).** Hirn 1858 p. 132 (leaf 143): "En comparant le travail produit avec la chaleur d\u00e9pens\u00e9e, l'auteur est tomb\u00e9 dans une singuli\u00e8re et manifeste erreur. Il admet que le travail seul fourni par l'expansion co\u00fbte du calorique; et par suite il calcule l'\u00e9quivalent m\u00e9canique, en divisant cette partie du travail total par la quantit\u00e9 totale du calorique disparu." p. 138: "la commission propose d'accorder \u00e0 l'auteur les 250 thalers d'or destin\u00e9s au prix ; et en m\u00eame temps elle exprime le v\u0153u qu'il reprenne encore une fois la question, pour calculer, d'apr\u00e8s les principes exacts de la th\u00e9orie m\u00e9canique de la chaleur, le r\u00e9sultat final de ses observations, les compl\u00e9tant, s'il le juge \u00e0 propos, par des nouvelles recherches" (the line with "thalers" is stained in the scan: an accent on its first vowel is not certain and the S6c agent types the word without one; "vœu" is the ligature as printed). (f) **The patent.** Thompson, Life of Lord Kelvin vol. 2 (`lifeofwillthom02thomrich`, leaf = page - 548), p. 1275 (leaf 727): "1854. 2547.\u2014Thomson (W.), Rankine (W. J. M'Q.), and Thomson (J.). Improvements in electrical conductors for telegraphic communication."; the initial "J." has no first name on the page. Not compared on an image by the S6c agent: every other row (the step 6 agents' labels stand).
2. **Decisions of the main agent (2026-12-13; recorded in `CH19-PLAN.md` section 4).** (i) "Napier" is James Robert Napier (1821 to 1879). (ii) The year in which he left his father's firm (1857 by MacLehose, 1859 by the notice in Graces Guide) stays open. (iii) Patent No. 2547 of 1854 is for electrical conductors, not for an engine: it is not presented as an engine. (iv) A printed note that answers another person (Clausius's report of 22 Mar. 1857 on Hirn's essay, Hirn's priority claim of 1865, Rankine's remark of 31 Mar. 1858 on Clausius's credit) is a printed act or dispute, not a personal tie. (v) `sim_*` scans of 19th-century prints with no rights field are public domain by age. (vi) Phil. Mag. items under CC BY-NC are text only. (vii) French and German quotes typed without accents must be checked letter by letter on the image before an episode prints them. (viii) The open item D4/13.1 of chapter 17 (Pambour's Equation A, Wicksteed's Old Ford engine) is answered by the engines report (mark 3). **Consequence for the rows:** rows `19:L-K19-4`, 6, 7, 8, 16 and 19 carry the class "tie (judgement in print ...)" and `19:L-V19-6` the class "tie (a competition: judge and candidate)"; by decision (iv) they are **printed acts or disputes, not personal ties**, and a chapter text does not call them ties. The ties of the chapter are the joint patent No. 1416 of Napier and Rankine, the joint application No. 2547 of 1854 (not an engine), the request of Napier to Rankine and Thomson in 1857, and the thanks of the Manual.
3. **The answer to the open item D4/13.1 of chapter 17 (engines report, section 1; rows `19:L-T19-1` to `19:L-T19-8`).** Equation (A) is on p. 103 of Pambour's English book of 1839 (image), as the first general relation between the data; Rankine's sentence "corresponds with Equation A." (Trans. RSE 20 p. 180) holds by the structure of the two equations. The number 6,277,560 that Rankine calls Pambour's own (p. 183) is the third column of Pambour's table on p. 198: a calculated Watt engine at 50 lb. per sq. in. and cut-off 0.11, not an engine test. Old Ford: Pambour names Wicksteed's experiment and book only in the Liege edition of 1848 (pp. 321 to 324; observed load 9.235, calculated 9.663 lb. per sq. in., difference 0.428, 4.63 per cent, asserted); the English book of 1839 does not name Wicksteed. Rankine's table of p. 200 recomputes within rounding with three FLAG cells. **The claim that Clausius, Annalen 79 p. 391, has a Cornish datum is not supported**: the page cites Pambour on the temperature of the steam that leaves a locomotive and has no Cornish datum. Wicksteed's book of 1841 was not found on archive.org: the first source of the Old Ford numbers is not seen.
4. **A statement of the Clausius report that chapter 18 answers.** The Clausius report (row `19:L-K19-16`, section 10) says that Clausius's answer to Joule's note of 20 Oct. 1856 was not found. Chapter 18 found it: Clausius, Zurich, Sun. 16 Nov. 1856, Phil. Mag. S.4 vol. 12 pp. 462 to 463 ("an inaccuracy of expression", "his beautiful investigations"; row `18:L-V18-2`; the earlier letter of Clausius of 20 Mar. 1856 is `18:L-C18-19`). Chapter 19 cites the row of 16 Nov. and does not say "no answer". The same report says that `ch19-rankine.md` and `ch19-engines.md` were absent when it was written: the facts it lacked are in rows `19:L-R19-8`, `19:L-R19-9`, `19:L-R19-19` (Rankine on Clausius) and `19:L-T19-12`, `19:L-T19-13` (Hirn).
5. **"J. Thomson" of the patent (flag, not decided).** The lives report (B1) infers that "Thomson (J.)" of No. 2547 (1854) is John Thomson, the engineer at 59 St. Vincent Street, Glasgow (the co-patentee of Rankine in No. 401 of 23 Feb. 1855), and not James Thomson, William Thomson's brother; the inference rests on the 1855 record and on the address, and the 1854 print gives no first name (the S6c agent saw the page: "Thomson (J.)"). `CH18-PLAN.md` section 4.1 (H4), `ch18/BRIEF.md` and `ch18/ep188.md` line 111 name James Thomson. Chapter 19 writes "J. Thomson" and gives the inference with its label H. **The main agent decides whether ch18/ep188.md changes; this agent did not touch it.**
6. **Flags that stay open (printed against recomputed; none corrected).** (i) Clausius p. 542: "606,5 + 0,305 t \u2212 1,013 t" gives 535,70 at t = 100 against the printed 536,2 (the line with 607 fits); (ii) Clausius pp. 548 to 552: three condenser rows differ by 17 to 57 kgm (0,05 to 0,19 per cent), cause not found; (iii) Clausius: the print has no test against a real engine and no word for work divided by heat; the loss from incomplete expansion is said to follow from N and is not computed (p. 529); (iv) Rankine 1854 art. 41 (p. 162): 0\u00b7288 printed for ln (412\u00bd/312\u00bd) = 0.2776; p. 159: 0\u00b70502 for 0\u00b70520; (v) Rankine p. 200 (Trans. RSE 20): three FLAG cells (rounding of l'/l); p. 183: gross effect 111,996 against 112,004; (vi) Hirn 1865: 38.08 against 58.08 (case 1C) and 21.5 against 21.15 (case 3A); 13 FLAG lines in `hirn_check.py`; (vii) the 1858 Table D of Hirn is illegible; (viii) Pambour: 390,430 against 390,422 (u.E. per lb. of coal); (ix) the volume constants of Pambour differ between the English book of 1839 (m = 3,875,969, n = 163.84) and the Liege edition of 1848 (4,100,000 and 250), and Clausius uses the later ones (B = 20000, b = 1200 and B = 21232, b = 3020); (x) Zeuner's Grundzuege: 1859 (one site) against 1860 (Clausius's footnote; NDB); (xi) Hirn's priority (1853 by his word, p. 140 of 1865) against the print of 25 Apr. 1855 and the order of the German print of 1856: the order is not decided.
7. **The word "Rankine cycle".** It is not printed on any page of the Manual (arts 235 to 293 read), of Phil. Trans. 144 (pages read) or of Tait's memoir (OCR). The Rankine report found three items of 1912 to 1920 with the phrase and opened none. The chapter does not use it as a word of the period. **The Manual's divisor is tau (art. 245, dH = tau d phi); the divisor of the paper of 1854 is Q, with (tau - kappa) in the engine formula and in Phi (p. 149); the Manual does not say that its phi is the F of 1854** (Rankine report 5.1).
8. **Row ids (decision).** Cite a row as `19:L-K19-1` (Clausius), `19:L-R19-1` (Rankine), `19:L-T19-1` (engines), `19:L-V19-1` (lives). The ties and printed exchanges of the lives report are its parts B1 to B8 (headings of the report, not ledger rows).
9. **Not done by the S6c agent.** Nine page images were read (mark 1). The ledger rows and the lives rows were copied word for word; the S6c agent edited none. `EVIDENCE.md` was only appended to. No modern value is computed in step 6 beyond the arithmetic of the prints; a modern comparison (the Carnot bound for the boiler and condenser temperatures, the heat consumption of an engine) needs one cited table and a script that the W1a agent writes.
"""
led = ["", "---", "", LH, "", "Copied by script (`code/ch19/ch19_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 23). Cite a row of this chapter as `19:L-K19-1`, `19:L-R19-1`, `19:L-T19-1`, `19:L-V19-1`.", "",
       MARKS, "",
       "## Rows from the Clausius report (prefix L-K19; 21 rows)", "", krows, "",
       "## Rows from the Rankine report (prefix L-R19; 28 rows)", "", rrows, "",
       "## Rows from the engines report (prefix L-T19; 16 rows)", "", trows, "",
       "## Rows from the lives report (prefix L-V19; 12 rows)", "", vrows, ""]
lives_heads = [("B1. Rankine and Thomson", None), ("B2. Rankine and Napier", None), ("B3. Clausius and Thomson", None), ("B4. Clausius and Rankine", None),
               ("B5. Clausius and Hirn", None), ("B6. Rankine and Hirn", None), ("B7. Clausius and Zeuner", None), ("B8. Other pairs", None)]
led += ["## Ties and printed exchanges (lives report, parts B1 to B8)", ""]
for p, _ in lives_heads:
    h, body = sec(li, re.escape(p).replace(r"\ ", " ")); led += [f"### {h}", "", body, ""]
for key, lab in ((r"C\. TIMELINE", "Timeline 1815 to 1890 (lives report, part C)"), (r"VERDICT TABLE", "Usual stories tested (lives report, verdict table)"), (r"QUOTE BANK", "Quote bank (lives report)"),
                 (r"EPISODE PROPOSALS", "Episode proposals (lives report)"), (r"SCRIPTS", "Scripts of the lives report"), (r"WHAT THE RECORD DID NOT HAVE", "Not found (lives report)"), (r"DOUBTS", "Doubts (lives report)")):
    h, body = sec(li, key); led += [f"## {lab}", "", body, ""]
led += paper_sections(cl, "Clausius report") + paper_sections(rk, "Rankine report") + paper_sections(en, "Engines report")
# the lives report: the head of part A (decision on Hirn's sheet) and part D go to LIVES.md
hA, bodyA = sec(li, r"A\. NEW YEARS"); preA = bodyA.split("\n### ")[0].strip("\n")
lv = ["", "---", "", "# Chapter 19 persons (from `EVIDENCE.md` REPORT 23.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 19)", "",
      "- The rows of earlier chapters are not rewritten. This chapter adds **new years** for Rankine (A1), Clausius (A2) and Thomson (A5, only what bears on the chapter), a **first sheet for Hirn** (A3: he had none; chapter 18 holds his years 1862, 1863 and 1865 only), the identity and sheet of **Napier** (A4: James Robert Napier, 1821 to 1879; main-agent decision of 2026-12-13; the year he left his father's firm, 1857 or 1859, stays open) and a short note on **Zeuner** (A6). The report prints A2, A3, A5 and A6 under its part B.",
      "- Ties and printed acts (both texts or the print read): Rankine and Napier (patent No. 1416 of Thu. 9 June 1853, hot-air engine; the request for advice of 1857; thanks in the Manual of Thu. 22 Sept. 1859); the joint patent No. 2547 of 1854 (Thomson, Rankine, J. Thomson; electrical conductors, **not an engine**; the initial J. is not decided: `LEDGER.md` chapter 19, mark 5); Clausius and Hirn (Clausius's report of Sun. 22 Mar. 1857 on Hirn's essay, signed with du Bois-Reymond and Wilhelmy on Fri. 10 July 1857; Hirn's footnote of 1855 and priority claim of 1865: printed acts, not personal ties by the main-agent decision); Rankine on Clausius (Wed. 31 Mar. 1858). **No tie found:** Clausius and Rankine (no letter); Rankine and Hirn; Clausius and Zeuner (colleagues at Zurich, no document); Clausius and Thomson in 1856 name no engine (their letters of 20 Mar. and 12 May 1856 are in chapter 18).",
      "- Images: see the lives report, part D (below). Items that failed a test are listed there. The portrait of Napier (MacLehose 1886) has no licence statement for the web copy; the Hirn photograph of Cassier's Magazine 1893 and the Rijksmuseum print need a check of the mark by W1b (no file that is public domain in the US only; no file sourced from Gallica or BnF). The Annalen heads are `sim_*` scans: public domain by age under the decision of 2026-12-13. W1b reads each licence.", "",
      "## Head of part A of the lives report (decision on Hirn's sheet)", "", preA, "",
      "## A. New years, 1853 to 1866 (lives report, part A; sections A1 to A6 in the order of their numbers)", ""]
for p in (r"A1\. Rankine", r"A2\. Clausius", r"A3\. Hirn", r"A4\. Napier", r"A5\. Thomson", r"A6\. Zeuner"):
    h, body = sec(li, p); lv += [f"### {h}", "", body, ""]
h, body = sec(li, r"D\. PUBLIC"); lv += ["## D. Public-domain image candidates (lives report, part D)", "", body, ""]
# keep each appended text free of CR
for x in ev + led + lv: assert "\r" not in x and "\ufeff" not in x

LINES_BEFORE = ev_old.count("\n")
if DRY:
    print("DRY: EVIDENCE", len("\n".join(ev)), "LEDGER", len("\n".join(led)), "LIVES", len("\n".join(lv)), "last part", parts[-1], "lines", LINES_BEFORE); sys.exit(0)
def append(fn, add, key):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); return False
    assert "\r" not in x[-5000:] and x.endswith("\n"), fn
    data = ("\n".join(add) + "\n").encode("utf-8")
    with open(f, "ab") as fh: fh.write(data)       # append only: no earlier byte is rewritten
    print(fn, "appended", len(data)); return True
append("EVIDENCE.md", ev, H23); append("LEDGER.md", led, LH); append("LIVES.md", lv, "# Chapter 19 persons")
e = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
assert cl in e and rk in e and en in e and li in e
assert e[:len(ev_old.rstrip("\n"))] == ev_old.rstrip("\n") or H23 in ev_old     # no earlier byte changed
print("PART 23 holds the four reports word for word; bytes:", {n: len(raw[n]) for n in names})
print("PASS")
