# ponytail: one-shot copy of the chapter 1 step 6 reports into the book files, word for word.
import re, pathlib, sys
R = pathlib.Path(".ignore/step6/ch01")
def sec(text, start, end=None):
    """Lines from heading `start` (regex) up to the next heading matching `end` (or EOF)."""
    L = text.splitlines(); i = next(k for k, l in enumerate(L) if re.match(start, l))
    j = next((k for k in range(i + 1, len(L)) if end and re.match(end, L[k])), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
b, o, v = [(R / f"ch01-{n}.md").read_text(encoding="utf-8") for n in ("boyle", "others", "lives")]
for t in (b, o, v): assert t.startswith("STATUS: COMPLETE"), "report not complete"
def size(n): return (R / f"ch01-{n}.md").stat().st_size
ev = ["", "", "# PART 6. Step 6 reports for chapter 1 (eleventh session, 2026-12-10)", "",
      "Three agents, each report copied word for word. Briefs at the end of this part.", ""]
for k, (n, who, what) in enumerate([("boyle", "s6-boyle (opus)", "Boyle 1660, Defence 1662, Linus 1661, Boyle 1673"),
                                     ("others", "s6-others (opus)", "Power 1664, Hooke 1665, Mariotte 1679"),
                                     ("lives", "s6-lives (sonnet)", "lives, timeline 1655 to 1680, ties, images")], 1):
    ev += [f"## REPORT 6.{k} Step 6, chapter 1: {what} (agent {who}; file `ch01-{n}.md`, {size(n)} bytes)", "",
           (R / f"ch01-{n}.md").read_text(encoding="utf-8").rstrip(), ""]
ev += ["## BRIEFS of the step 6 agents of chapter 1 (word for word)", ""]
for f in ("BRIEF-common", "BRIEF-paper", "TASK-boyle", "TASK-others", "TASK-lives"):
    ev += [f"### File {f}.md", "", (R / f"{f}.md").read_text(encoding="utf-8").rstrip(), ""]
led = ["", "---", "", '# Chapter 1, "The spring of the air" (1660 to 1679)', "",
       "Copied by script (`code/ch01_copy_step6.py`), word for word, from section 7 of the three step 6 reports and section 7 of the lives report (`EVIDENCE.md` Part 6). The agents wrote them.", "",
       "## Rows from the Boyle report (prefix L-B)", "", sec(b, r"## 7\.", r"## 8\."), "",
       "## Rows from the Power, Hooke and Mariotte report (prefix L-P)", "", sec(o, r"## 7\.", r"## 8\."), "",
       "## Rows from the lives report (prefix L-V, chapter 1)", "", sec(v, r"## 8\.", r"## 9\."), "",
       "## Tie events (from the lives report, section 7)", "", sec(v, r"## 7\.", r"## 8\."), ""]
lv = ["", "---", "", "# Chapter 1 persons (from `EVIDENCE.md` REPORT 6.3, copied by script, word for word)", "",
      "# Life sheet of Boyle", "", sec(v, r"## 2\.", r"## 3\."), "",
      "# Life sheet of Hooke", "", sec(v, r"## 3\.", r"## 4\."), "",
      "# Short lives: Towneley, Power, Mariotte, Linus, Brouncker", "", sec(v, r"## 4\.", r"## 5\."), ""]
for fn, add in (("EVIDENCE.md", ev), ("LEDGER.md", led), ("LIVES.md", lv)):
    p = pathlib.Path(fn); t = p.read_text(encoding="utf-8")
    if next(x for x in add if x.startswith("# ")) in t: print(fn, "already copied"); continue
    p.write_text(t.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
print("ok")
