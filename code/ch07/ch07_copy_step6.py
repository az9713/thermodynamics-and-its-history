# ponytail: one-shot copy of the chapter 7 step 6 reports into EVIDENCE.md (Part 12), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
import re, pathlib
R = pathlib.Path(".ignore/step6/ch07")
def sec(text, start, end):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if re.match(start, l)]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]
    j = next((k for k in range(i + 1, len(L)) if re.match(end, L[k])), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
def rows(text, prefix):
    # every "### L-xx" block up to the next heading; asserts the ids run 1..n without a gap
    L = text.splitlines(); out = []; ids = []; k = 0
    while k < len(L):
        m = re.match(r"### (L-" + prefix + r"7-(\d+))\s*$", L[k])
        if m:
            ids.append(int(m.group(2))); j = k + 1
            while j < len(L) and not re.match(r"#{1,3} ", L[j]): j += 1
            out += L[k:j]; k = j
        else: k += 1
    assert ids == list(range(1, len(ids) + 1)), (prefix, ids)
    return "\n".join(out).strip("\n"), len(ids)
names = ("memoir", "inputs", "heats", "lives")
rep = {n: (R / f"ch07-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n  # a note after COMPLETE is accepted
titles = {"memoir": "Lavoisier and de la Place, Mémoire sur la chaleur (Mém. Acad. 1780, pp. 355-408, read 18 June 1783): pages 355-378 on images, names and words of the whole memoir; the Histoire part; other printings; priority stories",
          "inputs": "the inputs of other persons to the memoir of 1783: Cavendish 1783 (freezing of mercury), Crawford 1779 and 1788, Wilcke 1781, Magellan 1780, Kirwan",
          "heats": "the heat model in Lavoisier's own texts: memoir pp. 378-408, the memoirs of 1777 (pp. 420 and 592), the Traité 1789, the Méthode de nomenclature 1787",
          "lives": "lives of Lavoisier (1793-94, the exit), Laplace, Crawford, Wilcke, Kirwan, Magellan; Black and Lavoisier; ties; timeline 1777 to 1794; images"}
H = "# PART 12. Step 6 reports for chapter 7 (seventeenth session, 2026-12-12)"
ev = ["", H, "", "Copied by `code/ch07/ch07_copy_step6.py`, word for word, from `.ignore/step6/ch07/`. Four agents wrote them, one for each file. The heats and lives reports have a note after `STATUS: COMPLETE` on their first line; the script accepts it. The ledger prefixes are L-M7 (memoir), L-I7 (inputs), L-C7 (heats) and L-V7 (lives).", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 12.{k} {titles[n]} (file `ch07-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 7 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-memoir", "TASK-inputs", "TASK-heats", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]
m, i, h, v = (rep[x] for x in names)
mrows, nm = rows(m, "M"); irows, ni = rows(i, "I"); hrows, nh = rows(h, "C"); vrows, nv = rows(v, "V")
assert (nm, ni, nh, nv) == (21, 25, 28, 17), (nm, ni, nh, nv)
LH = '# Chapter 7, "Heat by the pound of ice" (1777 to 1794)'
MARKS = """## Marks of the S6c agent (chapter 7; written by the integration agent, not by a step 6 agent)

1. **Reading date of the memoir.** The first printing (Mém. Acad. 1780, p. 355, margin: "18 Juin 1783.") was compared on the page image by the S6c agent (IMG). Crawford 1788 p. 332 prints "Lû a l'Académie Royale des Sciences, le 28 Juin, 1783" (IMG, compared by the S6c agent). The two disagree. The book uses 18 June 1783 (type D, the memoir's own print). 28 June is a later citation. No Académie register was opened, so no second document decides the day. Rows L-M7-1, L-M7-19 and L-I7-12 keep both dates.
2. **Crawford's death (29 July 1795) and Kirwan's death (22 June 1812): RE-READ BEFORE PRINT.** Two sonnet helpers built these life sheets. The lives agent did not re-view their images. The S6c agent did not find a page image in the reports that shows either date. One value of Kirwan's death differs in the reports (22 June against 1 June 1812). Do not print either date in the chapter until a page is opened.
3. **Grimaux letters of Lavoisier to Black (1774, 1789, 5 July 1790, and 13 Nov. 1790): OCR only.** GRX pp. 56-57, pp. 201-202, p. 391. Black's reply in the Annales de chimie 8 (March 1791) is IMG on pp. 225-226 and OCR on pp. 227-229. The original letters were not found: Grimaux is type H quoting type D.
4. **Lavoisier and Laplace joint work starts in 1777, not 1782.** Mém. Acad. 1780 p. 335 ("dans un Mémoire lû à l'Académie en 1777") and p. 337 note (c) ("Le Mémoire fait en commun par M.rs Lavoisier & de la Place n'a point été imprimé") were compared on the page images by the S6c agent (IMG). The winter of 1782-83 is the work of the printed memoir. Row L-V7-1.
5. **Kirwan's "je mets bas les armes" is 1792, not 1799.** GRX p. 124 (IMG, compared by the S6c agent): "en 1792 il écrivait à Berthollet". The "1799" is an OCR error. The letter was not found. Row L-V7-7.
6. **Laplace's death.** Fourier's Éloge (Mém. Acad. 10, leaf 114, folio "c", IMG, compared by the S6c agent) prints "il a succombé, dans la 78.me année de son âge, le 5 mai 1827, a neuf heures du matin" and "est né le 23 mars 1749". The age fits 5 March 1827. No second document was opened. The book shows both and chooses neither. Row L-V7-10.
7. **No act of Laplace for or against Lavoisier in 1793 to 1794** is in GRX pp. 257-322. Only the common purge arrete of Dec. 1793 (GRX p. 276, OCR) names them together. Not a tie.
8. **"calorique" and "Hidrogène" are first printed in de Morveau's memoir in the Méthode de nomenclature chimique (1787), pp. 31 and 33, not in Lavoisier's memoir (pp. 1-25).** p. 31 and p. 33 were compared on the page images by the S6c agent (IMG). "First print" is within this book's sources only. Rows L-C7-25 and L-C7-26.
9. **Number check.** The table of p. 374 of the memoir (tôle 0,109985; mercury 0,029) was compared on the page image (IMG). Mercury 0,029 is 1/34.5. The 1/33 of p. 362 is an illustrative value.
10. **Rows that repeat a row of an earlier chapter (reuse that id in the chapter text; the chapter 7 row stays as a second reading).** L-C7-24 (conservation of matter, Traité pp. 140-141) = `6:L-S6-16`. L-V7-6 (Lavoisier to Black, 1789) repeats `3:L-V3-36`. Laplace to De Luc, 28 June 1783 = `6:L-V6-11` and `6:L-W6-12`. Kirwan told Watt that Lavoisier learned Watt's theory from Blagden = `6:L-V6-9` and `6:L-W6-13`. The plates of the Traité engraved by Marie-Anne = `6:L-V6-21` (L-C7-21 adds the signature "Paulze Lavoisier, Sculp." on Planche VI). The execution of 8 May 1794 = `5:L-V5-24` (no chapter 7 row). The Kirwan translation of 1788 = lives tie 8.20 of chapter 6 (use of work; L-V7-8 adds the title page).
"""
led = ["", "---", "", LH, "", "Copied by script (`code/ch07/ch07_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 12). Cite a row of this chapter as `7:L-M7-1`, `7:L-I7-1`, `7:L-C7-1`, `7:L-V7-1`.", "",
       MARKS, "",
       "## Rows from the memoir report (prefix L-M7)", "", mrows, "",
       "## Rows from the inputs report (prefix L-I7)", "", irows, "",
       "## Rows from the heats report (prefix L-C7)", "", hrows, "",
       "## Rows from the lives report (prefix L-V7)", "", vrows, "",
       "## Tie events (lives report, part 7)", "", sec(v, r"## Part 7\. Tie events", r"## Part 8\."), "",
       "## Timeline 1777 to 1794 (lives report, part 6)", "", sec(v, r"## Part 6\. The chapter timeline", r"## Part 7\."), "",
       "## Table of dates of the work on specific heat and capacity (inputs report, X1)", "", sec(i, r"## X1\. The dates", r"## X2\."), "",
       "## Table of dates (heats report, section 5e)", "", sec(h, r"## 5e\. Table of dates", r"# SECTION 5f"), ""]
lv = ["", "---", "", "# Chapter 7 persons (from `EVIDENCE.md` REPORT 12.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 7)", "",
      "- Crawford's death (29 July 1795) and Kirwan's death (22 June 1812): **RE-READ BEFORE PRINT** (helper sheets, images not re-viewed).",
      "- The Grimaux letters of Lavoisier to Black (1774, 1789, 5 July 1790, 13 Nov. 1790): **OCR**. Black's letter of 1791: IMG on pp. 225-226.",
      "- Laplace's death: Fourier prints \"5 mai 1827\" with \"78.me année\" (IMG); the age fits 5 March. Both are shown; see the ledger marks.",
      "- Joint work of Lavoisier and Laplace: 1777 (unprinted memoir, Mém. Acad. 1780 pp. 335, 337, IMG). Kirwan's letter to Berthollet: 1792 (GRX p. 124, IMG).", "",
      "# Life sheet of Lavoisier, new events 1793 to 1794 (the exit), and the visitor tie with Laplace", "", sec(v, r"## Part 1\. ", r"## Part 2\."), "",
      "# Lavoisier and Black (pointer)", "", sec(v, r"## Part 2\. ", r"## Part 3\."), "",
      "# Life sheet of Laplace", "", sec(v, r"## Part 3\. ", r"## Part 4\."), "",
      "# Life sheets: Crawford, Wilcke, Kirwan, Magellan", "", sec(v, r"## Part 4\. ", r"## Part 5\."), "",
      "# Cavendish and Black, new rows", "", sec(v, r"## Part 5\. ", r"## Part 6\."), ""]
for fn, add, key in (("EVIDENCE.md", ev, H), ("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 7 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
    print(fn, "appended", len("\n".join(add)))
