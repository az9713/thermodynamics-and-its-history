"""Assemble ch16/chapter16.md from the chapter head (frame Part 1) and the 6 section drafts ch16/ep161.md to ep166.md.
Usage (from ROOT): python -X utf8 code/ch16/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch15/assemble.py. Order: chapter head (the book-text Part 1 of ch16/CH16-FRAME.md up to the head sections
that move to the notation), sections 16.1 to 16.6, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section writers could not see
across sections, the items of the FIX AT ASSEMBLY lists) is an (old, new) pair below; each asserts its count, so a draft
that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter16.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter16.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter16.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter16.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch16" / "chapter16.md"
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

KEYS = [str(i) for i in range(1, 7)]
EP = {k: (ROOT / "ch16" / f"ep16{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch16" / "CH16-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 16. Thomson: an absolute scale"):_frame.index("\n# Part 2.")]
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
assert EP["0"].startswith("## Chapter 16. Thomson: an absolute scale")
sub("0", "## Chapter 16. Thomson: an absolute scale", "# Chapter 16. Thomson: an absolute scale")


def apply_edits():
    # EDITS-BEGIN
    def asub(old, new, n=1):
        """Replace `old` by `new`; `old` must occur n times in exactly one of the texts (head or section)."""
        ks = [kk for kk in ALL if old in EP[kk]]
        assert len(ks) == 1 and EP[ks[0]].count(old) == n, (old[:70], ks)
        sub(ks[0], old, new, n)

    def hline(prefix, new, k="0"):
        """Replace the whole line of text k that starts with `prefix` (exactly one such line) by `new`."""
        lines = EP[k].split("\n")
        idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
        assert len(idx) == 1, (prefix[:60], len(idx))
        lines[idx[0]] = new
        EP[k] = "\n".join(lines)
        LOG.append(k)

    # --- 0a. names that are the Account's own sections, not the subsections of a section of this chapter
    gsub(r"\bsection 38 of the Account", "§38 of the Account", n=2)
    # --- 0c. the numbered headings inside a section are called subsections (the word "section" then names only 16.k)
    for _k in KEYS:
        usub(r"\bSection (\d+)\b(?!\.\d)", r"Subsection \1", k=_k)
        usub(r"\bsections (\d+)\b(?!\.\d)", r"subsections \1", k=_k)
        usub(r"\bsection (\d+)\b(?!\.\d)", r"subsection \1", k=_k)
    # --- 1. the word "episode" is "section" (outside quotations)
    usub(r"\bepisodes\b", "sections")
    usub(r"\bepisode\b", "section")
    usub(r"\bEpisodes\b", "Sections")
    usub(r"\bEpisode\b", "Section")

    # --- 2. code files named in backquotes, and the sections of units.py in square brackets, become code comments
    def _code(m):
        return "<!-- code: " + m.group(1) + (" " + m.group(2) if m.group(2) else "") + " -->"
    gsub(r"`(code/[^`\s]*\.py)`(?: (§\w+(?:(?:, | to | and )§\w+)*))?", _code)
    gsub(r"\[units\.py ((?:§\d+)(?:(?:, | to | and )§\d+)*)\]", lambda m: "<!-- code: code/ch16/units.py " + m.group(1) + " -->")
    # --- 5. the rows of the evidence list are called rows
    gsub(r"\bRows of the record: ", "Row ids: ")
    # --- 6. "the record" names the working files of the book: the text names the documents that were read (lesson of review B of chapter 15)
    usub(r"\b([Tt])he record read does not have\b", r"\1he documents read do not have")
    usub(r"\b([Tt])he record read has\b", r"\1he documents read have")
    usub(r"\b([Tt])he record read\b", r"\1he documents read")
    usub(r"\b([Tt])he record does not\b", r"\1he documents read do not")
    usub(r"\b([Tt])he record has\b", r"\1he documents read have")
    # --- 7. working words outside quotations (generic)
    usub(r"\bThe script\b", "The saved code")
    usub(r"\bthe script\b", "the saved code")
    # --- 20. the saved code is named in a phrase (a comment alone leaves a gap in the rendered sentence)
    gsub(r"\b(in|from|by|with|of|and|see) (?=<!-- code: )", r"\1 the saved code ")
    gsub(r"\bit runs (?=<!-- code: )", "it runs the saved code ")
    gsub(r"(?<=[;,] )(?=<!-- code: )", "the saved code ")
    gsub(r" \((<!-- code: [^>]*-->)\)", r" \1")
    gsub(r" (<!-- code: [^>]*-->)(?=[.,;:)\]])", r"\1")

    # --- 30. head and sections 16.1 to 16.4 (first half): working names and wording
    asub("No page of the record gives a room", "No document read gives a room")
    asub("(a recollection, see Part 4.4).[^160-1]", "(a recollection).[^160-1]")
    asub("(no tie before 1851: Part 4.1.7)", "(no tie before 1851)")
    asub("(ether, alcohol, water, turpentine), `13:L-K13-13`, `13:L-K13-14`; the letter of Hippolyte Carnot of Saturday 30 November 1878, `13:L-V13-16`.",
         "(ether, alcohol, water, turpentine); the letter of Hippolyte Carnot of Saturday 30 November 1878.")
    asub("recompute_mu.py -->, read only)", "recompute_mu.py -->)")
    asub("the record places the abstract of the scale paper under that head, in pp. 64 to 71, and the book read only p. 64 on the image.",
         "the abstract of the scale paper is under that head, in pp. 64 to 71, and the book read only p. 64 on the image.")
    asub("a few footnote signs differ (record; the definition page of the *Proceedings* was not read on the image).",
         "a few footnote signs differ (read in the machine text of the *Proceedings*; the page with the definition was not read on the image).")
    asub("The day that the record gives for the list is Friday 17 January 1845; the day is not among",
         "The list is dated Friday 17 January 1845 with p. 97 cited as the source; the day is not among")
    asub("rows 123, 133 and 146, in the record of the Account)", "rows 123, 133 and 146 of Table II)")
    asub("in the following formula:\n$\\theta=100", "in the following formula: $\\theta=100")
    asub("The rows of Table I do not have the form", "The rows of Table I are not of the form")
    asub("the day of birth is the one that the record gives from Thompson's life of Thomson", "the day of birth is the one given by Thompson's life of Thomson")
    asub("(at 1, 20, 40, ..., 220 and 230)", "(at rows 1, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220 and 230)")
    asub("and the record says that the *Transactions* and the reprint of 1882 do not carry the correction",
         "and the *Transactions* and the reprint of 1882 do not carry the correction (not checked on an image)")
    asub("is to say what the record shows about how", "is to say what the documents show about how")
    asub("The birth dates are those of the record of chapter 17; they are not re-read here.", "The birth dates are those of chapter 17.")
    asub("(*Proc. RSE* 2, p. 244, IMG as read in the record)", "(*Proc. RSE* 2, p. 244, IMG)")
    asub("for 0°, 1°, 2°, ... 230°, in millimetres", "for each degree from 0° to 230°, in millimetres")
    asub("(OCR; the note is of 1881, type R; not re-read on the image in this section)", "(OCR; the note is of 1881, type R; not read on the image)")
    asub("(OCR, not re-read on the image)", "(OCR, not read on the image)")
    asub("(the record of chapter 14; not re-read here)", "(from chapter 14)")
    asub("The text of Regnault's table of pressures is not read again in this section, and the cause",
         "Regnault's table of pressures is not opened in this section (it is in chapter 14), and the cause")
    asub("The rows are typed in the file `code/ch16/step6-checks/account/table1.csv`; row 2 (4.946) is from the file.",
         "The rows are typed in a saved file<!-- code: code/ch16/step6-checks/account/table1.csv -->; row 2 (4.946) is from that file.")
    asub("The record says that the reprint of 1882 repeats the three entries (the record of this chapter; not re-read in this section).",
         "The reprint of 1882 repeats the three entries (read in the machine text, not on the image).")

    # --- 31. sections 16.4 (second half) to 16.6: working names and wording
    asub("The record of chapter 17 gives the values 4.969, 4.338, 3.832, 3.486 and 3.248 for article XV (not re-read here), within 0.002 of these.",
         "Chapter 17 gives the values 4.969, 4.338, 3.832, 3.486 and 3.248 for article XV, within 0.002 of these.")
    asub("(the record of the chapter; not re-read on the image)", "(from chapter 13)")
    asub("The reprint repeats the air entry (record; not re-read).", "The reprint repeats the air entry (read in the machine text, not on the image).")
    asub("(Clausius 1850, p. 507, as the record of chapter 13 has them, rows `13:L-K13-13` and `13:L-K13-14`; not re-read in this section; type D). The record of chapter 13 gives the relation",
         "(Clausius 1850, p. 507, as chapter 13 gives them; type D). Chapter 13 gives the relation")
    asub("it is not a value of the record)", "it is not a value of the Account)")
    asub("as the record of the chapter read them, the figures from the image of p. 244 and the \"439\" from the machine text of p. 243; not re-read in this section; type D).[^164-5]",
         "the figures from the image of p. 244 and the \"439\" from the machine text of p. 243; type D).[^164-5]")
    asub("with the duty 377 (the record of chapter 17; not re-read here).", "with the duty 377 (the note is read in chapter 17).")
    asub("in the note of 1851 (record of the chapter; not re-read).", "in the note of 1851 (reprint p. 155; section 16.6).")
    asub("for the values 220, 210, 200, ... of $t$, ", "for the values of $t$ from 220 down in steps of 10, ")
    asub("The differences for the steps 150° to 160°, 160° to 170°, ..., 200° to 210° are 0.3211",
         "The differences for the six intervals from 150° to 160° up to 200° to 210° are 0.3211")
    asub("for the step 210° to 220° and 0.0310 for the step 220° to 230°", "for the interval 210° to 220° and 0.0310 for the interval 220° to 230°")
    asub("at the rows 1, 20, 40, ..., 220 and 230, from 5.12", "at the rows 1, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220 and 230, from 5.12")
    asub("(p. 120, note, machine text of the record)", "(p. 120, note, machine text)")
    asub("values of this book and are not in the record. Subsection 4 reads", "values of this book and are not in the papers read. Subsection 4 reads")
    asub("(p. 575, IMG as read in the record; type D, the text of James Thomson of 1849)", "(p. 575; type D, the text of James Thomson of 1849)")
    asub("(p. 575, same record)", "(p. 575)")
    asub("the first lines on p. 575 are known in the record)", "the first lines on p. 575 are not among the words read on the image)")
    asub("(record, p. 254, IMG)", "(p. 254, IMG)")
    asub("(subsection 35, as in the record)", "(§35)")
    asub("(§57; the record reuses this sentence, and the page was not opened again in this section)", "(§57 of the paper of 1851; the sentence is not checked on an image)")
    asub("and they are not in the record: $L=333.55$", "and they are not in the papers read: $L=333.55$")
    asub("are the same in the first two printings (record).", "are the same in the first two printings (compared in the machine text).")
    asub("reprint pp. 122 to 123, machine text of the record)", "reprint pp. 122 to 123, machine text)")
    asub("of the notes at the head of the Account (p. 120, record)", "of the notes at the head of the Account (p. 120, machine text)")
    asub("in other places that the record lists (", "in other places that a comparison of the machine texts shows (")
    asub("1848 by Larmor, in the record), and no source read", "1848 by Larmor), and no source read")
    asub("type D, reused from the record and not re-opened in this section; it is not a tie", "type D, taken over without a check on the page image; it is not a tie")
    asub("The record counts ten places in Art. XLI:", "A count of the notes in the machine text finds ten places in Art. XLI:")
    asub("values of this comparison are modern values of this book and are not in the record.", "values of this comparison are modern values of this book and are not in the papers read.")
    asub("The record found the text of the Account unchanged in the reprint except in three places, none with a note:",
         "The text of the Account is unchanged in the reprint, as far as the machine text shows, except in three places, none with a note:")
    asub("(the record cuts the sentence here)", "(the quotation is cut here)")
    asub("The record of this chapter does not have Art. XLVIII.", "Art. XLVIII was not read.")
    asub("the record infers that the value 1/1696 comes from a paper of Rankine of 1850 or later, and the book does not find which. A tie between Thomson and Maxwell before 1851 has no document in the record.",
         "the note is read as taking the value 1/1696 from a paper of Rankine of 1850 or later (an inference that the book does not check), and the book does not find which. A tie between Thomson and Maxwell before 1851 has no document among those read.")
    # --- 32. a citation is no tie; translations of the French quotations; markers of notes 161-4 and 163-4
    asub("A citation is not a personal tie, and the book does not make one from a citation.[^164-1]", "A citation is no tie, and the book does not make one from a citation.[^164-1]")
    asub("The ties are citations of printed works:", "These are citations of printed works, and a citation is no tie:")
    asub("The tie is Thomson and Joule: the Account cites printed results of Joule",
         "The relation of Thomson and Joule here is a citation, and a citation is no tie: the Account cites printed results of Joule")
    asub("Regnault: cited for a \"very slight\" correction in the Note; the tie of 1845", "Regnault: cited for a \"very slight\" correction in the Note, which is no tie; the tie of 1845")
    asub("and translated in the first volume of Taylor's Scientific Memoirs, that the author has become acquainted with Carnot's theory.—W. T.\" Carnot and Thomson",
         "and translated in the first volume of Taylor's Scientific Memoirs, that the author has become acquainted with Carnot's theory.—W. T.\" (translation by this book of the French titles: *Réflexions sur la Puissance Motrice du Feu* is \"Reflections on the Motive Power of Fire\", and *Journal de l'Ecole Polytechnique* is \"Journal of the Polytechnic School\".) Carnot and Thomson")
    asub("Nous ignorons entièrement ne quoi ces essais ont consisté, si toutefois ils sont réels.\" (p. 570, IMG; the print has \"ne quoi\").",
         "Nous ignorons entièrement ne quoi ces essais ont consisté, si toutefois ils sont réels.\" (p. 570, IMG; the print has \"ne quoi\"; translation by this book: \"Successful trials, it is said, have quite recently been made in England on the development of motive power by the action of heat on atmospheric air. We are entirely ignorant of what these trials consisted in, if indeed they are real.\").")
    asub("(reprint p. 100, IMG). The page numbers and the French passage",
         "(reprint p. 100, IMG; translation by this book of the titles: \"Reflections on the Motive Power of Fire, and on the Machines Fit to Develop This Power. By S. Carnot\" and \"Reflections on the Motive Power of Fire\"). The page numbers and the French passage")
    asub("auraient besoin de l'examen le plus attentif\")", "auraient besoin de l'examen le plus attentif\"; translation by this book: \"To deny it would be to overturn the whole theory of heat ... would need the most attentive examination\")")
    asub("ont été infructueuses\"; the text of 1849 gives none.", "ont été infructueuses\" (translation by this book: \"all the attempts ... to produce perpetual motion ... have been fruitless\"); the text of 1849 gives none.")
    asub("in his \"Recherches sur la Chaleur Spécifique des Fluides Élastiques\" (p. 567, IMG), a citation",
         "in his \"Recherches sur la Chaleur Spécifique des Fluides Élastiques\" (translation by this book of the title: \"Researches on the Specific Heat of Elastic Fluids\"; p. 567, IMG), a citation")
    asub("is \"reduced from metres to feet\" and repeated in §38 of the Account.", "is \"reduced from metres to feet\" and repeated in §38 of the Account.[^161-4]")
    asub("before 2 January 1849.[^163-2]",
         "before 2 January 1849.[^163-2] A fourth statement is not one of the three layers: a recollection of Thomson, after 47 years, of a bookseller in Paris in 1845 who gave him a book of Hippolyte Carnot on a social question when he asked for Carnot's book. The *Fortnightly Review* of March 1892 told it, and this book did not open that number (Type R).[^163-4]")

    # --- 33. the notes: working names, type letters, "the record"
    asub("Named, or tied to a person above, with no sheet of their own:", "Named, or tied to a person above:")
    rnote("0", "160-1",
          'The documents of the head: Thomson, "On an Absolute Thermometric Scale", *Phil. Mag.* ser. 3 vol. 33 no. 222 (Oct. 1848) pp. 313 to 317 (`londonedinburghp33lond`, leaf = page + 14), '
          'and *Proc. Camb. Phil. Soc.* vol. 1 pp. 64 to 71 (`mathematicalpro03englgoog`, leaf = page + 10 for pp. 64 to 71; the title leaf shows "Vol. I. 1843-63" and no year); '
          'the reprint, *Math. and Phys. Papers* vol. 1 (1882), Art. XXXIX pp. 100 to 106 and Art. XLI pp. 113 to 155 (`mathematicalphys01kelv`, leaf = page + 22); '
          'Thomson, "An Account of Carnot\'s Theory of the Motive Power of Heat", *Trans. RSE* 16 part V (1849) pp. 541 to 574 (`transactionsofro16roy`, leaf = page + 42); '
          'James Thomson, *Trans. RSE* 16 pp. 575 to 580; William Thomson, *Proc. RSE* 2 pp. 267 to 271 (the leaf is page - 263: leaf 4 shows printed p. 267, read on the image) '
          'and *Phil. Mag.* ser. 3 vol. 37 pp. 123 to 127 (leaf = page + 14); *Camb. and Dublin Math. J.* 5 pp. 248 to 255 (leaf = page + 3); '
          'Thompson, *Life of Lord Kelvin* vol. 1 p. 133 (leaf 163) and vol. 2 p. 913 (leaf 359). Type D for the prints, R for the notes of 1881 and 1851, H for Thompson. '
          'Row ids: `16:L-S16-1` to `16:L-S16-12`, `16:A16-1` to `16:A16-22` (no "L-" in these ids), `16:L-F16-1` to `16:L-F16-15`, `16:L-V16-1` to `16:L-V16-30`.')
    rnote("0", "160-2",
          'The lives of the persons of the head. Sources: Thompson (1910; IMG for the pages read on the image, OCR for the rest), Larmor (Stokes Memoir 1907; Collected Papers of James Thomson 1912), '
          'the Memoir of Gordon (1877) and the Life of Forbes (1873): all OCR; types H and R, and D where a letter is quoted. '
          'The persons with a life told in the sections are William Thomson, James Thomson, Stokes, Gordon and Forbes; twelve more persons are named for their ties only. '
          'The days of birth and death are by Python<!-- code: code/ch16/units.py §1 -->; no register was opened. '
          'The death on Tuesday 17 December 1907 is supported by Thompson vol. 2 p. 1209 (IMG); Gray\'s "December 18" is not.')
    rnote("0", "160-3",
          'The persons named or tied only (Faraday, Clausius, Walter Crum, Rankine, Maxwell, Clapeyron, Joule) have, in the documents read, only the ties that the sections state; '
          'row `T-V17` lists the ties that were looked for and not found (type D by absence). A citation is no tie. '
          'A tie of the kind "Thomson asks Maxwell to make specimens" has no document: Thompson p. 199 says only that Thomson went to Cambridge '
          '"to make acquaintance with the younger men - Steele, Maxwell, and Tait amongst them", with no date (type H). This chapter does not use that tie.')
    rnote("0", "160-4",
          'The six sections, 16.1 to 16.6, are listed in the head with the years that each covers. The dates of the head are type D (prints and minutes) or type H (Thompson), '
          'as the notes of each section state. This chapter merges no two sections.')
    rnote("0", "160-5",
          'The words that the chapter does not use for the prints of 1848 to 1850 are those of the head ("first law", "conservation of energy", "entropy", "kelvin"). '
          '"Predicted" is William Thomson\'s word of 1850 and of the note of the reprint; Thompson (1910, vol. 1 p. 221) also uses the word "prediction"; '
          'James Thomson\'s print has no "predict" and says that he made no experiment (p. 577). Type D for the prints, type H for Thompson.')
    asub("the abstract of the paper under it is in pp. 64 to 71 by the record; Type D)", "the abstract of the paper under it is in pp. 64 to 71; Type D)")
    asub("and Thomson is in the record for 1848 (Type D by absence", "and Thomson is among the documents read for 1848 (Type D by absence")
    asub("the day 17 January 1845 is given in the record with p. 97 as source and was not found among the words read there.",
         "the day 17 January 1845 is cited to p. 97 and was not found among the words read there.")
    asub("(Table II, read through the record; the first printing; Type D)", "(Table II, p. 561; the first printing; read on the image in section 16.4; Type D)")
    asub("(Type D; read through the record)", "(Type D; Table II read on the image in section 16.4)")
    asub("(not opened; Type R; footnote 4)", "(not opened; Type R; note 163-4)")
    asub("William Thomson and Stokes, the record of chapter 17 (not re-read).", "William Thomson and Stokes, as in chapter 17.")
    rnote("4", "164-2",
          'Tables I and II. Files: `code/ch16/step6-checks/account/table1.csv` and `table2.csv` (231 rows each; typed from the images of pp. 560 and 561 in an earlier check of this chapter; '
          'in this section the rows 1, 36, 79, 100, 157, 231 of Table I and 21 rows of Table II, including 122 to 124, 131 to 134 and 145 to 147, were read again on the images, and all agree with the files). '
          'Other checks used: the saved code<!-- code: code/ch16/step6-checks/account/sympy_checks.py -->, the saved code<!-- code: code/ch16/step6-checks/account/recompute_mu.py --> '
          'and the saved code<!-- code: code/ch16/step6-checks/account/check_text.py -->; and the saved code<!-- code: code/ch16/ep164_numbers.py §E to §K -->, '
          'which runs the saved code<!-- code: code/ch16/units.py --> and counts its checks. Type D for the printed rows.')
    asub("(`ch14-steam.md`, read only); they are not re-read in this section. The pressures 4.600 and 4.940 mm of (16.183) are from that record.",
         "(chapter 14); they are not opened in this section. The pressures 4.600 and 4.940 mm of (16.183) are from chapter 14.")
    asub("as in the record of chapter 13 (rows `13:L-K13-13` and `13:L-K13-14`); the page was not re-read in this section. Type D. The relation $C=3.2808/\\mu$ is that of the record.",
         "as in chapter 13 (rows `13:L-K13-13` and `13:L-K13-14`); the page was not opened in this section. Type D. The relation $C=3.2808/\\mu$ is that of chapter 13.")
    asub("(p. 203 read on the image in section 16.3 and in the record of this chapter)", "(p. 203 read on the image in section 16.3)")
    asub("in every row (record of this chapter). Type D.", "in every row (compared row by row; not checked on an image). Type D.")
    asub("the cause of the three flags of Table III and the abstract.", "the cause of the three flags of Table III and the abstract. Type D for the footnote of p. 571.")
    asub("and the lines of p. 575 are those of the record, `16:L-F16-1`, `16:L-F16-2`).", "and the lines of p. 575 are quoted from rows `16:L-F16-1` and `16:L-F16-2`).")
    asub("is that of the record (`16:L-F16-13`), compared word by word", "is row `16:L-F16-13`, compared word by word")
    asub("are from the machine text of the record (`16:A16-20`). Type R for the notes", "are from the machine text (`16:A16-20`). Type R for the notes")
    asub("The modern values of (16.259) and (16.260) are values of this book and are not in the record.", "The modern values of (16.259) and (16.260) are values of this book and are not in the papers read.")
    asub("the record's rule \"page - 259\" is not right and is not used)", "a leaf rule \"page - 259\" does not fit and is not used)")
    asub("read on the image in this section and in the record); type D. The Forbes footnote", "read on the image in this section); type D. The Forbes footnote")
    asub("is in the record (`16:L-F16-7`, note).", "is in row `16:L-F16-7` (note).")
    asub("p. 221 read on the image in this section and in the record); type H", "p. 221 read on the image in this section); type H")
    asub("(reuse of the record of chapter 13 and of `16:L-F16-14`; the pages were not re-opened in this section;", "(reuse of chapter 13 and of row `16:L-F16-14`; the pages were not opened in this section;")
    asub("Read on the image in the record: pp. 103 and 105 (crops), 136, 137 and 140.", "Also read on the image (rows of this chapter): pp. 103 and 105 (crops), 136, 137 and 140.")
    asub("The modern values of (16.303) are values of this book and are not in the record.", "The modern values of (16.303) are values of this book and are not in the papers read.")
    asub("are read in machine text of the record (`16:A16-20`)", "are read in machine text (`16:A16-20`)")
    asub("the record reads E4F4 from the figure, and the book follows it.", "the figure shows E4F4, and the book follows it.")
    asub("Chapter 17 (`ch17/chapter17.md`, lines 61 to 63) states D16.1", "Chapter 17 (its list of the results taken from chapter 16) states D16.1")
    asub("\"Can Carnot's theorem stay true if heat is not conserved?\" (line 15);", "\"Can Carnot's theorem stay true if heat is not conserved?\";")

    # --- 34. decimals are not put in parentheses (a number in parentheses is a citation of a chapter); small wording
    asub("row 2 (4.946) is from that file.", "row 2, which is 4.946, is from that file.")
    asub("the row 124 of Table I (3.654):", "the row 124 of Table I, which is 3.654:")
    asub("between row 79 (4.028) and row 80 (4.018) at 78.8° gives 4.025, and between row 157 (3.451) and row 158 (3.446) at 156.8° gives 3.4495",
         "between row 79 at 4.028 and row 80 at 4.018, at 78.8°, the value is 4.025, and between row 157 at 3.451 and row 158 at 3.446, at 156.8°, it is 3.4495")
    asub("at the start (4.960 to 4.946), so", "at the start, from 4.960 to 4.946, so")
    asub("that Table II records at the whole degrees", "that Table II gives at the whole degrees")
    asub("is 778.17 times 1.8 and is not a value of the record).", "is 778.17 times 1.8 and is not a value of the Account).")
    asub("were read again on the images, and all agree with the files)", "were checked on the images, and all agree with the files)")

    # --- 35. the join with the end of section 15.8: chapter 15 names Thomson only as a member of the committee of 1870
    asub("Chapter 15 ends on numbers of Joule in the units of Thomson's work. Chapter 16 begins at the same man's definition of Monday 5 June 1848:",
         "Chapter 15 ends on the letter of Saturday 30 November 1878 and on numbers of Joule in the units of the table of (15.303); it names William Thomson only as a member of the committee of 1870 (subsection 8 of section 15.8). Chapter 16 begins at his definition of Monday 5 June 1848:")
    asub("and chapter 16 cites that table and does not convert them again. The chapter starts from a paper",
         "and chapter 16 cites that table and does not convert them again. Chapter 15 named William Thomson as a member of the committee of 1870 and gave the date of the paper of this section (subsection 8 of section 15.8). The chapter starts from a paper")

    # --- 36. repeated runs across sections (scan of 9-word runs): a later section points to the earlier one
    asub("- Brief: Lewis Gordon", "- Others with a short account: Lewis Gordon")
    sub("2", "(at rows 1, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220 and 230)", "(at the rows listed in (16.156) of section 16.3)")
    sub("4", "For each tie the source, the words and the type (D, a document of the time; R, a later recollection by the person; H, a historian) are given where the tie is used.",
        "The source and the type of each tie are given where the tie is used, as in section 16.3.")
    span("3", "as read on the page image in section 16.1: \"Having never met", "acquainted with Carnot's Theory.—W. T.\"",
         "as read on the page image and quoted in full in section 16.1: \"Having never met with the original work\"")
    span("4", "prints 13 mean values of $\\mu$ at the rows 1, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220 and 230, from 5.12 to 3.19",
         "The numbers and their sums are in section 16.3, (16.156).",
         "prints 13 mean values of $\\mu$ from 5.12 to 3.19 and five sums of 20 rows; they stand 1.0 to 3.2 per cent above Table I of the Account at the same rows (5.12 against 4.960 is 3.2 per cent). "
         "The example of a boiler at 120° and a condenser at 40° (p. 204) is 328.6 foot-pounds against $\\mathrm{II}(120)-\\mathrm{II}(40)=322.55$<!-- code: code/ch16/ep164_numbers.py §K -->. "
         "The numbers and their sums are in section 16.3, (16.156).")
    sub("3", "The footnote to §8 says that the *evolution* of heat in a conductor \"has long been known\", that Joule \"pointed out that we cannot infer from any previously-published experimental researches, the actual *generation* of heat when the current originates in electro-magnetic induction\", that Joule \"after a most careful experimental investigation with reference to this question, finds that it must be answered in the negative\", and it cites Joule's paper \"On the Calorific Effects of Magneto-Electricity, and on the Mechanical Value of Heat\", read at Cork in 1843 and printed in the *Philosophical Magazine* 23, pp. 263, 347, 435. These are the words that the abstract of the *Proceedings* uses in its correction of the note of 1848 (section 16.2, (16.69)).",
        "The footnote to §8 has the words of the footnote of the abstract that (16.69) of section 16.2 quotes: the *evolution* of heat in a conductor \"has long been known\", Joule \"pointed out\" the case of induction, and he \"finds that it must be answered in the negative\"; it cites the same paper of Joule (*Phil. Mag.* 23, pp. 263, 347, 435). These are the words that the abstract of the *Proceedings* uses in its correction of the note of 1848.")
    sub("6", "reprint p. 100 (IMG), note of Nov. 5th, 1881: \"A few months later through the kindness of my late colleague Prof. Lewis Gordon, I received a copy of Carnot's original work\"; Thompson vol. 1 p. 133 (IMG): \"Not until the end of the year 1848 did he see the book, a copy of it being sent him by Professor Lewis Gordon.\"",
        "reprint p. 100 (IMG), note of Nov. 5th, 1881: \"A few months later\" and \"I received a copy of Carnot's original work\" (quoted in full in (16.122) of section 16.3); Thompson vol. 1 p. 133 (IMG): \"Not until the end of the year 1848 did he see the book\"")
    sub("6", "The text reads (IMG): \"From three separate series of experiments, Mr Joule deduces the following numbers for the work, in foot-pounds, necessary to produce a thermic unit Fahrenheit by the compression of a gas, namely, 820, 814, 760. Multiplying these by 1·8, to get the corresponding number for a thermic unit centigrade, we find 1476, 1465, and 1368.\" The text ends: \"we should expect, from the temperature in Mr Joule's experiments, to find a number between 1369 and 1379 as the result\\*\".",
        "The text is that of (16.195) of section 16.4 (p. 568 of the first printing), with Joule's numbers 820, 814 and 760 and the products 1476, 1465 and 1368. It ends with the expected number \"between 1369 and 1379\" and the mark of a note (IMG).")
    sub("6", "**(16.309) The formula of 1881 against Table II.**", "**(16.309) The slopes of the formula of 1881 and of Table II.**")
    sub("6", "so that a reading $T$ is proportional to the sum", "so that a reading $\\theta$ is proportional to the sum")
    span("6", "With $T=100\\,II(t)/II(100)$", "both are fixed to 0 and 100 by construction.",
         "With $\\theta=100\\,\\mathrm{II}(t)/\\mathrm{II}(100)$ (this is the book's reading of the definition, with the sums of Table II, and it is a recomputation and not a table of 1848, which is not printed), "
         "the readings of Table II and the readings of (16.308) with $t\\to273+t$ are those of the table of (16.5) of section 16.1: they differ by $-0.595$ at 50° and by $+6.601$ at 230°<!-- code: code/ch16/ep166_numbers.py §C -->. "
         "The two agree at 0° and 100°, where both are fixed to 0 and 100 by construction.")
    span("1", "It reads: \"This paper was wholly founded", "according to my first and according to my second thermodynamic absolute scale.\"",
         "It says that the paper \"was wholly founded on Carnot's uncorrected theory\" and that the corrections \"do not in any way affect the absolute scale for thermometry\"; "
         "it relates the scale to a second scale in the formula $\\theta=100\\,\\dfrac{\\log t-\\log 273}{\\log 373-\\log 273}$, "
         "\"where $\\theta$ and $t$ are the reckonings of one and the same temperature, according to my first and according to my second thermodynamic absolute scale\" "
         "(the note is quoted whole in (16.308) of section 16.6).")
    sub("6", "beyond the table of (16.309):", "beyond the table of (16.5):")
    sub("6", "at any temperature; the table above is the book's computation.", "at any temperature; the table of (16.5) is the book's computation.")

    # ================= end of section edits =================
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


parts_joined = re.sub(r"\*\*\((16\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(16\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(16\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)"
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^160-n], then sections [^16k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {}
for k in KEYS:
    src = (ROOT / "ch16" / f"ep16{k}.md").read_text(encoding="utf-8")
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
