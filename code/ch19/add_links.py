r"""Add online links to the sources named in the notes of ch19/chapter19.md.
Each archive.org identifier is the one named in the reports of chapter 19 (EVIDENCE.md Part 23, report 23.3 section 1a and
the tested ids of the brief) and in ch19/img/MANIFEST.md. A link is https://archive.org/details/ID/page/nN. N is the index of
the page in the viewer (the number that the image service also takes as .../page/nN_w700.jpg); it is NOT always the leaf
number of the page-number file: in an item whose first leaf is not shown in the viewer the viewer index is the leaf minus 1.
How TABLE was made (code/ch19/check_links.py repeats it and fails on any difference):
  - Items with an ID_page_numbers.json (A3, A4, A79, PM12, PT144, T20, PAT, TH1, TH2, INST, MAN, MISC, PAMB39): the leaf of
    a page is the leaf that the file gives for that printed page (roman pages: the same, in capitals); the neighbours
    leaf-1 and leaf+1 carry page-1 and page+1; N is the viewer index whose image is the same file as the image of that leaf.
  - Items without such a file: the Proc. R. S. 21 item (PRS21: object index of the OCR layout file; p. i = 12, p. ii = 13),
    PAMB48 (N = page + 19), HIRN58 (N = page + 10 from p. 126; p. 21 and p. 22 are N = 33 and 34), HIRN62 (N = page + 28),
    HIRN65 (N = page + 22), BUL (N = page + 18). The printed page number was read on the page image for each of
    these offsets (14 images, 2026-12-14).
Usage: python code/ch19/add_links.py   (idempotent: a citation already linked is skipped)
Each rule: (note id, exact text of the note to link, item key, printed page). The first occurrence of the text in the note is linked.
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch19" / "chapter19.md"
AO = "https://archive.org/details/"
ITEMS = {
 "A3": "sim_annalen-der-physik_1856_97_3", "A4": "sim_annalen-der-physik_1856_97_4", "A79": "sim_annalen-der-physik_1850_79_3",
 "PM12": "londonedinburghd12lond", "PT144": "philosophicaltra1441roya", "T20": "transactionsofro20royal",
 "PAT": "patentsforinven92offigoog", "TH1": "lifeofwillthom01thomrich", "TH2": "lifeofwillthom02thomrich",
 "INST": "transactionsins25scotgoog", "MAN": "amanualsteameng03rankgoog", "MISC": "miscellaneoussci00rank",
 "PAMB39": "theoryofsteameng00guyorich", "PAMB48": "thoriedesmachin01pambgoog", "HIRN58": "recherchessurlq00hirngoog",
 "HIRN62": "expositionanaly00hirngoog", "HIRN65": "bub_gb_JY1EKAwlbToC", "BUL": "bulletindelasoc263fragoog",
 "PRS21": "per_proceedings-of-the-royal-society-of-london_proce_november-21-1872-november-27-1873_21_139",
}
RULES = [
 ("190-1", "*Annalen der Physik und Chemie* 97, No. 3 pp. 441 to 476", "A3", "441"),
 ("190-1", "No. 4 pp. 513 to 558", "A4", "513"),
 ("190-1", "*Phil. Mag.* ser. 4 vol. 12 pp. 241, 338 and 426", "PM12", "241"),
 ("190-1", "*Phil. Trans.* 144 pp. 115 to 175", "PT144", "115"),
 ("190-1", "*Trans. RSE* 20 pp. 180 to 183, 195 to 204 and 575", "T20", "180"),
 ("190-1", "Bulletin 133 of the Société industrielle de Mulhouse", "BUL", "137"),
 ("190-1", "Patent No. 1416 in the volume of abridgments of 1873 (p. 182)", "PAT", "182"),
 ("190-1", "vol. 1 p. 349", "TH1", "349"),
 ("190-1", "vol. 2 p. 1275", "TH2", "1275"),
 ("190-1", "*Transactions of the Institution of Engineers in Scotland* vol. 1 pp. 105 to 115", "INST", "105"),
 ("191-1", "*Transactions of the Royal Society of Edinburgh* 20, p. 180", "T20", "180"),
 ("191-1", "the same volume, p. 195", "T20", "195"),
 ("191-2", "Pp. 79 to 82", "PAMB39", "79"),
 ("191-2", "pp. 99 to 105", "PAMB39", "99"),
 ("191-2", "pp. vi to viii", "PAMB39", "vi"),
 ("191-2", "197 and 198", "PAMB39", "197"),
 ("191-3", "p. 147", "T20", "147"),
 ("191-3", "p. 194", "T20", "194"),
 ("191-3", "p. 195", "T20", "195"),
 ("191-4", "Pp. 321 to 324", "PAMB48", "321"),
 ("191-5", "*Trans. RSE* 20, p. 182", "T20", "182"),
 ("191-6", "Pambour 1839, pp. 197 and 198", "PAMB39", "197"),
 ("191-7", "Pambour 1839, p. vii and p. viii", "PAMB39", "vii"),
 ("191-7", "Rankine, *Trans. RSE* 20, p. 200", "T20", "200"),
 ("191-8", "*Annalen der Physik* 79, p. 391", "A79", "391"),
 ("192-1", "\"AIR, GAS, AND OTHER\" (p. 182)", "PAT", "182"),
 ("192-1", "\"MOTIVE POWER ENGINES.\" (p. 183)", "PAT", "183"),
 ("192-2", "vol. 1 p. 349", "TH1", "349"),
 ("192-2", "vol. 2 p. 1275", "TH2", "1275"),
 ("192-5", "p. xxii", "MISC", "xxii"),
 ("192-6", "preface p. vi", "MAN", "vi"),
 ("192-6", "art. 275 pp. 370 and 371", "MAN", "370"),
 ("192-6", "art. 289 p. 405", "MAN", "405"),
 ("192-6", "*Proceedings of the Royal Society of London* 21 (1872 to 1873), p. ii", "PRS21", "ii"),
 ("193-1", "*Philosophical Transactions of the Royal Society of London* 144 (1854), pp. 115 to 175", "PT144", "115"),
 ("193-3", "Rankine 1854, p. 147", "PT144", "147"),
 ("193-4", "Rankine 1854, p. 149", "PT144", "149"),
 ("193-5", "Rankine 1854, p. 149", "PT144", "149"),
 ("193-6", "Rankine 1854, p. 137", "PT144", "137"),
 ("193-7", "Rankine 1854, pp. 162 to 164", "PT144", "162"),
 ("193-8", "Rankine 1854, p. 167", "PT144", "167"),
 ("193-9", "Rankine 1854, p. 165", "PT144", "165"),
 ("193-10", "Rankine 1854, p. 165", "PT144", "165"),
 ("193-11", "Rankine 1854, p. 162", "PT144", "162"),
 ("193-12", "Rankine 1854, p. 159", "PT144", "159"),
 ("193-13", "Rankine 1854, p. 166", "PT144", "166"),
 ("193-14", "Rankine 1854, p. 167", "PT144", "167"),
 ("193-15", "Rankine 1854, pp. 168 to 170", "PT144", "168"),
 ("193-16", "Rankine 1854, pp. 170 and 171", "PT144", "170"),
 ("194-1", "Bulletin 133 of the Société industrielle de Mulhouse, Tome XXVII, pp. 137 to 140", "BUL", "137"),
 ("194-2", "Hirn 1858: pp. 21 and 22", "HIRN58", "21"),
 ("194-2", "Hirn 1865: pp. 44 to 47 and p. 140", "HIRN65", "44"),
 ("194-4", "p. 44 of the book of 1865", "HIRN65", "44"),
 ("194-5", "pp. 44 to 46 of the book of 1865", "HIRN65", "44"),
 ("194-7", "Bulletin 133 p. 139", "BUL", "139"),
 ("194-8", "Hirn 1865 p. 140", "HIRN65", "140"),
 ("195-1", "*Annalen der Physik und Chemie*, Volume 97 (1856), Number 3, pp. 441 to 476", "A3", "441"),
 ("195-3", "pp. 448 and 449", "A3", "448"),
 ("195-3", "the footnote of p. 444", "A3", "444"),
 ("195-4", "pp. 442 and 443", "A3", "442"),
 ("195-5", "pp. 541 to 558 of Number 4", "A4", "541"),
 ("195-7", "pp. 469 and 470", "A3", "469"),
 ("196-1", "Number 4 of 1856", "A4", "513"),
 ("196-2", "p. 514", "A4", "514"),
 ("196-3", "on p. 520", "A4", "520"),
 ("196-4", "p. 528", "A4", "528"),
 ("196-5", "p. 555", "A4", "555"),
 ("196-6", "pp. 550 to 552", "A4", "550"),
 ("196-7", "p. 547", "A4", "547"),
 ("197-1", "the first page of the report (p. 126)", "HIRN58", "126"),
 ("197-2", "the first series (p. 126)", "HIRN58", "126"),
 ("197-3", "The sentence of p. 132", "HIRN58", "132"),
 ("197-4", "the image of p. 133", "HIRN58", "133"),
 ("197-6", "Pages 135 and 136", "HIRN58", "135"),
 ("198-1", "*Proceedings of the Royal Society* 21 (1872 to 1873)", "PRS21", "i"),
 ("198-1", "(pp. 1 and 2)", "INST", "1"),
 ("198-1", "the head of the Seventh Meeting (p. 105)", "INST", "105"),
 ("198-1", "the discussion (p. 115)", "INST", "115"),
 ("198-1", "the election (p. 134)", "INST", "134"),
 ("198-2", "*Proc. R. S.* 21, p. i", "PRS21", "i"),
 ("198-3", "Vol. 1, p. 1", "INST", "1"),
 ("198-3", "p. 2", "INST", "2"),
 ("198-4", "Vol. 1, p. 134", "INST", "134"),
 ("198-5", "*Proc. R. S.* 21, p. ii", "PRS21", "ii"),
 ("198-6", "Vol. 1, p. 105", "INST", "105"),
 ("198-6", "p. 115", "INST", "115"),
 ("198-7", "Vol. 1, p. 115", "INST", "115"),
 ("198-7", "Hirn, 1865, p. 140", "HIRN65", "140"),
 ("199-1", "Preface, p. vi", "MAN", "vi"),
 ("199-2", "Preface, p. vi", "MAN", "vi"),
 ("199-3", "P. xxxi", "MAN", "xxxi"),
 ("199-3", "P. xxx was", "MAN", "xxx"),
 ("199-4", "Pp. 227 and 228", "MAN", "227"),
 ("199-5", "Pp. 308 and 309", "MAN", "308"),
 ("199-6", "P. 319 (art. 251)", "MAN", "319"),
 ("199-7", "p. 342", "MAN", "342"),
 ("199-8", "Table IV (p. 560)", "MAN", "560"),
 ("199-8", "p. 237", "MAN", "237"),
 ("199-9", "P. 386 (art. 283)", "MAN", "386"),
 ("199-11", "P. 300 (art. 236)", "MAN", "300"),
 ("199-12", "p. 310 of the *Manual*", "MAN", "310"),
 ("1910-1", "Manual pp. 397, 398 and 399", "MAN", "397"),
 ("1910-2", "Manual p. 300 (art. 236)", "MAN", "300"),
 ("1910-2", "P. 386 (art. 283)", "MAN", "386"),
 ("1910-3", "Manual p. 404", "MAN", "404"),
 ("1910-4", "Manual pp. 404 to 406", "MAN", "404"),
 ("1910-5", "Manual p. 406", "MAN", "406"),
 ("1910-6", "Manual pp. 406 and 407", "MAN", "406"),
 ("1910-7", "The book of 1865, pp. 44 to 47", "HIRN65", "44"),
 ("1910-8", "The book of 1865, p. 56", "HIRN65", "56"),
 ("1910-9", "The book of 1862, pp. 50 and 226", "HIRN62", "50"),
]
# (item key, printed page) -> viewer index N; the output of code/ch19/check_links.py --table (checked 2026-12-14)
TABLE = {
    ('A3', '441'): 104,
    ('A3', '442'): 105,
    ('A3', '444'): 107,
    ('A3', '448'): 111,
    ('A3', '469'): 132,
    ('A4', '513'): 0,
    ('A4', '514'): 1,
    ('A4', '520'): 7,
    ('A4', '528'): 15,
    ('A4', '541'): 28,
    ('A4', '547'): 34,
    ('A4', '550'): 37,
    ('A4', '555'): 42,
    ('A79', '391'): 54,
    ('BUL', '137'): 155,
    ('BUL', '139'): 157,
    ('HIRN58', '21'): 33,
    ('HIRN58', '126'): 136,
    ('HIRN58', '132'): 142,
    ('HIRN58', '133'): 143,
    ('HIRN58', '135'): 145,
    ('HIRN62', '50'): 78,
    ('HIRN65', '44'): 66,
    ('HIRN65', '56'): 78,
    ('HIRN65', '140'): 162,
    ('INST', '1'): 18,
    ('INST', '2'): 19,
    ('INST', '105'): 122,
    ('INST', '115'): 132,
    ('INST', '134'): 151,
    ('MAN', 'vi'): 9,
    ('MAN', 'xxx'): 33,
    ('MAN', 'xxxi'): 34,
    ('MAN', '227'): 262,
    ('MAN', '237'): 272,
    ('MAN', '300'): 335,
    ('MAN', '308'): 343,
    ('MAN', '310'): 345,
    ('MAN', '319'): 354,
    ('MAN', '342'): 377,
    ('MAN', '370'): 405,
    ('MAN', '386'): 421,
    ('MAN', '397'): 432,
    ('MAN', '404'): 439,
    ('MAN', '405'): 440,
    ('MAN', '406'): 441,
    ('MAN', '560'): 594,
    ('MISC', 'xxii'): 27,
    ('PAMB39', 'vi'): 13,
    ('PAMB39', 'vii'): 14,
    ('PAMB39', '79'): 102,
    ('PAMB39', '99'): 122,
    ('PAMB39', '197'): 220,
    ('PAMB48', '321'): 340,
    ('PAT', '182'): 239,
    ('PAT', '183'): 240,
    ('PM12', '241'): 254,
    ('PRS21', 'i'): 12,
    ('PRS21', 'ii'): 13,
    ('PT144', '115'): 134,
    ('PT144', '137'): 156,
    ('PT144', '147'): 166,
    ('PT144', '149'): 168,
    ('PT144', '159'): 178,
    ('PT144', '162'): 181,
    ('PT144', '165'): 184,
    ('PT144', '166'): 185,
    ('PT144', '167'): 186,
    ('PT144', '168'): 187,
    ('PT144', '170'): 189,
    ('T20', '147'): 176,
    ('T20', '180'): 209,
    ('T20', '182'): 211,
    ('T20', '194'): 223,
    ('T20', '195'): 224,
    ('T20', '200'): 229,
    ('TH1', '349'): 382,
    ('TH2', '1275'): 720,
}

def url(key, page):
    return f"{AO}{ITEMS[key]}/page/n{TABLE[(key, page)]}"

def main():
    lines = P.read_bytes().decode("utf-8").split("\n")      # bytes in and out: LF stays LF on Windows
    idx = {}
    for i, l in enumerate(lines):
        m = re.match(r"\[\^(\d+-\d+)\]:", l)
        if m:
            idx[m.group(1)] = i
    added = skipped = 0
    for nid, text, key, page in RULES:
        i = idx[nid]
        line = lines[i]
        linked = f"[{text}]({url(key, page)})"
        if linked in line:
            skipped += 1
            continue
        assert line.count(text) >= 1, (nid, text)
        pos = line.index(text)
        assert not (line[:pos].endswith("[") or line[pos + len(text):pos + len(text) + 2] == "]("), (nid, text)
        lines[i] = line[:pos] + linked + line[pos + len(text):]
        added += 1
    P.write_bytes("\n".join(lines).encode("utf-8"))
    notes = [l for l in lines if re.match(r"\[\^\d+-\d+\]:", l)]
    print(f"links added {added}; already present {skipped}; notes {len(notes)}; with a link {sum('](http' in l for l in notes)}")

if __name__ == "__main__":
    main()
