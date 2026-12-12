# ponytail: one-shot copy of the chapter 3 step 6 reports into EVIDENCE.md (Part 8), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
import re, pathlib
R = pathlib.Path(".ignore/step6/ch03")
def sec(text, start, end):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if re.match(start, l)]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]
    j = next((k for k in range(i + 1, len(L)) if re.match(end, L[k])), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
names = ("black", "thermo", "bernoulli", "lives")
rep = {n: (R / f"ch03-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
titles = {"black": "Black (1754, 1756, Lectures 1803, letter of 1780, Enquiry 1770, Wilcke 1772, Irvine)",
          "thermo": "thermometers and mixtures (Newton 1701, Amontons, Fahrenheit 1724, Boerhaave 1732, Taylor 1723, Martine 1740, Richmann 1750, Cullen 1756, brief items)",
          "bernoulli": "Bernoulli 1738, Cavendish on heat (MS, printed 1921; Phil. Trans. 1783), Hales 1727",
          "lives": "lives, timeline, ties, images"}
H = "# PART 8. Step 6 reports for chapter 3 (sixteenth session, 2026-12-11)"
ev = ["", H, "", "Copied by `code/ch03/ch03_copy_step6.py`, word for word, from `.ignore/step6/ch03/`. Four agents (opus) wrote them.", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 8.{k} {titles[n]} (agent `s6-{n}`, file `ch03-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 3 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-black", "TASK-thermo", "TASK-bernoulli", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]
b, t, n, v = (rep[x] for x in names)
LH = '# Chapter 3, "The degree and the quantity of heat" (1701 to 1803)'
led = ["", "---", "", LH, "", "Copied by script (`code/ch03/ch03_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 8). Cite a row of this chapter as `3:L-B3-1`.", "",
       "## Rows from the Black report (prefix L-B3)", "", sec(b, r"## 7\. Ledger", r"## 7a\."), "",
       "## Table of the dates of Black's heat work (Black report, 7a)", "", sec(b, r"## 7a\.", r"## 7b\."), "",
       "## Rows from the thermometers report (prefix L-M3)", "", sec(t, r"## 7\. Ledger", r"## 8\."), "",
       "## Rows from the Bernoulli report (prefix L-N3)", "", sec(n, r"## A7\. Ledger", r"## A8\."), "",
       "## Rows from the Cavendish part (prefix L-N3)", "", sec(n, r"## B7\. Ledger", r"## B8\."), "",
       "## Rows from the lives report (prefix L-V3)", "", sec(v, r"## 8\. Ledger", r"## 9\."), "",
       "## Tie events (lives report, section 7)", "", sec(v, r"## 7\. Tie", r"## 8\."), ""]
lv = ["", "---", "", "# Chapter 3 persons (from `EVIDENCE.md` REPORT 8.4, copied by script, word for word)", "",
      "# Life sheet of Black", "", sec(v, r"## 2\. Life sheet", r"## 3\."), "",
      "# Cullen, Robison, Irvine, Watt (tie only)", "", sec(v, r"## 3\. Cullen", r"## 4\."), "",
      "# Short lives", "", sec(v, r"## 4\. Short lives", r"## 5\."), "",
      "# Brief persons", "", sec(v, r"## 5\. Brief", r"## 6\."), ""]
for fn, add, key in (("EVIDENCE.md", ev, H), ("LEDGER.md", led, LH), ("LIVES.md", lv, add[3] if False else "# Chapter 3 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
    print(fn, "appended", len("\n".join(add)))
