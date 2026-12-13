"""Assemble ch13/chapter13.md from the chapter head (frame Part 1) and the 9 section drafts ch13/ep131.md to ep139.md.
Usage (from ROOT): python -X utf8 code/ch13/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch12/assemble.py. Order: chapter head (the book-text Part 1 of ch13/CH13-FRAME.md up to the head sections
that move to the notation), sections 13.1 to 13.9, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section writers could not see
across sections) is an (old, new) pair below; each asserts its count, so a draft that changes makes the script stop.
The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter13.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter13.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter13.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter13.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch13" / "chapter13.md"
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
EP = {k: (ROOT / "ch13" / f"ep13{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch13" / "CH13-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 13. Carnot and Clapeyron"):_frame.index("\n---\n\n# Part 2.")]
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
assert EP["0"].startswith("## Chapter 13. Carnot and Clapeyron: the motive power of fire")
sub("0", "## Chapter 13. Carnot and Clapeyron: the motive power of fire", "# Chapter 13. Carnot and Clapeyron: the motive power of fire")


def apply_edits():
    # EDITS-BEGIN
    # --- 0. the numbered headings inside a section are called subsections (the word "section" then names only 13.k)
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
        if "/" not in name and name != "dates.py":
            name = "code/ch13/" + name
        return "<!-- code: " + name + (" " + m.group(2) if m.group(2) else "") + " -->" if name != "dates.py" else m.group(0)
    gsub(r"`([^`\s]*\.py)`(?: (\u00a7\w+(?: (?:to|and) \u00a7\w+)?))?", _code)
    gsub(r"\[units\.py (\u00a7\d)[^\]]*\]", lambda m: "<!-- code: code/ch13/units.py " + m.group(1) + " -->")

    # --- 3. a proof step is written "Step N" with a capital S: the lowercase "step N" is the working word that the check forbids
    usub(r"\bsteps (?=\d)", "Steps ")
    usub(r"\bstep (?=\d)", "Step ")

    # --- 4. "agent" in the sense of Carnot's "agens" is the working substance (quotations are not changed)
    usub(r"\bagents\b", "working substances")
    usub(r"\bagent\b", "working substance")

    # --- 5. the rows of the evidence list are called rows in the notes
    gsub(r"\bLedger ids: ", "Row ids: ")
    gsub(r"\bLedger (?=`)", "Row ")
    usub(r"\b([Tt])he ledger's\b", lambda m: m.group(1) + "he row's")
    usub(r"\bthe ledger row\b", "the row")
    usub(r"\bledger row\b", "row")
    usub(r"\b([Tt])he ledger\b", lambda m: m.group(1) + "he row")

    # --- 6. the head (the frame of the chapter was written before the sections: its corrections are applied here)
    sub("0", "- 13.1: the engines that Carnot names at pp. 6, 59 and 64, and no act of an engine builder toward Carnot.",
        "- 13.1: the engines that Carnot names at pp. 6, 103, 106 and 115 to 116, and no act of an engine builder toward Carnot.")
    sub("0", "- **From chapter 2.** The load of the atmosphere on a piston, lemma $(\\Lambda)$ and (2.3); the work of a gas on a piston, used here as $W=\\int p\\,dv$ (13.5).",
        "- **From chapter 2.** The load of the atmosphere on a piston, lemma $(\\Lambda)$ and (2.3); the work of a gas on a piston, used here as $W=\\int p\\,dv$ (13.4).")
    sub("0", "Watt's duty and the Cornish table of 1830: `4:L-H4-13` (Watt's proposal of 1778), `4:L-H4-14` (Smeaton, Chacewater, 1775), `4:L-H4-15` (Henwood 1830: about 25 million). Carnot's 56 and 30 million of 1824 have no source in the print (13.1). The indicator of 1822 is chapter 4's (13.6, test 1).",
        "Watt's duty and the Cornish table of 1830: Watt's proposal of 1778, Smeaton's engine at Chacewater in 1775 and Henwood's figure of 1830, about 25 million.[^130-8] Carnot's 56 and 30 million of 1824 have no source in the print (\u00a713.1). The indicator of 1822 is chapter 4's (\u00a713.6).")
    sub("0", "0.2669 per weight and its three values (11.140) to (11.151), `11:L-H11-14` (Carnot's 0,267 is its rounding); the ratio 1,3748 as Laplace prints it for Gay-Lussac and Welter, `11:L-S11-26`; the experiment of Clément and Desormes and Laplace's 1,354, (11.260) to (11.267), `11:L-S11-17`, `11:L-S11-21`. Carnot cites",
        "0.2669 per weight and its three values (11.140) to (11.151) (Carnot's 0,267 is its rounding); the ratio 1,3748 as Laplace prints it for Gay-Lussac and Welter; the experiment of Clément and Desormes and Laplace's 1,354, (11.260) to (11.267).[^130-9] Carnot cites")
    sub("0", "(`12:G12-2`; Clapeyron cites it, pp. 154 to 155, `13:L-K13-6`); the steam text of Arago and Dulong, 1830: 23.934 atmospheres at 224.15 degrees, (12.370) to (12.373), `12:G12-17`; Petit 1818: 17 kg m from steam against 72.2 kg m from the same heat in air, `12:G12-23`, and",
        "(Clapeyron cites it, pp. 154 to 155); the steam text of Arago and Dulong, 1830: 23.934 atmospheres at 224.15 degrees, (12.370) to (12.373); Petit 1818: 17 kg m from steam against 72.2 kg m from the same heat in air, and")
    sub("0", "$k=1{,}421$ for air (12.302), `12:G12-8`; the rise of 0°,421", "$k=1{,}421$ for air (12.302); the rise of 0°,421")
    sub("0", "Rankine's \"1·410\" is his own reduction, not Dulong's print.", "Rankine's \"1·410\" is his own reduction, not Dulong's print.")
    sub("0", "(Carnot p. 43, `13:L-T13-13`)", "(Carnot p. 43)")
    sub("0", "10 333 (the Step 6 value) gives 1.4109; neither is printed", "10 333 (a trial value that is not printed) gives 1.4109; neither is printed")
    sub("0", "Gilbert 1830 has a bushel of 84 lb (`13:L-N13-12`): 56 million", "Gilbert 1830 has a bushel of 84 lb: 56 million")
    gsub(r"pp\. 73 to 78", "pp. 73 to 79", k="0")
    sub("0", "and uses only the constants of <!-- code: code/ch13/ch13_modern_values.py --> (NIST SP 811 Appendix B.8 and B.9)",
        "and uses only the constants of the saved code <!-- code: code/ch13/ch13_modern_values.py --> (NIST SP 811 Appendix B.8 and B.9)")

    # --- 7. working words outside quotations (generic)
    usub(r"An earlier script of this book's record, which took Dalton's table, gave", "A computation on Dalton's table gave")
    usub(r"\bThe script\b", "The saved code")
    usub(r"\bthe script\b", "the saved code")
    usub(r"\bscript §", "saved code §")
    usub(r"\bthe lives sheet\b", "the record of the lives")
    usub(r"\bThe lives sheet\b", "The record of the lives")
    usub(r"\blives sheet\b", "record of the lives")
    usub(r"\b([Tt])he earlier reading\b", lambda m: m.group(1) + "he image reading")
    usub(r"\ban earlier reading\b", "an image reading")
    usub(r"\bearlier reading\b", "image reading")
    gsub(r"`ch(\d\d)/chapter\d\d\.md`", lambda m: "chapter " + str(int(m.group(1))))
    gsub(r"\bLIVES\.md rows\b", "the record of the lives, rows")
    gsub(r"\bLIVES\.md\b", "the record of the lives")
    usub(r"\bthe page maps of the record\b", "the earlier lists of the pages of the record")
    usub(r"\bThe page maps and this book's reading\b", "This book's reading")
    usub(r"\bThe earlier page map of the record had read\b", "An earlier reading of the line had")
    usub(r"\b[Tt]he earlier writer's page maps\b", "The earlier lists of the pages of the record")
    usub(r"\bpage maps?\b", "list of the pages")

    # --- 8. specific rewrites: ids out of the body, frame and plan words, the corrections of the frame
    def asub(old, new, n=1):
        ks = [kk for kk in ALL if old in EP[kk]]
        assert len(ks) == 1 and EP[ks[0]].count(old) == n, (old[:70], ks)
        sub(ks[0], old, new, n)

    asub(", `4:L-H4-15`)", ")")
    asub(" in the row `13:L-T13-32`; this book did not reopen it", "; this book did not reopen it")
    asub("is recorded in the rows `13:L-T13-*`;", "is recorded in the notes of this section;")
    asub("IMG for the row `13:L-T13-10`)", "IMG)")
    asub(' The frame of this section counts "pp. 73 to 78"; the page images give 73 to 79.', "")
    asub("(Saturday 12 June, 13.1, `13:L-T13-32`, Type D)", "(Saturday 12 June, section 13.1, Type D)")
    asub("(Hertz, as the plan records it; this book did not open it)", "(Hertz, second-hand; this book did not open it)")
    asub(" (`13:L-T13-37`).", ".")
    asub("The frame gives February 1833 for the issue, from a secondary source (DSB) that this book did not check.",
         "A secondary source (DSB) gives February 1833 for the issue; this book did not check it.")
    asub("(SEC; the row `13:L-V13-3`)", "(SEC)")
    asub("(the record of the lives, `dates.py`)", "(the record of the lives)")
    asub("The date of birth is from the record of the lives;", "The date of birth is given in the record of the lives;")
    asub("; translation by this book; `13:L-T13-24`.)", "; translation by this book.)")
    asub(" (`13:L-T13-25`.) (b)", " (b)")
    asub("IMG; `13:L-T13-25` to `13:L-T13-27`; ", "IMG; ")
    asub("IMG; `13:L-T13-26`.)", "IMG.)")
    asub("IMG; `13:L-T13-27`; ", "IMG; ")
    asub("; translation by this book; `13:L-T13-28`.)", "; translation by this book.)")
    asub("; translation by this book; `13:L-V13-16`.)", "; translation by this book.)")
    span("5", "*Four corrections to the frame, made at the page images.*", "comes before (13.150).",
         "*Corrections made at the page images.* (1) The footnote on Clément is at pp. 98 and 99 of the print of 1824 (leaves 109 and 110 of the scan; the leaf is the page plus 11 <!-- code: code/ch13/ep135_dates.py \u00a7D -->). The reprint of 1878 prints it as \"p. 55\", a page that this book did not compare. The quotation of the footnote in the record stops at \"l'auteur\" and omits the last sentence, which is on p. 99 (subsection 1). (2) The date 25 January 1825 has no event in the list of dates of this section; the record of the lives gives it as a second date in circulation for the lesson (Wikipedia and Bertrand), and it is a Tuesday, which is not a lesson day under the rule of the table (subsection 2). (3) The pages of the volume of 1878 are given by their printed folios (p. 69 for the letter and p. 95 for the note), and not by the numbers of the pdf file (subsection 4). (4) The numbers of the block (13.150) to (13.157) follow the dates, so the footnote on Clément takes the reserved numbers (13.158) to (13.161) and comes before (13.150).")
    asub("(the Step 6 script on the chapter 9 data; not rerun here)", "(a computation on the chapter 9 data; not rerun here)")

    # --- 9. section 13.6: the corrections of the frame become statements of the print
    def asubre(pat, fn, n=1):
        hit = [kk for kk in ALL if re.search(pat, EP[kk])]
        assert len(hit) == 1, (pat[:60], hit)
        EP[hit[0]], c = re.subn(pat, fn, EP[hit[0]])
        assert c == n, (pat[:60], c)
        LOG.append(hit[0])

    span("6", "*Corrections to the frame, made at the page images.*", "unknown function $C$ (subsection 5).",
         "*Corrections made at the page images.* (1) The circle of \u00a7 II has two operations in contact with a body at constant temperature and two in an envelope that does not let heat through, and the print calls it \"cercle d'op\u00e9rations\" (p. 158); it is not a circle of heating at constant volume, expansion, cooling at constant volume and compression. The device with constant volume belongs to \u00a7 V, fig. 5, for any body (pp. 174 to 177). This section writes what is printed at (13.210) and (13.182). (2) The print calls \"axiome fondamental de la m\u00e9canique\" the *impossibility* of creating action \"de toutes pi\u00e8ces et sans consommation de chaleur\" (p. 163, again p. 180). The maximum is not the axiom: it is a result that the print says it has shown. (3) The letters of the memoir are $f$ and $F$ (not $g$ and $G$) in (13.192); this section writes the print's letters. (4) The relation (13.195) is printed once, at p. 186, as \"d'o\u00f9 $dQ = RC\\,\\tfrac{dv}{v}$\" (13.277), and (13.200) is not printed. The memoir prints (13.193), (13.194) and (13.199). This section derives (13.195) and (13.200) from them and labels them. (5) The proportion for iron has 0,07911 in the print, and the exact quotient is 0.07910 (13.205). (6) The line of p. 165 \"$pv = R(267 + v)$\" has the letter $v$ where the sense needs $t$ (13.224). (7) The effect of the circle does not depend on $t$ only: the print says on p. 166 that \"rien ne prouve qu'elle soit ind\u00e9pendante de la temp\u00e9rature\" and takes the dependence on $t$ as the unknown function $C$ (subsection 5).")
    asub("**(13.182) The frame's description of the circle, corrected.**", "**(13.182) The circle of \u00a7 II: two operations at constant temperature, none at constant volume.**")
    asub("The frame's (13.182) is wrong in its description. The circle of the memoir has", "The circle of the memoir has")
    asub(" [comparison by this book] The frame's (13.182) is therefore replaced by this paragraph and by the table.", "")
    asub("The frame's (13.184) calls the maximum \"the axiom\"; the print does not.", "The print does not call the maximum \"the axiom\".")
    asub("The frame's (13.186) says that the effect \"depends on $t$ only\". The print says", "The question is whether the effect \"depends on $t$ only\". The print says")
    asub("; the frame writes $g$ and $G$.", ".")
    asubre(r"The frame's \(13\.182\) describes the circle of \u00a7 II with the two constant-volume operations of this circle\. That is wrong for \u00a7 II, and it is recorded at \(13\.210\)\.",
           lambda m: "The two operations at constant volume belong to this circle of \u00a7 V and not to the circle of \u00a7 II (13.182).")
    asubre(r"\(the letter is the print's (\$[^$]+\$); the frame writes \$[^$]+\$ for the same thing\)", lambda m: "(the letter is the print's " + m.group(1) + ")")
    asubre(r"The frame's description of this law \([^)]*\) is not the print's statement, and this section quotes the print\.",
           lambda m: "This section quotes the print's statement of the law, and does not describe it as proportional to the work of the circle.")
    asub("Here they serve only to correct the frame.", "Here they serve only to settle two digits.")
    asub("The frame has 0.07910 where the print has 0,07911.", "The print has 0,07911; the exact quotient below gives 0.07910.")
    asub("**(13.195) The heat of an isothermal change of volume: derived, not printed.**", "**(13.195) The heat of an isothermal change of volume: derived here, printed once at p. 186.**")
    asub("The memoir does not print (13.195). The line that the memoir prints is the integrated form (13.230).",
         "The memoir prints (13.195) once, at p. 186, in the sentence quoted at (13.277). Where it uses the law, the line that the memoir prints is the integrated form (13.230).")
    asub("The frame labels (13.195) and (13.200) [derivation inside the model]. The labels differ, and this book keeps the frame's label in this section because the two derivations are exact inside the model of the memoir.",
         "This section labels (13.195) and (13.200) [derivation inside the model]. The two labels name different objects: the derivation, which is exact inside the model of the memoir, and the premise of the model, the conservation of heat, which was later rejected. This section keeps its label for the derivation; chapter 17 can keep its label for the premise.")
    asub("(IV.) is not printed by Clapeyron. (13.195) is derived from (13.189) and (13.194).",
         "(IV.) is printed by Clapeyron once, at p. 186, as \"d'o\u00f9 $dQ = RC\\,\\tfrac{dv}{v}$\" after $Q = R(B - C\\log p)$ (13.277); (13.195) is derived here from (13.189) and (13.194).")
    asub("Chapter 17 should say that the two relations are derived from the memoir and not read in it.",
         "Chapter 17 should say that (V.) is derived from the memoir and not read in it, and that (IV.) is read in it only at p. 186, as a consequence of the formula of p. 167.")
    asub("The frame's word rule does not allow \"Carnot's function\" for the $C$ of the memoir (13.190).",
         "This section does not call the $C$ of the memoir \"Carnot's function\" (13.190).")
    asubre(r"The two series of \$1/C\$ of p\. 185, which the print calls \"un accord assez satisfaisant\" \(the left column, 1,586 at \$t = 0\$, is the second one\), differ at \$t = 0\$ by 0,176, which is 11\.1 per cent of 1,586 \(section 13\.7\)",
           lambda m: "The two columns of p. 185, which the print calls \"un accord assez satisfaisant\" (the left column has 1,586 at $t = 0$, the right column 1,410), differ at $t = 0$ by 0,176, which is 11.1 per cent of 1,586 (section 13.7)")

    # --- 10. head notes, notes with frame words, page numbers of the volume of 1878 given as printed folios
    rnote("0", "130-5", "The join with chapter 12: the last paragraph of chapter 12 ends in 1838 with the funeral of Dulong, and the first paragraph of 13.1 takes up again his memoir of 1829 and the text of 1830. Dulong 1829: *Annales de chimie et de physique* 41, pp. 113 to 158, the head \"(Acad\u00e9mie des Sciences; s\u00e9ance du 18 mai 1828.)\" (a Sunday, `12:G12-1`); Arago and Dulong 1830, *Annales* 43, p. 108 (`12:G12-17`). Type D, IMG.")
    rnote("0", "130-6", "The words not used for the book of 1824 and the memoir of 1834 are listed in the rules of the notation (N1). Chapter 17 takes three results from this chapter and calls them D13.1 to D13.3; the labels of those results are compared at (13.207). Not a claim about the past.")
    EP["0"] = EP["0"].rstrip("\n") + "\n\n" + "\n\n".join([
        "[^130-8]: Rows: `4:L-H4-13` (Watt's proposal of 1778), `4:L-H4-14` (Smeaton, Chacewater, 1775), `4:L-H4-15` (Henwood 1830, about 25 million); `13:L-N13-12` (Gilbert 1830 and the bushel of 84 lb); `13:L-T13-13` (Carnot p. 43). Type D for the documents, as chapter 4 and section 13.1 read them.",
        "[^130-9]: Rows: `11:L-H11-14` (0.2669 per weight), `11:L-S11-26` (the ratio 1,3748), `11:L-S11-17` and `11:L-S11-21` (the experiment of Cl\u00e9ment and Desormes and Laplace's 1,354); `12:G12-2` (the compression of 1/267 of Dulong, which Clapeyron cites at pp. 154 to 155, `13:L-K13-6`), `12:G12-8` (k = 1,421 for air), `12:G12-17` (the steam text of 1830), `12:G12-23` (Petit 1818). Type D for the documents, as chapters 11 and 12 read them."]) + "\n"
    asub("Step 6 report `numbers` (`13:L-N13-1` to `13:L-N13-12`); `13:L-N13-7` (the 56 million, p. 115).", "Rows `13:L-N13-1` to `13:L-N13-12`; `13:L-N13-7` (the 56 million, p. 115).")
    asub(" The frame of this section puts the end of the footnote at p. 78; the images put it at p. 79.", " The footnote ends at p. 79 on the images.")
    asub("is this book's and is the frame's flag.", "is this book's.")
    asub("Type: comparison by this book.", "Type R (comparison by this book).")
    asub("The frame cites `13:L-T13-17` for the *Bibliographie*; that row is the letter of H. Carnot of 30 November 1878, and the *Bibliographie* is `13:L-T13-32`. The frame gives the review as \"pp. 411 to 412 (another source has 411 to 414)\"; the images give 411 to 414 (note 4).",
         "The row `13:L-T13-17` is the letter of H. Carnot of 30 November 1878, and the *Bibliographie* is `13:L-T13-32`. A secondary source gives the review as \"pp. 411 to 412\" (another source has 411 to 414); the images give 411 to 414 (note 4).")
    asub(" The frame's \"Girard's report\" form is not used.", " Type R for the *Proc\u00e8s-verbaux* (printed in the 20th century) and Type D for the review.")
    asub("The row and the frame give \"pp. 411 to 412\";", "The row and a secondary source give \"pp. 411 to 412\";")
    asub("The frame's \"DSB, secondary\" for February 1833 was not checked.", "The date February 1833 is given by the DSB, a secondary source, and was not checked.")
    asub("Changes against the frame: the footnote of Cl\u00e9ment is at pp. 98 to 99 and not \"p. 98\" alone; the Notice names the Conservatoire as a place that Carnot frequented, at pp. 75 to 76 (13.179), which the frame does not mention; the numbers of the block are not in the order of the text (Situation). The frame's (13.153) \"6 December 1824; lesson 14 on 20 January 1825 is 45 days later; 25 January 1825 is 5 days after it\" is kept as it is.",
         "The footnote of Cl\u00e9ment is at pp. 98 to 99 and not at \"p. 98\" alone; the Notice names the Conservatoire as a place that Carnot frequented, at pp. 75 to 76 (13.179); the numbers of the block are not in the order of the text (Situation). The days of (13.153) are 45 days from 6 December 1824 to 20 January 1825 (lesson 14) and 5 days from that day to 25 January 1825. Type D for the prints; the day counts are Type R.")
    asub("pp. 67, 68, 69, 77, 78, 79, 80 (pdf 84, 85, 86, 94, 95, 96, 97), the half-title (pdf 106), the plate (pdf 107) and pp. 89 to 96 and 102 (pdf 108 to 115 and 121), IMG, compared on the whole page; pp. 97 to 101 (pdf 116 to 120) were read",
         "pp. 67, 68, 69, 77, 78, 79, 80, the half-title, the plate and pp. 89 to 96 and 102, IMG, compared on the whole page; pp. 97 to 101 were read")
    asub("Carnot 1878, pdf 106 (the half-title) and pdf 107 (the plate), IMG,", "Carnot 1878, the half-title and the plate, IMG,")
    asub("\"qu'\u00e0\" against the print's \"A la v\u00e9rit\u00e9\": read at zoom 3.", "\"qu'\u00e0\" against the print's \"A la v\u00e9rit\u00e9\": read at zoom 3. Type D.")
    asub("Carnot 1878 pp. 89 to 94 (pdf 108 to 113), IMG", "Carnot 1878 pp. 89 to 94, IMG")
    asub("The row gives \"edition opened: pdf pp. 108 and 109, OCR\" for L-T13-24 and \"pdf pp. 111 to 112, OCR\" for L-T13-26; this book compared the images,",
         "The rows give the text layer (OCR) for L-T13-24 and L-T13-26; this book compared the images,")
    asub("Carnot 1878 p. 79 (pdf 96), IMG; *Revue encyclop\u00e9dique* t. LV p. 530 as read in 13.4 (`13:L-V13-17`, LEDGER section C).", "Carnot 1878 p. 79, IMG; *Revue encyclop\u00e9dique* t. LV p. 530 as read in 13.4 (`13:L-V13-17`). Type D for the Notice and the *Revue*; Type H for Hertz.")
    asub("The row for the *Comptes rendus* of 16 December 1878 (OCR) gives", "Type D for the half-title and for the *Comptes rendus* of 1878. The row for the *Comptes rendus* of 16 December 1878 (OCR) gives")

    # --- 11. the items of the agent reports, the pdf numbers, the comments of the section writers
    gsub(r"<!-- (?:Corrections to the preliminary numbered list|Corrections to statements of the preliminary|Decisions of the writer of this section).*?-->\n?", "", n=3, flags=re.S)
    asub("qui rend beaucoup plus faciles leur intelligence", "qui rendit beaucoup plus faciles leur intelligence")
    asub("a graphical representation that makes their understanding and their application much easier", "a graphical representation that made their understanding and their application much easier")
    asub("is in the row (OCR) <!-- code: code/ch13/ep135_dates.py \u00a7B -->.", "is on p. 967 of the *Comptes rendus* 87 (IMG, read in section 13.9) <!-- code: code/ch13/ep135_dates.py \u00a7B -->.")
    asub("The row records that the *Comptes rendus* of 16 December 1878 (OCR only, not compared with an image) speak of", "The *Comptes rendus* of 16 December 1878 (87, pp. 967 to 969, IMG, read in section 13.9) speak of")
    asub("The row for the *Comptes rendus* of 16 December 1878 (OCR) gives \"en quatre cahiers\";", "The row for the *Comptes rendus* of 16 December 1878 gave \"en quatre cahiers\" from the text layer; the page images of pp. 967 to 969 (section 13.9) have the same words;")
    asub(" and the pdf page is the folio plus 17 for pp. 67 to 88 <!-- code: code/ch13/ep135_dates.py \u00a7D -->.", ".")
    asub("The leaf before the text (pdf p. 106, IMG)", "The leaf before the text (IMG)")
    span("5", "The next leaf (pdf p. 107) is the plate;", "p. 95 is pdf 114.",
         "The next leaf is the plate; the text starts on the leaf after it (p. 89 of the volume, with no folio printed) and ends on p. 102, so the *Extrait* has 14 pages <!-- code: code/ch13/ep135_dates.py \u00a7D -->. This section names the pages of the volume of 1878 by their printed folios and does not use the numbers of the pages of the pdf file.")
    asub("The plate (pdf p. 107, IMG, compared at zoom 3 to 4)", "The plate (the leaf after the half-title, IMG, compared at zoom 3 to 4)")
    asubre(r"The leaf numbers of the PDF of the edition are not used in the text: the writer's renders put p\. 67 at file index 83, p\. 69 at 85, p\. 94 at 112 and p\. 95 at 113, while 13\.5 gives one more for p\. 69 and p\. 95; the printed folios on the images were used\.",
           lambda m: "The leaf numbers of the pdf of the edition are not used in the text; the printed folios on the images were used.")
    asub("pp. 92 and 93 are read in OCR only. The print of 1824 is read again on the page images", "pp. 92 and 93 are read here in OCR only, and section 13.5 compared them on the page images. The print of 1824 is read on the page images")
    asub("Where an earlier reader of this book read a page and this section did not open it again, the note says so.", "Where a page was compared in a check that this section did not repeat, the note says so.")
    asub("The other two are from an image reading, on images of English pp. 360 and 375; this section did not open those two pages again.", "The other two, on English pp. 360 and 375, were compared on the page images in a check that this section did not repeat (IMG).")
    asub("Section 13.6 found other misprints of 1834 (at pp. 165, 175 and 177), and it did not compare the English and German prints at those places; this section did not either.",
         "Section 13.6 found other misprints of 1834 (at pp. 165, 175 and 177). The same check on the images of the English print found two more misprints, at English p. 357 (the letter $v$ for $t$) and p. 366 (the letter $P$); English pp. 357, 360, 366, 373 and 375 keep the misprints of 1834 at all 6 places compared. This section did not match the two new places to the misprints of 13.6 and did not compare the German print at those places.")
    asub("was read in OCR only by the earlier reader; it has", "was compared on the page image in the same check (IMG); it has")
    asub("The earlier reader found the inverted factor (German p. 449, IMG) and the letter $z$ (German p. 584, IMG) kept as well.", "The inverted factor (German p. 449, IMG) and the letter $z$ (German p. 584, IMG) are kept as well, as the check on the images found.")
    asub("It was read in OCR only. It does not correct a misprint of 1834,", "It is at p. 586 (IMG), and the page that it corrects, p. 576, was seen on the image as well. It does not correct a misprint of 1834,")
    asub("and 1,115 in the German print (p. 580) <!--", "and 1,115 in the German print (pp. 579 and 580, IMG) <!--")
    asub("and 1,076 in the German print (p. 580).", "and 1,076 in the German print (pp. 579 and 580, IMG).")
    asub("(the earlier reader's image reading of pp. 580 and 582 was repeated)", "(pp. 580 and 582 were compared on the images twice)")
    asub("The misprints at English pp. 360 (the inverted factor) and 375 (the letter $z$ in the note) and the values on p. 371 are from an image reading of this book (pp. 360 and 375 on images, p. 371 in OCR), not opened again for this section. Type D.",
         "The misprints at English pp. 357, 360, 366 and 375 and the values on p. 371 are from a check on the page images (IMG) that this section did not repeat: all 6 places compared keep the misprints of 1834. Type D.")
    asub("the \"Berichtigung\" for p. 576 line 13 at the end (OCR); the inverted factor at p. 449 and the letter $z$ at p. 584 from an image reading on images.",
         "the \"Berichtigung\" for p. 576 line 13 at p. 586 (IMG); the inverted factor at p. 449 and the letter $z$ at p. 584 (IMG, from the check that this section did not repeat).")
    asub("the ratio \"127\" is in the print as the earlier reader recorded it); first footnote with \"Bearbeitungen\" at p. 368 of No. 3, read on the page image by the writer of chapter 17 (chapter 17, note 172-4). The earlier reader of this book read pp. 505 to 507 on images; this section did not open them again.",
         "the ratio \"127\" is in the print as the check on the images recorded it); first footnote with \"Bearbeitungen\" at p. 368 of No. 3, read on the page image for chapter 17 (chapter 17, note 172-4). Pp. 505 to 507 were compared on the images in that check, which this section did not repeat.")
    asub("pp. 169 and 189, which this section did not read again;", "pp. 169 and 189, which are read in section 13.6 and not here;")
    asub("(the ellipsis is in the record's copy; translation by this book:", "(the ellipsis is in the copy that this book read; translation by this book:")
    asub("the quoted sentence has an ellipsis in the record's copy)", "the quoted sentence has an ellipsis in the copy that this book read)")
    asub("The statement that no earlier candidacy was found is the record's: the *Comptes rendus* of 1840 to 1857 were not searched.", "The statement that no earlier candidacy was found rests on a search that did not cover the *Comptes rendus* of 1840 to 1857.")
    asub("Barbin's short biography (type H, SEC) as the record noted; it is refuted", "Barbin's short biography (type H, SEC); it is refuted")
    asub("born 6 April 1801 by the record of the Biblioth\u00e8que nationale (REC)", "born 6 April 1801 by the catalogue record of the Biblioth\u00e8que nationale (REC)")
    asub("so far as the record shows.", "so far as the documents read show.")
    asub("The record gives no sentence of Cl\u00e9ment on the maximum", "No document read gives a sentence of Cl\u00e9ment on the maximum")
    asub("The record gives the following dated facts, all from secondary sources", "The documents read give the following dated facts, all from secondary sources")
    asub("Two statements follow from the record, and no more.", "Two statements follow from these documents, and no more.")
    asub("(the count is the earlier writer's; this book saw the five pages on the images for this section)", "(the count was made in a check that this section did not repeat; this book saw the five pages on the images for this section)")
    asub("by this book and by an earlier writer of the book (note 1)", "by this book and in a check that this section did not repeat (note 1)")
    asub("An earlier reading of the line had $t$.", "A reading of the line from the list of the pages of the record has $t$.")
    asub("(pp. 153 and 154, list of the pages; the end of the sentence is on p. 154, IMG)", "(pp. 153 and 154, read from the list of the pages of the record; the end of the sentence is on p. 154, IMG)")
    asub("typed from the same appendix and not re-read for this section", "typed from the same appendix and not checked again for this section")
    asub("Page 153 was read from the list of the pages of the working folder, which is an image reading by an earlier writer of this book, and the quotations from it are labelled \"page map\".",
         "Page 153 was read from the list of the pages of the record, an image reading made before this section, and the quotations from it are labelled \"list of the pages\".")
    asubre(r"Changes against the frame: \(13\.182\) is replaced.*?\(13\.203\) quotes the law of p\. 180 in the words of the print\.",
           lambda m: "Points of the print that the numbering follows: (13.182) is the circle of \u00a7 II (two isotherms and two curves \"d'une loi inconnue\"; the circle with constant volume is \u00a7 V); (13.184) states that the axiom is the impossibility and not the maximum; (13.186) is the open question of p. 166; (13.195) is printed once, at p. 186, and (13.200) is derived and not printed; (13.205) has 0,07911; the letters of the print are $f$ and $F$, and $T$ in (13.201) to (13.203); (13.196) is at p. 171 and the inverted fraction of p. 169 is at (13.216); (13.197) goes from the sameness of $C$ to the law of equal volumes (p. 169); (13.203) quotes the law of p. 180 in the words of the print.")
    asub("This book does not say that the premise is false in a later theory; it says where the memoir uses it.", "This book does not say that the premise is false in a later theory; it says where the memoir uses it. Type D for the print; the count is Type R.")
    asub("The English print of 1837 and the German print of 1843 were not read at these lines.", "The English print of 1837 and the German print of 1843 were not read at these lines. Type D.")

    # --- 12. joins, the closing paragraph of 13.7 (the contradiction with 13.6 is removed in 13.6), last working words
    asub("was read on the image,. Pp. 75 to 80", "was read on the image. Pp. 75 to 80")
    asub("pp. 505 to 507, in the reading of an earlier reader of this book, who read the pages on images; this section did not open them again)", "pp. 505 to 507, compared on the page images in a check that this section did not repeat)")
    asub("are those of an earlier reader of the edition. The statement that the plate has no parenthesis is the earlier reader's (13.167), confirmed at display size here.", "are those of a check on the text layer that this section did not repeat. The statement that the plate has no parenthesis is that of 13.167, confirmed at display size here.")
    asub("p. 93 (OCR; the page image was not read for this section, 13.170 read p. 94 for the end of the sentence)", "p. 93 (OCR here; compared on the page image in 13.5; 13.170 read p. 94 for the end of the sentence)")
    asub("(IMG); ledger `13:L-T13-23`.", "(IMG); row `13:L-T13-23`.")
    asub("It does not say how the power depends on the two temperatures, and it gives no number.", "It does not say how the power depends on the two temperatures, and it gives no number. The pages that give numbers are in the same book of 12 June 1824, and they carry the value $k = 383/267$ of (13.40) into their arithmetic.")
    asub("The book of 13.2 and 13.3 was on sale on Saturday 12 June 1824 (13.1).", "The book of 13.2 and 13.3 was on sale on Saturday 12 June 1824 (13.1), and on Monday 14 June 1824, 2 days later, it was on the table of the Acad\u00e9mie des sciences.")
    asub("is the subject of a spoken account 42 days after that (13.4).", "is the subject of a spoken account on Monday 26 July 1824, 42 days after that (13.4).")
    asub("The next chapter, on Regnault, starts at 1840", "The next chapter, chapter 14, on Regnault, starts at 1840")
    span("7", "Two statements of earlier sections and of chapter 17 need the attention", "this section calls the columns left and right.",
         "Two statements of chapter 17 need its attention; chapter 17 is not changed here. (a) The note of chapter 17 cites pp. 167 and 173 of the memoir for (IV.) and (V.); (IV.), $dQ = RC\\,dv/v$, is printed at p. 186 (13.277), and (V.) is not printed (13.207). (b) The note of chapter 17 for its D13.3 cites p. 185; the values agree with p. 183 at three of four temperatures and with the right column of p. 185 at two (13.269). The columns of p. 185 are called left and right in this section and in (13.198).")

    # --- 13. numbers that a note names as unused are written without parentheses; (13.41) gets its display
    asub("(13.139) is unused because", "13.139 is unused because")
    asub("(13.208) to (13.230) except (13.215), which is not used", "(13.208) to (13.230) except 13.215, which is not used")
    asub("Reserved numbers used from the block (13.271) to (13.319): (13.272), (13.273), (13.275), (13.276), (13.277) and (13.278); (13.271), (13.274) and (13.279) to (13.319) are not used.",
         "Reserved numbers used from the block 13.271 to 13.319: (13.272), (13.273), (13.275), (13.276), (13.277) and (13.278); 13.271, 13.274 and 13.279 to 13.319 are not used.")
    asub("Hence $c_v/c_p = 267/383 = 0.69713$ and $c_p - c_v = 0.30287\\,c_p$ (13.41). The print has",
         "Hence\n$$ c_v/c_p = 267/383 = 0.69713, \\qquad c_p - c_v = 0.30287\\,c_p. \\tag{13.41}$$\nThe print has")

    # --- 14. Euler's number is the upright e
    asub("the series of $1 - e^{-x}$ with", "the series of $1 - \\mathrm{e}^{-x}$ with")

    # --- 15. the lists "Not found for this section" move to the end matter; the labels of the evidence are defined in N1
    asub("the English print of 1837 and the German print of 1843 at the lines of (13.224) and (13.216);", "the German print of 1843 at the lines of (13.224) and (13.216), and the English print of 1837 at the line of (13.216) (section 13.8 compared the English print at pp. 357 and 366 and did not match them to these lines);")
    asub("English pp. 360 and 375 and German pp. 449 and 584, which this section did not open again; ", "")
    asub("; at the time of writing that chapter is not yet written, and no document in the record joins Regnault", ", and no document in the record joins Regnault")
    gsub(r"[ ]*Not found for this section:[^\n]*", "")
    gsub(r"\n{3,}", "\n\n")
    usub(r"are those of the row: IMG", "are these: IMG")
    usub(r"are those of the row\.", "are these.")

    # --- 16. the head table writes the letters that the sections use
    sub("0", "$vQ_v-pQ_p=G(pv)$ and its integral $Q=g(pv)-G(pv)\\log p$", "$vQ_v-pQ_p=F(pv)$ and its integral $Q=f(pv)-F(pv)\\log p$")
    sub("0", "$\\ell=(1-\\delta/\\rho)(dp/dt)\\,C$", "$k=(1-\\delta/\\rho)(dp/dt)\\,C$")
    sub("0", "any body: $dQ=C\\,dv/\\Theta_p$", "any body: $dQ=C\\,dv/T_p$")

    # --- 17. the letters of (13.192)
    asub("(3) The letters of the memoir are $f$ and $F$ (not $g$ and $G$) in (13.192); this section writes the print's letters.", "(3) The memoir writes the two functions of (13.192) with the letters $f$ and $F$, and this section writes the print's letters.")

    # --- 18. a file name leaves the body
    asub(" (`clapeyron1834.pdf`, 1,353,441 bytes)", " (1,353,441 bytes)")
    asub("and not by the numbers of the pdf file (subsection 4)", "and not by the page numbers of the scan (subsection 4)")

    # --- 19. no search tool and no line number of another file in the body
    asub("This book grepped chapter 17 for \"Clapeyron\" and did not edit it.", "This book searched chapter 17 for \"Clapeyron\" and did not edit it.")
    asub("Chapter 17, at line 2514, calls (IV.) and (V.)", "Chapter 17 calls (IV.) and (V.)")

    # --- 20. the saved code is named in a phrase; the repeated convention sentences become pointers
    gsub(r"; the comments of the form `<!-- code: \u2026 \u00a7X -->` name its sections", "")
    gsub(r"\b(in|from|by|with|of|and|see) (?=<!-- code: )", r"\1 the saved code ")
    gsub(r"\bScripts?: (?=<!-- code: )", "Saved code for this section ")
    gsub(r"\bit runs (?=<!-- code: )", "it runs the saved code ")
    gsub(r"(?<=[;,] )(?=<!-- code: )", "the saved code ")
    gsub(r" \((<!-- code: [^>]*-->)\)", r" \1")
    gsub(r" (<!-- code: [^>]*-->)(?=[.,;:)\]])", r"\1")
    usub(r"The labels IMG, OCR and SEC are these\. Gaps are numbered", "The labels IMG, OCR and SEC are those of sections 13.5 and 13.6. Gaps are numbered")
    usub(r"A computed number is written with a decimal point and a printed number with the print's comma, so the reader can see the difference at once\.", "A computed number has a decimal point and a printed number has the decimal comma (N1 rule 12).")
    usub(r"A computed number is written with a decimal point and a printed number with the decimal comma of the print, so the reader sees which is which\.", "A computed number has a decimal point and a printed number has the decimal comma (N1 rule 12).")
    sub("9", "No result of this section is a measurement: no author in these pages measured heat, and the label [measured finding] is not used.", "As in 13.8, no result of this section is a measurement, and the label [measured finding] is not used.")
    # (13.207): statements, no advice to chapter 17, no search tool, no inventory ids
    asub("This book searched chapter 17 for \"Clapeyron\" and did not edit it. Four findings.", "Chapter 17 is not changed by this section; four places of it are compared with the memoir.")
    asub("Chapter 17 should say that (V.) is derived from the memoir and not read in it, and that (IV.) is read in it only at p. 186, as a consequence of the formula of p. 167.", "So (V.) is derived from the memoir and not read in it, and (IV.) is read in it only at p. 186, as a consequence of the formula of p. 167.")
    asub("Chapter 17 calls (IV.) and (V.) \"Clapeyron's and Clausius's form of Carnot's function\".", "The table of symbols of chapter 17 calls $C$ \"Clapeyron's and Clausius's form of Carnot's function\".")
    asub("for its R3 and R4, and this section reads", "for its two relations of Clapeyron, and this section reads")
    asub("The values of $C$ in D13.3, 0,733, 0,828, 0,897 and 0,930, are the inverses of 1,364, 1,208, 1,115 and 1,075; the memoir prints", "The values of $C$ in D13.3, 0,733, 0,828, 0,897 and 0,930, have the inverses 1,364, 1,208, 1,115 and 1,075 (this book's computation); the memoir prints")
    asub("Chapter 17 uses the word \"cycle\" for the text of Clausius, which is correct for his text. It must not use it for the text of 1824 or of 1834 (section 13.6, Situation). The numbers of chapter 17 are recorded here as read in the grep, and the differences", "The word \"cycle\" is correct for the text of Clausius, and it is not in the text of 1824 or of 1834 (section 13.6, Situation). The numbers of chapter 17 are those of its Table I, and the differences")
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


parts_joined = re.sub(r"\*\*\((13\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(13\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(13\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^130-n], then sections [^13k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {}
for k in KEYS:
    src = (ROOT / "ch13" / f"ep13{k}.md").read_text(encoding="utf-8")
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
