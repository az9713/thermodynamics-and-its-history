# ponytail: one-shot copy of the chapter 6 step 6 reports into EVIDENCE.md (Part 11), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
import re, pathlib
R = pathlib.Path(".ignore/step6/ch06")
def sec(text, start, end):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if re.match(start, l)]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]
    j = next((k for k in range(i + 1, len(L)) if re.match(end, L[k])), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
names = ("cavendish", "watt", "lavoisier", "lives")
rep = {n: (R / f"ch06-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n  # a note after COMPLETE is accepted
titles = {"cavendish": "Cavendish, three papers on air and water (Phil. Trans. 73, 74, 75: the eudiometer of 1783, Experiments on Air 1784 and 1785); Thorpe 1921, Harcourt 1840 and Wilson 1851 for dates and editors",
          "watt": "Watt, \"Thoughts on the constituent Parts of Water\" (Phil. Trans. 74, 1784, pp. 329-353) and the Sequel; Muirhead's Correspondence (1846) and Life (1858); Priestley, Phil. Trans. 73; Blagden in Crell 1786",
          "lavoisier": "Lavoisier, memoir on the composition of water (Mem. Acad. 1781, pp. 468-494, read Saint-Martin 1783); Meusnier and Lavoisier (pp. 269-283); Traite 1789; Monge, Mem. 1783; Reflexions sur le phlogistique",
          "lives": "lives of Cavendish, Watt, Lavoisier, Priestley, Blagden, Meusnier, Monge, Berthollet, De Luc, Laplace; timeline 1781 to 1789; ties; images"}
H = "# PART 11. Step 6 reports for chapter 6 (seventeenth session, 2026-12-12)"
ev = ["", H, "", "Copied by `code/ch06/ch06_copy_step6.py`, word for word, from `.ignore/step6/ch06/`. Four agents wrote them, one for each file. The Cavendish and Watt reports have a note after `STATUS: COMPLETE` on their first line; the script accepts it. The Lavoisier report is written in lettered parts (A to I) and has no section 12; its ledger prefix is L-S6.", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 11.{k} {titles[n]} (file `ch06-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 6 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-cavendish", "TASK-watt", "TASK-lavoisier", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]
c, w, l, v = (rep[x] for x in names)
LH = '# Chapter 6, "Water is not an element" (1781 to 1789)'
led = ["", "---", "", LH, "", "Copied by script (`code/ch06/ch06_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 11). Cite a row of this chapter as `6:L-C6-1`.", "",
       "## Rows from the Cavendish report (prefix L-C6)", "", sec(c, r"## 11\. LEDGER ROWS", r"## 12\."), "",
       "## Table of all trials of Cavendish 1783 to 1785 (Cavendish report, section 5.3)", "", sec(c, r"### 5\.3 Table of the trials", r"### 5\.4"), "",
       "## Table of dates of the Cavendish papers and notebooks (Cavendish report, section 10)", "", sec(c, r"## 10\. TABLE OF DATES", r"## 11\."), "",
       "## Rows from the Watt report (prefix L-W6)", "", sec(w, r"## 10\. Ledger", r"## 11\."), "",
       "## Who knew what, when, 1781 to 1784, from Muirhead's documents (Watt report, section 2.3)", "", sec(w, r"### 2\.3 ", r"### 2\.4"), "",
       "## All dates 1781 to 1784 of the water question (Watt report, section 7)", "", sec(w, r"## 7\. All dates", r"## 8\."), "",
       "## Rows from the Lavoisier report (prefix L-S6)", "", sec(l, r"# G\. LEDGER ROWS", r"# EPISODE PROPOSALS"), "",
       "## Table of the proportion of the two airs in water, as printed and recomputed (Lavoisier report, B.7)", "", sec(l, r"## B\.7 ", r"## B\.8"), "",
       "## Table of weighings and volumes of the memoir of 1781 (Lavoisier report, B.8)", "", sec(l, r"## B\.8 ", r"## B\.9"), "",
       "## Dates of the Lavoisier texts on water (Lavoisier report, F.1)", "", sec(l, r"## F\.1 ", r"## F\.2"), "",
       "## The proportion of the two airs, side by side (Lavoisier report, F.4)", "", sec(l, r"## F\.4 ", r"## F\.5"), "",
       "## Rows from the lives report (prefix L-V6)", "", sec(v, r"## 9\. Ledger rows", r"## 10\."), "",
       "## Tie events (lives report, section 8)", "", sec(v, r"## 8\. Tie events", r"## 9\."), "",
       "## Timeline 1781 to 1789 (lives report, section 7)", "", sec(v, r"## 7\. Timeline", r"## 8\."), ""]
lv = ["", "---", "", "# Chapter 6 persons (from `EVIDENCE.md` REPORT 11.4, copied by script, word for word)", "",
      "# Life sheet of Cavendish, new events 1781 to 1789", "", sec(v, r"### 2\.1 Henry CAVENDISH", r"## 3\."), "",
      "# Life sheet of Watt, new events 1781 to 1789", "", sec(v, r"### 3\.1 James WATT", r"## 4\."), "",
      "# Life sheet of Lavoisier, new events 1776 to 1793, and Marie-Anne Paulze Lavoisier", "", sec(v, r"### 4\.1 Antoine-Laurent", r"## 5\."), "",
      "# Life sheet of Priestley, rows 1781 to 1791", "", sec(v, r"### 5\.1 Joseph PRIESTLEY", r"## 6\."), "",
      "# Blagden, Meusnier, Monge, Berthollet, De Luc, Laplace and ties-only persons", "", sec(v, r"### 6\.1 Charles BLAGDEN", r"## 7\."), ""]
for fn, add, key in (("EVIDENCE.md", ev, H), ("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 6 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
    print(fn, "appended", len("\n".join(add)))
