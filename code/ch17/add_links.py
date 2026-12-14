r"""Add online links to the sources named in the notes of ch17/chapter17.md.
Each identifier below is from the record (EVIDENCE.md, LEDGER.md, ch17/FIXES.md) or was found by the archive.org
search API on 10 Dec 2026 and checked with the metadata API (title, volume, issue) and the page-number file.
A page link (/page/N) is added only when the cited page is inside the page range of that scan.
Usage: python code/ch17/add_links.py   (idempotent: a title already inside [...](...) is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch17" / "chapter17.md"
AO = "https://archive.org/details/"
# scan id -> (first page, last page) of the printed page numbers (None: no page link)
RANGE = {
 "sim_annalen-der-physik_1850_79_3": (338, 480), "sim_annalen-der-physik_1850_79_4": (482, 578),
 "sim_annalen-der-physik_1850_81_9": (3, 176), "sim_annalen-der-physik_1850_81_10": (179, 319),
 "sim_annalen-der-physik_1850_81_11": (322, 480), "sim_annalen-der-physik_1851_82_2": (163, 336),
 "sim_annalen-der-physik_1851_82_3": (338, 459), "sim_annalen-der-physik_1851_83_5": (3, 195),
 "transactionsofro20royal": (2, 668), "transactionsofro16roy": (2, 652),
 "londonedinburghp23lond": (3, 552), "londonedinburg3371850lond": (3, 552), "londonedinburghd02lond": (3, 579),
 "londonedinburghp01maga": (2, 592), "londonedinburghp11maga": (2, 560), "londonedinburghp33lond": (5, 560),
 "mmoiresdelacad21memo": (4, 767), "lifeofwilliamtho01thomuoft": (3, 583), "miscellaneoussci00rank": (2, 567),
 "scientificpapers01joul": (3, 657), "dictionaryofnati47stepuoft": (8, 442),
}
ANN = {"79": ["sim_annalen-der-physik_1850_79_3", "sim_annalen-der-physik_1850_79_4"],
       "81": ["sim_annalen-der-physik_1850_81_9", "sim_annalen-der-physik_1850_81_10", "sim_annalen-der-physik_1850_81_11"],
       "82": ["sim_annalen-der-physik_1851_82_2", "sim_annalen-der-physik_1851_82_3"],
       "83": ["sim_annalen-der-physik_1851_83_5"]}
PRSE = "per_proceedings-of-the-royal-society-of-edinburgh_proceedings-of-the-royal-socie"
def page_after(text, end):
    m = re.match(r"[^;]{0,90}?\bp\. (\d+)", text[end:])
    return int(m.group(1)) if m else None
def link(sid, pg):
    r = RANGE.get(sid)
    if (sid, pg) in OVERRIDE:
        return AO + sid + "/page/" + OVERRIDE[(sid, pg)]
    return AO + sid + (f"/page/{pg}" if r and pg and r[0] <= pg <= r[1] else "")
def annalen(m, text):
    pg = page_after(text, m.end())
    for sid in ANN[m.group("vol")]:
        lo, hi = RANGE[sid]
        if pg and lo <= pg <= hi:
            return link(sid, pg)
    no = re.match(r"[^;]{0,20}?No\. (\d+)", text[m.end():])
    if no:
        sid = f"{ANN[m.group('vol')][0].rsplit('_', 1)[0]}_{no.group(1)}"
        if sid in RANGE:
            return link(sid, None)
    return None
def fixed(sid):
    return lambda m, text: link(sid, page_after(text, m.end()))
def url(u):
    return lambda m, text: u
RULES = [
 (r"\*Réflexions sur la puissance motrice du feu[^*]*\*", url(AO + "bub_gb_QX9iIWF3yOMC")),
 (r"\*Annalen(?: der Physik und Chemie)?\*,?(?: Bd\.)? (?P<vol>79|81|82|83)(?: \(18(?:50|51)\))?(?!, Inhalt)", annalen),
 (r"\*(?:Trans\. RSE|Transactions of the Royal Society of Edinburgh)\* XX\b", fixed("transactionsofro20royal")),
 (r"\*(?:Trans\. RSE|Transactions of the Royal Society of Edinburgh)\* XVI\b", fixed("transactionsofro16roy")),
 (r"\*(?:Phil\. Mag\.|Philosophical Magazine)\* ser\. 3, vol\. 23\b", fixed("londonedinburghp23lond")),
 (r"\*(?:Phil\. Mag\.|Philosophical Magazine)\* ser\. 3, vol\. 33\b", fixed("londonedinburghp33lond")),
 (r"\*(?:Phil\. Mag\.|Philosophical Magazine)\* ser\. 3, vol\. 37\b", fixed("londonedinburg3371850lond")),
 (r"\*(?:Phil\. Mag\.|Philosophical Magazine)\* ser\. 4, vol\. 1\b", fixed("londonedinburghp01maga")),
 (r"\*(?:Phil\. Mag\.|Philosophical Magazine)\* ser\. 4, vol\. 2\b", fixed("londonedinburghd02lond")),
 (r"\*(?:Phil\. Mag\.|Philosophical Magazine)\* ser\. 4, vol\. 11\b", fixed("londonedinburghp11maga")),
 (r"\*Edinburgh New Philosophical Journal\* XLVII", url(AO + "sim_the-edinburgh-new-philosophical-journal_april-1849-october-1849_47")),
 (r"\*Mémoires de l'Académie royale des sciences de l'Institut de France\* XXI", fixed("mmoiresdelacad21memo")),
 (r"\*Journal de l'École Royale Polytechnique\*", url("https://academicweb.nd.edu/~powers/ame.20231/clapeyron1834.pdf")),
 (r"\*Phil\. Trans\.\* 140 \(1850\)", url("https://doi.org/10.1098/rstl.1850.0004")),
 (r"\*(?:The )?Life of William Thomson(?:, Baron Kelvin of Largs)?\*(?=[^;]{0,30}vol\. 1\b)", fixed("lifeofwilliamtho01thomuoft")),
 (r"\*(?:The )?Life of William Thomson(?:, Baron Kelvin of Largs)?\*(?=[^;]{0,30}vol\. 2\b)", url(AO + "lifeofwillthom02thomrich")),
 (r"\*Miscellaneous Scientific Papers\*", fixed("miscellaneoussci00rank")),
 (r"\*Mathematical and Physical Papers\*(?: vol\. 1\b)?", url(AO + "india.history.resource.92752")),
 (r"\*Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen\* 35", url(AO + "per_abhandlungen-der-koniglichen-gesellschaft-der_1889_35")),
 (r"\*Revue des questions scientifiques\* 27", url(AO + "revuedesquestion00soci_25")),
 (r"\*(?:Proc\. RSE|Proceedings of the Royal Society of Edinburgh)\*,? (?:vol\. )?2, No\. 35", url(AO + PRSE + "_1849-1850_2_35")),
 (r"\*(?:Proc\. RSE|Proceedings of the Royal Society of Edinburgh)\*,? (?:vol\. )?2, [Nn]o\. 37", url(AO + "per_proceedings-of-the-royal-society-of-edinburgh_proceedings-of-the-royal-society-of_1850_2_37")),
 (r"\*(?:Proc\. RSE|Proceedings of the Royal Society of Edinburgh)\*,? (?:vol\. )?3, no\. 41", url(AO + PRSE + "_1850-1851_3_41")),
 (r"\*(?:Proc\. RSE|Proceedings of the Royal Society of Edinburgh)\*,? 8\b", url(AO + PRSE + "_1873-1874_8_88")),
 (r"\*Proceedings of the Royal Society\* 21", url(AO + "per_proceedings-of-the-royal-society-of-london_proce_november-21-1872-november-27-1873_21_139")),
 (r"\*Proceedings of the Royal Society of London\* 48 \(1890\)", url(AO + "per_proceedings-of-the-royal-society-of-london_proceedings-of-the-roy_may-1-december-1-1890_48")),
 (r"\*The Scientific Papers\*, vol\. 1 \(London 1884\)", fixed("scientificpapers01joul")),
 (r"\*The London, Edinburgh and Dublin Philosophical Magazine\* ser\. 4, vol\. 1\b", fixed("londonedinburghp01maga")),
 (r"\*Annalen der Physik und Chemie\* 79 \(1850\)(?=, Inhalt)", url(AO + "sim_annalen-der-physik_1850_79_index")),
 (r"\*(?:Monatsberichte der Königl\. Preuß\. Akademie der Wissenschaften zu Berlin|Bericht über die zur Bekanntmachung geeigneten Verhandlungen der Königl\. Preuss\. Akademie der Wissenschaften zu Berlin, aus dem Jahre 1850)\*", url(AO + "berichtberdiez50berl")),
 (r"Tait, \"Memoir\" \(1881\)", url(AO + "miscellaneoussci00rank")),
 (r"Thompson, \*Life\*(?=, vol\. 1\b)", fixed("lifeofwilliamtho01thomuoft")),
]
# Corrections of 2026-12-14 (code/check_links_all.py): a link /page/P is right only when the page-number file of the item has the
# page P. In scientificpapers01joul the file has no page 328 (it numbers leaves 360 to 367 as pp. 320 to 327 and leaf 373 as p. 331);
# leaf 368 shows p. 328 (page image opened and read), and the viewer index of leaf 368 is 363 (same image, MD5). A link that has
# an old target below is given the new one, so a second run changes nothing.
OVERRIDE = {("scientificpapers01joul", 328): "n363"}
CORRECT = {AO + "scientificpapers01joul/page/328": AO + "scientificpapers01joul/page/n363"}
src = P.read_bytes().decode("utf-8")      # bytes in and out: the line ends of the file stay as they are
corrected = 0
for old, new in CORRECT.items():
    corrected += src.count("](" + old + ")")
    src = src.replace("](" + old + ")", "](" + new + ")")
added = 0
def do_note(line):
    global added
    for pat, fn in RULES:
        out, pos = [], 0
        for m in re.finditer(r"(?<!\[)" + pat, line):
            u = fn(m, line)
            if not u or line[m.end():m.end() + 2] == "](":
                continue
            out.append(line[pos:m.start()] + f"[{m.group(0)}]({u})"); pos = m.end(); added += 1
        line = "".join(out) + line[pos:]
    return line
lines = [do_note(l) if l.startswith("[^17") else l for l in src.split("\n")]
P.write_bytes("\n".join(lines).encode("utf-8"))
notes = [l for l in lines if l.startswith("[^17")]
print(f"links corrected {corrected}; links added {added}; notes {len(notes)}; with a link {sum('](http' in l for l in notes)}")
