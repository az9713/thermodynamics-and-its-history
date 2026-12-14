"""Assemble ch19/chapter19.md from the chapter head (frame Part 1) and the 10 section drafts ch19/ep191.md to ep1910.md.
Usage (from ROOT): python -X utf8 code/ch19/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch18/assemble.py. Order: chapter head (the book-text Part 1 of ch19/CH19-FRAME.md up to the head sections
that move to the notation), sections 19.1 to 19.10, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section writers could not see
across sections, the items of the FIX AT ASSEMBLY lists, the figures) is an (old, new) pair in the edit blocks of section 1 of this file;
each asserts its count, so a draft that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter19.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter19.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter19.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter19.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch19" / "chapter19.md"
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

KEYS = [str(i) for i in range(1, 11)]
EP = {k: (ROOT / "ch19" / f"ep19{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch19" / "CH19-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 19. The theory goes back to the engine"):_frame.index("\n# Part 2.")]
ALL = ["0"] + KEYS
LOG = []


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
assert EP["0"].startswith("## Chapter 19. The theory goes back to the engine")
sub("0", "## Chapter 19. The theory goes back to the engine", "# Chapter 19. The theory goes back to the engine")


# ---------------------------------------------------------------- 1. the edits of stage W3
if not NOEDITS:
    def G(old, new, n=1):
        """Plain replacement in all sections with an asserted total count."""
        tot = 0
        for kk in ALL:
            c = EP[kk].count(old)
            if c:
                EP[kk] = EP[kk].replace(old, new)
                tot += c
        assert tot == n, (old[:70], tot, n)
        LOG.append("G")


    def note_new(k, nid, text):
        """Add a note definition [^nid] at the end of section k (the marker is put in the text by a sub)."""
        assert ("[^" + nid + "]:") not in EP[k], nid
        EP[k] = EP[k].rstrip("\n") + "\n\n[^" + nid + "]: " + text + "\n"
        LOG.append(k)


    def quote_translations():
        """Put the text of every '(translation by this book: ...)' in straight quotes, so that it is a quotation of this book's
        translation (the first-person words of a translated author are then not read as the voice of the chapter)."""
        total = 0
        for kk in ALL:
            s, out, i = EP[kk], [], 0
            pat = re.compile(r"\([tT]ranslation by this book: ")
            while True:
                m = pat.search(s, i)
                if not m:
                    out.append(s[i:])
                    break
                out.append(s[i:m.start()])
                start, depth, j = m.end(), 1, m.end()
                while j < len(s):
                    if s.startswith("$$", j):
                        j = s.index("$$", j + 2) + 2
                        continue
                    c = s[j]
                    if c == "$":
                        j = s.index("$", j + 1) + 1
                        continue
                    if c == "(":
                        depth += 1
                    elif c == ")":
                        depth -= 1
                        if depth == 0:
                            break
                    j += 1
                assert j < len(s), ("no closing parenthesis of a translation", kk, s[m.start():m.start() + 80])
                inner = s[start:j]
                if inner.startswith('"') and inner.count('"') == 2 and inner.endswith('"'):
                    out.append("(translation by this book: " + inner + ")")
                else:
                    assert "\n" not in inner, ("a translation runs over a line", kk, inner[:80])
                    out.append('(translation by this book: "' + inner.replace('"', "'") + '")')
                    total += 1
                i = j + 1
            EP[kk] = "".join(out)
        LOG.append("tr")
        return total


    # -------------------- block A: the word "episode" (a section of the chapter is cited as section 19.k), "script", "writer"
    usub(r"\b[Ee]pisodes (19\.\d+) (and|to) (19\.\d+)", r"sections \1 \2 \3")
    usub(r"(?<![\w§.])episode (19\.\d+)", r"section \1")
    usub(r"(?<![\w§.])Episode (19\.\d+)", r"Section \1")
    usub(r"\bscripts?\b", lambda m: "programs" if m.group(0).endswith("s") else "program")
    usub(r"\bwriters\b", "authors")
    usub(r"\bwriter\b", "author")
    # the head: the code references of the frame ([units.py §n]) become comments, as in chapter 18
    gsub(r"\[units\.py (§\d+)\]", r"<!-- code: code/ch19/units.py \1 -->", k="0")
    sub("0", "Ten episodes add one document group each:", "Ten sections add one document group each:")
    sub("0", "| No. | Result | Status | Episode |", "| No. | Result | Status | Section |")
    def ptq(k, start, end):
        """A paragraph that starts 'Translation by this book: START ... END' becomes '(translation by this book: "START ... END")'.
        START and END are the first and last words of the translated text (the commentary of this book after END stays outside)."""
        pre = "Translation by this book: " + start
        assert EP[k].count(pre) == 1, (k, start[:50], EP[k].count(pre))
        i = EP[k].index(pre)
        j = EP[k].index(end, i) + len(end)
        inner = EP[k][i + len("Translation by this book: "):j].replace('"', "'")
        EP[k] = EP[k][:i] + '(translation by this book: "' + inner + '")' + EP[k][j:]
        LOG.append(k)


    FOREIGN = re.compile(r"\b(?:le|la|les|des|du|de|et|que|pour|dans|est|pendant|mon|sur|une|qui|nous|je|elle|avec|ses|son|aux|der|die|das|und|nicht|von|zu|mit|ein|eine|ist|den|dem|hat|sich|auf|wird|dass|daß|ich|welche|werden|dieser|diese|nur|bei|oder|wenn|aber)\b")


    def label_translations():
        """A foreign quotation (the test of xref_check.py) whose translation stands in a parenthesis with no label right after it
        gets the label: (X) becomes (translation by this book: "X"). Returns the number of labels added."""
        total = 0
        for kk in ALL:
            lines = EP[kk].split("\n")
            for li, line in enumerate(lines):
                if line.lstrip().startswith(("<figure", "<img", "<figcaption")):
                    continue
                pos = 0
                while True:
                    done = False
                    for m in re.finditer(r'"[^"\n]*"', line):
                        if m.start() < pos:
                            continue
                        q = m.group(0)
                        if len(q) >= 25 and len(set(FOREIGN.findall(q))) >= 3 and "translation by this book" not in line[m.end():m.end() + 900]:
                            rest = line[m.end():]
                            mm = re.match(r"\s*\(", rest)
                            if not mm:
                                pos = m.end()
                                continue
                            s0 = m.end() + mm.end()
                            depth, j = 1, s0
                            while j < len(line):
                                if line.startswith("$$", j):
                                    j = line.index("$$", j + 2) + 2
                                    continue
                                c = line[j]
                                if c == "$":
                                    j = line.index("$", j + 1) + 1
                                    continue
                                if c == "(":
                                    depth += 1
                                elif c == ")":
                                    depth -= 1
                                    if depth == 0:
                                        break
                                j += 1
                            assert j < len(line), (kk, q[:50])
                            inner = line[s0:j]
                            if inner.startswith("translation") or inner.startswith("Translation"):
                                pos = m.end()
                                continue
                            line = line[:s0] + 'translation by this book: "' + inner.replace('"', "'") + '"' + line[j:]
                            total += 1
                            pos = m.end()
                            done = True
                            break
                    if not done:
                        break
                lines[li] = line
            EP[kk] = "\n".join(lines)
        LOG.append("label")
        return total


    # -------------------- block B: translations that stand as paragraphs (first-person text of Clausius and Hirn)
    ptq("5", "The preceding equations, which represent", "is really in accordance with nature.")
    ptq("6", "The influence that the difference between", "must take its place.")
    ptq("6", "\"On the behaviour of steam", "wrong in principle.")
    ptq("6", "In the same way one can also deduct", "given in (XIV).")
    ptq("7", "Report read by Mr. Clausius", "Experimental researches on the mechanical equivalent of heat.")
    ptq("7", "After this, therefore, I think", "intended more particularly to compete.")
    ptq("7", "With the help of the figures given by the author", "beside those of the author.")
    ptq("7", "The whole of these results seems", "back to its first state.")
    ptq("7", "... have supplied many results", "than for any other observer.")
    ptq("7", "When, in discussing my way", "one of its most able defenders.")
    ptq("7", "The method of calculation applied", "supposes them *partially* true both")
    ptq("7", "It is Messrs. Clausius and Rankine who first", "p. 137).")
    ptq("7", "In comparing the work produced with the heat spent", "that has disappeared.")
    ptq("7", "What proves that this way of seeing", "without consumption of heat.")
    # -------------------- block C: working words, and foreign quotations that have no translation
    usub(r"\bepisodes\b", "sections")
    usub(r"\bEpisodes\b", "Sections")
    usub(r"\bepisode\b", "section")
    usub(r"\bre-read\b", "read")
    sub("4", 'On a donc :"', 'On a donc :" (translation by this book follows the equation)')
    sub("4", 'il se condense $1-0{,}85165=0^{\\text{k}},14835$."',
        'il se condense $1-0{,}85165=0^{\\text{k}},14835$." (translation by this book: which teaches us that the mass of steam diminishes during the expansion, and that in the particular case $1-0.85165=0.14835$ kilogram condenses)')
    sub("5", '; p. 442, IMG; the footnote names "Théorie des Machines à Vapeur, par le Comte F. M. G. de Pambour. Paris 1844"). The book reads these three places',
        '). The remark is on p. 442 (IMG), and its footnote names "Théorie des Machines à Vapeur, par le Comte F. M. G. de Pambour. Paris 1844" (translation by this book: "Theory of steam engines, by Count F. M. G. de Pambour. Paris 1844"). The book reads these three places')
    sub("7", 'calculate again "d\'après les principes exacts de la théorie mécanique de la chaleur" is a request',
        'calculate again "d\'après les principes exacts de la théorie mécanique de la chaleur" (translation by this book: "according to the exact principles of the mechanical theory of heat") is a request')
    sub("7", '"le travail que produit l\'expansion de la vapeur d\'eau".',
        '"le travail que produit l\'expansion de la vapeur d\'eau" (translation by this book: "the work that the expansion of the steam of water produces").')
    sub("7", 'the last phrase of the commission, "les principes exacts de la théorie mécanique de la chaleur".',
        'the last phrase of the commission, "les principes exacts de la théorie mécanique de la chaleur" (translation by this book: "the exact principles of the mechanical theory of heat").')
    sub("8", 'calculate again "d\'après les principes exacts de la théorie mécanique de la chaleur".',
        'calculate again "d\'après les principes exacts de la théorie mécanique de la chaleur" (translation by this book: "according to the exact principles of the mechanical theory of heat").')
    sub("4", '"voyez le bulletin 133 de la Société industrielle de Mulhouse, p. 137".',
        '"voyez le bulletin 133 de la Société industrielle de Mulhouse, p. 137" (translation by this book: "see bulletin 133 of the Industrial Society of Mulhouse, p. 137").')
    sub("5", 'Paris 1844" and "Diese Ann. Bd. LXXIX, S. 368"',
        'Paris 1844" (translation by this book: "Theory of steam engines, by Count F. M. G. de Pambour. Paris 1844") and "Diese Ann. Bd. LXXIX, S. 368"')
    sub("7", '"Il admet que le travail seul fourni par l\'expansion coûte du calorique",',
        '"Il admet que le travail seul fourni par l\'expansion coûte du calorique" (translation by this book: "He admits that only the work supplied by the expansion costs heat"),')
    # -------------------- block D: working phrases, decision numbers, note types
    sub("3", "and does not need to be read again; the section cites them.", "and is not read here; the section cites them.")
    sub("7", "The first two were read in earlier sections of this chapter and are not read again here.", "The first two are read in earlier sections of this chapter and are only cited here.")
    sub("10", "Section 19.4 read pp. 44 to 47 of the book of 1865 on the page images and does not need to be read again here.", "Section 19.4 reads pp. 44 to 47 of the book of 1865 on the page images, and this section cites them.")
    sub("8", "is Type D, read in section 19.6 and not read again here.", "is Type D, read in section 19.6 and cited here.")
    sub("9", "is that of chapter 18 and was not read again.", "is that of chapter 18 and is cited from it.")
    sub("2", "(*Proc. R. S.* 21, p. ii; the page image was read in an earlier reading that this section does not repeat).", "(*Proc. R. S.* 21, p. ii, IMG).")
    sub("2", "p. ii; its page image was read in an earlier reading that this section does not repeat.", "p. ii (IMG).")
    sub("8", "The page that records the election", "The page that gives the election")
    sub("8", "is decision D2 and stays open.", "is not decided and stays open.")
    sub("8", "with the limit of decision D20: the day of the discussion", "with this limit: the day of the discussion")
    sub("10", "a pencil mark of an earlier reader is on that page", "a pencil mark of a reader of that copy is on that page")
    sub("4", "The sources of this book give a letter of Hirn", "A secondary source of this book names a letter of Hirn")
    sub("8", "this book gives no verdict (D9).", "this book gives no verdict.")
    sub("8", "the day is by position only (D20) |", "the day is by position only |")
    sub("8", "| no verdict (D9) |", "| no verdict |")
    sub("1", "(2.13, 2.13, 2.32, 2.30 and 2.41)", "(the ratios are 2.13, 2.13, 2.32, 2.30 and 2.41)")
    rnote("0", "190-4", 'The words "entropy" and "kelvin" are not used for the prints of 1853 to 1859, and "Rankine cycle" is not used as a word of the period: no page read prints it, and the machine text of the paper of Clausius has no hit for "Entropie". Type D for the prints read. Not a claim about the past for the use of these words by this book.')
    note_add("0", "190-2", "Type R for the dates of the lives, from secondary sources; type D for the statement that no letter was found in the prints read.")
    note_add("0", "190-3", "Not a claim about the past.")
    note_add("4", "194-5", "Type D for the printed data; the recomputations are by this book and are not a claim about the past.")
    note_add("4", "194-7", "Type D, IMG.")
    note_add("5", "195-3", "Type D, IMG.")
    note_add("5", "195-5", "Not a claim about the past.")
    note_add("5", "195-6", "Not a claim about the past.")
    note_add("5", "195-8", "Type D for the pages read; the search of the machine text is not a claim about the past.")
    note_add("6", "196-2", "Type D, IMG, for the print's statement.")
    note_add("6", "196-3", "Type D, IMG.")
    note_add("6", "196-4", "Type D, IMG, for the pages named.")
    note_add("6", "196-5", "Type D, IMG, for rows 40 to 56; the other rows are a typed copy, and the tests are not a claim about the past.")
    note_add("6", "196-6", "Type D, IMG.")
    note_add("6", "196-7", "Type D, IMG.")
    note_add("6", "196-8", "Type H for the months and pages of the English print, from secondary sources.")
    # -------------------- block E: joins, the scope of the statements on the pages of Pambour
    sub("1", "The chapter starts at an equation of the work of steam in a cylinder, because Rankine writes of his own equation",
        'Chapter 18 ended on p. 385 of the paper of 1865, where Clausius says that the applications of his equations were discussed at length "in der Abhandlung über die Dampfmaschinen" (translation by this book: "in the paper on the steam engines"). '
        "This chapter goes back to the engine and to that paper, which sections 19.5 and 19.6 read. "
        "The chapter starts at an equation of the work of steam in a cylinder, because Rankine writes of his own equation")
    _hf = ("**(19.316) Hand-forward.** [historical claim] The next section, 19.7, reads the report that Clausius signed on Sunday 22 March 1857, "
           "$367$ days after his letter of Thursday 20 March 1856. <!-- code: code/ch19/ep196_pambour_numbers.py §1 -->")
    sub("6", _hf + "\n\n### Consequence", "### Consequence")
    sub("6", "is a statement of the print and is not tested here, because no page of Pambour was read.",
        "is a statement of the print and is not tested here, because the section reads no page of Pambour's own book.\n\n" + _hf)
    sub("6", "is not tested here: no page of Pambour was read for this section.",
        "is not tested here: the section reads no page of Pambour's own book (the constants of his books of 1839 and 1848 are in (19.11)).")
    sub("6", "because no page of Pambour was read; such a comparison would also need the units of those editions.",
        "because the section reads no page of Pambour's own book. The constants of the two editions are in (19.11), in pounds on the square foot, and a comparison with the constants of Clausius, in kilograms on the square metre, would need a conversion of units that the book does not make.")
    sub("6", "and no page of Pambour read |", "and no page of Pambour's own book read for this section |")
    # -------------------- block F: the 12 figures of ch19/img (captions after img/MANIFEST.md; the width over the height sets the flex value)
    ASPECT = {
        "clausius-portrait-psm-1888.jpg": 0.72, "clausius-portrait-schafgans-commons.jpg": 0.652,
        "hirn-portrait-c1880-rijksmuseum.jpg": 0.698, "hirn-recherches-1858-p138-commission-report.jpg": 0.646,
        "hirn-recherches-1858-titlepage.jpg": 0.635, "institution-engineers-scotland-1858-p115-discussion.jpg": 0.621,
        "patent-abridgment-1873-p182-no1416-napier-rankine.jpg": 0.628, "rankine-manual-1859-p362-fig105-stirling.jpg": 0.65,
        "rankine-manual-1859-p370-fig107-napier-rankine-heater.jpg": 0.65, "rankine-portrait-1881-frontispiece.jpg": 0.618,
        "thomson-patents-list-1910-p1275-no2547.jpg": 0.606, "thomson-portrait-1852-thomson1910-leaf267.jpg": 0.614,
    }
    FIGS_PLACED = []
    FIG_IDS = []

    def fig(k, anchor, fid, items, caption):
        """Put a figure block before the heading line `anchor` of section k. items = [(file, alt text)]."""
        FIG_IDS.append(fid)
        n = len(FIG_IDS)
        imgs = "".join('<img src="img/%s" alt="%s" style="flex:%s">' % (f, alt, ASPECT[f]) for f, alt in items)
        block = '<figure id="%s" class="fig gallery">\n%s\n<figcaption><strong>Fig. 19.%d.</strong> %s</figcaption>\n</figure>\n\n' % (fid, imgs, n, caption)
        old = "\n" + anchor + "\n"
        assert EP[k].count(old) == 1, (k, anchor)
        EP[k] = EP[k].replace(old, "\n" + block + anchor + "\n")
        FIGS_PLACED.extend(f for f, _ in items)
        LOG.append(k)

    fig("1", "### Work", "img-rankine", [
        ("rankine-portrait-1881-frontispiece.jpg", "Engraved portrait of a man with a beard and a high collar, with a handwritten signature below it and the name of the publisher"),
    ], "William John Macquorn Rankine. The engraved frontispiece of his <em>Miscellaneous Scientific Papers</em> (London, Charles Griffin and Company, 1881; edited by W. J. Millar), from the copy on archive.org (item <code>miscellaneoussci00rank</code>, leaf 10); the engraver is H. Adlard; public domain by age (Rankine died in 1872). The frontispiece is signed \"W. J. Macquorn Rankine\" and \"Charles Griffin &amp; Company, London\". The date of the portrait is not printed, so the book does not know at what age it shows him.")
    fig("2", "#### 2. Patent No. 1416 of 1853", "img-patent-1416", [
        ("patent-abridgment-1873-p182-no1416-napier-rankine.jpg", "Printed page of patent abridgments with the entry of a patent of 1853 for developing mechanical power by the action of heat on air"),
    ], "Page 182 of the volume of abridgments of 1873 (archive.org item <code>patentsforinven92offigoog</code>, leaf 240): the entry of the patent No. 1416 of Thursday 9 June 1853, \"Developing mechanical power by the action of heat on air\", with Napier and Rankine as patentees. It is an abridgment printed in 1873 of the record of 1853 and it is not the specification; no drawing is on the page. Public domain by age; the scan is a Google scan, and Google's usage note on it is a request and not a licence.")
    fig("2", "#### 4. Patent No. 2547 of 1854", "img-patent-2547", [
        ("thomson-patents-list-1910-p1275-no2547.jpg", "Printed page of a list of patents with an entry of 1854 that names three patentees"),
        ("thomson-portrait-1852-thomson1910-leaf267.jpg", "Half-length photograph of a man in a dark coat with a high collar, with a handwritten signature below the picture"),
    ], "(1) Page 1275 of S. P. Thompson, <em>Life of William Thomson</em> (London, 1910), volume 2, Appendix C, from archive.org (item <code>lifeofwillthom02thomrich</code>, leaf 727): the entry \"1854. 2547. Thomson (W.), Rankine (W. J. M'Q.), and Thomson (J.)\". It is a printed list and it is not the specification; the page gives the third patentee as \"Thomson (J.)\" and prints no first name. (2) William Thomson, in the photograph that is dated \"[1852]\" in brackets and printed by Emery Walker in the same book, volume 1 (item <code>lifeofwillthom01thomrich</code>, leaf 267); the photographer is not named and the date in brackets is not certain. It is the photograph of the first portrait of Fig. 18.1, from a different scan. Public domain by age (Thomson died in 1907, Thompson in 1916).")
    fig("2", "#### 6. What the patent of 1853 is not, and the thanks of the *Manual*", "img-manual-pages", [
        ("rankine-manual-1859-p362-fig105-stirling.jpg", "Printed page of a textbook with a figure of an air engine and the number of an article"),
        ("rankine-manual-1859-p370-fig107-napier-rankine-heater.jpg", "Printed page of a textbook with a figure of a heating apparatus"),
    ], "Two pages of Rankine's <em>Manual of the Steam Engine and other Prime Movers</em> (London and Glasgow, 1859), from the copy on archive.org (item <code>amanualsteameng03rankgoog</code>); the engraver of the figures is not read; public domain by age (Rankine died in 1872); the scan is a Google scan, and Google's usage note on it is a request and not a licence. (1) P. 362, with fig. 105, Stirling's air engine, and the article 275 printed on the image; the figure is on leaf 397 and not on leaf 398. (2) P. 370, with fig. 107, the heating apparatus proposed by James R. Napier and Rankine, as the text prints it. The first page is shown because an air engine works by heated air and is not the steam engine of section 19.1.")
    fig("4", "### Work", "img-hirn", [
        ("hirn-portrait-c1880-rijksmuseum.jpg", "Brown albumen photograph of a bearded man in a dark coat, with a printed caption below"),
    ], "Gustave-Adolphe Hirn. An albumen print of 139 by 101 millimetres by Anton Meyer, Colmar, about 1878 to about 1883 (the dates of the catalogue), in the Rijksmuseum, Amsterdam (object RP-F-2001-7-1461-11). The Public Domain Mark 1.0 is read on the object page. The file has a low resolution, and the identity is from the printed caption \"HIRN, GUSTAVE-ADOLPHE\". The portrait shows Hirn 13 to 25 years after the books of this section.")
    fig("5", "### Work", "img-clausius", [
        ("clausius-portrait-schafgans-commons.jpg", "Photograph of a bearded man in a dark coat, with a printed facsimile signature below it"),
        ("clausius-portrait-psm-1888.jpg", "Engraved oval portrait of a bearded man in a dark coat"),
    ], "Rudolf Clausius in two portraits. (1) A photograph by Theodor Schafgans, Bonn (the Commons category dates his photographs from 1859 to 1907), printed with the facsimile signature \"R. Clausius\" in a heliogravure by Meisenbach, Riffarth and Company, 1896; the photograph is dated only as before 1889; public domain (the Commons tag, and Clausius died in 1888). A second copy of the same plate, in the Science History Institute, was not kept. (2) An engraved oval portrait printed in <em>Popular Science Monthly</em> volume 35, between 1888 and 1889 (Commons); the engraver is unknown; public domain (the Commons tag, and publication before 1929); its likeness is from the print and not from a dated source. Neither portrait is dated to 1856: the engraving was printed 32 to 33 years after the paper of this section, and the photograph is dated only as before 1889.")
    fig("7", "### Work", "img-hirn-1858-title", [
        ("hirn-recherches-1858-titlepage.jpg", "Printed title page of a book in French"),
    ], "Leaf 18 of the copy on archive.org (item <code>recherchessurlq00hirngoog</code>): the title page of G.-A. Hirn, <em>Recherches sur l'équivalent mécanique de la chaleur</em> (1858), the book that holds the report of Clausius. The archive record calls this leaf a half-title; the image shows the title. Public domain by age (Hirn died in 1890); the scan is a Google scan, and Google's usage note on it is a request and not a licence.")
    fig("7", "#### 6. The proposal of p. 138", "img-hirn-1858-p138", [
        ("hirn-recherches-1858-p138-commission-report.jpg", "Printed page in French that ends a report with a signature and a date, and begins the decision of a commission"),
    ], "P. 138 of the same book (leaf 149): the end of the report, with the line \"Signé: R. CLAUSIUS, Zurich, le 22 mars 1857\" (translation by this book: \"Signed: R. Clausius, Zurich, 22 March 1857\"), and the decision of the commission of 10 July 1857. Parts of the scan are faint. The signatures are of 1857 and the book is of 1858.")
    fig("8", "#### 4. The discussion printed under the Seventh Meeting", "img-institution-p115", [
        ("institution-engineers-scotland-1858-p115-discussion.jpg", "Printed page of the proceedings of a society with the end of a discussion of a paper"),
    ], "P. 115 of volume 1 of the <em>Transactions of the Institution of Engineers in Scotland</em> (Glasgow, W. Mackenzie, 1858), from archive.org (item <code>transactionsins25scotgoog</code>, leaf 132): the head of the discussion on the papers of Mr Lawrie and Mr Morton, and the minute, in the third person, of what the President says on the share of credit that is due to Clausius. The page does not name the President; section 19.8 reads him as Rankine from two other pages. The date of the meeting, Wednesday 31 March 1858, is not printed on this page and is known by its place in the volume. Public domain by age; the scan is a Google scan, and Google's usage note on it is a request and not a licence.")
    assert sorted(FIGS_PLACED) == sorted(ASPECT), "every image of ch19/img is placed once"
    # -------------------- block H: the head (names, the two engines of Old Ford, the attribution of 16000 and 15200, the numbers used)
    sub("0", "Joseph Wicksteed (the Old Ford trial;", "Thomas Wicksteed (the Old Ford trials;")
    sub("0", "the numbers that Rankine puts beside Pambour's (1853); the Old Ford trial.",
        "the numbers that Rankine puts beside Pambour's (1853); the two engines of Old Ford (a single-acting engine of Watt in Pambour's book of 1848, and the Cornish engine of Rankine's table of p. 200).")
    sub("0", "Wednesday 25 April 1855 (Hirn's memoir, read at Mulhouse)", "Wednesday 25 April 1855 (Hirn's memoir, read at Mulhouse; the day is from a secondary source)")
    sub("0", "14990 and 14450 kgm against 16000 and 15200.",
        "14990 and 14450 kgm, with the volume from Clausius's own equations, against 16000 and 15200 kgm, with the volume of Pambour's law, both given by Clausius.")
    for _row, _a, _b in [("(19.1) to (19.14)", "(19.1) to (19.14)", "(19.1) to (19.15)"), ("(19.61) to (19.68)", "(19.61) to (19.68)", "(19.61) to (19.69)"),
                         ("(19.121)", "(19.121) to (19.138)", "(19.121) to (19.154)"), ("(19.181)", "(19.181) to (19.196)", "(19.181) to (19.204)"),
                         ("(19.241)", "(19.241) to (19.262)", "(19.241) to (19.268)"), ("(19.301)", "(19.301) to (19.316)", "(19.301) to (19.330)"),
                         ("(19.361)", "(19.361) to (19.370)", "(19.361) to (19.385)"), ("(19.421)", "(19.421) to (19.428)", "(19.421) to (19.433)"),
                         ("(19.481)", "(19.481) to (19.494)", "(19.481) to (19.512)"), ("(19.541)", "(19.541) to (19.554)", "(19.541) to (19.560)")]:
        sub("0", "| " + _a + " |", "| " + _b + " |", n=2)      # the second place is the table of N5 in the head, which the hand-written N5 replaces
    # -------------------- block I: the hand-forward to chapter 20 (the paper of Clausius of 1857 on the motion that is heat)
    sub("0", "It hands on to chapter 20: Hirn's 432, the absolute zero −274 °C of the *Manual*, and the gas.[^190-4]",
        "It hands on to chapter 20 what the engines leave open: the laws of the gas (Mariotte, Gay-Lussac, T = 273 + t, the zero −274 °C of the *Manual*) stand in these prints as stated premises, and no print read in this chapter derives them from the motion of particles. "
        "Chapter 20 reads the paper of Clausius of 1857 on the kind of motion that heat is.[^190-4]")
    sub("10", "and it hands on to chapter 20.", "and it hands on the gas to chapter 20.")
    sub("10", "Its pages do not state the objection's content. Chapter 20 reads it.", "Its pages do not state the objection's content, and this chapter does not read the objection itself.")
    span("10", "**(19.554) The hand-forward.**", "chapter 20 may use that sentence.",
         "**(19.554) The hand-forward.** [historical claim] Chapter 20 receives from this section the gas as the prints of the chapter take it, and the numbers that stand beside it: the number $432$ of Hirn against the $424$ of Joule and the $423{\\cdot}55$ of the *Manual*, with the dispute of 1862 to 1865 over Hirn's number, which this section does not read; Table IV of the *Manual* and the zero $-274^\\circ$ Centigrade of art. 201 (section 19.9, (19.487), (19.488)); and the closed cycle of art. 265 for a gas. "
         "This section did not read art. 272 of the *Manual*. It did not read the law of volume of Pambour for steam, which the Sketch of the *Manual* calls \"conducive to the progress of that science\" (19.500) and of which the book of 1862 calls one proposition false (19.551). "
         "The span from the preface of the *Manual* to the reading of Clausius at Zurich is $2041$ days (19.552). The *Manual* also names Helmholtz and Waterston on p. xxxi of its Sketch as having \"aided that progress\", and gives them no further page on the pages read.")
    sub("10", "Chapter 20 takes the gas. It may begin from the number $432$ against the $424$ of Joule, or from the zero of the *Manual*, $-274^\\circ$ Centigrade, which is $-461{\\cdot}2^\\circ$ Fahrenheit (section 19.9, (19.487)).",
        "The prints of this chapter take the laws of the gas (Mariotte, Gay-Lussac, $T=273+t$, the zero $-274^\\circ$ Centigrade of the *Manual*, which is $-461{\\cdot}2^\\circ$ Fahrenheit, section 19.9, (19.487)) as stated premises, and this chapter reads no derivation of them from a motion of particles. "
        "Chapter 20 takes the gas: it reads the paper of Clausius of 1857 on the kind of motion that heat is.")
    sub("1", "and at a number of his, 6,277,560, that is a calculation and not a test.",
        "and at the number that Rankine sets beside his result, 6,277,560, which is Pambour's calculation for a Cornish double-acting engine and not a test.")
    sub("0", "Regnault, du Tremblay, Helmholtz", "Regnault, du Trembley (the preface of the *Manual* prints \"DU TREMBLEY\"), Helmholtz")
    sub("1", "The prints do not say whether the waterworks had one engine or two. The names of the systems differ:",
        "The two prints describe two engines: a single-acting engine of Watt with a cylinder of 60 inches in the print of 1848, and a Cornish engine built by Harvey and West in the print of 1851. The prints do not say how many engines the waterworks had in all. The names of the systems differ:")
    sub("4", "are not read on a page here (type H for the place of these numbers).",
        "are not read on a page of this section; section 19.10 reads p. 56 of the book of 1865 on the page image (type D).")
    sub("4", "The place of the numbers $424$ and $432$ in the book of 1865 is from secondary sources of this book (type H); the section does not read it.",
        "The place of the numbers $424$ and $432$ in the book of 1865 is p. 56, which section 19.10 reads on the page image (type D); this section does not read that page.")
    # -------------------- block G: one name and one form for the patentee of the patent No. 2547
    gsub(r'"J\. Thomson"', '"Thomson (J.)"', n=9)
    gsub(r"William Thomson and J\. Thomson \(the patent of 1854\)", "William Thomson and Thomson (J.) (the patent of 1854)", n=1)
    sub("2", 'Chapter 18 writes "James Thomson" for the third name; this section does not change that chapter and gives the evidence as it stands.',
        'Chapter 18 writes "Thomson (J.)", as the print does, and lists the identity with James Thomson as not found; this section gives the evidence for each reading as it stands.')
    # EDITS-END
    # ---- last block: the translations of the first-person authors go in straight quotes (run after the other edits)
    _n_tr = quote_translations()
    # a translation that stands in the paragraph after its quotation moves up to the line of the quotation (the check reads the same line)
    for _k in ALL:
        EP[_k] = re.sub(r'"\n\n(\(translation by this book: )', r'" \1', EP[_k])
    _n_label = label_translations()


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
T_NOT, T_CON, T_UNC, T_NUM = ("Notation of the chapter", "Values that conflict", "Uncertainty: the method for each measured finding", "Numbering of the chapter")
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


parts_joined = re.sub(r"\*\*\((19\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(19\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(19\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)"
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^190-n], then sections [^19k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {}
if not NOEDITS:
    for k in KEYS:
        src = (ROOT / "ch19" / f"ep19{k}.md").read_text(encoding="utf-8")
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
