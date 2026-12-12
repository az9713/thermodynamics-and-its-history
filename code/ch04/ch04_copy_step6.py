# ponytail: one-shot copy of the chapter 4 step 6 reports into EVIDENCE.md (Part 9), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
import re, pathlib
R = pathlib.Path(".ignore/step6/ch04")
def sec(text, start, end):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if re.match(start, l)]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]
    j = next((k for k in range(i + 1, len(L)) if re.match(end, L[k])), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
names = ("steam", "power", "patents", "lives")
rep = {n: (R / f"ch04-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
titles = {"steam": "Watt's notes on steam (latent heat, pressure, volume), Robison's article \"Steam\", Southern's letter of 1814, Beighton's value",
          "power": "horse power, duty and indicator in Watt's notes (Robison 1822 vol. II); ratings of a horse 1699 to 1814; duty figures 1717 to 1818; Smeaton's trials",
          "patents": "the specifications of 1769 and 1782, the Act of 1775, the cases Bull and Hornblower, Black's statement of 1796-97",
          "lives": "lives of Watt, Boulton, Roebuck, Smeaton from 1760, Robison, Southern, Hornblower, Giddy, Small; timeline; ties; images"}
H = "# PART 9. Step 6 reports for chapter 4 (seventeenth session, 2026-12-11)"
ev = ["", H, "", "Copied by `code/ch04/ch04_copy_step6.py`, word for word, from `.ignore/step6/ch04/`. Four agents wrote them (`s6b-steam`, `s6-power`, `s6b-patents`, `s6b-lives`).", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 9.{k} {titles[n]} (file `ch04-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 4 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-steam", "TASK-power", "TASK-patents", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]
s, p, t, v = (rep[x] for x in names)
LH = '# Chapter 4, "Watt: steam measured and the separate condenser" (1764 to 1822)'
led = ["", "---", "", LH, "", "Copied by script (`code/ch04/ch04_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 9). Cite a row of this chapter as `4:L-S4-1`.", "",
       "## Rows from the steam report (prefix L-S4)", "", sec(s, r"## 13\. Ledger rows", r"## 14\."), "",
       "## Table of the latent-heat values 1762 to 1814 (steam report, 9.1)", "", sec(s, r"### 9\.1 ", r"### 9\.2"), "",
       "## Rows from the power report (prefix L-H4)", "", sec(p, r"## 7\. Ledger rows", r"## 8\."), "",
       "## Table of the ratings of a horse 1699 to 1814 (power report, 5e)", "", sec(p, r"## 5e\.", r"## 5f\."), "",
       "## Table of the duty figures 1717 to 1818 (power report, 5f)", "", sec(p, r"## 5f\.", r"## 5g\."), "",
       "## Rows from the patents report (prefix L-X4)", "", sec(t, r"## O\. Ledger rows", r"## P\."), "",
       "## Table of the dates of the idea of the separate condenser (patents report, E3)", "", sec(t, r"### E3\.", r"## F\."), "",
       "## Rows from the lives report (prefix L-V4)", "", sec(v, r"## Part G\. Ledger rows", r"## Part H\."), "",
       "## Tie events (lives report, Part F)", "", sec(v, r"## Part F\. Tie events", r"## Part G\."), ""]
lv = ["", "---", "", "# Chapter 4 persons (from `EVIDENCE.md` REPORT 9.4, copied by script, word for word)", "",
      "# Life sheet of Watt", "", sec(v, r"## Part B\. Life sheet", r"## Part C\."), "",
      "# Boulton, Roebuck, Smeaton from 1760, Robison (ties only), Southern, Hornblower with Bull and Maberly, Giddy, Small", "", sec(v, r"## Part C\. Life sheets", r"## Part D\."), "",
      "# Black: new events", "", sec(v, r"## Part D\. Black", r"## Part E\."), ""]
for fn, add, key in (("EVIDENCE.md", ev, H), ("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 4 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
    print(fn, "appended", len("\n".join(add)))
