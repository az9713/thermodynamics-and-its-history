# ponytail: one-shot copy of the chapter 24 step 6 reports into EVIDENCE.md (Part 28), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
# Model: code/ch23/ch23_copy_step6.py. Run once; a second run prints "already copied". `--dry` builds everything and writes nothing.
# Differences from chapter 23: (1) three ledgers with these row ids: early `L-L24-E1` to 20, htheorem `L24-H1` to 26 (heading may carry a suffix such as "(R5)"), lives `L-L24-L1` to 10;
# (2) the page maps (section 4 of the early and htheorem reports) are NOT repeated in LEDGER.md (they stay in EVIDENCE.md); (3) of the lives report, sections 6 (lives) and 8 (images) go to LIVES.md, all other sections to LEDGER.md;
# (4) the marks of the S6c agent are in code/ch24/ch24_marks.txt; (5) files are appended to in mode "ab"; each report is decoded with utf-8-sig and CR is removed.
import re, pathlib, datetime, sys
DRY = "--dry" in sys.argv
R = pathlib.Path(".ignore/step6/ch24")

# --- checks by the S6c agent (weekday by Python datetime; day counts) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
WK = [((1844, 2, 20), "Tue"), ((1860, 9, 3), "Mon"), ((1865, 10, 12), "Thu"), ((1866, 2, 8), "Thu"), ((1866, 5, 31), "Thu"), ((1866, 12, 17), "Mon"), ((1867, 12, 11), "Wed"), ((1868, 3, 19), "Thu"),
      ((1868, 10, 8), "Thu"), ((1871, 4, 13), "Thu"), ((1871, 5, 16), "Tue"), ((1872, 10, 10), "Thu"), ((1873, 8, 14), "Thu"), ((1873, 9, 22), "Mon"), ((1873, 9, 25), "Thu"), ((1874, 4, 9), "Thu")]
for (y, m, d), w in WK:
    assert wd(D(y, m, d)) == w, (y, m, d, wd(D(y, m, d)), w)
iv = lambda a, b: (D(*b) - D(*a)).days
CNT = [((1867, 12, 11), (1873, 9, 22), 2112), ((1868, 10, 8), (1871, 4, 13), 917), ((1871, 4, 13), (1872, 10, 10), 546), ((1868, 10, 8), (1872, 10, 10), 1463), ((1871, 4, 13), (1871, 5, 16), 33),
       ((1873, 9, 22), (1873, 9, 25), 3), ((1873, 9, 25), (1874, 4, 9), 196), ((1867, 12, 11), (1868, 10, 8), 302), ((1872, 10, 10), (1873, 9, 22), 347), ((1860, 9, 3), (1868, 10, 8), 2957),
       ((1866, 12, 17), (1867, 12, 11), 359)]
for a, b, n in CNT:
    assert iv(a, b) == n, (a, b, iv(a, b), n)
NDATES, NCOUNTS = len(WK), len(CNT)
print("dates and weekdays: asserted", NDATES, NCOUNTS)

# --- helpers (as chapter 23) ---
def heading_level(line):
    m = re.match(r"(#{1,6}) ", line)
    return len(m.group(1)) if m else 0
def sec(text, start):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if heading_level(l) and re.match(start, l.lstrip("#").lstrip())]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]; lv = heading_level(L[i])
    j = next((k for k in range(i + 1, len(L)) if 0 < heading_level(L[k]) <= lv), len(L))
    return L[i].lstrip("#").strip(), "\n".join(L[i + 1:j]).strip("\n")
ROWRE = r"### ((?:L-L24-E|L24-H|L-L24-L)(\d+))(?:\s.*)?$"
def block_rows(text, prefix, n):
    """ledger blocks `### <prefix><n>`; the numbers must be 1..n"""
    L = text.splitlines(); blocks = {}; k = 0
    while k < len(L):
        m = re.match(r"### (" + re.escape(prefix) + r"(\d+))(?:\s.*)?$", L[k])
        if m:
            j = k + 1
            while j < len(L) and not heading_level(L[j]): j += 1
            body = L[k:j]
            while body and body[-1].strip() in ("", "---"): body.pop()
            key = int(m.group(2)); assert key not in blocks, key; blocks[key] = body; k = j
        else: k += 1
    assert sorted(blocks) == list(range(1, n + 1)), (prefix, sorted(blocks))
    return "\n\n".join("\n".join(blocks[key]) for key in range(1, n + 1)), len(blocks)
