# ponytail: one-shot copy of the chapter 5 step 6 reports into EVIDENCE.md (Part 10), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
import re, pathlib
R = pathlib.Path(".ignore/step6/ch05")
def sec(text, start, end):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if re.match(start, l)]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]
    j = next((k for k in range(i + 1, len(L)) if re.match(end, L[k])), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
names = ("cavendish", "lavoisier", "oxygen", "lives")
rep = {n: (R / f"ch05-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
titles = {"cavendish": "Cavendish, \"Three Papers ... Factitious Air\" (Phil. Trans. 56, 1766): densities of inflammable and fixed air, the use of loss of weight; Rey 1630 and Lomonosov 1756",
          "lavoisier": "Lavoisier, sealed-vessel calcination of tin (Mem. Acad. 1774, pp. 351-367), the Opuscules of 1774, the sealed note of 1772, Rozier's Journal Dec. 1774",
          "oxygen": "the new air of 1774 to 1777: Lavoisier's memoir on the principle that combines with metals (1775, 1778), Priestley, Bayen, Scheele, \"air vital\" 1777",
          "lives": "lives of Cavendish, Lavoisier, Priestley, Bayen, Scheele; timeline 1750 to 1780; ties; images"}
H = "# PART 10. Step 6 reports for chapter 5 (seventeenth session, 2026-12-12)"
ev = ["", H, "", "Copied by `code/ch05/ch05_copy_step6.py`, word for word, from `.ignore/step6/ch05/`. Four agents wrote them (`s6-cavendish`, `s6b-lavoisier`, `s6-oxygen`, `s6b-lives`). The oxygen report has no page-map section and no separate inputs section; they are in its parts A to H (see `CH05-PLAN.md`).", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 10.{k} {titles[n]} (file `ch05-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 5 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-cavendish", "TASK-lavoisier", "TASK-oxygen", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]
c, l, o, v = (rep[x] for x in names)
LH = '# Chapter 5, "Airs weighed" (1766 to 1780)'
led = ["", "---", "", LH, "", "Copied by script (`code/ch05/ch05_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 10). Cite a row of this chapter as `5:L-C5-1`.", "",
       "## Rows from the Cavendish report (prefix L-C5)", "", sec(c, r"## 14\. LEDGER ROWS", r"## 15\."), "",
       "## Table of all trials of Cavendish 1766 (Cavendish report, section 6)", "", sec(c, r"## 6\. TABLE OF ALL TRIALS", r"## 7\."), "",
       "## Dates of the work and of the documents of Cavendish 1766 (Cavendish report, section 8)", "", sec(c, r"## 8\. DATES OF THE WORK", r"## 9\."), "",
       "## Rows from the Lavoisier report (prefix L-S5)", "", sec(l, r"## 16\. LEDGER ROWS", r"## 17\."), "",
       "## Table of the weighings of the memoir of 1774 (Lavoisier report, section 7)", "", sec(l, r"## 7\. RESULTS", r"## 8\."), "",
       "## Rows from the oxygen report (prefix L-O5)", "", sec(o, r"### G\.2 Ledger rows", r"## PART H"), "",
       "## Dates of the new air 1771 to 1780 (oxygen report, F.1)", "", sec(o, r"### F\.1 ", r"### F\.2"), "",
       "## Table of tests of the air (oxygen report, F.2)", "", sec(o, r"### F\.2 ", r"### F\.3"), "",
       "## Rows from the lives report (prefix L-V5)", "", sec(v, r"## 8\. Ledger rows", r"## 9\."), "",
       "## Tie events (lives report, section 7)", "", sec(v, r"## 7\. Tie events", r"## 8\."), ""]
lv = ["", "---", "", "# Chapter 5 persons (from `EVIDENCE.md` REPORT 10.4, copied by script, word for word)", "",
      "# Life sheet of Cavendish", "", sec(v, r"## 2\. Life sheet of Henry", r"## 3\."), "",
      "# Life sheet of Lavoisier", "", sec(v, r"## 3\. Life sheet of Antoine", r"## 4\."), "",
      "# Life sheet of Priestley", "", sec(v, r"## 4\. Life sheet of Joseph", r"## 5\."), "",
      "# Brief persons: Bayen and Scheele", "", sec(v, r"## 5\. Brief persons", r"## 6\."), ""]
for fn, add, key in (("EVIDENCE.md", ev, H), ("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 5 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
    print(fn, "appended", len("\n".join(add)))
