"""Assemble ch22/chapter22.md from the chapter head (frame Part 1) and the 9 section drafts ch22/ep221.md to ep229.md.
Usage (from ROOT): python -X utf8 code/ch22/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch20/assemble.py. Order: chapter head (the book-text Part 1 of ch22/CH22-FRAME.md up to the head sections
that move to the notation), sections 22.1 to 22.9, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section authors could not see
across sections, the items of the FIX AT ASSEMBLY lists, the figures) is an (old, new) pair in the edit blocks of section 1 of this file;
each asserts its count, so a draft that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter22.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter22.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter22.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter22.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch22" / "chapter22.md"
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

KEYS = [str(i) for i in range(1, 10)]
EP = {k: (ROOT / "ch22" / f"ep22{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch22" / "CH22-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 22. Maxwell: the law of speeds and the friction of gases"):_frame.index("\n# Part 2.")]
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
assert EP["0"].startswith("## Chapter 22. Maxwell: the law of speeds and the friction of gases")
sub("0", "## Chapter 22. Maxwell: the law of speeds and the friction of gases", "# Chapter 22. Maxwell: the law of speeds and the friction of gases")


# ---------------------------------------------------------------- 1. the edits of stage W3
if not NOEDITS:
    # EDITS-BEGIN
    # ---- head (EP["0"])
    sub("0", "- Brief: Katherine Maxwell", "- Mentioned in passing: Katherine Maxwell")
    # table of results: the numbers of each section (the block ends at the last number that the section anchors)
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=The\ date\ step)", "| (22.1) to (22.50) | ")
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=The\ letter\ of\ Wednesday)", "| (22.61) to (22.70) | ")
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=The\ rotation)", "| (22.121) to (22.129) | ")
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=The\ friction\ of\ a\ gas)", "| (22.181) to (22.193) | ")
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=Thomson's\ problem)", "| (22.241) to (22.247) | ")
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=The\ Bakerian\ lecture)", "| (22.301) to (22.310) | ")
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=Clausius's\ paper)", "| (22.361) to (22.367) | ")
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=The\ new\ proof)", "| (22.421) to (22.436) | ")
    rsub("0", r"(?m)^\| \(22\.\d+\) to \(22\.\d+\)(?: and \(22\.50\))? \| (?=The\ Addition)", "| (22.481) to (22.490) | ")
    sub("0", "(Prop. IV, R1)", "(Prop. IV)")
    sub("0", "(6), (7) (R2)", "(6), (7)")
    sub("0", "(R3: the law $e^{-x/\\ell}$, $\\sqrt{2}$ against $4/3$) and the equal numbers in equal volumes (R6)", "(the law $e^{-x/\\ell}$, $\\sqrt{2}$ against $4/3$) and the equal numbers in equal volumes")
    sub("0", " with $\\gamma = 1.408$ (R5);", " with $\\gamma = 1.408$;")
    sub("0", "independent of the density (R4); the numbers 930, 1505, 1/447000 inch, 8,077,200,000; the flags 1484.07 and 441161", "independent of the density; the numbers 930, 1505, 1/447000 inch, 8,077,200,000; the recomputed values 1484.07 and 441161 that differ from the print's")
    sub("0", "the uncertainty (R7);", "the uncertainty;")
    sub("0", "the sentence on Maxwell (Clausius R8)", "the sentence on Maxwell")
    sub("0", "The new proof of 1867 (R8); the molecules that repel as $r^{-5}$ (R9);", "The new proof of 1867; the molecules that repel as $r^{-5}$;")
    sub("0", "a column of gas (R10);", "a column of gas;")
    sub("0", " (TEST) |\n| Moment of area", " (computed by this book) |\n| Moment of area")
    sub("0", "the pound of 7000 grains is this book's (TEST)", "the pound of 7000 grains is this book's")
    sub("0", "Nine episodes add one group", "Nine sections add one group")
    # ---- working names in the text and in the notes
    sub("0", " (the lives report; LIVES.md lines 4881 to 4975)", "")
    note_add("0", "220-2", " Type D for the prints and the letters; type R for the Life of 1882 and the Memoir of 1907.")
    note_add("0", "220-3", " Not a claim about the past: the order is the choice of this book.")
    sub("0", "The days in the head are computed in [units.py §1]:", "The days in the head are counted by this book<!-- code: code/ch22/units.py §1 -->:")
    sub("0", "Monday 1 January 1860 to Thursday 8 February 1866, 2230 days", "Sunday 1 January 1860 to Thursday 8 February 1866, 2230 days")
    note_add("0", "220-4", " Type H for the counts; the dates are type D.")
    sub("1", "The record of the answer has three layers,", "The answer is documented in three layers,")
    sub("1", "**(22.7) The model and the plan.**", "**(22.7) The model and the order of the argument.**")
    sub("1", "The law report searched Part I for", "A search of Part I for")
    sub("1", "found 0 hits; the lives report found no document that names the Aberdeen meeting", "found 0 hits, and no document was found that names the Aberdeen meeting")
    sub("1", "and records 21 September as the day", "and gives 21 September as the day")
    sub("1", "as in the ledger row;", "as in the print;")
    sub("1", "word for word as in `22:L-S22-7`.", "word for word as in the print.")
    sub("1", " (`22:L-C22-11`)", "")
    sub("1", "is the law report's check (\"agent's check\") and is confirmed by the text", "is confirmed by the text")
    sub("1", " (the law report)", "")
    sub("1", "this book did not open the page again in this stage.", "this book did not open that page.")
    sub("2", "(the lives report; p. 16 is known from machine text only)", "(p. 16 is known from machine text only)")
    sub("2", "no document of this episode records a meeting", "no document of this episode reports a meeting")
    sub("2", "is the remark of the ledger, confirmed here on the text of (22.33)", "is a remark that this book confirms on the text of (22.33)")
    sub("2", "The ledger finds \"Graham\" 5 times", "A search finds \"Graham\" 5 times")
    sub("3", "were not copied letter by letter in this stage;", "were not copied letter by letter;")
    sub("3", "were read letter by letter in the earlier stage;", "were read letter by letter;")
    sub("3", "are named by the earlier stage:", "are:")
    sub("4", "No ledger row has the number of Stokes; the source is the viscosity report of step 6, source 3 (EVIDENCE.md PART 26).", "The number of Stokes is taken from the memoir as the print of Maxwell gives it.")
    sub("4", "The letter is in the lives report of step 6 as quote Q14 (EVIDENCE.md PART 26); no ledger row has it.", "The letter is read on machine text only.")
    sub("5", "are not found in this stage.", "are not found.")
    sub("5", "The images that this book takes from this print are listed in `ch22/img/MANIFEST.md`.", "The images that this book takes from this print are listed with the figures of the chapter.")
    sub("5", "the reason that the earlier stage had flagged", "the reason of the difference that was found earlier in this section")
    sub("4", "(22.190) A flag in the print.", "(22.190) A number of the print that differs from its recomputation.")
    nsub("5", "225-4", " (`22:L-F22-12`; episode 22.6)", " (episode 22.6)")
    sub("7", "`22:L-C22-21` to `22:L-C22-28`.", "")
    # ---- translations of the German quotations: convert the bracketed English into 'translation by this book'
    def trp(k, key):
        q = '"' + key
        assert EP[k].count(q) == 1, (k, key, EP[k].count(q))
        i = EP[k].index(q)
        j = EP[k].index('"', i + 1) + 1
        assert EP[k][j:j + 2] == " (", (k, key, EP[k][j:j + 30])
        d, p = 0, j + 2
        while True:
            c = EP[k][p]
            if c == "(":
                d += 1
            elif c == ")":
                if d == 0:
                    break
                d -= 1
            p += 1
        inner = EP[k][j + 2:p]
        assert '"' not in inner, (k, key)
        EP[k] = EP[k][:j + 2] + 'translation by this book: "' + inner + '"' + EP[k][p:]
        LOG.append(k)

    def trn(k, key, en):
        q = '"' + key
        assert EP[k].count(q) == 1, (k, key, EP[k].count(q))
        i = EP[k].index(q)
        j = EP[k].index('"', i + 1) + 1
        EP[k] = EP[k][:j] + ' (translation by this book: "' + en + '")' + EP[k][j:]
        LOG.append(k)
    for key in ["Die Resultate meiner", "Es ergiebt sich aus beiderlei", "die mir einfacher als die", "kann nur innerhalb enger"]:
        trp("6", key)
    trn("6", "Eine beschraenkte Gueltigkeit", "a limited validity of the law is not excluded by the stated results of the observations, but rather made probable")
    trn("6", "Demnach ist das Maxwell'sche", "accordingly Maxwell's law is in any case approximately right")
    trn("6", "ungefaehr mit dem etwas kleineren", "agreeing approximately with Maxwell's somewhat smaller value (1/447000 inch)")
    for key in ["Die gegenseitige Einwirkung", "Maxwell hat in seiner oben", "Maxwell hat auf diese Weise", "Ein solches Gesetz ist", "Maxwell hat aus Angaben", "Ohne mich hier", "wenn er auch, streng", "könnte zu Ungereimtheiten", "hat in seinen Rechnungen", "von dem obigen nur", "Maxwell hat ein ganz anderes", "Der Einwurf, diese"]:
        trp("7", key)
    trn("7", "Eine ungefähre numerische Rechnung", "An approximate numerical calculation, in which the value calculated by Maxwell for the mean path of the molecules is used, gives for atmospheric air near the freezing point a conducting power that is 1400 times smaller than that of lead")
    trn("7", "Für einen gegebenen Werth", "For a given value of dt/dx the conduction of heat grows with the temperature that the gas has at the place considered, and in the same ratio as the speed of sound grows with the temperature, namely proportional to the quantity sqrt(1 + alpha t)")
    trn("7", "Die Wärmeleitung ist unabhängig", "The conduction of heat is independent of the pressure under which the conducting gas stands")
    trn("7", "nimmt also nicht", "therefore does not assume, as one might perhaps suppose at first sight, a state such that the temperature forms a linear function of the abscissa")
    trn("7", "sondern eine mit Massenbewegung", "but a heat motion connected with a motion of mass and conveyed in part by it")
    trn("7", "ist nur dadurch angenähert", "has become approximately right only because two errors have partly cancelled each other")
    trn("7", "$11\\cdot3600/4\\,000\\,000 = 1/100$. Diese Rechnung", "$11\\cdot3600/4\\,000\\,000 = 1/100$. This calculation therefore leads to a conduction of heat that is 1400 times smaller than that of lead")
    sub("7", "Translation by this book:", "In English (translation by this book):")
    # ---- the notation sections of the head (N1 to N4)
    sub("0", " (ledger mark 5)", "")
    sub("0", "(the step 6 agent's derivation; both prints agree with each other)", "(this book's derivation in section 22.6; both prints agree with each other)")
    sub("0", "(step 6 script; units.py does not rerun it); the table p. 75 ($p_1/p$): at $t = T$ eq. (90) gives $5.4\\times10^{-5}$ against the printed .01193 (step 6 script);", "(section 22.8); the table p. 75 ($p_1/p$): the closed-tube series of section 22.8 gives $3\\times10^{-5}$ at $t = T$ and $.0876$ at $t = 12T$ against the printed .01193 and .08845, and no single position along the tube gives both (section 22.8);")
    sub("0", "the thread between Maxwell and Clausius is \"one direction\" (the lives report) or \"judgement in print on each side\" (the law report): the chapter writes the sentence of decision D2.", "the thread between Maxwell and Clausius is read in one account as one direction and in another as judgement in print on each side: the chapter writes \"judgement in print\" for each of the two prints and states no tie.")
    sub("0", "(the step 6 agent's)", "(this book's)")
    sub("0", " (R4) |", " |")
    sub("0", "The Bakerian lecture (R7) |", "The Bakerian lecture |")
    sub("0", "The transport results for $r^{-5}$ (R9) |", "The transport results for $r^{-5}$ |")
    sub("0", "Clausius's conduction (Clausius R8) |", "Clausius's conduction |")
    # ---- Euler's number is the upright \mathrm{e} in the math of every section (rule 1 of N1; symbol_scan.py)
    _MATH = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", re.S)
    _n_e = [0]

    def _euler(m):
        t = m.group(0)
        t2 = re.sub(r"(?<![A-Za-z\\])e(?=\s*\^)", lambda mm: "\\mathrm{e}", t)
        t2 = re.sub(r"(?<=[A-Za-z])e(?=\s*\^)", lambda mm: "\\mathrm{e}", t2)
        t2 = re.sub(r"\\log_e\s*", lambda mm: "\\ln ", t2)
        t2 = re.sub(r"(?<=\\log_\{10\})e(?![A-Za-z])", lambda mm: "\\mathrm{e}", t2)
        t2 = re.sub(r"(?<=1/)e(?![A-Za-z])", "\\\\mathrm{e}", t2)
        _n_e[0] += (t2 != t)
        return t2
    for _k in ALL:
        EP[_k] = _MATH.sub(_euler, EP[_k])
    sub("0", "$\\Theta$ is the absolute temperature in the paper of 1867 (the print's $\\theta$ in pp. 84, 86 to 87). **The angle** of an encounter, which that paper also calls $\\theta$, is written $\\vartheta$: the relative velocity is turned through $2\\vartheta$.", "In sections 22.8 and 22.9, as in the paper of 1867, $\\theta$ is the absolute temperature (pp. 84, 86 to 87; $\\theta_0$ in (149)); in section 22.8 only, $\\theta$ is also the half-angle of the deflection of an encounter, as on p. 62 of that paper (the relative velocity is turned through $2\\theta$); N6 lists both. In section 22.1 the angle between the directions of two particles is $\\vartheta$.")
    sub("0", "| $R$, $3R$ | molar gas constant | — | not in any print; used only in 22.4 and 22.6 of the modern comparison if at all |", "| $R$ | the constant of one gas in $p = R\\rho\\theta$ | speed squared per degree | not in any print; used in 22.9 |")
    # ---- joins
    # ---- translations of the German quotations (each is placed after the quotation; the convention of the chapter: translation by this book)
    # ---- generic rewrites that run last
    def _cm(m):
        inner = m.group(1).strip()
        return "<!-- code: " + ("code/ch22/units.py " + inner if inner.startswith("§") else inner) + " -->"
    GEN = {}
    GEN["unitsprog"] = gsub(r"`code/ch22/units\.py` §(\d+[a-z]*)", lambda m: "the program of dates and units<!-- code: code/ch22/units.py §" + m.group(1) + " -->")
    GEN["units"] = gsub(r"\s*\[units\.py ([^\]]*)\]", lambda m: "<!-- code: code/ch22/units.py " + m.group(1).replace("ch22_modern_values.py", "code/ch22/ch22_modern_values.py") + " -->")
    GEN["modern"] = gsub(r"\s*\[ch22_modern_values\.py\]", "<!-- code: code/ch22/ch22_modern_values.py -->")
    GEN["scriptprog"] = gsub(r"\b([Tt])he script `code/ch22/(ep22\d_\w+\.py)`", lambda m: m.group(1) + "he program of this section<!-- code: code/ch22/" + m.group(2) + " -->")
    GEN["progbare"] = gsub(r"`code/ch22/(ep22\d_\w+\.py)`", lambda m: "the program of this section<!-- code: code/ch22/" + m.group(1) + " -->")
    GEN["scripts"] = usub(r"\bscripts\b", "programs")
    GEN["script"] = usub(r"\bscript\b", "program")
    GEN["episodes"] = usub(r"\bepisodes\b", "sections")
    GEN["Episodes"] = usub(r"\bEpisodes\b", "Sections")
    GEN["episode"] = usub(r"\bepisode\b", "section")
    GEN["Episode"] = usub(r"\bEpisode\b", "Section")
    # ledger ids at the end of a note become a comment
    GEN["ledger"] = gsub(r"\s*((?:`22:L-[A-Z]+22-\d+`)(?:(?:,|\s+and|\s+to)\s*`22:L-[A-Z]+22-\d+`)*)\.?[ \t]*(?=\n|$)", lambda m: "<!-- ledger: " + m.group(1).replace("`", "") + " -->")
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


parts_joined = re.sub(r"\*\*\((22\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\((22\.\d+[a-z]?)\)\*\*", text_body)) - len(re.findall(r"\*\*\((22\.\d+[a-z]?)\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)"
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^220-n], then sections [^22k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {} if NOEDITS else dict(RENUM)
if not NOEDITS:
    for k in KEYS:
        src = (ROOT / "ch22" / f"ep22{k}.md").read_text(encoding="utf-8")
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
