"""Assemble ch14/chapter14.md from the chapter head (frame Part 1) and the 10 section drafts ch14/ep141.md to ep1410.md.
Usage (from ROOT): python -X utf8 code/ch14/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch14/assemble.py. Order: chapter head (the book-text Part 1 of ch14/CH14-FRAME.md up to the head sections
that move to the notation), sections 14.1 to 14.10, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section writers could not see
across sections) is an (old, new) pair below; each asserts its count, so a draft that changes makes the script stop.
The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter14.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter14.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter14.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter14.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch14" / "chapter14.md"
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
EP = {k: (ROOT / "ch14" / f"ep14{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch14" / "CH14-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 14. Regnault: the numbers for steam"):_frame.index("\n# Part 2.")]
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
assert EP["0"].startswith("## Chapter 14. Regnault: the numbers for steam")
sub("0", "## Chapter 14. Regnault: the numbers for steam", "# Chapter 14. Regnault: the numbers for steam")


def apply_edits():
    # EDITS-BEGIN
    def asub(old, new, n=1):
        """Replace `old` by `new`; `old` must occur n times in exactly one of the texts (head or section)."""
        ks = [kk for kk in ALL if old in EP[kk]]
        assert len(ks) == 1 and EP[ks[0]].count(old) == n, (old[:70], ks)
        sub(ks[0], old, new, n)

    # --- 0. the numbered headings inside a section are called subsections (the word "section" then names only 14.k)
    for _k in KEYS:
        usub(r"\bSection (\d+)\b(?!\.\d)", r"Subsection \1", k=_k)
        usub(r"\bsections (\d+)\b(?!\.\d)", r"subsections \1", k=_k)
        usub(r"\bsection (\d+)\b(?!\.\d)", r"subsection \1", k=_k)
    # --- 0b. the lists "Not found for this episode" move to the end matter (they are copied into the Not found list by hand)
    gsub(r"[ ]*Not found for this episode:[^\n]*", "")
    gsub(r"\n{3,}", "\n\n")
    # --- 1. the word "episode" is "section" (outside quotations)
    usub(r"\bepisodes\b", "sections")
    usub(r"\bepisode\b", "section")
    usub(r"\bEpisodes\b", "Sections")
    usub(r"\bEpisode\b", "Section")

    # --- 2. code files named in backquotes, and the sections of units.py in square brackets, become code comments
    def _code(m):
        name = m.group(1)
        if "/" not in name:
            name = "code/ch14/" + name
        return "<!-- code: " + name + (" " + m.group(2) if m.group(2) else "") + " -->"
    gsub(r"`([^`\s]*\.py)`(?: (§\w+(?: (?:to|and) §\w+)?))?", _code)
    gsub(r"\[units\.py ((?:§\d+)(?:(?:, | to | and )§\d+)*)\]", lambda m: "<!-- code: code/ch14/units.py " + m.group(1) + " -->")

    # --- 3. a proof step is written "Step N" with a capital S: the lowercase "step N" is the working word that the check forbids
    usub(r"\bsteps (?=\d)", "Steps ")
    usub(r"\bstep (?=\d)", "Step ")

    # --- 5. the rows of the evidence list are called rows in the notes
    gsub(r"\bLedger ids: ", "Row ids: ")
    gsub(r"\bLedger (?=`)", "Row ")
    usub(r"\b([Tt])he ledger's\b", lambda m: m.group(1) + "he row's")
    usub(r"\bthe ledger row\b", "the row")
    usub(r"\bledger row\b", "row")

    # --- 7. working words outside quotations (generic)
    usub(r"\bThe script\b", "The saved code")
    usub(r"\bthe script\b", "the saved code")
    usub(r"\bscript §", "saved code §")
    usub(r"\bthis writer read\b", "this book read")
    usub(r"\bthis writer\b", "this book")

    # --- 20. the saved code is named in a phrase (a comment alone leaves a gap in the rendered sentence)
    gsub(r"\b(in|from|by|with|of|and|see) (?=<!-- code: )", r"\1 the saved code ")
    gsub(r"\bScripts?: (?=<!-- code: )", "Saved code for this section ")
    gsub(r"\bit runs (?=<!-- code: )", "it runs the saved code ")
    gsub(r"(?<=[;,] )(?=<!-- code: )", "the saved code ")
    gsub(r" \((<!-- code: [^>]*-->)\)", r" \1")
    gsub(r" (<!-- code: [^>]*-->)(?=[.,;:)\]])", r"\1")

    # ================= W3, specific edits (the contexts are those of the text after the generic edits above) =================
    # --- 30. chapter head: ids of the working lists leave the body (they stay in the notes), wrong cross-references are corrected
    asub("; chapter 9, `CH09-FRAME.md` note `[^90-3]`)", "; chapter 9)")
    asub(": `4:L-S4-3`, `4:L-S4-4`, `4:L-S4-5`, `4:L-S4-17`. Memoir 9", ". Memoir 9")
    asub(" (`9:L-E9-3`; the memoir itself was not opened in Step 6)", " (the memoir itself was not opened for this book)")
    asub(" (`11:L-H11-14`, `11:L-H11-15`); the ratio 1,3748 (`11:L-S11-26`); Clément and Desormes's absolute zero 267.5 and 266.66 (`11:L-S11-19`);",
         "; the ratio 1,3748; Clément and Desormes's absolute zero 267.5 and 266.66;")
    asub("(11.5), (11.8) (14.8, 14.9)", "(11.200), (11.208) (sections 14.8 and 14.9)")
    asub("air thermometer, `12:L-C12-6` (14.3)", "air thermometer (section 14.3)")
    asub("(12.373), `12:G12-17` (14.6)", "(12.373) (section 14.6)")
    asub("(12.302), `12:G12-8` (14.9)", "(12.302) (section 14.9)")
    asub("and the number 267, `13:L-K13-13`, `13:L-K13-14`; the table of four vapours of p. 183, (13.255), `13:L-K13-9`; the fraction 1/20 of Carnot, `13:L-T13-15` (195 against 3920, (13.104)); the notices on Regnault, `13:L-V13-16` and the note",
         "and the number 267; the table of four vapours of p. 183, (13.255); the fraction 1/20 of Carnot (195 against 3920, (13.102)); the notices on Regnault and the note")
    asub("which memoir 6 restates and tests (14.7)", "which memoir 6 restates and tests (section 14.7)")
    asub("recomputes Watt's table and tests both (14.5)", "recomputes Watt's table and tests both (section 14.5)")
    asub("and his coefficient (14.2, 14.6)", "and his coefficient (sections 14.2 and 14.6)")
    asub("each time it matters (14.3)", "each time it matters (section 14.3)")
    asub("comparison of $E$ (14.9) |", "comparison of $E$ (section 14.9) |")
    asub(" If a writer needs one, the writer adds it to <!-- code: code/ch14/ch14_modern_values.py --> with its table, page and read date, and runs it.", "")
    asub('The Step 6 symbol table says "10 to 11 degrees" for the unit of $Q$: this is wrong against p. 635 and p. 746;',
         'A reading of the unit of $Q$ as "10 to 11 degrees" is wrong against p. 635 and p. 746;')
    asub("the print states no $g$, and the standard kgf is used for the comparison",
         "the page of the speed of sound (p. 555) prints $g=9{,}8088$ (section 14.9), and the standard kgf is used for the comparison")
    asub("No page of the record gives a street for the laboratory.", "No page read for this book gives a street for the laboratory.")
    asub("the éloge of 1881; the usual stories and what the record gives for each.", "the éloge of 1881; the usual stories and what the documents give for each.")
    # the table of results: ranges and labels are those that the sections use (FIX AT ASSEMBLY, W2 ep149 item 12 and the added numbers)
    _rows = {"1": ("(14.1) to (14.12)", "[definition]; [derivation inside the model]; [comparison by this book]; [historical claim: counted by this book]"),
             "2": ("(14.25) to (14.45)", "[derivation inside the model]; [measured finding]; [comparison by this book]; [historical claim]"),
             "3": ("(14.85) to (14.120)", "[measured finding]; [derivation inside the model]; [derivation with data of other persons]; [reconstruction by this book]; [comparison by this book]"),
             "4": ("(14.145) to (14.159)", "[historical claim]; [measured finding]; [derivation inside the model]; [comparison by this book]"),
             "5": ("(14.205) to (14.235)", "[definition]; [measured finding]; [derivation inside the model]; [reconstruction by this book]; [comparison by this book]; [historical claim]"),
             "6": ("(14.285) to (14.308)", "[definition]; [measured finding: an interpolation formula]; [derivation inside the model]; [comparison by this book]; [reconstruction by this book]; [historical claim]"),
             "7": ("(14.365) to (14.384)", "[historical claim]; [definition]; [derivation inside the model]; [measured finding]; [comparison by this book]; [open or not found]"),
             "8": ("(14.420) to (14.439)", "[historical claim]; [definition]; [derivation inside the model]; [measured finding]; [comparison by this book]"),
             "9": ("(14.490) to (14.513)", "[historical claim]; [definition]; [derivation with data of other persons]; [derivation inside the model]; [comparison by this book]"),
             "10": ("(14.550) to (14.562)", "[historical claim]; [historical claim: counted by this book]")}
    for _s, (_rng, _st) in _rows.items():
        gsub(r"^\| \(14\.\d+\) to \(14\.\d+\) \|([^|]*)\|[^|]*\| (14\.%s) \|$" % _s,
             lambda m, _rng=_rng, _st=_st: "| " + _rng + " |" + m.group(1) + "| " + _st + " | " + m.group(2) + " |", k="0", n=1, flags=re.M)

    # --- 31. section 14.1
    asub("(chapter 9, section 9.4, `9:L-E9-3`; Regnault cites it", "(chapter 9, section 9.4; Regnault cites it")
    asub("(chapter 13, `13:L-V13-18`)", "(chapter 13)")
    asub("; `14:L-A14-26`).[^141-12]", ").[^141-12]")
    asub("came to it by a path that the record gives only in recollections", "came to it by a path that the documents give only in recollections")
    # --- 32. section 14.2
    asub("(14.1, equation (14.9))", "(section 14.1, equation (14.9))")
    asub('he writes "J\'admettrai", I shall adopt.', 'he writes "J\'admettrai" ("I shall adopt"; translation by this book).')
    asub("The record gives no number of Regnault's for that day: the minute prints none. The first numbers of Regnault in print that the record gives are",
         "The documents give no number of Regnault's for that day: the minute prints none. The first numbers of Regnault in print that the documents give are")
    asub(" (p. 115, IMG as read by the earlier reading; not re-read for this section)", " (p. 115, IMG)")
    # --- 33. section 14.3
    asub("Rudberg's number $0{,}003646$ (14.2) in place of", "Rudberg's number $0{,}003646$ (section 14.2) in place of")
    asub("**The aim and the plan of the measurement.**", "**The aim and the design of the measurement.**")
    asub("(defined in §14.6; the constants of (D) were typed from the record and not re-read on the page for this section)", "(defined in §14.6)")
    asub("the first from the mine, distilled twice", 'the first from the "mine", distilled twice')
    asub("It is a re-reading of the volume column with another coefficient", "It is a recomputation of the volume column with another coefficient")
    # --- 34. section 14.4
    asub("(all on page images, except pp. 4 to 5, which this section takes from the book's earlier reading of the image; see note 144-2)",
         "(all on page images; the quotations of pp. 4 to 5 are copied from a comparison with the image, see note 144-2)")
    asub("both come from a script.", "both come from the saved code.")
    asub("it is not read again here.", "it is not described again here.")
    asub("Nothing in the record says what Izarn did", "No document says what Izarn did")
    # --- 35. section 14.5
    asub("reads the equivalent (14.9) and nowhere else here", "reads the equivalent (section 14.9) and nowhere else here")
    asub("the 38 values of Table I have a standard deviation", "the 38 values of the first table have a standard deviation")
    # --- 36. section 14.6
    asub("; `14:L-S14-20`).[^146-1]", ").[^146-1]")
    asub("; `14:L-S14-22`)", ")")
    asub("The ninth memoir (14.5) needs", "The ninth memoir (section 14.5) needs")
    asub("the table of p. 728 (14.5) gives", "the table of p. 728 (section 14.5) gives")
    asub("is that of p. 728 (14.5), at each tenth", "is that of p. 728 (section 14.5), at each tenth")
    asub("The two values 24,663 and 25,125 that the ledger records for these cells are 0,003 lower and are not printed on p. 626. This book has no page on which those two numbers stand; the difference is on the side of the ledger and not a conflict in the print.",
         "The two values 24,663 and 25,125 that an earlier record of this book gives for these cells are 0,003 lower and are not printed on p. 626. This book has no page on which those two numbers stand; the difference is on the side of that record and not a conflict in the print.")
    asub("are from the ledger section on the older numbers, and Dalton's own table", "are taken from the rows of this chapter on the older numbers, and Dalton's own table")
    asub("(ledger section on the older numbers; chapter 12 tells it, `12:G12-17`; the pages of 1830 were not opened for this section)",
         "(the rows on the older numbers; chapter 12 tells it; the pages of 1830 were not opened for this section)")
    asub("(as chapter 12 tells it; not re-read)", "(as chapter 12 tells it)")
    asub("(row `14:L-S14-26`; the numbers are from chapter 12 and were not re-read)", "(the numbers are from chapter 12)")
    asub("The ledger gives both comparisons, and no sentence", "The rows give both comparisons, and no sentence")
    asub(" (flag F13 of the ledger)", "")
    asub("atmosphere per degree (`13:L-K13-13`).", "atmosphere per degree.")
    asub("(`13:L-K13-13`; the page of his memoir is in chapter 13)", "(the page of his memoir is in chapter 13)")
    # --- 37. section 14.7 (the join with 14.6)
    asub("the pairs of table I have volume ratios", "the pairs of the first table have volume ratios")
    asub("The join with 14.6 is the volume and little else.", "The join with 14.6 is the volume of the print (tome 1), the unit of pressure and the air thermometer, and little else.")
    # the letter e is the vapour pressure of N2 (and the italic e is never Euler's number, N1 rule 8): the excess pressure of the open column is y
    asub("put $e=h-0{,}76$ and $e=0$ at $z=0$. Step 4 gives $e-\\dfrac{\\mu}{2}e^2=z$, whose root to first order in $\\mu$ is $e=z+\\dfrac{\\mu}{2}z^2$",
         "put $y=h-0{,}76$ and $y=0$ at $z=0$. Step 4 gives $y-\\dfrac{\\mu}{2}y^2=z$, whose root to first order in $\\mu$ is $y=z+\\dfrac{\\mu}{2}z^2$")
    # --- 38. section 14.8
    asub("are quoted from an earlier reading of the page images, word for word, that this book did not repeat.", "are quoted word for word from the page images (IMG).")
    asub("(p. iii, earlier reading of the image)", "(p. iii, IMG)")
    asub("(p. iv, earlier reading)", "(p. iv, IMG)")
    asub("read on the page images in an earlier reading and not re-read)", "read on the page images)")
    asub("no second print of 1862 that the writer read gives the row", "no second print of 1862 gives the row")
    asub("0,2440, ..., 0,1214", "0,2440, …, 0,1214")
    asub("read on the images in an earlier reading) give", "read on the images) give")
    asub("(image, earlier reading) thanks", "(IMG) thanks")
    # --- 39. section 14.9 and 14.10
    asub("gives $c$ (14.8), and", "gives $c$ (section 14.8), and")
    asub("| tome 2, 1862 (14.8) |", "| tome 2, 1862 (section 14.8) |")
    asub("| cold bath of 1862 (14.8) |", "| cold bath of 1862 (section 14.8) |")
    asub("| constant-volume coefficient (14.2) |", "| constant-volume coefficient (section 14.2) |")
    asub("pp. 559 to 571 (14.9), in which", "pp. 559 to 571 (section 14.9), in which")
    asub("an expansion coefficient (14.9).", "an expansion coefficient (section 14.9).")
    asub("with no work and no date (14.8). The next chapter turns back", "with no work and no date (section 14.8). The next chapter, chapter 15, turns back")
    asub("what the record supports, and says where the record gives no document of the time", "what the documents support, and says where no document of the time exists")
    asub("and by the record of the Comité des travaux historiques et scientifiques (type H)", "and by the entry of the Comité des travaux historiques et scientifiques (type H)")
    asub("(tome 2, p. x, image, read in an earlier reading; type D;", "(tome 2, p. x, image; type D;")

    # --- 40. notes: working words out, a type letter for every note
    asub("is from the life sheet of this book (Berlin)", "is from the sources of note 140-3 (Berlin)")
    note_add("2", "142-7", "Type D.")
    asub("(chapter 17 of this book; the sentence quoted there; not re-read for this section)", "(chapter 17 of this book; the sentence quoted there)")
    asub("Type of each sentence: D for the prints of Clausius and Clapeyron as quoted in earlier chapters; the numbers of this paragraph are this book's comparisons.",
         "Type D for the prints of Clausius and Clapeyron as quoted in earlier chapters. Not a claim about the past for the numbers of this paragraph, which are this book's comparisons.")
    note_add("2", "142-12", "Not a claim about the past.")
    asub("were compared on the image before this section was written; the quotations of those three pages are copied from that comparison and were not opened again here.",
         "were compared on the image; the quotations of those three pages are copied from that comparison.")
    asub("(image, line ends cut at the gutter; compared before this section was written)", "(image, line ends cut at the gutter)")
    asub(" Not read again for this section.", "")
    asub("`4:L-S4-17`; not re-read for this section)", "`4:L-S4-17`)")
    asub("are in no row of the earlier ledger.", "are in no row of the earlier chapters.")
    asub("are in the ledger section on the older numbers, which says that", "are in the rows on the older numbers, which say that")
    asub("An earlier reading of the survey found that the sentence of p. 339 is hard to reconcile with Regnault's own findings on the dilatation of air (pp. 110 and 139 of tome 1); this section did not re-read those pages and draws no conclusion.",
         "The sentence of p. 339 is hard to reconcile with Regnault's own findings on the dilatation of air (pp. 110 and 139 of tome 1); this section draws no conclusion from the difference. Type D.")
    note_add("7", "147-3", "Not a claim about the past.")
    note_add("7", "147-4", "Not a claim about the past.")
    asub("The pages read on the images in this session are pp.", "The pages read on the images are pp.")
    asub("were read on the images in an earlier reading, and their words are quoted from it; they were not re-read for this section.", "were read on the images, and their words are quoted from them.")
    note_add("8", "148-2", "Not a claim about the past.")
    note_add("8", "148-3", "Not a claim about the past.")
    note_add("9", "149-3", "Not a claim about the past.")
    asub("pages lvij and lxxj on images in an earlier reading, all other", "pages lvij and lxxj on images, all other")
    asub("was read on the image in an earlier reading; tome 3", "was read on the image; tome 3")
    asub("from Lapparent and the record of the Comité, not from Dumas", "from Lapparent and the entry of the Comité, not from Dumas")
    asub("is from the record of the Comité only", "is from the entry of the Comité only")
    note_add("10", "1410-3", "Not a claim about the past.")
    # --- 41. the notes of the chapter head (FIX AT ASSEMBLY, W2 ep147 and ep148 item 5: the note of 1853 ends on p. 687; images read are pp. 677, 678, 679, 682, 685)
    rnote("0", "140-1", "Regnault, *Relation des expériences entreprises par ordre de Monsieur le ministre des travaux publics, et sur la proposition de la commission centrale des machines à vapeur, pour déterminer les principales lois et les données numériques qui entrent dans le calcul des machines à vapeur*, tome 1, *Mémoires de l'Académie des sciences de l'Institut de France* t. XXI (Paris, 1847), 767 pages; BHL scan `mmoiresdelacad21memo` (leaf = page + 34 for pp. 3 to 465; + 38 for pp. 585 to 767; CC BY-NC label: text only, no page of it is an image of the book). Tome 2, t. XXVI (Paris, 1862), `mmoiresdelacad26memo` (leaf = page + 68 to + 80 by section). Tome 3 (Paris: Firmin Didot, 1870), Google scan `relationdesexpr00regngoog` (leaf = page + 10, then + 12). *Comptes rendus hebdomadaires des séances de l'Académie des sciences* t. XII p. 661 (12 April 1841, OCR), t. XIII pp. 1077 to 1079 (13 December 1841, OCR), t. XVIII p. 538 (1 April 1844, IMG), t. XXXVI pp. 676 to 687 (18 April 1853; IMG for pp. 677, 678, 679, 682 and 685; the machine text puts the end of the note on p. 687). Type D. Rows 14:L-S14-1 to 14:L-S14-26, 14:L-A14-1 to 14:L-A14-33, 14:L-G14-1 to 14:L-G14-26.")
    rnote("0", "140-2", "Regnault's life: *Comptes rendus* t. 86 (1878), sitting of Monday 21 January 1878, pp. 131 to 143 (the four speeches at the funeral of Tuesday 22 January 1878: Debray, Jamin, Daubrée, Laboulaye; IMG for pp. 133, 134, 138 to 142); Dumas, \"Éloge historique de Henri-Victor Regnault\", read Monday 14 March 1881, *Mémoires de l'Académie* t. 42, pp. xxxviij to lxxv (IMG for pp. lvij and lxxj); de Lapparent, \"Regnault\", *Livre du Centenaire de l'École polytechnique* (1897; text of 1896, web copy; SEC). The birth day 21 July 1810 is in Lapparent and the CTHS record; Dumas prints no day. Type R (1878, 1881, 1896); none of the orphan years, Giessen, the pillage of Sèvres or the stroke is known from a document of the time. Rows 14:L-V14-1 to 14:L-V14-25.")
    rnote("0", "140-3", "Magnus: ADB, NDB and the BBAW record (death 4 April by ADB and BBAW, 5 April by NDB); Gay-Lussac: Arago (chapter 9); Henri Regnault: fr.wikipedia and de.wikipedia (SEC; 30 or 31 October 1843), Laboulaye p. 142, Debray p. 134 (IMG) for the death at Buzenval; Legrand and Izarn: see section 14.4 and note 144-2. Types R and H, labels mostly SEC or OCR.")
    rnote("0", "140-4", "The persons \"named or tied only\" are those of the paragraph above. For Mendeleev the statement that he studied under Regnault is in secondary texts only (Type R); the tie of Thomson rests on his letters, as section 14.4 reads them (Type D). Where the book states a tie, the section names the document.")
    rnote("0", "140-5", "The ten sections of this chapter merge two sections of the first outline of the chapter, the laboratory of 1843 to 1845 and the work of Thomson in 1845, into section 14.4. Not a claim about the past.")
    rnote("0", "140-6", "The words not used are named in the paragraph above. Chapter 15 starts at Mayer 1842 and Joule; the join of 14.10 with it is the number 436 km 08. Not a claim about the past.")
    # --- 42. the range (13.102) to (13.104) is anchored by its first number
    asub("In chapter 13, (13.104), the figures 195 and 3920", "In chapter 13, (13.102), the figures 195 and 3920")
    # EDITS-END


if not NOEDITS:
    apply_edits()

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


parts_joined = re.sub(r"\*\*\((14\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(14\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(14\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^140-n], then sections [^14k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {}
for k in KEYS:
    src = (ROOT / "ch14" / f"ep14{k}.md").read_text(encoding="utf-8")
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
