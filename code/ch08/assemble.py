"""Assemble ch08/chapter08.md from the 9 section drafts (ep81.md holds the chapter head).
Usage (from ROOT): python -X utf8 code/ch08/assemble.py [--force] [--to FILE]

Adapted from code/ch07/assemble.py and code/ch06/assemble.py. Order: chapter head (ep81.md up to "## 8.1": Years,
Places, Persons, the question, results from outside, results proved, Units), sections 8.1 to 8.9, the hand-written end
matter (Notation of the chapter N1 to N6, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter).
Every edit of stage W3 (joins, duplicates, headings, working names, errors of fact that the section writers could not
see across sections) is an (old, new) pair below; each asserts its count, so a draft that changes makes the script
stop. The drafts, the frame and chapters 1 to 7 are read only.
The hand-written end matter is kept from the existing chapter08.md between the two END MATTER markers.
Without --force the script never overwrites chapter08.md: it builds the text in memory, runs every assertion and
compares the result with the file (prints PASS in both cases). With --to FILE it writes the build to FILE.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch08" / "chapter08.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
TO = pathlib.Path(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else None
NOEDITS = "--no-edits" in sys.argv          # a raw build, for the scan of working names (never written to OUT)
kept = None
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 10)]
EP = {k: (ROOT / "ch08" / f"ep8{k}.md").read_text(encoding="utf-8") for k in KEYS}
LOG = []


def sub(k, old, new, n=1):
    """Replace `old` by `new` in section k; `old` must occur exactly n times."""
    c = EP[k].count(old)
    assert c == n, (k, c, n, old[:90])
    EP[k] = EP[k].replace(old, new)
    LOG.append(k)


def note_add(k, nid, text):
    """Append text to the end of note [^nid] in section k."""
    pat = re.compile(r"^(\[\^" + re.escape(nid) + r"\]:.*)$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: m.group(1).rstrip() + " " + text, EP[k])
    LOG.append(k)


def rnote(k, nid, text):
    """Replace the whole note [^nid] of section k."""
    pat = re.compile(r"^\[\^" + re.escape(nid) + r"\]:.*$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: "[^" + nid + "]: " + text, EP[k])
    LOG.append(k)


def rsub(k, pat, rep, n=1, flags=0):
    """Regex replacement in section k with an asserted count; `rep` is a plain string (no group references)."""
    EP[k], c = re.subn(pat, lambda m: rep, EP[k], flags=flags)
    assert c == n, (k, pat[:60], c, n)
    LOG.append(k)


def gsub(pat, rep, k=None, n=None, flags=0):
    """Regex replacement in one section (k) or in all; n = expected total number of replacements."""
    tot = 0
    for kk in ([k] if k else KEYS):
        EP[kk], c = re.subn(pat, rep, EP[kk], flags=flags)
        tot += c
    if n is not None:
        assert tot == n, (pat, tot, n)
    LOG.append(k or "all")
    return tot


# ---------------------------------------------------------------- 0. leading comments of each draft
for k in KEYS:
    first = re.search(r"^#{2,3} ", EP[k], flags=re.M).start()
    EP[k] = EP[k][first:]
assert EP["1"].startswith("## Chapter 8. Rumford: heat without limit")
sub("1", "## Chapter 8. Rumford: heat without limit", "# Chapter 8. Rumford: heat without limit")

# ---------------------------------------------------------------- 1. edits
RENAMED_TAGS = {}


def apply_edits():
    # EDITS-BEGIN
    # ---- 1. Join 0 (end of chapter 7, now chapter07.md) and the head of the chapter
    rsub("1", r"^- \*\*From chapter 7\*\*.*$",
         '- **From chapter 7** (§7.8 and §7.9, and the last join of chapter 7). The caloric model of chapter 7: a fluid, "free or combined", '
         'under the word "calorique" (*Traité* of 1789, tome 1 pp. 54 to 55, p. 94 and p. 100); the sentence of the *Traité* (tome 1 pp. 5 to 6) '
         'that one is not even obliged to suppose that caloric is "une matière réelle"; caloric as the second of 33 simple substances '
         '(5 + 6 + 17 + 5 = 33 <!-- code: code/ch08/units.py §0 -->), with the statement of p. 194 that the table is the end point of analysis in the '
         'present state of knowledge. The exit of Lavoisier (§7.9): the decree of arrest of 24 November 1793 (4 frimaire an II, a Sunday under the '
         'calendar rule that §7.9 states as an [assumption]; the print of Grimaux has "14 novembre") and the execution of 8 May 1794 (19 floréal an II, '
         'a Thursday), 165 days later. Marie-Anne Paulze Lavoisier was arrested on 14 June 1794 and released on 17 August 1794 (§7.9; Grimaux p. 313, type H); '
         'chapter 7 did not read the pages of Grimaux after p. 322. Crawford: the rule of mixtures (1779) and the absolute heat of pure air, "as 87 to 1" '
         'in the first edition (p. 53) and 4.7490 in the table of the second edition (1788), which chapter 7 reports (§7.2, §7.7). '
         'Chapter 8 does not prove these again.', flags=re.M)
    rsub("1", r"^- \*\*From chapter 5\.\*\*.*$",
         "- **From chapters 5 and 6.** Marie-Anne married Lavoisier on 16 December 1771 (§5.3). Grimaux (type H) says that she drew the plates of the "
         "*Traité* and translated Kirwan's *Essay on Phlogiston* (Paris, 1788) (chapter 6). Chapter 8 adds her years from 1796 and repeats no row "
         "of the earlier chapters.", flags=re.M)
    sub("1", "- **From chapter 4.** Watt's horse-power of 33,000 foot-pounds a minute, which Joule uses in 1850 (the chapter 4 relation $H = \\dot W/33000$ is not re-proved).",
        "- **From chapter 4.** Watt's horse-power of 33,000 foot-pounds a minute, which Joule uses in 1850 (§4.7: the note of p. 145 of the volume of 1822, "
        "written about 1814, type R; the chapter 4 relation $H = \\dot W/33000$ is not proved again).")
    sub("1", "- **Not used:** chapters 1, 2 and 6 (the plates of the Traité are named only);",
        "- **Not used:** chapters 1 and 2 (the plates of the *Traité* are named only);")
    sub("1", "Chapter 7 ended with the table of 33 simple substances in the *Traité* of 1789, with caloric the second entry on it, and with the arrest of its author on 24 Nov. 1793 and his execution on 8 May 1794.[^81-1]",
        "Chapter 7 ended with the table of 33 simple substances in the *Traité* of 1789, with caloric the second entry on it, with the decree of arrest of its author "
        "of 24 Nov. 1793 (a Sunday, by the calendar rule that §7.9 states as an [assumption]) and with his execution on 8 May 1794, 165 days later (§7.9).[^81-1]")
    sub("1", "and whose own events of these years are in episode 8.8.",
        "and whose own events of these years are in §8.8. Chapter 7 left her at her release of 17 Aug. 1794 and said that the pages of Grimaux after p. 322 were not read for it (§7.9); note 81-10 reads p. 332.")
    sub("1", "(a cross-reference to chapter 7: the table of 33 simple substances of the *Traité* of 1789, the arrest of 24 Nov. 1793 and the execution of 8 May 1794; see `ch07/ep79.md`, last paragraph)",
        "(a cross-reference to chapter 7: the table of 33 simple substances of the *Traité* of 1789, the decree of arrest of 24 Nov. 1793 and the execution of 8 May 1794; §7.9, last paragraph)")
    # the results table: blocks that hold real anchors only
    for old, new in (("| (8.1) to (8.9) | Gift", "| (8.1) to (8.4) | Gift"), ("| (8.30) to (8.79) | The unit", "| (8.30) to (8.41) | The unit"),
                     ("| (8.100) to (8.119) | The argument", "| (8.100) to (8.104) | The argument"), ("| (8.140) to (8.179) | Fordyce", "| (8.140) to (8.146) | Fordyce"),
                     ("| (8.200) to (8.219) | Davy", "| (8.200) to (8.205) | Davy"), ("| (8.230) to (8.249) | Dates", "| (8.230) to (8.234) | Dates"),
                     ("| (8.260) to (8.309) | The register", "| (8.260) to (8.269) | The register"), ("| (8.330) to (8.349) | 24 October", "| (8.330) to (8.336) | 24 October"),
                     ("| (8.360) to (8.379) | Joule", "| (8.360) to (8.368) | Joule"), ("| No. | Result | Status | Episode |", "| No. | Result | Status | Section |")):
        sub("1", old, new)
    gsub(r"^- 8\.(\d): ", r"- §8.\1: ", k="1", n=9, flags=re.M)
    # the 1797 sentence goes back into the body (it was in a note only because it holds the word "agent")
    sub("1", 'The sentence continues, after a colon in the print, with the words that the book keeps: it is "not only dangerous to admit" the action of such a thing, '
        'because its "existence is not yet clearly demonstrated", and "it appears to me that this supposition is quite unnecessary". The elastic force of heated aqueous vapour, '
        'he writes, "whose existence can hardly be doubted", is "quite sufficient to account for all the phænomena" (p. 233, IMG).[^81-8]',
        'The print has a colon after "powder", and the sentence goes on: "but it is not only dangerous to admit the action of an agent whose existence is not yet clearly '
        'demonstrated, but it appears to me that this supposition is quite unnecessary; the elastic force of the heated aqueous vapour, whose existence can hardly be doubted, '
        'being quite sufficient to account for all the phænomena" (p. 233, IMG).[^81-8]')
    rsub("1", r'The sentence in full: "M\. LAVOISIER[^\n]*?phænomena\."', "The sentence is quoted in the text of §8.1.")
    # the 1799 "doubts" are about heat as a fluid that passes from body to body, and the other sentence is about heat as a substance
    sub("1", '"I cannot help entertaining doubts" (1799).',
        '"I cannot help entertaining doubts" (1799), which concern heat as a fluid that passes from body to body (p. 192; §8.4).')
    sub("1", '(OCR; "I cannot help entertaining doubts")',
        '(OCR; "I cannot help entertaining doubts", of heat as a fluid that passes from body to body)')
    # ---- 2. Wording: section, not episode; section pointers as §8.k
    gsub(r"\b[Ee]pisodes? (8\.[1-9])\b", r"§\1")
    sub("3", "The next episode begins in 1785 and in the winter of 1787, before the paper of this one,",
        "§8.4 begins in 1785 and in the winter of 1787, before the paper of this section,")
    sub("4", "The next episode begins in April 1798, three months after 25 January 1798,",
        "§8.5 begins in April 1798, three months after 25 January 1798,")
    sub("7", "took from the paper of 1798 is in 8.9.", "took from the paper of 1798 is in §8.9.")
    sub("7", "to his daughter of marriage (8.8):", "to his daughter of marriage (§8.8):")
    sub("8", "is the figure of Joule in 1850 (8.9).", "is the figure of Joule in 1850 (§8.9).")
    sub("2", "1 is a truncation (5.31);", "1 is a truncation (the printed 5.31);")
    gsub(r"\bepisodes\b", "sections")
    gsub(r"\bEpisodes\b", "Sections")
    gsub(r"\bepisode\b", "section")
    gsub(r"\bEpisode\b", "Section")
    gsub(r"\bnot re-opened\b", "not opened again")
    gsub(r"\bre-opened\b", "opened again")
    gsub(r"\bnot re-read\b", "not read again")
    gsub(r"\bre-read\b", "read again")
    gsub(r"read in the earlier work on the chapter", "read earlier")
    gsub(r"\bsaved script\b", "saved code")
    # the saved code is named in a code comment, not in the words of a note
    gsub(r"`(code/ch08/\w+\.py)`(?: (§\w+(?: to §\w+)?))?",
         lambda m: "the saved code <!-- code: " + m.group(1) + ((" " + m.group(2)) if m.group(2) else "") + " -->")
    sub("9", "is computed by a saved code that is named beside it; the algebra is checked by a SymPy script", "is computed by saved code that is named beside it; the algebra is checked by a SymPy check")
    sub("8", "an earlier reading of the text gave 24 Oct. 1807", "a reading of the OCR text gave 24 Oct. 1807")
    sub("9", "The facts are in the chapter list of this book: the entry of chapter 9 names Davy", "The facts are those that the outline of this book holds for chapter 9: it names Davy")
    # tie events: the ids of the list of tie events of the lives (part 7) are written 8:T-7.n, as chapter 6 writes 6:T-8.n
    gsub(r"\b8:T(\d+)\b", r"8:T-7.\1", n=15)
    # ---- 3. Equation scheme of §8.5: letter suffixes follow the claim (8.203, 8.203a, 8.203b)
    sub("5", "\\tag{8.203c}", "\\tag{8.203b}")
    RENAMED_TAGS["8.203c"] = "8.203b"
    # EDITS-END


if not NOEDITS:
    apply_edits()

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
e1 = EP["1"]
SPLIT = [l for l in e1.split("\n") if l.startswith("## 8.1 ")]
assert len(SPLIT) == 1
SPLIT = SPLIT[0]
assert e1.count(SPLIT) == 1
head, rest = e1.split(SPLIT, 1)
EP["1"] = SPLIT + rest


def hsec(text, title):
    """Text of the head section '### title' up to the next '### ' heading (or the end of the text)."""
    assert text.count("### " + title) == 1, title
    t = text.split("### " + title, 1)[1]
    t = re.split(r"\n### ", t, maxsplit=1)[0]
    return t.strip("\n")


def split_notes(text):
    body, notes, cur = [], [], None
    for line in text.splitlines():
        if re.match(r"\[\^[^\]]+\]:", line):
            cur = [line]
            notes.append(cur)
            continue
        if cur is not None and line.startswith("    "):
            cur.append(line)
            continue
        cur = None
        body.append(line)
    return "\n".join(body), ["\n".join(n) for n in notes]


head_main, head_notes_list = split_notes(head)
T_NOT, T_CON, T_UNC, T_NUM = ("Notation of the chapter", "Values that conflict", "Uncertainty: the method for each measured finding", "Numbering of the chapter")
sec_notation = hsec(head_main, T_NOT)
sec_conflict = hsec(head_main, T_CON)
sec_uncert = hsec(head_main, T_UNC)
sec_num = hsec(head_main, T_NUM)
for t in (T_NOT, T_CON, T_UNC, T_NUM):
    s = head_main.index("### " + t)
    m = re.search(r"\n### ", head_main[s + 4:])
    e = s + 4 + m.start() + 1 if m else len(head_main)
    head_main = head_main[:s] + head_main[e:]
head_main = head_main.rstrip() + "\n"
assert "**Table of symbols.**" in sec_notation
n1_rules, n2_table = sec_notation.split("**Table of symbols.**", 1)
n1_rules = n1_rules.replace("**Rules.**", "").strip("\n")
n2_table = n2_table.strip("\n")

# ---------------------------------------------------------------- 3. concatenate
all_notes = list(head_notes_list)
parts = [re.sub(r"\n{3,}", "\n\n", head_main).strip()]
for k in KEYS:
    body, notes = split_notes(EP[k])
    body = re.sub(r"^<!-- Notes of [^>]*-->\s*$", "", body, flags=re.M)
    body = re.sub(r"^### Notes\s*$", "", body, flags=re.M)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    parts.append(body)
    all_notes += notes

ids_def = [re.match(r"\[\^([^\]]+)\]:", n).group(1) for n in all_notes]
assert len(ids_def) == len(set(ids_def)), "a note id is defined twice"

# a bold label opens a numbered claim once: a later bold label with the same number becomes plain text
text_body = "\n\n".join(parts)
seen = set()


def _lab(m):
    n = m.group(1)
    if n in seen:
        return "(" + n + ")"
    seen.add(n)
    return m.group(0)


parts_joined = re.sub(r"\*\*\((8\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(8\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(8\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^80-n], then sections [^8k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
for k in KEYS:
    src = (ROOT / "ch08" / f"ep8{k}.md").read_text(encoding="utf-8")
    for t in re.findall(r"\\tag\{([^}]*)\}", src):
        t2 = RENAMED_TAGS.get(t, t)
        assert out.count("\\tag{%s}" % t2) == 1, ("tag", t, t2)
    for nid in re.findall(r"^\[\^([^\]]+)\]:", src, flags=re.M):
        assert ("[^%s]:" % nid) in out, ("note", nid)

if TO is not None:
    TO.write_text(out, encoding="utf-8")
    print(f"wrote {TO}: {len(all_notes)} note definitions, {len(LOG)} edits, {n_unbolded} repeated bold labels made plain")
elif FORCE or not OUT.exists():
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words with notes and comments; "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; PASS")
else:
    cur = OUT.read_text(encoding="utf-8")
    same = "identical to the file" if cur == out else "differs from the file (links, figures or repairs were added after assembly)"
    print(f"{OUT} exists and was not changed. Assembly in memory: {len(all_notes)} note definitions, "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; {same}; PASS")
