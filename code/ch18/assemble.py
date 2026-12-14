"""Assemble ch18/chapter18.md from the chapter head (frame Part 1) and the 10 section drafts ch18/ep181.md to ep1810.md.
Usage (from ROOT): python -X utf8 code/ch18/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch16/assemble.py. Order: chapter head (the book-text Part 1 of ch18/CH18-FRAME.md up to the head sections
that move to the notation), sections 18.1 to 18.10, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section writers could not see
across sections, the items of the FIX AT ASSEMBLY lists, the figures) is an (old, new) pair in the blocks of section 1 of this file; each asserts
its count, so a draft that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter18.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter18.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter18.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter18.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch18" / "chapter18.md"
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
EP = {k: (ROOT / "ch18" / f"ep18{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch18" / "CH18-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 18. Absolute temperature, dissipation and entropy"):_frame.index("\n# Part 2.")]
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
assert EP["0"].startswith("## Chapter 18. Absolute temperature, dissipation and entropy")
sub("0", "## Chapter 18. Absolute temperature, dissipation and entropy", "# Chapter 18. Absolute temperature, dissipation and entropy")

# ---------------------------------------------------------------- 1. the edits of stage W3
if not NOEDITS:
    # -------------------- block edits_d0: quotes that a displayed equation or a line break leaves odd (run first: the later blocks count quotes)
    # ---- block D0: quotations that run over a displayed equation or over a line (one quotation mark pair for each line)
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


    G("ordinarily assumed, we should have\n", "ordinarily assumed, we should have\"\n")
    G("\nwhere J is the mechanical equivalent of the thermal unit;", "\n\"where J is the mechanical equivalent of the thermal unit;")
    G("$\\psi'\\tau=1$, and\n", "$\\psi'\\tau=1$, and\"\n")
    G("\n$\\mathfrak{k}$ being the real specific heat of the body\"", "\n\"$\\mathfrak{k}$ being the real specific heat of the body\"")
    G("either in heat or mechanical work.\n> LAW II.", "either in heat or mechanical work.\"\n> \"LAW II.")
    G("The corresponding expression of the First Law is\n", "The corresponding expression of the First Law is\"\n")
    G("\nwhere $W$ denotes the aggregate amount of work spent", "\n\"where $W$ denotes the aggregate amount of work spent")
    G("Erhaltung der Kraft\"; von R. Clausius.\"", "Erhaltung der Kraft“; von R. Clausius.\"")

    # -------------------- block edits: section words, program words and the first notes (blocks A, B, C)
    # ---- block A: the word "episode" (a section of the chapter is cited as section 18.k)
    usub(r"\b[Ee]pisodes (18\.\d+) (and|to) (18\.\d+)", r"sections \1 \2 \3")
    usub(r"(?<![\w§.])episode (18\.\d+)", r"§\1")
    usub(r"(?<![\w§.])Episode (18\.\d+)", r"Section \1")
    usub(r"\bthis episode\b", "this section")
    usub(r"\bThis episode\b", "This section")
    usub(r"\b([Tt])he episode\b", r"\1he section")
    usub(r"\b([Nn])ext episode\b", r"\1ext section")
    usub(r"\bthat episode\b", "that section")
    usub(r"\blater episodes\b", "later sections")
    usub(r"\b([Tt])he whole episode\b", r"\1he whole section")
    usub(r"\bEach episode\b", "Each section")

    # ---- block B: generic working words (outside quotations)
    usub(r"\bscripts?\b", lambda m: "programs" if m.group(0).endswith("s") else "program")
    usub(r"\bwriters\b", "authors")
    usub(r"\bwriter\b", "author")
    usub(r"\bstep (\d)\b", r"item \1")
    usub(r"\bStep (\d)\b", r"Item \1")


    def wrap_translations():
        """A translation of a foreign quotation stands in straight quotation marks: (translation by this book: "...")."""
        key = "(translation by this book: "
        n = 0
        for kk in ALL:
            s = EP[kk]
            out, i = [], 0
            while True:
                j = s.find(key, i)
                if j < 0:
                    out.append(s[i:])
                    break
                a = j + len(key)
                depth, p = 1, a
                while p < len(s) and depth:
                    depth += {"(": 1, ")": -1}.get(s[p], 0)
                    p += 1
                inner = s[a:p - 1]
                assert "\n" not in inner, (kk, inner[:80])
                if inner.startswith(('"', "“")):
                    out.append(s[i:p])
                else:
                    parts = inner.split('"')
                    inner2 = parts[0]
                    for q, seg in enumerate(parts[1:]):
                        inner2 += ("“" if q % 2 == 0 else "”") + seg
                    out.append(s[i:a] + '"' + inner2 + '")')
                    n += 1
                i = p
            EP[kk] = "".join(out)
        return n


    N_TR = wrap_translations()

    # ---- block C1: section 18.1 (items of the list: join with chapter 17, Part II constants, markers, notes)
    sub("1", "is the plan of the joint paper of 1853 (§18.4). Joule and Thomson began joint experiments in May 1852 (chapter 17); this section has only the one author.",
        "is the arrangement of the joint paper of 1853 (§18.4). Joule and Thomson began joint experiments in May 1852 (chapter 17); this section has only the one author.[^181-3]")
    sub("1", "The substitution is checked in `ep181_partV.py` §B <!--", "The substitution is checked symbolically <!--")
    sub("1", "Part II has $.238$)", "Part II, p. 359, has $.238$)")
    sub("1", "Part II has $H=26\\,224$ for this product)", "Part II, p. 359, has $H=26\\,224$ for this product)")
    sub("1", "$1390/300=4.63$ <!-- code: code/ch18/ep181_partV.py §E -->.\n", "$1390/300=4.63$ <!-- code: code/ch18/ep181_partV.py §E -->.[^181-4]\n")
    sub("1", "That is the assumption (17.31) of chapter 17, in the notation of the print.",
        "That is the assumption of chapter 17 (the additional assumption (17.31), which with (17.25) gives $\\partial U/\\partial v=0$), in the notation of the print.")
    rnote("1", "181-2", "The footnote of p. 482 and the table of $\\mu$: the table is Table I of Thomson, \"An Account of Carnot's Theory of the Motive Power of Heat\", *Trans. Roy. Soc. Edinburgh* 16, part V (1849), p. 560, as read in chapter 16 (231 rows, from $4.960$ to $3.134$). The value $\\mu(0)=4.967$ is chapter 16's own extension of the first two rows, and not a printed number. The inputs $K=.24$, $J=1390$, $E=1/273$ and $p_0v_0=2116.3\\times12.39$ are the book's test inputs: V-20 prints none of them. The values $K=.238$ and $H=26\\,224$ named in (18.9) are printed on p. 359 of Part II, read on the image in §18.4 ((18.185)). The footnote itself names \"Appendix II\" of the Account as the place of the values of $\\mu$ \"I have used formerly\"; that appendix was not read. Type D for the print of 1851 and the table of 1849; the computation of (18.9) is the book's. <!-- code: code/ch18/ep181_partV.py §E -->")
    rnote("1", "181-4", "The units: $J$ in foot-pounds per pound-degree centigrade; Joule's $772$ foot-pounds per degree Fahrenheit and the factor $1.8$ are from the table (15.303); $1390$ is the value of the joint paper of 1854. $1/E=272.85$ for $E=.003665$ (Regnault, chapters 13 and 14); the book uses $E=1/273$ in the test of (18.9) because the footnote's number is rounded to $0.1$ degree. Type D for the printed values; the conversions are the book's. <!-- code: code/ch18/ep181_partV.py §B to §D -->")
    # ---- block C2: section 18.2
    sub("2", "the book does not decide whether the two are one.", "the book does not decide whether the two are one.[^182-3]")
    rnote("2", "182-3", "The footnote on Mayer's hypothesis: *Phil. Mag.* p. 306 and *Proc. Roy. Soc. Edinburgh* 3, p. 141, both read on the image. Mayer is named by his hypothesis only. No letter or meeting of Thomson and Mayer is in the documents read, and the footnote is a citation of a hypothesis, not a report of contact. Type D. The numerical checks of (18.63) to (18.66a) use inputs that the print does not give (the temperatures $40°$ and $160°$, the zero $a$, the two parts at $0°$ and $100°$); these are the book's test inputs. <!-- code: code/ch18/ep182_dissipation.py §A to §G -->")
    note_add("2", "182-1", "Type D.")
    note_add("2", "182-2", "Not read on an image: the claims about the reprint stand on machine text.")
    sub("2", "They should be read on the image before the book is printed.", "They were not read on an image.")
    # ---- block C3: section 18.3
    rnote("3", "183-3", "Rankine, \"On the Mechanical Effect of Heat and of Chemical Forces. In a Letter to J. P. Joule\", *Phil. Mag.* ser. 4, vol. 5, pp. 6 to 9; read on the image: pp. 6, 7, 8 and 9. The head of the first page has the footnote \"Communicated, with the permission of the Author, by Mr. J. P. Joule.\" The number of the issue and its date are not on the pages read. The papers that Rankine received are not listed. The only one named on p. 6 is the one \"on the 'Œconomical production of Mechanical Effect from Chemical Forces'\"; the page does not say who wrote it or where it was printed. The footnote † of p. 6 cites a different paper, \"Experiments and Observations on the Mechanical Powers of Electro-magnetism, Steam, and Horses\", by Messrs. Scoresby and Joule, *Phil. Mag.* S. 3, vol. xxviii, p. 451, 1846, for a statement on the strengths of the current. The brewery at Salford, in which, according to the biography of Joule by Reynolds, the experiments of the plug were made in 1853, is by machine text only and is used in §18.4. Type D for the letter; type H for Reynolds. The rows of the Supplement that are in machine text, and the inputs of §18.3 that the print does not give, are marked in the program. <!-- code: code/ch18/ep183_supplement.py §A to §E -->")

    # -------------------- block edits_d: translations of the German and French quotations
    # ---- block D: translations of the foreign quotations (translation by this book)
    def tr(start, english, n=None, exact=False):
        """After each complete straight quotation that begins with `start` (exact: equals `start`), add
        (translation by this book: "english"). A quotation that already has the sentence after it is not changed.
        n = expected number of insertions."""
        pat = re.compile(r'("' + re.escape(start) + ('"' if exact else r'[^"\n]*"') + r')(?! \(translation by this book)')
        tot = 0
        for kk in ALL:
            EP[kk], c = pat.subn(lambda m: m.group(1) + ' (translation by this book: "' + english + '")', EP[kk])
            tot += c
        assert tot == (n if n is not None else tot) and tot >= 1, (start[:50], tot, n)
        LOG.append("tr")


    tr("über die bewegende Kraft der Wärme", "on the moving force of heat and the laws that can be derived from it for the theory of heat itself", 1)
    tr("die Wärme kann nicht von selbst aus einem kälteren", "heat cannot pass of itself from a colder to a warmer body", 2)
    tr("eine endliche oder unendliche Anzahl", "a finite or infinite number of simple cyclic processes", 1)
    tr("IV. Ueber einige Stellen der Schrift von Helmholtz", "IV. On some passages of the writing of Helmholtz 'on the conservation of force'; by R. Clausius", 1)
    tr("IV. Erwiederung auf die Bemerkungen", "IV. Reply to the remarks of Mr. Clausius", 1)
    tr("IV. Ueber die Anwendung des Satzes von der Aequivalenz", "IV. On the application of the theorem of the equivalence of transformations to internal work; by R. Clausius", 1)
    tr("Ueber eine veränderte Form des zweiten Hauptsatzes der mechanischen Wärmetheorie", "On a changed form of the second principal theorem of the mechanical theory of heat", exact=True)
    tr("durch die augenblicklich stattfindende Anordnung", "completely determined by the arrangement of the constituents of the body that exists at the moment", 1)
    tr("Damit diese Gleichung mit der Gleichung (I)", "For this equation to agree with equation (I), namely $\\oint dQ/T = 0$, the following equation must hold for every reversible cyclic process", 1)
    tr("man kann sich z. B. die Disgregation", "one can, for example, think of the disgregation of the body as such a quantity", 1)
    tr("so oft die Gröfsen $T$ und $X$", "as often as the quantities $T$ and $X$ again reach the same values as at the beginning", 1)
    tr("ebenfalls das vollständige Differential", "likewise the complete differential of a function of $T$ and $X$", 1)
    tr("nur etwa halb so grofs", "only about half as great as that of liquid water", 1)
    tr("die negative Verwandlung nicht von selbst", "the negative transformation cannot take place of itself ..., whereas the positive transformation can very well go on without a negative one", 1)
    tr("durch diese Operation nur bestätigt wird", "is only confirmed by this operation", 1)
    tr("es kann nie Wärme aus einem kälteren", "heat can never pass from a colder to a warmer body unless at the same time another change connected with it occurs", 2)
    tr("bleibende Veränderung, welche als ein Aequivalent", "a lasting change, which is to be regarded as an equivalent", 1)
    tr("I. Ueber verschiedene für die Anwendung bequeme Formen", "I. On various forms of the main equations of the mechanical theory of heat, convenient for application; by R. Clausius", 1)
    tr("Wenn Kraft und Gegenkraft verschieden sind", "If force and counterforce are different, the way in which the change proceeds is a non-reversible one.", 1)
    tr("Hiernach kann man sagen, die Disgregation sey", "According to this one can say that the disgregation is the transformation value of the arrangement of the constituents of the body that exists at the moment", 1)
    tr("der *Verwandlungsinhalt* oder die *Entropie*", "the *transformation content* or the *entropy*", 1)
    tr("Vorläufig will ich mich darauf beschränken", "For the present I will limit myself to stating as a result that, if one imagines the same quantity, which I have called the *entropy* of a single body, formed consistently, with regard to all circumstances, for the whole universe, and if one uses at the same time the other concept, simpler in its meaning, of *energy*, the fundamental laws of the universe that correspond to the two main theorems of the mechanical theory of heat can be stated in the following simple form. 1) *The energy of the world is constant.* 2) *The entropy of the world strives toward a maximum.*", 1)
    tr("Journ. de l'école polyt. T. 19", "Journ. de l'école polyt. vol. 19 and this Ann. vol. 59, p. 374.", 3)
    tr("Ueber eine veränderte Form des zweiten Hauptsatzes der mechanischen Wärmetheorie. Diese Ann.", "On a changed form of the second principal theorem of the mechanical theory of heat. This Ann. vol. XCIII p. 481", 1)
    tr("(wie in der Gleichung (4), wo nicht", "(as in equation (4), where not a quantity of heat taken up by the body but one given off by it was counted positive)", 1)

    # -------------------- block edits_e: translations of two lines of reading
    # ---- block E: more translations
    tr("(Vorgetragen in der naturf. Gesellsch. zu Zürich den 24. April 1865.)", "(Presented to the Society of Natural Science at Zürich on 24 April 1865.)", 1)
    tr("(Vorgetragen in der Züricher naturforschenden Gesellschaft am 27. Januar 1862.)", "(Presented to the Zürich Society of Natural Science on 27 January 1862.)", 1)

    # -------------------- block edits_f: working words, the patent paragraph, note types
    # ---- block F: working words in the sections, notes with a type, the patent (FIX AT ASSEMBLY), the title translation
    G("The book re-read every digit of the eight rows on the image and the mean agrees with the print.",
      "The book checked every digit of the eight rows on the image and the mean agrees with the print.")
    G("Before writing this, the book re-read columns 6, 7 and 8 and the last column on the image digit by digit, and the printed digits are those used.",
      "Before writing this, the book checked columns 6, 7 and 8 and the last column on the image digit by digit, and the printed digits are those used.")
    G("In what I read, the heat-potential has a name", "In the prints that the book read, the heat-potential has a name")
    G("The book records that the status of (35)", "The book notes that the status of (35)")
    G("fixed by the plan to a precision that is stated", "fixed by that proposal to a stated precision")
    G("a claim of priority that the book records and does not judge", "a claim of priority that the book reports and does not judge")
    G("it records that three prints give three wordings for one premise", "it notes that three prints give three wordings for one premise")
    G("The text of 1854 can now be read against the conditions.", "The text of 1854 is read here against the conditions.")
    G("(*Annalen* 93, p. 488; the book quotes this wording from its earlier reading of the print for the chapter and did not open the page again for this section)",
      "(*Annalen* 93, p. 488, read on the image in §18.7)")
    # the patent No. 2547 of 1854: both pages are now read on the image
    G("The patent No. 2547 of 1854, in the names of Thomson, Rankine and James Thomson, was abandoned (Thompson vol. 1 p. 349, OCR). The title \"Improvements in electrical conductors for telegraphic communication\" and the place Thompson vol. 2 appendix C, p. 1275, are from an earlier reading and were not checked again on the page; the text of the patent was not seen.[^188-6]",
      "The patent No. 2547 of 1854, taken out by Thomson with Rankine, was abandoned (Thompson vol. 1 p. 349, IMG: \"He had in 1854, along with Rankine, taken out a patent, No. 2547, for improvements in electrical conductors for telegraphic communication, in which they proposed a stranded multiple conductor. For some reason this patent was abandoned.\"). The list of patents (Thompson vol. 2, appendix C, p. 1275, IMG) gives the number, the year 1854 and the names as \"Thomson (W.), Rankine (W. J. M'Q.), and Thomson (J.)\", with the title \"Improvements in electrical conductors for telegraphic communication\". The page prints the initial J. and not a name: the book writes J. Thomson, and it does not identify him from these two pages. The text of the patent was not seen.[^188-6]")
    rnote("8", "188-6", "Thompson, *Life of Lord Kelvin* vol. 1 p. 349 (IMG; archive item `lifeofwillthom01thomrich`, image n382 of the viewer) for the abandonment, and vol. 2 appendix C p. 1275 (IMG; archive item `lifeofwillthom02thomrich`, image n720 of the viewer) for the number, the year, the names and the title of the patent. Type H for the biographer's sentence; type D for the printed list of patents. The text of the patent, the patent office record and the identity of J. Thomson were not seen.")
    # the title of the paper of Clausius of 1854: one translation in all places

    # notes: each carries its type (D print or letter, R later recollection, H later biography) or says that it is no claim about the past
    note_add("0", "180-2", "Type H for the three lives, written after the events; the dates and the prints that they cite are type D where the book read the print.")
    rnote("0", "180-3", "The ten sections follow the order of the dates of the documents. Not a claim about the past: this is the order of the chapter.")
    rnote("0", "180-4", "The words that the chapter does not use for the prints of 1853 to 1863 are named in the rules of the notation of the chapter (N1). Not a claim about the past.")
    note_add("4", "184-2", "Type D.")
    note_add("4", "184-3", "Type D.")
    note_add("4", "184-4", "Type D.")
    rnote("4", "184-5", "The tables of this section are recomputed by the book: Table I of p. 325 and the means of p. 329, the table of p. 349 with the sum rule, the sign scan (TEST: no sign pattern of the three corrections reproduces the print), the decomposition of (18.202), p. 350 and equation (30), the carbonic acid table and the simplified formula, and the tables of Part IV. The lines that use the book's reading of units (the $14.7$ lb on the square inch of (18.194), and $\\Pi=2117/144$ of (18.188)) are marked in the program. Type D for the printed numbers; the recomputation is the book's. <!-- code: code/ch18/ep184_plug.py §A to §F -->")
    note_add("4", "184-6", "Type D.")
    note_add("5", "185-1", "Type D.")
    note_add("6", "186-1", "Type D.")
    note_add("6", "186-2", "Type D.")
    note_add("7", "187-3", "Type D for the pages read on the image and type D (machine text) for pp. 483, 485 and 490.")
    note_add("7", "187-4", "Type D.")
    note_add("8", "188-2", "Not a claim about the past.")
    note_add("8", "188-3", "Type D for the printed letter of Thomson; type H for the words of the biographer.")
    note_add("8", "188-4", "Type D.")
    note_add("8", "188-5", "Type R for the memoir of 1892; the note of Joule of 1885 is type R as printed there.")

    # -------------------- block edits_g: joins, head, results table, notation N1 to N5, numbering
    # ---- block G: the join from chapter 17, markers, the chapter head and the sections that move to the notation
    sub("1", "Chapter 17 left a question about a gas that expands with no outside work: whether its temperature changes, and what a change or no change says about the divisor $a+t$. The question gets an equation on Monday 15 December 1851.",
        "Chapter 17 left a question about a gas that expands with no outside work. By (17.160), a perfect gas that flows through an orifice leaves at its first temperature exactly when its energy does not depend on its volume, which is the assumption (17.31) of Clausius and the hypothesis of Mayer. Does the temperature change, by how much, and what does a change or no change say about $C=A(a+t)$, (17.63), and about $\\mu=J/(a+t)$, (17.140)? The question gets an equation on Monday 15 December 1851.")
    G("($1/E$ for $E=.003665$)", "($1/E$ for $E=.003665$, the coefficient of Part II, §18.4)")
    sub("6", "which is one fewer; the count does not enter the proof, and the book uses $n-1$.", "which is one fewer; the count does not enter the proof, and the book uses $n-1$.[^186-2]")
    G("the patent office record and the identity of J. Thomson", "the register of the patent office and the identity of J. Thomson")
    G("vol. 12 pp. 385 and 462 to 463", "vol. 12 pp. 385 to 386 and p. 463")
    sub("10", "A misprint of \"cxvi\" for \"xcvi\" is possible, and the book does not decide it.",
        "Annalen 116 p. 73 is the head of the paper of 27 January 1862, read on the image (§18.9), so the volume \"xcvi\" of the print of Rankine is a misprint for \"cxvi\" unless p. 73 of volume 96 also holds a paper of Clausius on the same subject. Volume 96 was not opened: the book gives the volume as 116 and does not state the cause of the \"xcvi\".")

    # ---- the chapter head
    sub("0", "Ten episodes add one document group each:[^180-3]", "Ten sections follow, with one group of documents in each:[^180-3]")
    sub("0", "the footnote with \"entropie\" in 1865)", "the word \"entropie\" in paragraph 13 of the paper of 4 September 1865)")
    span("0", "The chapter does not decide who was first.", "It hands on to chapter 19 (Rankine's engine; the statements on the Welt).[^180-4]",
         "The chapter does not decide who was first. For each print it gives the day of the reading or of the signature (Rankine, Thursday 19 January 1854; Thomson, Monday 1 May 1854, 102 days later). It does not use \"entropy\" for a print of 1853 to 1863, \"kelvin\", \"first law\" for the prints of 1854 (Thomson prints Law I and Law II), \"reversible\" for Clausius 1854 (the print has \"umkehrbar\", translation by this book: \"reversible\"), or \"absolute zero\" for Thomson 1854. It does not write \"Thomson proved 273.7\": 273.68 is on p. 349 of Part II and \"probably about 273·7\" on p. 352. It hands on to chapter 19 (Rankine's engine; the statements on the Welt).[^180-4]")
    rnote("0", "180-4", "The words that the chapter does not use are named in the paragraph on priority above. Not a claim about the past.")
    sub("0", "One extra line: 772 × 1.8 = 1 389.6 against J = 1390 in Part II [units.py §0].", "One extra line: 772 × 1.8 = 1 389.6 against J = 1390 in Part II (§18.4). <!-- code: code/ch18/units.py §0 -->")
    sub("0", "the plan of Part IV (17.146)", "the proposal of Part IV (17.146)")
    sub("0", "both texts are read again in 18.8)", "both texts are quoted in §18.8)")
    sub("0", "Regnault's E = .003665 for air (1/E = 272.851) [units.py §0].", "Regnault's E = .003665 for air (1/E = 272.851). <!-- code: code/ch18/units.py §0 -->")
    span("0", "| No. | Result | Status | Episode |", "| 18.10 |\n",
         """| Section | Numbers | What the section holds | Labels used |
    |---|---|---|---|
    | 18.1 | (18.1) to (18.16) | Part V (vol. 20): day counts; the chain of equations (3) to (19) of the print; Mayer's hypothesis as a condition on $\\mu$; the factor $1/J$ that the printed (10) lacks; the footnote with 4.4 degrees against the table of $\\mu$ (ratio .976, for inputs that the print does not give); the size of the doubt in $J$ | [historical claim]; [derivation inside the model]; [comparison by this book] |
    | 18.2 | (18.61) to (18.67) | The dissipation paper: the words of the print; $R = (T + a)/(S + a)$; the number "about 1/4"; two equal parts; the printed formula of the final temperature against the engine condition (a flag) | [derivation inside the model]; [comparison by this book] |
    | 18.3 | (18.121) to (18.131) | The Supplement of Belfast: the means of five series; 1390 and the ratios 1416/1390 and 1430.6/1390; the letter of Rankine with 274.6; premises of the test of Mayer's hypothesis and a gas with cohesion | [measured finding]; [comparison by this book]; [definition] |
    | 18.4 | (18.181) to (18.202) | Parts I to IV: Table I of p. 325 and the means of p. 329; the formula of p. 348; the table of p. 349 (mean 289.68, 273.68) and its sum rule (a flag); p. 350 and equation (30); the carbonic acid table of p. 336; Part IV; what 273.68 is made of | [derivation with numerical data]; [measured finding]; [comparison by this book] |
    | 18.5 | (18.241) to (18.257) | Rankine's heat-potential of 1853 and thermo-dynamic function of 1854; the three gaps; the judgement in print; $Q$ proportional to Thomson's temperature | [definition]; [derivation inside the model]; [hypothesis]; [historical claim] |
    | 18.6 | (18.301) to (18.313) | Thomson's Part V (vol. 21): Law I and Law II; the scale of 1854 with 273.7 and 373.7; the sum of $H/t$ is 0; the thermo-electric equations (13) to (19); the hypothesis of §106; the three divisors side by side | [definition]; [derivation]; [hypothesis] |
    | 18.7 | (18.361) to (18.392) | Clausius 1854: the Grundsatz; the equivalence values; $N=\\sum Q/T$; $T=a+t$ from the Nebenannahme with $a=272.851$; conduction | [derivation]; [derivation from an assumption]; [historical claim] |
    | 18.8 | (18.421) to (18.429) | Letters of 1855 and 1856: the days; the two exchanges; the dispute of 1852 to 1854; the address; Part II and 1856; the functions of Joule, Thomson and Clausius in one form | [historical claim]; [derivation with numerical data] |
    | 18.9 | (18.481) to (18.496) | Clausius 1862 and 1863 and Thomson's paper on the Earth: the days; the sign relation of 1862 and 1865; the limits against the inputs; the Hirn operation | [historical claim]; [derivation]; [derivation with numerical data]; [measured finding] |
    | 18.10 | (18.541) to (18.550) | Clausius 1865, equations (59) to (71): $dS = dQ/T$, $S = Y + Z$ and the name; the two statements of p. 400; Rankine in 1865 and Tait in 1868 | [definition]; [derivation]; [historical claim] |
    """)
    sub("0", "Part II p. 348 reading)", "the book's reading in §18.4)")
    G(" [units.py §0]", " <!-- code: code/ch18/units.py §0 -->", 3)
    G("| [units.py §14] |", "| none <!-- code: code/ch18/units.py §14 --> |")
    G("Weekdays and day counts are those of [units.py §1]", "Weekdays and day counts are computed by the book's program <!-- code: code/ch18/units.py §1 -->")
    G("[units.py §7] |", "<!-- code: code/ch18/units.py §7 --> |", 2)
    G("[units.py §3] |", "<!-- code: code/ch18/units.py §3 --> |", 2)
    G("[units.py §2] |", "<!-- code: code/ch18/units.py §2 --> |", 2)
    G("[units.py §14] |", "<!-- code: code/ch18/units.py §14 --> |", 1)
    # N1 rules, N2 table, N3 conflicts
    sub("0", "8. Every calculation is printed with `<!-- code: code/ch18/units.py §n -->` beside the number, or with the name of the program that the section adds.",
        "8. Every calculation of the chapter is made by a program of the book. The file and the section of the program stand in an HTML comment beside the number, and a line of the program that uses an input which the print does not give is marked TEST there.")
    sub("0", "| J | mechanical equivalent of heat | ft lb per lb per °C | J (V-20 §81; Part II p. 348) |", "| J | mechanical equivalent of heat | ft lb per lb per °C | J (V-20 §81; Part II p. 359) |")
    sub("0", "E (Part I p. 357; Part II p. 348)", "E (Part I p. 357; Part II pp. 347 and 348)")
    sub("0", "| K, H (Part II p. 348) |", "| K, H (Part II p. 359) |")
    sub("0", "274.6 (Rankine 1852, the gas zero) against 272½", "274.6 (Rankine 1852, the gas zero) against C = 274 (Rankine's letter of 9 May 1854, Part II p. 336) against 272½")
    sub("0", "volume \"xcvi\" against \"cxvi\" for Annalen p. 73 (the citation of Rankine and of Clausius);", "volume \"xcvi\" (Rankine, 1865) against \"cxvi\" (Clausius, 1866) for Annalen p. 73, a page of volume 116; \"Section II.\" of Part II p. 358 (the book reads Section III); the footnote of Part II p. 321 that calls Part I \"Part III\"; 17°.125 of Part IV p. 579 against the mean bath 17.006 of Table I;")
    span("0", "### Numbering of the chapter", "| (18.541) to (18.600) | (18.541) to (18.550) |",
         """### Numbering of the chapter

    - Numbers. A displayed equation carries its number at the right. A bold label (18.k) opens a numbered claim that has no display. Each section has a block of 60 numbers: 18.1 to 18.60 for §18.1, 18.61 to 18.120 for §18.2, and so on to 18.541 to 18.600 for §18.10. A number is fixed when it is printed and is not moved. A later addition takes an unused number of the block, or a letter after a fixed number. A section is cited as §18.k and never as (18.k). Results of chapters 1 to 17 are cited as (n.k).
    - Numbers out of order (20), in the order of the text: 18.6, 18.2, 18.7, 18.8, 18.10, 18.243, 18.244, 18.248, 18.312, 18.363, 18.364, 18.365, 18.373, 18.367, 18.369, 18.386, 18.368, 18.370, 18.427, 18.422. Each of them kept the place that the block gave it when the section was written.
    - Notes are numbered by section and, inside a section, in the order of their markers: note 1 of §18.1 is 181-1 and note 4 of §18.10 is 1810-4. The four notes of the head are 180-1 to 180-4.

    | Section | Place, years | Block | Numbers used |
    |---|---|---|---|
    | 18.1 | Edinburgh, 1851 | 18.1 to 18.60 | 18.1 to 18.16 |
    | 18.2 | Edinburgh, 1852 | 18.61 to 18.120 | 18.61 to 18.67 |
    | 18.3 | Manchester, Belfast, Glasgow, 1852 | 18.121 to 18.180 | 18.121 to 18.131 |
    | 18.4 | Manchester, Salford, 1853 to 1862 | 18.181 to 18.240 | 18.181 to 18.202 |
    | 18.5 | Glasgow, Edinburgh, London, 1853 to 1854 | 18.241 to 18.300 | 18.241 to 18.257 |
    | 18.6 | Edinburgh, 1854 | 18.301 to 18.360 | 18.301 to 18.313 |
    | 18.7 | Zürich, Berlin, 1854 | 18.361 to 18.420 | 18.361 to 18.392 |
    | 18.8 | Creuznach, Zürich, Oakfield, 1855 to 1856 | 18.421 to 18.480 | 18.421 to 18.429 |
    | 18.9 | Zürich, Edinburgh, Samaden, 1862 to 1863 | 18.481 to 18.540 | 18.481 to 18.496 |
    | 18.10 | Zürich, Geneva, Glasgow, 1865 to 1868 | 18.541 to 18.600 | 18.541 to 18.550 |""")

    # -------------------- block edits_h: the sentence that hands on to chapter 19
    # ---- block H: the join to chapter 19
    G("Chapter 19 goes back from these prints to the engine:", "Chapter 19 does not repeat the two statements of p. 400, which §18.10 gives; it goes back from these prints to the engine:")

    # -------------------- block edits_i: the figures
    # ---- block I: the 37 figures of ch18/img (captions after img/MANIFEST.md; the width over the height of each file sets its flex value)
    ASPECT = {
        "clausius-1850-p368.jpg": 0.612, "clausius-1854-annalen93-p481-first-page.jpg": 0.627,
        "clausius-1856-phil-mag-p463-reply.jpg": 0.579, "clausius-1865-annalen125-p353-first-page.jpg": 0.650,
        "clausius-1865-annalen125-p400-statements.jpg": 0.650, "clausius-1865.jpg": 0.750, "glasgow-college-1870.jpg": 0.782,
        "glasgow-old-college-quadrangle-thompson1910-leaf37.jpg": 0.550, "helmholtz-1847-title-page.jpg": 0.628,
        "helmholtz-hoffmann-litho-1857.jpg": 0.660, "helmholtz-photo-1848.jpg": 0.777, "helmholtz-photo-1884.jpg": 0.632,
        "helmholtz-rade-album-before-1877.png": 0.697, "hirn-statue-colmar-bartholdi.jpg": 0.750,
        "joule-1856-phil-mag-p385-head.jpg": 0.579, "joule-1860.jpg": 0.800, "joule-alfred-brothers-c1875.jpg": 0.609,
        "joule-collier-1882.jpg": 0.835, "joule-eth-c1870-engraving.jpg": 0.701, "joule-nlw-c1875.jpg": 0.568,
        "joule-patten-1863-engraving-reynolds1892.jpg": 0.631, "rankine-1849-plate1.jpg": 1.654, "rankine-annan.jpg": 0.760,
        "rankine-misc-papers-1881-frontispiece.jpg": 0.618, "tait-1870-knott1911-photograph.jpg": 0.696,
        "thomson-1851-p261.jpg": 0.694, "thomson-glasgow-1860s.jpg": 0.770, "thomson-jeens-engraving-1876.jpg": 0.673,
        "thomson-joule-1854-plate3.jpg": 0.680, "thomson-joule-1854-plate4.jpg": 0.684,
        "thomson-joule-part1-1853-p357-head.jpg": 0.667, "thomson-joule-part2-1854-p321-head.jpg": 0.681,
        "thomson-joule-part3-1860-p325-head.jpg": 0.664, "thomson-joule-part4-1862-p579-head.jpg": 0.693,
        "thomson-peterhouse-dickinson-1869.jpg": 0.776, "thomson-portrait-1852-thompson1910-leaf269.jpg": 0.550,
        "zurich-polytechnikum-1865-huber.jpg": 1.715,
    }
    FIGS_PLACED = []
    FIG_IDS = []


    def fig(k, anchor, fid, items, caption):
        """Put a figure block before the heading line `anchor` of section k. items = [(file, alt text)]."""
        FIG_IDS.append(fid)
        n = len(FIG_IDS)
        imgs = "".join('<img src="img/%s" alt="%s" style="flex:%s">' % (f, alt, ASPECT[f]) for f, alt in items)
        block = '<figure id="%s" class="fig gallery">\n%s\n<figcaption><strong>Fig. 18.%d.</strong> %s</figcaption>\n</figure>\n\n' % (fid, imgs, n, caption)
        old = "\n" + anchor + "\n"
        assert EP[k].count(old) == 1, (k, anchor)
        EP[k] = EP[k].replace(old, "\n" + block + anchor + "\n")
        FIGS_PLACED.extend(f for f, _ in items)
        LOG.append(k)


    fig("1", "### Work", "img-thomson-portraits", [
        ("thomson-portrait-1852-thompson1910-leaf269.jpg", "Half-length photograph of a man in a dark coat with a high collar, with a handwritten signature below the picture and the name of the printer"),
        ("thomson-glasgow-1860s.jpg", "Photograph of a seated man in a black academic gown holding a sheet of paper"),
        ("thomson-peterhouse-dickinson-1869.jpg", "Oil painting of a man in a red academic gown leaning on a table with a paper"),
        ("thomson-jeens-engraving-1876.jpg", "Engraved portrait of a man with a beard, with a printed caption and the names of the engraver and the publisher below"),
    ], "William Thomson in four portraits. (1) A half-length photograph signed \"Yours very truly William Thomson\" and dated \"[1852]\" in brackets, printed by Emery Walker in S. P. Thompson, <em>Life of William Thomson</em> (1910); the photographer is not named, the date is in brackets and so is not certain, and the identity comes from the signature; public domain by age. (2) Thomson seated in a professor's gown, holding a paper, in the 1860s, an image of the University of Glasgow Story (UGSP00039) by way of Wikimedia Commons; the identity comes from the Commons caption; public domain. (3) An oil painting of 1869 by Lowes Cato Dickinson (1819 to 1908) in the Peterhouse collection; public domain (the artist died more than 70 years ago); the identity comes from the file title and the Peterhouse record. (4) An engraving by C. H. Jeens after a photograph by Fergus, printed in <em>Nature</em> of 7 September 1876; the Commons record gives about 1865, the print gives 1876, and the book gives 1876; public domain. The portraits show Thomson at the dates named and not on the days of the papers of this section.")
    fig("1", "#### 2. The definitions of §§81 to 85", "img-thomson-1851-p261", [
        ("thomson-1851-p261.jpg", "Printed page with the title of a paper and an introductory notice in small type below it"),
    ], "The first page, p. 261, of \"On the Dynamical Theory of Heat, with numerical results deduced from Mr Joule's equivalent ... and M. Regnault's Observations on Steam\", with its \"Introductory Notice\", <em>Trans. Roy. Soc. Edinburgh</em> 20, from the volume on archive.org (item <code>transactionsofro20royal</code>); public domain by age. It is the paper of 17 March 1851 that chapter 17 reads (§17.6), not the paper of this section. It is shown because its title begins with the title of the series, \"On the Dynamical Theory of Heat\", that V-20 carries.")
    fig("3", "#### 1. The days", "img-joule-portraits", [
        ("joule-1860.jpg", "Close view of the face of a bearded man, printed in halftone"),
        ("joule-alfred-brothers-c1875.jpg", "Small carte-de-visite photograph of a bearded man with a handwritten name below it"),
        ("joule-eth-c1870-engraving.jpg", "Engraved portrait of a bearded man with a printed caption below it"),
        ("joule-nlw-c1875.jpg", "Oval photograph of a bearded man"),
        ("joule-collier-1882.jpg", "Oil portrait of a bearded man"),
        ("joule-patten-1863-engraving-reynolds1892.jpg", "Engraved portrait with a handwritten paragraph and a signature below it, and the names of the painter, the engraver and the printer at the foot"),
    ], "James Prescott Joule in six portraits. (1) A close view of a bearded man, c. 1860, which the ETH-Bibliothek record names \"J. P. Joule\"; the identity comes from that caption only and is not confirmed by a second source; public domain. (2) A carte-de-visite of about 1875 by Alfred Brothers (1826 to 1912) of Manchester, with the handwritten \"Dr Joule\", in the Metropolitan Museum of Art; the date is the Commons date; public domain. (3) An engraved portrait of about 1870 with the caption \"J. P. Joule\", from the ETH-Bibliothek; public domain. (4) An oval photograph of about 1875 by Alfred Brothers, from the National Library of Wales; the identity comes from that record; public domain. (5) An oil portrait of 1882 by John Collier (1850 to 1934); public domain by age where the term is the life of the artist and 70 years, and not public domain where the term is the life and 100 years, until 2035. (6) An engraved portrait after the painting \"George Patten, A.R.A. pinx 1863\", engraved by \"H. Manesse sc.\" and printed by \"Imp. Wittmann, Paris\", with a handwritten paragraph and the signature of Joule, from Reynolds, <em>Memoir of James Prescott Joule</em> (1892); public domain by age. No portrait shows Joule on the day of a paper or a letter of this chapter.")
    fig("4", "#### 3. Part II: Table I and its means", "img-part1-head", [
        ("thomson-joule-part1-1853-p357-head.jpg", "Printed page with an article number and title, the names of two authors, a line giving the dates of receipt and reading, and text below"),
    ], "The head of Part I, p. 357, of \"On the Thermal Effects of Fluids in Motion\" (article XIV), by William Thomson and J. P. Joule, <em>Phil. Trans.</em> 143 (1853), with \"Received June 15,—Read June 16, 1853\"; from the volume on archive.org (item <code>philosophicaltra1431roya</code>, leaf 375); public domain by age. The page holds the sentence on the porous plug that this section quotes.")
    fig("4", "#### 4. The formula of p. 348, and what Part II says it does", "img-part2-pages", [
        ("thomson-joule-part2-1854-p321-head.jpg", "Printed page with an article number and title, a part number, the names of two authors and a footnote at the foot"),
        ("thomson-joule-1854-plate3.jpg", "Engraved plate with two charts of temperature curves and the name of the engraver at the foot"),
        ("thomson-joule-1854-plate4.jpg", "Engraved plate with a chart of temperature curves and, at the foot, a scale drawing of a nozzle"),
    ], "Part II, <em>Phil. Trans.</em> 144 (1854), from the volume on archive.org (item <code>philosophicaltra1441roya</code>); public domain by age. (1) The head, p. 321, \"XV. On the Thermal Effects of Fluids in Motion.—Part II\", by J. P. Joule and Professor W. Thomson, with \"Read June 15, 1854\"; the footnote of the page calls the first paper \"Part III\" (§18.4). (2) Plate III, with \"Chart No. 1\" (stop cock shut) and \"Chart No. 3\" (carbonic acid and atmospheric air), engraver \"J. Basire sc.\"; it is Plate III and not Plate IV, and it shows the charts only. (3) Plate IV, with \"Chart No. 2\" (stop cock opened) and \"Fig. 1, Scale 1/6\", the boxwood nozzle with the space for the cotton wool, which the text calls \"fig. 1, Plate IV\". The section uses no number from the charts.")
    fig("4", "#### 7. Part IV of 1862", "img-part3-part4-heads", [
        ("thomson-joule-part3-1860-p325-head.jpg", "Printed page with an article number and title, a part number, the names of two authors and a line giving the dates of receipt and reading"),
        ("thomson-joule-part4-1862-p579-head.jpg", "Printed page with an article number and title, a part number, the names of two authors and a line giving the dates of receipt and reading"),
    ], "The heads of two later papers with the same main title. (1) Part III, <em>Phil. Trans.</em> 150 (1860), p. 325, \"XIX. On the Thermal Effects of Fluids in Motion.—Part III. On the Changes of Temperature experienced by bodies moving through Air\", by Professor W. Thomson and J. P. Joule, \"Received June 21, Read June 21, 1860\"; item <code>philosophicaltra1501roya</code>, leaf 371; Part III is not a plug paper (§18.4). (2) Part IV, <em>Phil. Trans.</em> 152 (1862), p. 579, \"XXV. On the Thermal Effects of Fluids in Motion.—Part IV\", by J. P. Joule and Professor W. Thomson, \"Received June 19, Read June 19, 1862\"; item <code>philosophicaltra1521roya</code>, leaf 655. Both volumes are on archive.org; public domain by age.")
    fig("5", "#### 1. The days", "img-rankine", [
        ("rankine-annan.jpg", "Photograph of a seated man in an academic gown with a book"),
        ("rankine-misc-papers-1881-frontispiece.jpg", "Engraved portrait with a handwritten signature below it and the name of a publisher at the foot"),
        ("rankine-1849-plate1.jpg", "Engraved plate with curves on a grid and a title below it"),
    ], "William John Macquorn Rankine. (1) A photograph by Thomas Annan (1829 to 1887), Rankine seated in an academic gown with a book, taken before 1872, the year of Rankine's death; the credit is the National Galleries of Scotland by way of Wikimedia Commons; the date of the photograph is not known; public domain. (2) The frontispiece of <em>Miscellaneous Scientific Papers</em> by W. J. Macquorn Rankine, edited by W. J. Millar (London, Charles Griffin and Company, 1881), an engraved portrait by H. Adlard with the signature \"W. J. Macquorn Rankine\"; the date of the portrait is not printed; archive.org item <code>miscellaneoussci00rank</code>; public domain. (3) Plate I of a paper of 1849, \"Comparison of Mr Rankine's formulae for the elasticity of the vapors of alcohol, ether, turpentine and petroleum with Doctor Ure's experiments\", \"Edin. New Phil. Journ. Vol. XLVII. p. 55\", engraved by W. and A. K. Johnston, from chapter 17; public domain by age; which paper of Rankine begins at p. 55 was not checked.")
    fig("5", "#### 1. The days", "img-glasgow", [
        ("glasgow-college-1870.jpg", "Black and white photograph of a stone college building of two floors with a tall clock tower and a door at the centre, with small figures in the street before it"),
        ("glasgow-old-college-quadrangle-thompson1910-leaf37.jpg", "Photograph of a courtyard with a tall tower with a clock above a dark archway, old gabled buildings at both sides, under a printed caption"),
    ], "Glasgow, the place of Thomson's chair and of the letters of Rankine to Joule. (1) The Old University of Glasgow on the High Street, with the clock tower, about 1870, a photograph by Thomas and Richard Annan in a copy from Eyre-Todd (1898); public domain; the caption \"Thomson taught here from 1846\" is not on the image. (2) \"Quadrangle of the Old Glasgow College\", with the printed caption \"The rooms used as Laboratory of Natural Philosophy are in the dark corner on the right\", from S. P. Thompson, <em>Life of William Thomson</em> (1910); the photograph is from before 1870 and the photographer is not named; public domain by age; the caption fixes the place of the laboratory and not the date of its use.")
    fig("7", "#### 2. The equivalence of heat and work as the print states it, and equation (3)", "img-clausius-papers", [
        ("clausius-1854-annalen93-p481-first-page.jpg", "Title page of a volume of a German journal with the first page of an article below it"),
        ("clausius-1850-p368.jpg", "Printed page with the title of an article at the head, in German type, and text below"),
    ], "Two first pages of Clausius, both in the <em>Annalen der Physik und Chemie</em>; public domain by age; both scans have no rights field. (1) Vol. 93, No. 12 (1854), p. 481, \"Ueber eine veränderte Form des zweiten Hauptsatzes der mechanischen Wärmetheorie\" (translation by this book: \"On a changed form of the second principal theorem of the mechanical theory of heat\"); the leaf is the title page of the issue with the first page of the paper below it (item <code>sim_annalen-der-physik_1854_93_12</code>). (2) Vol. 79 (1850), p. 368, \"Ueber die bewegende Kraft der Wärme und die Gesetze, welche sich daraus für die Wärmelehre selbst ableiten lassen\" (translation by this book: \"On the moving force of heat and the laws that can be derived from it for the theory of heat itself\"), from chapter 17 (item <code>sim_annalen-der-physik_1850_79_3</code>).")
    fig("8", "#### 1. Thomson to Helmholtz, Creuznach, 24 July 1855, and the days after it", "img-helmholtz", [
        ("helmholtz-1847-title-page.jpg", "Title page of a printed treatise in German type with the place and the name of the printer"),
        ("helmholtz-hoffmann-litho-1857.jpg", "Lithograph of a man in a dark coat with a signature below the picture"),
        ("helmholtz-photo-1848.jpg", "Photograph of a young man seated"),
        ("helmholtz-photo-1884.jpg", "Sepia photograph of a man in profile"),
        ("helmholtz-rade-album-before-1877.png", "Small photograph of a man from an album page"),
    ], "Hermann Helmholtz. (1) The title page of \"Über die Erhaltung der Kraft, eine physikalische Abhandlung ... am 23sten Juli 1847\" (translation by this book: \"On the conservation of force, a physical treatise ... on the 23rd of July 1847\"), Berlin, G. Reimer, 1847, as a page of a Google scan of a facsimile of 1966 (archive.org item <code>berdieerhaltung00berlgoog</code>); public domain by age; the usage note of Google is a request and not a licence. (2) A lithograph by R. C. Hoffmann (1820 to 1882) after a photograph by Schallenberg of Bonn, signed \"H. Helmholtz\" and \"Hoffmann 1857\", published by G. A. Lenoir at Vienna; the identity comes from the printed signature; public domain. (3) Helmholtz as a young man, from Koenigsberger (1906); the Commons title gives 1848 and no source read dates it, so the image is not dated 1848 here; the identity rests on the Commons title and the book; public domain. (4) A sepia photograph of 1884 by Julius Cornelius Schaarwächter, with \"1884\" on the print; public domain. (5) A small photograph (216 by 310 pixels) from an album of German and Austrian scientists by Emil Rade (1832 to 1931), before 1877, from the Darwin Correspondence Project; the identity comes from the file title; public domain. The portraits are not documents of the letters of §18.8.")
    fig("8", "#### 4. Joule's note, Oakfield, 20 October 1856, and the reply of Clausius, Zürich, 16 November 1856", "img-phil-mag-1856", [
        ("joule-1856-phil-mag-p385-head.jpg", "Printed page of two columns with the end of a note at the top and a new article title and the name of its author below it"),
        ("clausius-1856-phil-mag-p463-reply.jpg", "Printed page with the title of an article and the name of its author, text below, and a place and a date at the end"),
    ], "Two pages of the <em>Philosophical Magazine</em>, fourth series, vol. 12 (1856), from the Natural History Museum copy on archive.org (item <code>londonedinburghd12lond</code>); public domain by age; the item has no rights field. (1) P. 385, \"XLVIII. Note on Prof. Clausius's Application of the Mechanical Theory of Heat to the Steam-engine. By J. P. Joule, Esq.\" (leaf 399); the page also holds the end of another note above the head. (2) P. 463, \"LXI. Reply to a Note of Mr. Joule, contained in the November Number of the Philosophical Magazine. By Prof. Clausius\", dated \"Zurich, Nov. 16, 1856\" (leaf 477).")
    fig("9", "#### 1. Clausius, Zürich, 27 January 1862: the head, the aim and the signs", "img-zurich", [
        ("zurich-polytechnikum-1865-huber.jpg", "Colour print of a large building with a terrace in front of it and a view over a town"),
    ], "The Polytechnikum at Zürich, a colour print \"Polytechnikum 1865\" signed \"C. Huber\", from <em>Hundert Jahre: Bilder aus der Geschichte der Stadt Zürich</em> (Zürich, 1914), vol. 1 (translation by this book: \"A hundred years: pictures from the history of the city of Zürich\"), by way of Wikimedia Commons. The licence tag on Commons is \"Public domain\" and is the uploader's tag; the death date of the artist was not read, so public domain by age is not confirmed. The print is of 1865. The paper of 27 January 1862 was presented to the Zürich Society of Natural Science, and the documents of this section do not place it in this building.")
    fig("9", "#### 7. A letter of Clausius to Mayer and the answer, June 1862", "img-hirn", [
        ("hirn-statue-colmar-bartholdi.jpg", "Photograph of a bronze statue of a seated man on a granite base with an inscription"),
    ], "A statue of Gustave-Adolphe Hirn at Colmar, in bronze, seated, by Frédéric Auguste Bartholdi (died 1904), on a granite base inscribed \"PHYSICA\", \"G. A. HIRN\" and \"1815 - 1890\"; a photograph by Khero of 2006 from Wikimedia Commons, with the licence tag \"Public domain\" of the uploader. It is a statue and not a likeness of Hirn from life, and the date of the statue was not read. §18.9 knows the objection of Hirn from the footnotes and the paper of Clausius of 25 August 1863.")
    fig("10", "#### 1. The paper of 24 April 1865: head, aim and signs", "img-clausius-1865", [
        ("clausius-1865.jpg", "Photograph of a man standing beside a column with one hand on a book"),
        ("clausius-1865-annalen125-p353-first-page.jpg", "Title page of a volume of a German journal with the first page of an article below it"),
    ], "Clausius in 1865. (1) A carte-de-visite photograph of Clausius standing beside a column with a hand on a book, about 1865 by the date of the ETH-Bibliothek record, photographer J. Keller by the credit on Wikimedia Commons; the identity comes from the ETH caption; public domain. (2) The title page of the <em>Annalen der Physik</em>, vol. 125, No. 7 (1865), with the opening, p. 353, of \"Ueber verschiedene für die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Wärmetheorie\" (translation by this book: \"On various forms of the main equations of the mechanical theory of heat, convenient for application\"), read at Zürich on 24 April 1865; the head prints \"Poggendorff's Annal. Bd. CXXV\" and \"No. 7\" (item <code>sim_annalen-der-physik_1865_125_7</code>, leaf 0); public domain by age; the scan has no rights field.")
    fig("10", "#### 7. Section 17: the two statements on the Welt", "img-clausius-p400", [
        ("clausius-1865-annalen125-p400-statements.jpg", "Printed page in German type with two numbered statements in italics near the end of the text"),
    ], "P. 400 of the same paper (item <code>sim_annalen-der-physik_1865_125_7</code>, leaf 47), with the two statements \"1) Die Energie der Welt ist constant.\" and \"2) Die Entropie der Welt strebt einem Maximum zu.\" (translation by this book: \"1) The energy of the world is constant.\" and \"2) The entropy of the world strives toward a maximum.\"); public domain by age. The image shows the statements as printed. They are statements of the print and not a proof.")
    fig("10", "#### 9. The prints after 1865: the lecture of 1867, the English book of 1867, Tait in 1868", "img-tait", [
        ("tait-1870-knott1911-photograph.jpg", "Photograph of a seated man with an open book on his knee and a handwritten signature below it"),
    ], "Peter Guthrie Tait with an open book, a photograph signed \"Yours truly P. G. Tait\", the frontispiece of C. G. Knott, <em>Life and Scientific Work of Peter Guthrie Tait</em> (Cambridge University Press, 1911); the frontispiece dates it about 1870 and the photographer is Dr Adamson of St Andrews, as the book states; archive.org item <code>lifescientificwo00knotuoft</code>, leaf 10; public domain by age (Tait died in 1901, Knott in 1922). The date comes from the frontispiece alone. §18.10 reads the <em>Sketch of Thermodynamics</em> of Tait of 1868 (p. 29 and p. 102).")
    assert len(FIGS_PLACED) == 37 and len(set(FIGS_PLACED)) == 37, len(FIGS_PLACED)

    # -------------------- block edits_j: Euler's number and the print's etc.
    # ---- block J: Euler's number is the upright \mathrm{e} (the letter e is the energy of a body in section 18.1)
    _n = gsub(r"(?<!\\mathrm\{)(?<![A-Za-z]\{)e\^\{(-?\\phi)\}", r"\\mathrm{e}^{\1}", k="1")
    assert _n >= 8, _n
    sub("5", "\\epsilon\\,e^{\\frac1J\\int^{\\tau}\\mu\\,d\\tau}", "\\epsilon\\,\\mathrm{e}^{\\frac1J\\int^{\\tau}\\mu\\,d\\tau}")
    sub("9", "\\;e^{-x^2/(4\\kappa t)}", "\\;\\mathrm{e}^{-x^2/(4\\kappa t)}")
    sub("9", "\\int_0^\\infty e^{-z^2}dz", "\\int_0^\\infty \\mathrm{e}^{-z^2}dz")
    sub("9", "the factor $e^{-4}$", "the factor $\\mathrm{e}^{-4}$")
    _n = gsub(r"\\&c\.", r"\\text{\\&c.}", k="6")
    assert _n >= 4, _n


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


parts_joined = re.sub(r"\*\*\((18\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(18\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(18\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)"
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^180-n], then sections [^18k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {}
if not NOEDITS:
    for k in KEYS:
        src = (ROOT / "ch18" / f"ep18{k}.md").read_text(encoding="utf-8")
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
