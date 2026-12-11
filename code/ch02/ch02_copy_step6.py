# ponytail: one-shot copy of the chapter 2 step 6 ledger rows, ties and lives into LEDGER.md and LIVES.md, word for word.
# The reports themselves are already in EVIDENCE.md Part 7. Run from the book root.
import re, pathlib
R = pathlib.Path(".ignore/step6/ch02")
def sec(text, start, end):
    """Lines after the one heading that matches `start` up to the next line that matches `end`."""
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if re.match(start, l)]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]
    j = next(k for k in range(i + 1, len(L)) if re.match(end, L[k]))
    return "\n".join(L[i + 1:j]).strip("\n")
p, e, t, v = [(R / f"ch02-{n}.md").read_text(encoding="utf-8") for n in ("papin", "engines", "tests", "lives")]
for x in (p, e, t, v): assert x.startswith("STATUS: COMPLETE"), "report not complete"
H = '# Chapter 2, "Fire and the weight of the atmosphere" (1673 to 1759)'
led = ["", "---", "", H, "",
       "Copied by script (`code/ch02/ch02_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 7, REPORT 7.1 to 7.4). The agents wrote them. "
       "Row ids repeat prefixes of other chapters (L-P is Power in chapter 1 and Papin here; L-T is Thomson in chapter 17 and the tests report here): cite a row of this chapter as `2:L-P1`.", "",
       "## Rows from the Papin and Huygens report (prefix L-P)", "", sec(p, r"## 7\. Ledger", r"## 8\."), "",
       "## Rows from the engines report (prefix E)", "", sec(e, r"## 7\. Ledger", r"## 8\."), "",
       "## Rows from the tests report (prefix L-T)", "", sec(t, r"## 7\. Ledger", r"## 8\."), "",
       "## Rows from the lives report (prefix L-V2)", "", sec(v, r"## 8\. LEDGER ROWS", r"## 9\."), "",
       "## Rows from the lives report, annex A (prefix L-V2-E)", "", sec(v, r"## 4\. LEDGER ROWS", r"## 5\."), "",
       "## Rows from the lives report, annex B (prefix L-V2-F)", "", sec(v, r"## 6\. Ledger rows", r"## 7\."), "",
       "## Tie events (lives report, section 7)", "", sec(v, r"## 7\. TIE EVENTS", r"## 8\."), "",
       "## Tie events (lives report, annex A, section 3)", "", sec(v, r"## 3\. TIE EVENTS", r"## 4\."), "",
       "## Tie events (lives report, annex B, section 5)", "", sec(v, r"## 5\. Tie events", r"## 6\."), ""]
lv = ["", "---", "", "# Chapter 2 persons (from `EVIDENCE.md` REPORT 7.4, copied by script, word for word)", "",
      "# Life sheet of Papin", "", sec(v, r"## 2\. LIFE SHEET OF PAPIN", r"## 3\."), "",
      "# Life sheets: Huygens, Savery, Newcomen, Desaguliers", "", sec(v, r"## 3\. LIFE SHEETS", r"## 4\."), "",
      "# Short lives: Beighton, Bélidor, Smeaton, Amontons", "", sec(v, r"## 4\. SHORT LIVES", r"## 5\."), "",
      "# Brief persons", "", sec(v, r"## 5\. BRIEF PERSONS", r"## 6\."), "",
      "# Annex A: life sheets from English sources", "", sec(v, r"## 1\. LIFE SHEETS", r"## 2\."), "",
      "# Annex B: life sheets of Amontons, Bélidor, Smeaton", "", sec(v, r"## 1\. Life sheet: Guillaume", r"## 4\."), ""]
for fn, add in (("LEDGER.md", led), ("LIVES.md", lv)):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if add[3] in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
print("ok")
