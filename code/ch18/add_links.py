r"""Add online links to the sources named in the notes of ch18/chapter18.md.
Each archive.org identifier is the one named in the notes or manifests of chapters 16 to 18, or was found by the archive.org
search API on 13 Dec 2026, and was checked with the metadata API (title, volume). A page link is /page/nLEAF, where LEAF
is the leaf number read from the item's page-number file (ID_page_numbers.json, fetched 13 Dec 2026); it agrees with the leaf
rules of the notes (Edinburgh 20: page + 42; Edinburgh 21: +24; Annalen 93 No. 12: page - 481; Phil. Mag. 5, 30, 31: +14).
Three page images of Thompson (vol. 1 p. 349, vol. 2 p. 1275) and Clausius, Abhandlung IV (p. 127 = leaf 152) were opened
to check the leaf. Where the file has no number for a page (Thompson vol. 1 pp. 232 and 308), the link goes to the item.
Usage: python code/ch18/add_links.py   (idempotent: a citation already inside [...](...) is skipped)
Each rule: (note id, exact text of the note to link, archive identifier, leaf or None).
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch18" / "chapter18.md"
AO = "https://archive.org/details/"
T16, T20, T21, T23 = "transactionsofro16roy", "transactionsofro20royal", "transactionsofro21royal", "transactionsofro23royal"
PRSE = "per_proceedings-of-the-royal-society-of-edinburgh_proceedings-of-the-royal-socie_"
PR3, PR4 = PRSE + "1851-1852_3_42", PRSE + "1861-1862_4_58"
PM4, PM5, PM11, PM12 = "londonedinburghp04maga", "londonedinburghd05lond", "londonedinburghp11maga", "londonedinburghd12lond"
PM25, PM30, PM31 = "londonedinburg4251863lond", "londonedinburg4301865lond", "londonedinburgh431186lond"
PT143, PT144, PT150, PT152 = "philosophicaltra1431roya", "philosophicaltra1441roya", "philosophicaltra1501roya", "philosophicaltra1521roya"
A89, A91, A93 = "sim_annalen-der-physik_1853_89_8", "sim_annalen-der-physik_1854_91_2", "sim_annalen-der-physik_1854_93_12"
A116, A120, A125 = "sim_annalen-der-physik_1862_116_5", "sim_annalen-der-physik_1863_120_11", "sim_annalen-der-physik_1865_125_7"
TH1, TH2 = "lifeofwillthom01thomrich", "lifeofwillthom02thomrich"
REYN, KNOTT, MAYER, TAIT = "cu31924012326009", "lifescientificwo00knotuoft", "kleinereschrifte00mayeuoft", "sketchofthermody00taitrich"
ABH, VORTRAG, MPP1 = "abhandlungenber00claugoog", "berdenzweitenha00claugoog", "india.history.resource.92752"
RULES = [
 ("180-1", "*Trans. RSE* 20, pp. 475 to 482", T20, 511),
 ("180-1", "*Proc. RSE* 3 pp. 139 to 142", PR3, 66),
 ("180-1", "*Phil. Mag.* ser. 4 vol. 4 pp. 304 to 306", PM4, 326),
 ("180-1", "*Phil. Mag.* ser. 4 vol. 4 pp. 481 to 492", PM4, 507),
 ("180-1", "*Phil. Trans.* 143 pp. 357 to 365", PT143, 375),
 ("180-1", "144 pp. 321 to 364", PT144, 351),
 ("180-1", "150 pp. 325 to 336", PT150, 371),
 ("180-1", "152 pp. 579 to 589", PT152, 655),
 ("180-1", "*Trans. RSE* 20 pp. 565 to 589", T20, 607),
 ("180-1", "*Phil. Mag.* ser. 4 vol. 5 pp. 6 to 9", PM5, 20),
 ("180-1", "pp. 106 to 117", PM5, 120),
 ("180-1", "*Phil. Trans.* 144 pp. 115 to 175", PT144, 135),
 ("180-1", "*Trans. RSE* 21 pp. 123 to 171", T21, 147),
 ("180-1", "*Annalen der Physik und Chemie* 93 No. 12 pp. 481 to 506", A93, 0),
 ("180-1", "116 pp. 73 to 112", A116, 84),
 ("180-1", "120 No. 11 pp. 426 to 452", A120, 89),
 ("180-1", "125 No. 7 pp. 353 to 400", A125, 0),
 ("180-1", "*Phil. Mag.* ser. 4 vol. 11 pp. 388 to 390", PM11, 408),
 ("180-1", "447 to 448", PM11, 469),
 ("180-1", "vol. 12 pp. 385 to 386", PM12, 399),
 ("180-1", "p. 463", PM12, 477),
 ("180-1", "*Trans. RSE* 23 pp. 157 to 169", T23, 197),
 ("180-2", "*Memoir of James Prescott Joule*", REYN, None),
 ("180-2", "*Life and Scientific Work of Peter Guthrie Tait*", KNOTT, None),
 ("181-1", "*Trans. Roy. Soc. Edinburgh* 20, art. XXXI, pp. 475 to 482", T20, 511),
 ("181-1", "*Proc. Roy. Soc. Edinburgh* 3, pp. 90 to 91", PR3, 17),
 ("181-1", "*Life of Lord Kelvin* (1910), vol. 1, p. 223", TH1, 255),
 ("181-2", "*Trans. Roy. Soc. Edinburgh* 16, part V (1849), p. 560", T16, 602),
 ("181-3", "*Phil. Trans.* 143 (1853), art. XIV, pp. 357 to 365", PT143, 375),
 ("182-1", "*Proc. Roy. Soc. Edinburgh* 3, pp. 139 to 142", PR3, 66),
 ("182-1", "*Phil. Mag.* ser. 4, vol. 4, no. 25 (Oct. 1852), art. XLVII, pp. 304 to 306", PM4, 326),
 ("182-2", "*Mathematical and Physical Papers*, vol. 1 (1882)", MPP1, None),
 ("182-3", "*Phil. Mag.* p. 306", PM4, 330),
 ("182-3", "*Proc. Roy. Soc. Edinburgh* 3, p. 141", PR3, 68),
 ("183-1", "*Phil. Mag.* ser. 4, vol. 4, pp. 481 to 492", PM4, 507),
 ("183-2", "*The Life of Lord Kelvin*, vol. 1, p. 232", TH1, None),
 ("183-3", "*Phil. Mag.* ser. 4, vol. 5, pp. 6 to 9", PM5, 20),
 ("184-1", "*Phil. Trans.* 143 (1853), pp. 357 to 365", PT143, 375),
 ("184-1", "*Memoir of James Prescott Joule* (1892)", REYN, None),
 ("184-2", "*Phil. Trans.* 144 (1854), pp. 321 to 364", PT144, 351),
 ("184-3", "*Phil. Trans.* 150 (1860), p. 325", PT150, 371),
 ("184-4", "*Phil. Trans.* 152, pp. 579 to 589", PT152, 655),
 ("185-1", "*Transactions of the Royal Society of Edinburgh* 20", T20, 595),
 ("185-1", "*Philosophical Magazine* series 4, vol. 5", PM5, 20),
 ("185-1", "*Philosophical Transactions* 144", PT144, 135),
 ("186-1", "*Transactions of the Royal Society of Edinburgh*, vol. 21, part I", T21, 147),
 ("187-1", "*Annalen der Physik und Chemie* (Poggendorff) 93 No. 12, pp. 481 to 506", A93, 0),
 ("187-2", "*Abhandlungen über die mechanische Wärmetheorie*, first part (Braunschweig 1864), \"Abhandlung IV\", pp. 127 to 154", ABH, 152),
 ("188-1", "*Phil. Mag.* ser. 4 vol. 11 pp. 388 to 390", PM11, 408),
 ("188-1", "vol. 11 pp. 447 to 448", PM11, 469),
 ("188-1", "*Phil. Mag.* ser. 4 vol. 12 pp. 385 to 386", PM12, 399),
 ("188-1", "vol. 12 p. 463", PM12, 477),
 ("188-1", "*Life of Lord Kelvin* vol. 1 (1910) pp. 308 to 310", TH1, None),
 ("188-1", "*Annalen der Physik und Chemie* 89 pp. 568 to 579", A89, 75),
 ("188-1", "*Annalen* 91 p. 241", A91, 82),
 ("188-1", "*Memoir of James Prescott Joule* (1892)", REYN, None),
 ("188-3", "pp. 309 and 310 of vol. 1 of Thompson", TH1, 349),
 ("188-4", "*Annalen der Physik und Chemie* 89 (1853) Heft 8 pp. 568 to 579", A89, 75),
 ("188-4", "91 (1854) Heft 2 p. 241", A91, 82),
 ("188-5", "*Memoir of James Prescott Joule* (Manchester 1892)", REYN, None),
 ("188-6", "*Life of Lord Kelvin* vol. 1 p. 349", TH1, 389),
 ("188-6", "vol. 2 appendix C p. 1275", TH2, 727),
 ("189-1", "*Annalen der Physik und Chemie* 116 (1862) p. 73", A116, 84),
 ("189-1", "*Transactions of the Royal Society of Edinburgh* 23 (1864 volume, part 1) p. 157", T23, 197),
 ("189-1", "*Annalen* 120 (1863) p. 426", A120, 89),
 ("189-13", "*Trans. Roy. Soc. Edinb.* 23 pp. 157 to 169", T23, 197),
 ("189-15", "*Proceedings of the Royal Society of Edinburgh* 4, pp. 610 and 611", PR4, 71),
 ("189-15", "*Philosophical Magazine* series 4 vol. 25", PM25, None),
 ("189-22", "section XVIII, letter 1 pp. 365 to 366", MAYER, 391),
 ("189-22", "letter 2 pp. 367 to 368", MAYER, 393),
 ("1810-1", "*Annalen der Physik und Chemie* 125 (1865) No. 7, pp. 353 to 400", A125, 0),
 ("1810-7", "*Phil. Mag.* series 4, vol. 30 (1865) p. 244", PM30, 258),
 ("1810-7", "pp. 407 to 410", PM30, 421),
 ("1810-7", "*Phil. Mag.* series 4, vol. 31 (1866) pp. 28 and 33", PM31, 42),
 ("1810-8", "*Ueber den zweiten Hauptsatz der mechanischen Wärmetheorie*", VORTRAG, None),
 ("1810-9", "*Sketch of Thermodynamics* (Edinburgh 1868), pp. 29, 100 and 102", TAIT, 41),
]

def main():
    lines = P.read_bytes().decode("utf-8").split("\n")      # bytes in and out: LF stays LF on Windows
    idx = {}
    for i, l in enumerate(lines):
        m = re.match(r"\[\^(\d+-\d+)\]:", l)
        if m:
            idx[m.group(1)] = i
    added = skipped = 0
    for nid, text, sid, leaf in RULES:
        i = idx[nid]
        line = lines[i]
        url = AO + sid + (f"/page/n{leaf}" if leaf is not None else "")
        linked = f"[{text}]({url})"
        if linked in line:
            skipped += 1
            continue
        assert line.count(text) == 1, (nid, text, line.count(text))
        pos = line.index(text)
        assert not (line[:pos].endswith("[") or line[pos + len(text):pos + len(text) + 2] == "]("), (nid, text)
        lines[i] = line.replace(text, linked, 1)
        added += 1
    P.write_bytes("\n".join(lines).encode("utf-8"))
    notes = [l for l in lines if re.match(r"\[\^\d+-\d+\]:", l)]
    print(f"links added {added}; already present {skipped}; notes {len(notes)}; with a link {sum('](http' in l for l in notes)}")

if __name__ == "__main__":
    main()