def nolr(t):
    L = t.splitlines(); out = []; k = 0
    while k < len(L):
        if re.match(ROWRE, L[k]):
            k += 1
            while k < len(L) and not heading_level(L[k]): k += 1
        else: out.append(L[k]); k += 1
    return "\n".join(out).strip("\n")
def level2(text):
    L = text.splitlines(); idx = [k for k, l in enumerate(L) if heading_level(l) == 2]
    out = [(None, "\n".join(L[:idx[0]]).strip("\n"))]
    for a, b in zip(idx, idx[1:] + [len(L)]): out.append((L[a][3:].strip(), "\n".join(L[a + 1:b]).strip("\n")))
    return out
def paper_sections(rep, label, skip=()):
    out = []
    for h, body in level2(rep):
        if h is not None and any(h.startswith(s) for s in skip): continue
        body = nolr(body)
        if h is None: h = "head of the report (marks)"; body = "\n".join(l for l in body.splitlines() if not l.startswith("STATUS:") and heading_level(l) != 1).strip("\n")
        if body.strip(): out += [f"## {label}: {h}", "", body, ""]
    return out

names = ("early", "htheorem", "lives")
raw = {n: (R / f"ch24-{n}.md").read_bytes() for n in names}
rep = {n: raw[n].decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
ea, ht, li = (rep[x] for x in names)
titles = {"early": "Boltzmann 1868 and 1871: Wien. Ber. 58 (II) pp. 517 to 560 (P1), Wien. Ber. 63 (II) pp. 397 to 418 (P2) and pp. 679 to 711 (P3); results R1 to R4",
          "htheorem": "Boltzmann 1872, Weitere Studien ueber das Waermegleichgewicht unter Gasmolekuelen: Wien. Ber. 66 (II) pp. 275 to 370 (P4), read on the OEAW scan (CC BY-SA 4.0: reading only); results R5 to R7",
          "lives": "Maxwell's finite being (letter to Tait 11 Dec. 1867; Theory of Heat 1871 and 1872); the priority exchange of Clausius and Boltzmann 1871; lives of Boltzmann to 1873; timeline 1866 to 1873; images; usual stories"}

ev_old = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
parts = [int(m.group(1)) for m in re.finditer(r"^# PART (\d+)\. Step 6 reports", ev_old, re.M)]
H28 = "# PART 28. Step 6 reports for chapter 24 (2026-12-19)"
assert parts[-1] == 27 or H28 in ev_old, parts[-3:]
ev = ["", H28, "",
      "Copied by `code/ch24/ch24_copy_step6.py`, word for word, from `.ignore/step6/ch24/`. Three agents wrote them, one after the other. All three start with `STATUS: COMPLETE`. The ledger rows are also copied into `LEDGER.md` (chapter 24). Cite a row as `24:L-L24-E1`, `24:L24-H1` or `24:L-L24-L1`.",
      "",
      "**Headings inside the reports.** The reports carry their own headings (`## 1. Summary`, `### P1 (1868)`, `## Source ...`). Only the line `# PART 28. Step 6 reports for chapter 24` is a part of the book; find the last book part by the pattern `^# PART [0-9]+\\. Step 6 reports`.",
      "",
      "**Shapes of the reports.** The early report has 1 (summary and ten flags), 1a (inventory E-1 to E-27), 2 (heads of the prints), 3 (symbols), 4 (page map of P1, P2, P3), 5 (tables), 6 (chains R1 to R4), 7 (inputs), 8 (ledger `L-L24-E1` to 20), 9 (episode proposals), 10 (not found), 11 (sites and tools). The htheorem report has 1 (summary), 1a (inventory), 2 (head of the print), 3 (symbols), 4 (page map of pp. 275 to 370, canvas = page + 9), 5 (tables: every place with the word Entropie, senses of Wahrscheinlichkeit, persons named, slips, formulas, script results), 6 (chains R5 to R7, smallest cases), 7 (inputs of others), 8 (ledger `L24-H1` to 26), 9 (episodes A to C), 10 (not found), 11 (sites and tools). The lives report has 1 (summary and twelve flags), 1a (inventory V-1 to V-13), 2 (Maxwell's finite being: 2.1 Theory of Heat, 2.2 letter of 11 Dec. 1867, 2.3 Thomson 1874), 3 (the priority exchange: heads of four prints), 4 (prints that join Boltzmann and Maxwell), 5 (ties), 6 (lives: 6.1 Boltzmann V24-B1 to B14, 6.2 reuse), 7 (timeline), 8 (images), 9 (ledger `L-L24-L1` to 10), 10 (viewer indexes), 11 (verdicts on the usual stories), 12 (quote bank), 13 (episode proposals), 14 (not found), 15 (sites and tools).",
      "",
      "**Licence items.** Text and checking images only, never a figure: the OEAW scan of the 1872 paper (CC BY-SA 4.0); the BSB scans of the Vienna Academy volumes of 1866 and 1868 (Google scans; rights note `NoC-NC`, a request, not a licence).",
      ""]
for k_, n in enumerate(names, 1):
    ev += [f"## REPORT 28.{k_} {titles[n]} (file `ch24-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 24 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-early", "TASK-htheorem", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_bytes().decode("utf-8-sig").replace("\r\n", "\n").replace("\r", ""), ""]
erows, ne = block_rows(ea, "L-L24-E", 20); hrows, nh = block_rows(ht, "L24-H", 26); vrows, nv = block_rows(li, "L-L24-L", 10)
assert (ne, nh, nv) == (20, 26, 10)
assert len(re.findall(ROWRE, "\n".join([erows, hrows, vrows]), re.M)) == 56

LH = '# Chapter 24, "Boltzmann: equilibrium and the H-theorem" (1867 to 1873)'
MARKS = pathlib.Path("code/ch24/ch24_marks.txt").read_text(encoding="utf-8")
MARKS = MARKS.replace("{NDATES}", str(NDATES)).replace("{NCOUNTS}", str(NCOUNTS))
assert MARKS.startswith("## Marks of the S6c agent") and "\ufeff" not in MARKS
led = ["", "---", "", LH, "", "Copied by script (`code/ch24/ch24_copy_step6.py`), word for word, from the three step 6 reports (`EVIDENCE.md` Part 28). Cite a row of this chapter as `24:L-L24-E1`, `24:L24-H1`, `24:L-L24-L1`. The page maps of the early and htheorem reports are in `EVIDENCE.md` only.", "",
       MARKS.strip("\n"), "",
       "## Rows from the early report (prefix L-L24-E; 20 rows)", "", erows, "",
       "## Rows from the htheorem report (prefix L24-H; 26 rows)", "", hrows, "",
       "## Rows from the lives report (prefix L-L24-L; 10 rows)", "", vrows, ""]
led += paper_sections(ea, "Early report", skip=("4. Page map",)) + paper_sections(ht, "Htheorem report", skip=("4. Page map",)) + paper_sections(li, "Lives report", skip=("6. Lives", "8. Images"))
h6, b6 = sec(li, r"6\. Lives"); h8, b8 = sec(li, r"8\. Images")
lv = ["", "---", "", "# Chapter 24 persons (from `EVIDENCE.md` REPORT 28.3, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 24)", "",
      "- The rows of earlier chapters are not rewritten. This chapter adds the dated events of Boltzmann to 31 Dec. 1873 (6.1) and a reuse list for persons who have a sheet (6.2). No new sheet is made for Maxwell, Clausius or Tait.",
      "- Dates of Boltzmann's career rest on web leads (WEB: Austrian biographical lexicon, Höflechner 2006, correspSearch) and on the heads of his prints (IMG). Each row carries its label. A row that carries only WEB is a lead, not a fact of the book.",
      "- Images: see section 8 of the lives report (below). The S6c agent compared nothing in section 8; W1b decides, public domain only.",
      "", "## 6. Lives to 31 Dec. 1873 (lives report section 6)", "", b6, "",
      "## 8. Public-domain image candidates (lives report section 8)", "", b8, ""]
for x in ev + led + lv: assert "\r" not in x and "\ufeff" not in x

LINES_BEFORE = ev_old.count("\n")
if DRY:
    print("DRY: EVIDENCE", len("\n".join(ev)), "LEDGER", len("\n".join(led)), "LIVES", len("\n".join(lv)), "last part", parts[-1], "lines", LINES_BEFORE); sys.exit(0)
def append(fn, add, key):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); return False
    assert "\r" not in x[-5000:] and x.endswith("\n"), fn
    data = ("\n".join(add) + "\n").encode("utf-8")
    with open(f, "ab") as fh: fh.write(data)
    print(fn, "appended", len(data)); return True
append("EVIDENCE.md", ev, H28); append("LEDGER.md", led, LH); append("LIVES.md", lv, "# Chapter 24 persons")
e = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
assert ea in e and ht in e and li in e
assert e[:len(ev_old.rstrip("\n"))] == ev_old.rstrip("\n") or H28 in ev_old
print("PART 28 holds the three reports word for word; bytes:", {n: len(raw[n]) for n in names})
print("PASS")
