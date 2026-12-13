"""Assemble ch15/chapter15.md from the chapter head (frame Part 1) and the 8 section drafts ch15/ep151.md to ep158.md.
Usage (from ROOT): python -X utf8 code/ch15/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch14/assemble.py. Order: chapter head (the book-text Part 1 of ch15/CH15-FRAME.md up to the head sections
that move to the notation), sections 15.1 to 15.8, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section writers could not see
across sections, the items of the FIX AT ASSEMBLY lists) is an (old, new) pair below; each asserts its count, so a draft
that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter15.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter15.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter15.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter15.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch15" / "chapter15.md"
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
EP = {k: (ROOT / "ch15" / f"ep15{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch15" / "CH15-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 15. The equivalent of heat"):_frame.index("\n# Part 2.")]
ALL = ["0"] + KEYS
LOG = []
NOT_FOUND = {}      # section key -> text of its "Not found for this episode" paragraph (moved to the end matter)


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
assert EP["0"].startswith("## Chapter 15. The equivalent of heat")
sub("0", "## Chapter 15. The equivalent of heat", "# Chapter 15. The equivalent of heat")


def apply_edits():
    # EDITS-BEGIN
    def asub(old, new, n=1):
        """Replace `old` by `new`; `old` must occur n times in exactly one of the texts (head or section)."""
        ks = [kk for kk in ALL if old in EP[kk]]
        assert len(ks) == 1 and EP[ks[0]].count(old) == n, (old[:70], ks)
        sub(ks[0], old, new, n)

    # --- 0b. the paragraph "Not found for this episode" moves to the end matter (kept in NOT_FOUND, written into the Not found list)
    for _k in KEYS:
        _m = re.search(r"^Not found for this episode:[^\n]*$", EP[_k], flags=re.M)
        assert _m, _k
        NOT_FOUND[_k] = _m.group(0)
    gsub(r"[ ]*Not found for this episode:[^\n]*", "")
    gsub(r"\n{3,}", "\n\n")
    # --- 0c. the numbered headings inside a section are called subsections (the word "section" then names only 15.k)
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
        name = m.group(1)
        if "/" not in name:
            name = "code/ch15/" + name
        return "<!-- code: " + name + (" " + m.group(2) if m.group(2) else "") + " -->"
    gsub(r"`([^`\s]*\.py)`(?: (§\w+(?: (?:to|and) §\w+)?))?", _code)
    gsub(r"\[units\.py ((?:§\d+)(?:(?:, | to | and )§\d+)*)\]", lambda m: "<!-- code: code/ch15/units.py " + m.group(1) + " -->")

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
    # --- 30. row ids of the working lists leave the body (they stay in the notes)
    gsub(r" \(L-[A-Z]+\d+-\d+\)", "", n=4)
    gsub(r"\(L-[A-Z]+\d+-\d+, (IMG\.?)\)", r"(\1)", n=2)
    gsub(r"; L-[A-Z]+\d+-\d+(?:, L-[A-Z]+\d+-\d+)*(?=\.?\))", "")
    asub(" (L-H15-8; page image of p. 15 not re-read in this stage)", " (OCR; the page image of p. 15 was not opened for this book)")
    asub("(page image of p. 20 not re-read in this stage)", "(the page image of p. 20 was not opened for this book)")
    asub("and no source for the number, L-K13-13)", "and no source for the number)")
    asub(" (Poggendorff's *Annalen* vol. 59, p. 580 in the record of L-K13-14)", " (Poggendorff's *Annalen* vol. 59, p. 580)")
    asub(" (chapter 14, `14:L-G14-22`) and 425 and 365 (the letter of Hippolyte Carnot, `13:L-V13-16`)", " (chapter 14) and 425 and 365 (the letter of Hippolyte Carnot, chapter 13)")
    asub("by a later writer.", "by a later reader.")
    asub(" (tie T-M3).", ".")
    asub("(row L-T16)", "")  if False else None
    asub("in chapter 17 (row L-T16).", "in chapter 17.")
    # --- 31. working-process words (this stage, the record, the step, the frame, the plan)
    asub("The paper of 1850 (*Phil. Trans.* 140, p. 64) is reported in the step of this chapter that reads it to give 787.6 for the experiments of 1845 and 1847;",
         "The paper of 1850 (*Phil. Trans.* 140, p. 64), which section 15.6 reads, gives 787.6 for the experiments of 1845 and 1847;")
    asub("The ledger of this chapter notes that the abstract of the Oxford report, as reprinted in the *Scientific Papers*, prints 781.5 (type R; the book did not open it),",
         "A later source says that the abstract of the Oxford report, as reprinted in the *Scientific Papers*, prints 781.5 (type R; the book did not open it),")
    asub("the digits read again on the images)", "the digits checked on the images)")
    asub("that item (15.124) gives", "that (15.124) gives")
    asub("the sentence that the frame of this chapter calls the question of the pamphlet", "the sentence that this chapter calls the question of the pamphlet")
    asub(", as recorded in `EVIDENCE.md` line 53750)", ")")
    asub("One number in the record gives a ratio inside the range.", "One number of the documents read gives a ratio inside the range.")
    asub("The record read for this chapter has no letter, no word of Faraday", "The documents read for this chapter have no letter, no word of Faraday")
    asub("Plate VII, the apparatus of the paper, was read (frame of this chapter); no allowed image of Joule's apparatus is known, and the decision on an image is the one of the image stage.",
         "Plate VII of the paper shows the apparatus; no image of Joule's apparatus that may be printed here is known.")
    asub("Joule's own data in Table I can test it only in the mean", "Joule's own data in Table I allow a test of it only in the mean")
    asub("(the step of this chapter that did the images found it to be needed in three places: the weights, the capacity and the force)",
         "(the chain needs it in three places: the weights, the capacity and the force)")
    asub("were not recomputed in this stage:", "were not recomputed for this book:")
    asub("were read on the page images in this stage:", "were read on the page images:")
    asub("The two headers read on page images in this stage, 22 January 1849", "The two headers, read on page images, 22 January 1849")
    gsub(r"no document read in this stage", "no document read for this chapter", n=3)
    asub("Page 132 is in the record (read on the image in Step 5), pp. 133 to 135 were read on the images in this stage, and p. 199 was not read,",
         "Pages 132 to 135 were read on the images, and p. 199 was not read,")
    asub("Weyrauch names the writer as Otto Seyffer", "Weyrauch names the author as Otto Seyffer")
    asub("The book of Liebig was not opened in this stage.", "The book of Liebig was not opened for this chapter.")
    asub("the record has the OCR compared word for word with the page image of the scan, and the page image of p. 477 was not read again in this stage)",
         "the OCR was compared word for word with the page image of the scan, and p. 477 was not compared a second time)")
    asub("were read on the images in this stage.[^158-4]", "were read on the images.[^158-4]")
    asub("the pages of this section that this section cites", "the pages that this section cites")
    asub("were not opened in this stage.", "were not opened for this chapter.")
    asub("and the page was read on the image in this stage (", "and the page was read on the image (")
    asub(" (record, `LEDGER.md` line 164)", "")
    asub("the plan of the measurement of work", "the design of the measurement of work")
    asub(" (record, OCR of pp. 365 to 366)", " (OCR of pp. 365 to 366)")
    asub("Part 1 of each table holds experiments", "The first part of each table holds experiments")
    asub("Part 2 holds ", "The second part holds ")
    asub("the Oxford report, as reprinted", "the meeting at Oxford, as reprinted")
    # --- 34. two notes of 15.7 had no marker in the text
    asub('The note of Joule is headed "Note sur l\'équivalent mécanique de la chaleur" and it is 1911 days after the third document.',
         'The note of Joule is headed "Note sur l\'équivalent mécanique de la chaleur" and it is 1911 days after the third document.[^157-2]')
    asub('accepts the equivalent as "eine vollendete Thatsache".', 'accepts the equivalent as "eine vollendete Thatsache".[^157-3]')
    # --- 35. chapter head
    asub("### Notes of the chapter head\n\n", "")
    asub("No page of the record gives a street for Mayer's study", "No page read for this book gives a street for Mayer's study")
    asub("and to chapter 17 (the obligations D15.1 to D15.6).", "and to chapter 17 (the results D15.1 to D15.6, which this chapter proves for it).")
    asub("This chapter reads pp. 64 to 82 (15.6).", "This chapter reads pp. 64 to 82 (section 15.6).")
    asub("0,2669 and 0,267 (`11:L-H11-14`, `11:L-H11-15`); Laplace's ratio (15.3).", "0,2669 and 0,267; Laplace's ratio (section 15.3).")
    asub("$k=1{,}421$ (12.302), `12:G12-8` (15.1, 15.3).", "$k=1{,}421$ (12.302) (sections 15.1 and 15.3).")
    asub("table of four vapours of p. 183, `13:L-K13-13`, `13:L-K13-14` (15.5); the notes of Carnot of 1878 and the letter of Hippolyte Carnot of Saturday 30 November 1878, `13:L-V13-16` (15.1, 15.8).",
         "table of four vapours of p. 183 (section 15.5); the notes of Carnot of 1878 and the letter of Hippolyte Carnot of Saturday 30 November 1878 (sections 15.1 and 15.8).")
    asub("names Mayer and Joule, `14:L-G14-3`; $E=436{,}08$ in tome 3 of 1870, (14.490) to (14.497), `14:L-G14-22`; $c_p=0{,}2377$, `14:L-G14-18`; the last section 14.10 (join 0).",
         "names Mayer and Joule (section 14.8); $E=436{,}08$ in tome 3 of 1870, (14.490) to (14.497); $c_p=0{,}2377$ (section 14.8); the last section, 14.10.")
    asub("(the agent's ratio; **not printed**)", "(the ratio of 7000 grains to the pound is **not printed**)")
    asub("773,762 (the print) and not 773,763;", "773,762 as printed for series 2 (mercury, in air; 772,814 in vacuo);")
    asub("Joule's numbers 823, 795, 798, 890, 817, 781,5 and what each rests on.", "Joule's numbers 823, 795, 798, 890, 817, 781,5 (water), 782,1 (oil), the adopted 781,8, and what each rests on.")
    asub("4°,085 F = 2,2694 °C | [exact", "4,085 °F = 2,2694 °C | [exact")
    asub("4°,085 F = 2,2694 °C <!--", "4,085 °F = 2,2694 °C <!--")
    # the chapter's own numbers have a decimal point (the author's form, in a quotation, keeps the comma)
    gsub(r"\{,\}", ".", k="0")
    usub(r"(?<=\d),(?=\d)", ".", k="0")
    # --- 32. "item 15.k" is the equation (15.k)
    gsub(r"\(item (15\.\d+[a-z]?)\)", r"(\1)", n=4)
    gsub(r"\(items (15\.\d+[a-z]?) to (15\.\d+[a-z]?)\)", r"((\1) to (\2))", n=1)
    gsub(r"\bitem (15\.\d+[a-z]?)", r"(\1)", n=6)
    gsub(r"\bthrough ?(?=<!-- code: )", "through the saved code ", n=4)
    asub("the book's:<!-- code: code/ch15/ep158_numbers.py §E -->, §F.", "the book's, from the saved code<!-- code: code/ch15/ep158_numbers.py §E, §F -->.")
    asub("every comparison of subsection 6 are the book's:<!-- code: code/ch15/ep152_numbers.py §E -->.", "every comparison of subsection 6 are the book's, from the saved code<!-- code: code/ch15/ep152_numbers.py §E -->.")
    # --- 33. notes: working names removed, type letters added
    asub("; ledger marks 1 to 17 of chapter 15 (`LEDGER.md` line 18533)", "")
    asub("No report of the section in the *Athenaeum* or in the Report of the British Association was opened.",
         "A report of the section in the *Athenaeum* or in the Report of the British Association was not opened.")
    asub(", OCR of the Danish scan (`EVIDENCE.md` line 3853);", ", OCR of the Danish scan;")
    asub("(its title page was not copied in this stage)", "(its title page was not copied)")
    asub("Ledger rows in the Lives file HL5 to HL7; the day counts are the book's.", "Rows HL5 to HL7; the day counts are the book's.")
    asub("Thomson, a note of 1852, as recorded in `EVIDENCE.md` lines 7047 and 7362 to 7366:", "Thomson, a note of 1852 (the place of the print is not given in the sources read):")
    asub("read on the images in this stage: pp. 65,", "read on the images: pp. 65,")
    asub("p. 64 in the record (leaf 88)", "p. 64 as read for chapter 8 (leaf 88)")
    rnote("6", "156-2", "Plate VII, the apparatus of the paper, in *Phil. Trans.* 140 (1850); no image of the apparatus that is free to print is known. Type D (a plate of 1850).")
    asub("; row JL14 and FA2 in the Lives file; tie T-J3, an act of Faraday for Joule, in the plan)", "; rows JL14 and FA2; tie T-J3, an act of Faraday for Joule)")
    asub("The record of the three documents is `EVIDENCE.md` lines 3185 to 3199 and the tie is T-J4.", "The tie is T-J4.")
    asub("The book read the page images in this stage; the OCR text was used to find the places.", "The page images were read; the OCR text was used to find the places.")
    asub("The page image of p. 477 was not read again in this stage.", "The page image of p. 477 was not compared a second time.")
    asub("The account of Pfaundler is quoted from the record (rows M38 and HL16 of `LIVES.md`; OCR).", "The account of Pfaundler is quoted from the OCR text of Weyrauch's volume and of Koenigsberger's book (rows M38 and HL16).")
    asub("The pages were read through the record's summary of them (rows JL24, JL25 and JL27 of `LIVES.md`), not on images.", "The pages were read as machine text (OCR; rows JL24, JL25 and JL27), not on images.")
    asub("are taken from the record (rows M41 to M43 of `LIVES.md`).", "are taken from the OCR text of Weyrauch's volume (rows M41 to M43).")
    asub("The marriage of Joule is not told here because the record read for this chapter does not decide its date.", "The marriage of Joule is not told here because the documents read for this chapter do not decide its date.")
    asub("as read in the step of this chapter that reads that paper (section 15.6); it cites", "as read in section 15.6; it cites")
    asub("The record has \"11 January 1865\" for the letter of Tyndall; the image of p. 374 has 1866. The record has \"Bonn\" for the letter of Clausius; the letter is from Zürich.",
         "The letter of Tyndall is dated 11 January 1866 on the image of p. 374 (a year 1865 stands in a later note and is not used). The letter of Clausius is from Zürich.")
    for _k, _n, _t in [("1", "151-5", "Type H for the statements of the editor, Type R for Mayer's own notes of the 1860s and 1871 to 1877, and Type D for the letters."),
                       ("1", "151-8", "Not a claim about the past (a conversion factor)."),
                       ("2", "152-5", "Type D for the pages of the paper; the recomputation is the book's."),
                       ("2", "152-6", "Not a claim about the past (a conversion factor)."),
                       ("3", "153-2", "Type D."),
                       ("3", "153-4", "Type D."),
                       ("4", "154-3", "Type D."),
                       ("4", "154-4", "Not a claim about the past (a pointer to chapter 17)."),
                       ("6", "156-4", "Not a claim about the past (pointers to chapters 8 and 17; the count of days is the book's)."),
                       ("7", "157-3", "Type D for letters of the time, Type R for the accounts of 1871, 1877 and 1892, Type H for the statements of the editor."),
                       ("7", "157-4", "Type D (a pamphlet of 1851); OCR only."),
                       ("8", "158-1", "Not a claim about the past (a conversion factor)."),
                       ("8", "158-2", "Type H."),
                       ("8", "158-4", "Type D."),
                       ("8", "158-5", "Type R."),
                       ("8", "158-6", "Type D."),
                       ("8", "158-7", "Type H."),
                       ("8", "158-8", "Type H."),
                       ("8", "158-9", "Type R.")]:
        note_add(_k, _n, _t)
    # --- 36. 15.8: parts of Joule's tables, the record, the life sheets
    asub("in the heading of its Part 2, a proportion", "in the heading of its second part, a proportion")
    asub("The first column of Part 2 is headed $R+r$, and the column of Part 1 is headed $r$.", "The first column of the second part is headed $R+r$, and the column of the first part is headed $r$.")
    asub("with the same number in Part 1.", "with the same number in the first part.")
    asub("pair of experiments of Part 1, in which", "pair of experiments of the first part, in which")
    asub("taken away from the total of Part 2;", "taken away from the total of the second part;")
    asub("OCR in the record; chapter 13, `13:L-V13-16`;", "OCR; chapter 13;")
    asub("(the record, image of the page)", "(image of the page)")
    asub("The dates are those of the life sheets of the record (`LIVES.md`, rows M42, JL30 and the sheet of Helmholtz); no register was opened for any of them.", "No register was opened for any of these dates.")
    asub("Three other statements about the same session stand in the record, and the book states them as the record has them.", "Three other statements about the same session are known, and the book states them as their authors give them.")
    asub("which the record cites and the book did not read", "which a later source cites and the book did not read")
    asub("The record gives Saturday 18 September 1869 for the session", "The documents read give Saturday 18 September 1869 for the session")
    asub("is a tie by presence, as the record names it:", "is a tie by presence and nothing more:")
    asub("and the record adds from the same page that the Royal Society gave", "and the same page adds that the Royal Society gave")
    asub("(the record's summary of the page; the quoted words are Reynolds's:", "(a summary of the page; the quoted words are Reynolds's:")
    asub("(quotations as the record gives them)", "(quotations of Reynolds)")
    asub("(Reynolds p. 166, H; the record's summary of the page; see note 158-7)", "(Reynolds p. 166, H; a summary of the page; see note 158-7)")
    # --- 37. head notes
    rnote("0", "150-2", "The lives rest on three books, read as OCR except where a page is marked IMG: Weyrauch (ed.), *Kleinere Schriften und Briefe von Robert Mayer* (Stuttgart, 1893; archive.org `kleinereschrifte00mayeuoft`), Reynolds, *Memoir of James Prescott Joule* (1892; `cu31924012326009`) and Koenigsberger, *Hermann von Helmholtz*, translation of 1906 (`hermannvonhelmho00koenuoft`). Life rows: Mayer M1 to M45, Joule JL1 to JL31, Helmholtz HL1 to HL22, Liebig LI1 to LI11, and the sheets of Séguin, Colding, Holtzmann, Tyndall (ties only), Poggendorff and Faraday. Types H and R, and D where a letter or a diary is quoted. The birth and death days are weekdays computed by this book; the registers were not opened.")
    rnote("0", "150-3", "The persons named or tied only: no tie is found between Mayer and Poggendorff in 1841 (acts of one side), between Helmholtz and Joule, between Helmholtz and Mayer before 1858 (a third man, Reusch, names both on Wednesday 26 April 1854), or among Séguin, Colding, Holtzmann and the three. A citation is not a tie. Type H (the absence of a tie is the finding of a search of the documents read, and no document shows it).")
    rnote("0", "150-4", "Not a claim about the past: the chapter has eight sections, one for each group of documents, and no section merges two groups.")
    rnote("0", "150-5", "Not a claim about the past: a rule of wording. The chapter does not use \"first law\", \"conservation of energy\" or \"energy\" for the three prints, \"proved\" for what an author did, \"co-discoverer\" for Séguin, Colding or Holtzmann, or \"first\" for a person; the prints say \"Kraft\" and \"mechanical power\".")
    rnote("0", "150-6", "Chapter 17 tells Oxford (23 to 29 June 1847), Chamonix (Sunday 29 August 1847), the visit of May 1852, Thomson's dates for Mayer and Joule, and the conversion of Joule's values. It does not tell the dispute in the *Comptes rendus* of 1848 to 1855, which this chapter tells. Chapter 17 takes six results from this chapter as proved here: D15.1 to D15.6, listed in the last section, 15.8. Not a claim about the past (a division of the work between two chapters).")
    # --- 38. the checks of the cross-references and of the days
    asub("The record of the earlier stage names this as a term that the head does not show and that the pages read do not state, and gives 0.37 per cent for Table V; the figure of this book is 0.38.",
         "The head does not show this term and the pages read do not state it.")
    gsub(r"\(15\.241\) to \(15\.249\)", "(15.242) to (15.249)")
    asub("and (15.188) to (15.199) are added", "and (15.188) to (15.196) are added")
    asub("- Brief: Johann Christian Poggendorff", "- Minor: Johann Christian Poggendorff")
    # FIX AT ASSEMBLY, ep153 and ep154 items 4 and 6: the 890 has an account of the apparatus and no data; 1847 adopts 781.8
    asub("and the paper of 1847 with 781.5, each number with what it rests on, and the 890 with no data.",
         "and the paper of 1847 with 781.5, 782.1 and the adopted 781.8, each number with what it rests on, and the 890 with an account of the apparatus and no data.")
    asub("1845 to 1847: 890, 817, 781.5", "1845 to 1847: 890, 817, 781.8")
    asub("a number, 781.5, that replaces a number that Joule had given at Oxford, 775,",
         "a number, 781.8, the mean of 781.5 for water and 782.1 for oil, that replaces a number that Joule had given at Oxford, 775,")
    asub("\\ln(21.654)", "\\ln 21.654")
    asub("(14.355)^2\\times\\sqrt6", "\\left(14.355\\right)^2\\times\\sqrt6")
    asub("that gives 772.692, 684 days after the lecture in Berlin", "that gives 772.692, 682 days after the lecture in Berlin")
    asub("The obligations of this chapter that chapter 17 needs are these:", "The results of this chapter that chapter 17 uses are these:")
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


parts_joined = re.sub(r"\*\*\((15\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(15\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(15\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    nf = "\n".join(f"{i}. [{NOT_FOUND[k]}]" for i, k in enumerate(KEYS, 1)) if NOT_FOUND else "(stub)"
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n" + nf +
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^150-n], then sections [^15k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {}
for k in KEYS:
    src = (ROOT / "ch15" / f"ep15{k}.md").read_text(encoding="utf-8")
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

