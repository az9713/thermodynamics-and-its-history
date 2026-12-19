"""Assemble ch23/chapter23.md from the chapter head (frame Part 1) and the 8 section drafts ch23/ep231.md to ep238.md.
Usage (from ROOT): python -X utf8 code/ch23/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch20/assemble.py. Order: chapter head (the book-text Part 1 of ch23/CH23-FRAME.md up to the head sections
that move to the notation), sections 23.1 to 23.8, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section authors could not see
across sections, the items of the FIX AT ASSEMBLY lists, the figures) is an (old, new) pair in the edit blocks of section 1 of this file;
each asserts its count, so a draft that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter23.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter23.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter23.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter23.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch23" / "chapter23.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
TO = pathlib.Path(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else None
KEPT = pathlib.Path(sys.argv[sys.argv.index("--kept") + 1]) if "--kept" in sys.argv else None
NOEDITS = "--no-edits" in sys.argv          # a raw build, for the scan of working names (never written to OUT)
kept = None
if KEPT is not None:
    kept = KEPT.read_text(encoding="utf-8").strip("\n")
elif OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 9)]
EP = {k: (ROOT / "ch23" / f"ep23{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch23" / "CH23-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 23. The size and the number of molecules: Loschmidt, Stoney, Thomson and Maxwell"):_frame.index("\n# Part 2.")]
ALL = ["0"] + KEYS
LOG = []
RENUM = {}      # letter-suffixed number of a draft -> free number of its block (filled in the edits)


def sub(k, old, new, n=1):
    """Replace `old` by `new` in section k; `old` must occur exactly n times."""
    c = EP[k].count(old)
    assert c == n, (k, c, n, old[:90])
    EP[k] = EP[k].replace(old, new)
    LOG.append(k)


def span(k, start, end, new):
    """Replace the text of section k from `start` to the first `end` after it (both included) by `new`."""
    assert EP[k].count(start) == 1, (k, start[:60])
    i = EP[k].index(start)
    j = EP[k].index(end, i) + len(end)
    EP[k] = EP[k][:i] + new + EP[k][j:]
    LOG.append(k)


def note_add(k, nid, text):
    """Append text to the end of note [^nid] in section k."""
    pat = re.compile(r"^(\[\^" + re.escape(nid) + r"\]:.*)$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: m.group(1).rstrip() + " " + text, EP[k])
    LOG.append(k)


def rnote(k, nid, text):
    """Replace the whole note [^nid] of section k (one line)."""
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
    for kk in ([k] if k else ALL):
        EP[kk], c = re.subn(pat, rep, EP[kk], flags=flags)
        tot += c
    if n is not None:
        assert tot == n, (pat, tot, n)
    LOG.append(k or "all")
    return tot


def nsub(k, nid, old, new, n=1):
    """Replace `old` by `new` inside the note [^nid] of section k only; `old` must occur n times in that note."""
    pat = re.compile(r"^\[\^" + re.escape(nid) + r"\]:.*$", re.M)
    m = pat.search(EP[k])
    assert m, nid
    c = m.group(0).count(old)
    assert c == n, (nid, c, n, old[:80])
    EP[k] = EP[k][:m.start()] + m.group(0).replace(old, new) + EP[k][m.end():]
    LOG.append(k)


def trans(k, q, en, n=None):
    """After each quotation that begins with "q (q = the first words) in section k and has no 'translation by this book'
    within the next 900 characters, put (translation by this book: "en"). At least one insertion (n = exact number)."""
    key = '"' + q
    out, pos, c, found = [], 0, 0, 0
    while True:
        i = EP[k].find(key, pos)
        if i < 0:
            break
        found += 1
        j = EP[k].index('"', i + len(key)) + 1
        out.append(EP[k][pos:j])
        if "translation by this book" not in EP[k][j:j + 900].split("\n")[0]:
            out.append(' (translation by this book: "' + en + '")')
            c += 1
        pos = j
    out.append(EP[k][pos:])
    assert found >= 1 and (n is None or c == n), (k, found, c, n, q[:60])
    EP[k] = "".join(out)
    LOG.append(k)


QUOTE = re.compile(r'"[^"\n]*"')


def usub(pat, rep, k=None, n=None, flags=0):
    """Regex replacement outside straight quotation marks (a quotation of a source is never changed).
    `rep` is a string with group references or a function; n = expected total number of replacements."""
    tot = 0
    for kk in ([k] if k else ALL):
        out = []
        for line in EP[kk].split("\n"):
            segs, last = [], 0
            for m in QUOTE.finditer(line):
                segs.append((line[last:m.start()], True))
                segs.append((m.group(0), False))
                last = m.end()
            segs.append((line[last:], True))
            new = ""
            for text, free in segs:
                if free:
                    text, c = re.subn(pat, rep, text, flags=flags)
                    tot += c
                new += text
            out.append(new)
        EP[kk] = "\n".join(out)
    if n is not None:
        assert tot == n, (pat, tot, n)
    LOG.append(k or "all")
    return tot


# ---------------------------------------------------------------- 0. leading comments of each draft
for k in ALL:
    first = re.search(r"^#{2,3} ", EP[k], flags=re.M).start()
    EP[k] = EP[k][first:]
assert EP["0"].startswith("## Chapter 23. The size and the number of molecules: Loschmidt, Stoney, Thomson and Maxwell")
sub("0", "## Chapter 23. The size and the number of molecules: Loschmidt, Stoney, Thomson and Maxwell", "# Chapter 23. The size and the number of molecules: Loschmidt, Stoney, Thomson and Maxwell")


# ---------------------------------------------------------------- 1. the edits of stage W3
if not NOEDITS:
    # EDITS-BEGIN
    # ---- Euler's number is the upright \mathrm{e} in the math of every section (rule 1 of N1; symbol_scan.py)
    _MATH = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", re.S)
    _n_e = [0]

    def _euler(m):
        t = m.group(0)
        t = re.sub(r"\\mathrm\s+e(?![A-Za-z])", lambda mm: "\\mathrm{e}", t)
        t2 = re.sub(r"(?<![A-Za-z\\])e(?=\s*\^)", lambda mm: "\\mathrm{e}", t)
        t2 = re.sub(r"(?<=[A-Za-z])e(?=\s*\^)", lambda mm: "\\mathrm{e}", t2)
        t2 = re.sub(r"\\log_e\s*", lambda mm: "\\ln ", t2)
        _n_e[0] += (t2 != t)
        return t2
    for _k in ALL:
        EP[_k] = _MATH.sub(_euler, EP[_k])
    # ---- generic rewrites that run last
    GEN = {}
    GEN["codeparen"] = gsub(r"\s*\(`code/(ch2[23])/(\w+\.py)`\)", lambda m: "<!-- code: code/" + m.group(1) + "/" + m.group(2) + " -->")
    GEN["unitsprog"] = gsub(r"`code/ch23/units\.py` §(\d+[a-z]*)(?: and §(\d+[a-z]*))?", lambda m: "the program of dates and units<!-- code: code/ch23/units.py §" + m.group(1) + (" and §" + m.group(2) if m.group(2) else "") + " -->")
    GEN["units"] = gsub(r"\s*\[units\.py ([^\]]*)\]", lambda m: "<!-- code: code/ch23/units.py " + m.group(1) + " -->")
    GEN["progbare"] = gsub(r"`code/(ch2[23])/(ep23\d_\w+\.py)`", lambda m: "the program of this section<!-- code: code/" + m.group(1) + "/" + m.group(2) + " -->")
    GEN["progother"] = gsub(r"`code/(ch2[23])/(\w+\.py)`", lambda m: "the program of this book<!-- code: code/" + m.group(1) + "/" + m.group(2) + " -->")
    GEN["scripts"] = usub(r"\bscripts\b", "programs")
    GEN["script"] = usub(r"\bscript\b", "program")
    GEN["episodes"] = usub(r"\bepisodes\b", "sections")
    GEN["Episodes"] = usub(r"\bEpisodes\b", "Sections")
    GEN["episode"] = usub(r"\bepisode\b", "section")
    GEN["Episode"] = usub(r"\bEpisode\b", "Section")
    # ledger ids become a comment (a list of ids, with the space before it and an optional full stop)
    GEN["ledger"] = gsub(r"[ \t]*`23:[LMV]23-\d+`(?:(?:,|[ \t]+and|[ \t]+to)[ \t]*`23:[LMV]23-\d+`)*\.?", lambda m: "<!-- ledger: " + re.sub(r"[`]", "", m.group(0)).strip().rstrip(".") + " -->")
    # EDITS-END

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
head = EP["0"]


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
T_NOT, T_CON, T_UNC, T_NUM = ("Notation of the chapter", "Values that conflict", "Uncertainty: the method for each finding", "Numbering of the chapter")
sec_notation = hsec(head_main, T_NOT)
sec_conflict = hsec(head_main, T_CON)
sec_uncert = hsec(head_main, T_UNC)
sec_num = hsec(head_main, T_NUM)
for t in (T_NOT, T_CON, T_UNC, T_NUM, "Notes of the chapter head"):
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
    body = re.sub(r"^---\s*$", "", body, flags=re.M)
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


parts_joined = re.sub(r"\*\*\((23\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\((23\.\d+[a-z]?)\)\*\*", text_body)) - len(re.findall(r"\*\*\((23\.\d+[a-z]?)\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)"
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^230-n], then sections [^23k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {} if NOEDITS else dict(RENUM)
if not NOEDITS:
    for k in KEYS:
        src = (ROOT / "ch23" / f"ep23{k}.md").read_text(encoding="utf-8")
        for t in re.findall(r"\\tag\{([^}]*)\}", src):
            t2 = RENAMED_TAGS.get(t, t)
            assert out.count("\\tag{%s}" % t2) == 1, ("tag", t, t2, out.count("\\tag{%s}" % t2))
        for nid in re.findall(r"^\[\^([^\]]+)\]:", src, flags=re.M):
            assert ("[^%s]:" % nid) in out, ("note", nid)

if TO is not None:
    TO.write_text(out, encoding="utf-8", newline="\n")
    print(f"wrote {TO}: {len(all_notes)} note definitions, {len(LOG)} edits, {n_unbolded} repeated bold labels made plain")
elif FORCE or not OUT.exists():
    OUT.write_text(out, encoding="utf-8", newline="\n")
    print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words with notes and comments; "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; PASS")
else:
    cur = OUT.read_text(encoding="utf-8")
    same = "identical to the file" if cur == out else "differs from the file (links, figures or repairs were added after assembly)"
    print(f"{OUT} exists and was not changed. Assembly in memory: {len(all_notes)} note definitions, "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; {same}; PASS")
