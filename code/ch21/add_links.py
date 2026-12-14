r"""Add online links to the sources named in the notes of ch21/chapter21.md.
A rule is (note id, exact text of the note to link, item key, page). The item key names a source (ITEMS, EXT). The page is the
PRINTED page that the note names (an int), or None for a link to the item itself, or a key of LEHR_LEAF.
Italian Sunto (Il Nuovo Cimento 7, 1858): Google Books id VQOrAAAAIAAJ. The link is books.google.com/books?id=ID&pg=PAn, where the
page label PAn is the printed page n; the viewer shows that page (code/ch21/check_links.py asks the viewer for each label and
the images of pp. 321 and 327 were read on the page itself).
Archive.org items: the printed page gives the LEAF of the image service (leaf = page + OFF[key]; the Lehrbuch has two offsets, see
LEHR_LEAF); the link carries the VIEWER index N (https://archive.org/details/ID/page/nN), which is NOT the leaf in every item.
TABLE maps (item, leaf) to N; code/ch21/check_links.py --table makes it (N = the index whose page image is the same file as the
image of the leaf, compared by MD5) and the plain run asserts it. Offsets of the leaf were read on the page headers (14 Dec 2026):
TR (translation of 1910) +8; Comptes rendus 10: +40 (N = page + 9, the viewer hides 31 leaves), 11: +10, 12: +10 (N = page + 9),
13: +62; Comptes rendus 46 and 47: +6; Annales 53: +10; Revue germanique 11: +6; Moniteur scientifique 2: +18; Chemical News 2:
+332; Wurtz 1869: +14; Piria 1883: +3; Meyer 1864: +8; J. Chem. Soc. 25: +13. A rule with page None links the item. Zenodo items
are linked as items. Only link targets are added: the text of a note is never changed by this script. Where the text of a rule
occurs more than once in a note, the first occurrence that is not inside a link is linked.
Usage: python -X utf8 code/ch21/add_links.py   (idempotent: a link that has the right target is skipped; one with another
target is corrected; a citation not yet linked is linked)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch21" / "chapter21.md"
AO = "https://archive.org/details/"
GBID = "VQOrAAAAIAAJ"
ID_RE = re.compile(r"[A-Za-z0-9._-]+")
ITEMS = {'TR': 'b21687158', 'CR10': 'comptesrendusheb10scie', 'CR11': 'comptesrendusheb11acad', 'CR12': 'comptesrendusheb12acad',
         'CR13': 'comptesrendusheb13sean', 'CR46': 'comptesrendusheb46acad', 'CR47': 'comptesrendusheb47acad', 'ANN': 's696id13664690',
         'LEHR': '10073032bsb', 'REV': 'revuegermanique00onzigoog', 'MON': 'lemoniteurscient2185unse', 'CN': 'chemicalnewsand05croogoog',
         'WURTZ': 'histoiredesdoctr00wurt', 'PIRIA': 'sullavitaesulle00pirigoog', 'MEYER': 'b22371333',
         'FAR': 'sim_journal-of-the-chemical-society-1862_1872_25', 'THORPE': 'essaysinhistoric00thor'}
EXT = {'GBID': "https://books.google.com/books?id=" + GBID, 'Z104': "https://zenodo.org/records/1427096", 'Z106': "https://zenodo.org/records/1427102"}
OFF = {'TR': 8, 'CR10': 40, 'CR11': 10, 'CR12': 10, 'CR13': 62, 'CR46': 6, 'CR47': 6, 'ANN': 10, 'REV': 6, 'MON': 18, 'CN': 332,
       'WURTZ': 14, 'PIRIA': 3, 'MEYER': 8, 'FAR': 13}
LEHR_LEAF = {100: 117, 115: 132, 162: 183, 163: 184, 'III': 10, 'IV': 11, 'title': 6}
RULES = [
 # item links (the identifier of an item, in the note that names it)
 ('211-1', '`VQOrAAAAIAAJ`', 'GBID', None),
 ('211-1', '`b21687158`', 'TR', None),
 ('211-11', '`b21687158`', 'TR', None),
 ('212-1', '`VQOrAAAAIAAJ`', 'GBID', None),
 ('212-1', '`b21687158`', 'TR', None),
 ('213-1', '`VQOrAAAAIAAJ`', 'GBID', None),
 ('213-1', '`b21687158`', 'TR', None),
 ('214-1', '`VQOrAAAAIAAJ`', 'GBID', None),
 ('214-1', '`b21687158`', 'TR', None),
 ('215-1', '`comptesrendusheb10scie`', 'CR10', None),
 ('215-1', '`comptesrendusheb11acad`', 'CR11', None),
 ('215-1', '`comptesrendusheb12acad`', 'CR12', None),
 ('215-1', '`comptesrendusheb13sean`', 'CR13', None),
 ('216-1', 'Zenodo item 1427096', 'Z104', None),
 ('216-1', 'Zenodo item 1427102', 'Z106', None),
 ('216-1', '`comptesrendusheb47acad`', 'CR47', None),
 ('216-1', '`10073032bsb`', 'LEHR', None),
 ('217-1', '`comptesrendusheb46acad`', 'CR46', None),
 ('217-1', '`comptesrendusheb47acad`', 'CR47', None),
 ('217-1', '`s696id13664690`', 'ANN', None),
 ('217-16', '`histoiredesdoctr00wurt`', 'WURTZ', None),
 ('218-1', '`revuegermanique00onzigoog`', 'REV', None),
 ('218-1', '`lemoniteurscient2185unse`', 'MON', None),
 ('218-1', '`chemicalnewsand05croogoog`', 'CN', None),
 ('219-1', '`sullavitaesulle00pirigoog`', 'PIRIA', None),
 ('219-1', '`b22371333`', 'MEYER', None),
 ('219-1', '`histoiredesdoctr00wurt`', 'WURTZ', None),
 ('219-1', '`sim_journal-of-the-chemical-society-1862_1872_25`', 'FAR', None),
 ('219-1', '`essaysinhistoric00thor`', 'THORPE', None),
 ('219-1', '`b21687158`', 'TR', None),
 # Google Books, Il Nuovo Cimento 7 (1858): the page label PAn is the printed page n
 ('211-1', 'pp. 321 to 366', 'GB', 321),
 ('212-1', 'pp. 321 to 366', 'GB', 321),
 ('212-1', 'pages 325, 326, 327 and 328', 'GB', 325),
 ('213-1', 'pp. 321 to 366', 'GB', 321),
 ('213-1', 'pages 327 to 334', 'GB', 327),
 ('214-1', 'pp. 321 to 366', 'GB', 321),
 ('214-1', 'pages 337 to 349', 'GB', 337),
 # the translation of 1910 (b21687158): leaf = page + 8
 ('211-2', 'its p. 55', 'TR', 55),
 ('211-6', 'its p. 4', 'TR', 4),
 ('211-10', 'p. 55', 'TR', 55),
 ('211-12', 'its p. 6', 'TR', 6),
 ('212-1', 'p. 6 (leaf 14)', 'TR', 6),
 ('212-2', 'its p. 6', 'TR', 6),
 ('212-3', 'p. 6', 'TR', 6),
 ('213-1', 'its p. 11', 'TR', 11),
 ('213-3', 'p. 11', 'TR', 11),
 # Comptes rendus 10, 11, 12, 13 (1840, 1841)
 ('215-1', 'tome 10 pp. 658, 659, 661, 662 and 663', 'CR10', 658),
 ('215-1', 'tome 12 pp. 56, 60, 61, 62, 72, 73, 75, 76, 77 and 78', 'CR12', 56),
 ('215-1', 'tome 10 p. 660', 'CR10', 660),
 ('215-1', 'tome 12 pp. 57 to 59, 63 to 71, 74, 79 and 80', 'CR12', 57),
 ('215-1', 'tome 11 pp. 65 to 66', 'CR11', 65),
 ('215-1', 'tome 13 pp. 1179 to 1180', 'CR13', 1179),
 ('215-1', 'p. 76', 'CR12', 76),
 ('215-1', 'p. 73', 'CR12', 73),
 ('215-1', 'p. 659', 'CR10', 659),
 ('215-1', 'p. 662', 'CR10', 662),
 ('215-1', 'p. 72', 'CR12', 72),
 ('215-2', 'p. 658', 'CR10', 658),
 ('215-2', 'page 664', 'CR10', 664),
 ('215-3', 'Tome 10 p. 658', 'CR10', 658),
 ('215-3', 'p. 659', 'CR10', 659),
 ('215-4', 'pp. 662 to 663', 'CR10', 662),
 ('215-4', 'p. 80', 'CR12', 80),
 ('215-4', 'p. 75', 'CR12', 75),
 ('215-4', 'p. 64', 'CR12', 64),
 ('215-4', 'p. 663', 'CR10', 663),
 ('215-5', 'Tome 12 pp. 72 and 73', 'CR12', 72),
 ('215-5', 'tome 10 p. 661', 'CR10', 661),
 ('215-5', 'tome 12 p. 73', 'CR12', 73),
 ('215-6', 'Tome 12 p. 56', 'CR12', 56),
 ('215-7', 'Tome 11 pp. 65 to 66', 'CR11', 65),
 ('215-7', 'tome 13 pp. 1179 to 1180', 'CR13', 1179),
 ('215-8', 'Tome 12 pp. 60, 61 and 62', 'CR12', 60),
 ('215-9', 'Tome 12 p. 77', 'CR12', 77),
 # Zenodo items of the Annalen are linked as items above; Comptes rendus 46 and 47 (1858)
 ('216-1', 'pp. 378 and 379', 'CR47', 378),
 ('216-1', 'p. 361', 'CR47', 361),
 ('216-1', 'pp. 100 and 115', 'LEHR', 100),
 ('216-1', 'pp. 162 and 163', 'LEHR', 162),
 ('216-1', 'p. III', 'LEHR', 'III'),
 ('216-1', 'The title page, leaf 6', 'LEHR', 'title'),
 ('216-3', 'p. 378', 'CR47', 378),
 ('216-9', 'pp. 378 and 379', 'CR47', 378),
 ('216-11', 'Pp. III, IV, 100, 115, 162 and 163', 'LEHR', 'III'),
 ('216-12', 'p. 100', 'LEHR', 100),
 ('217-1', 'p. 1123', 'CR46', 1123),
 ('217-1', 'pp. 1157 to 1160', 'CR46', 1157),
 ('217-1', 'pp. 378, 379 and 380', 'CR47', 378),
 ('217-1', 'pp. 469, 473, 477, 478, 479 and 483', 'ANN', 469),
 ('217-3', 'p. 1123', 'CR46', 1123),
 ('217-3', 'p. 1157', 'CR46', 1157),
 ('217-3', 'p. 380', 'CR47', 380),
 ('217-4', 'pp. 1157 and 1158', 'CR46', 1157),
 ('217-5', 'p. 1157', 'CR46', 1157),
 ('217-6', 'p. 1157', 'CR46', 1157),
 ('217-7', 'pp. 1158', 'CR46', 1158),
 ('217-8', 'p. 1158', 'CR46', 1158),
 ('217-8', 'p. 379', 'CR47', 379),
 ('217-9', 'pp. 469, 473, 477 and 483', 'ANN', 469),
 ('217-10', 'pp. 477 to 479', 'ANN', 477),
 ('217-11', 'p. 479', 'ANN', 479),
 ('217-13', 'pp. 378, 379 and 380', 'CR47', 378),
 ('217-14', 'pp. 378 and 379', 'CR47', 378),
 ('217-14', 'pp. 1157 and 1158', 'CR46', 1157),
 ('217-16', 'p. 215', 'WURTZ', 215),
 ('217-16', 'p. 225', 'WURTZ', 225),
 ('217-16', 'p. 214', 'WURTZ', 214),
 ('217-20', 'pp. 1157 to 1160', 'CR46', 1157),
 # Revue germanique 11, Moniteur scientifique 2, Chemical News 2 (1860)
 ('218-1', 'pp. 726 to 732', 'REV', 726),
 ('218-1', 'pp. 984 to 986', 'MON', 984),
 ('218-1', 'pp. 226 to 228', 'CN', 226),
 ('218-2', 'p. 727', 'REV', 727),
 ('218-3', 'p. 727', 'REV', 727),
 ('218-3', 'p. 728', 'REV', 728),
 ('218-3', 'pp. 728 to 729', 'REV', 728),
 ('218-4', 'p. 728', 'REV', 728),
 ('218-5', 'pp. 729 and 730', 'REV', 729),
 ('218-5', 'p. 984', 'MON', 984),
 ('218-6', 'p. 985', 'MON', 985),
 ('218-6', 'p. 226', 'CN', 226),
 ('218-7', 'p. 985', 'MON', 985),
 ('218-7', 'p. 986', 'MON', 986),
 ('218-7', 'pp. 730 and 731', 'REV', 730),
 ('218-8', 'p. 985', 'MON', 985),
 ('218-8', 'pp. 730 to 731', 'REV', 730),
 ('218-9', 'p. 985', 'MON', 985),
 ('218-10', 'p. 986', 'MON', 986),
 ('218-10', 'pp. 731 to 732', 'REV', 731),
 ('218-13', 'pp. 728 to 729', 'REV', 728),
 ('218-13', 'p. 730', 'REV', 730),
 ('218-13', 'p. 984', 'MON', 984),
 ('218-13', 'p. 226', 'CN', 226),
 ('218-14', 'p. 984', 'MON', 984),
 ('218-14', 'p. 985', 'MON', 985),
 ('218-15', 'p. 226', 'CN', 226),
 ('218-15', 'pp. 227 and 228', 'CN', 227),
 ('218-16', 'pp. 52 to 56', 'PIRIA', 52),
 # section 21.9: Piria 1883, Meyer 1864, Wurtz 1869, Faraday Lecture 1872
 ('219-1', 'pp. 50 to 56', 'PIRIA', 50),
 ('219-1', 'p. 72', 'PIRIA', 72),
 ('219-1', 'pp. 24, 29, 33, 42, 52, 106 and 145', 'MEYER', 24),
 ('219-1', 'p. 231', 'WURTZ', 231),
 ('219-1', 'pp. 941, 946, 947 and 955', 'FAR', 941),
 ('219-2', 'Discorso p. 72', 'PIRIA', 72),
 ('219-6', 'pp. 33 (leaf 41)', 'MEYER', 33),
 ('219-7', 'p. 33', 'MEYER', 33),
 ('219-8', 'p. 106', 'MEYER', 106),
 ('219-9', 'pp. 24 (leaf 32)', 'MEYER', 24),
 ('219-10', 'pp. 50, 51, 52', 'PIRIA', 50),
 ('219-10', 'p. 72', 'PIRIA', 72),
 ('219-11', 'pp. 52, 53 and 54', 'PIRIA', 52),
 ('219-12', 'p. 55', 'PIRIA', 55),
 ('219-12', 'p. 56', 'PIRIA', 56),
 ('219-13', 'p. 56', 'PIRIA', 56),
 ('219-14', 'p. 231', 'WURTZ', 231),
 ('219-15', 'p. 941', 'FAR', 941),
 ('219-15', 'p. 946', 'FAR', 946),
 ('219-15', 'p. 947', 'FAR', 947),
 ('219-15', 'p. 955', 'FAR', 955),
 ('219-16', 'pp. 946 to 947', 'FAR', 946),
 ('219-16', 'p. 24', 'MEYER', 24),
 ('211-2', 'It. p. 366', 'GB', 366),
 ('211-3', 'It. p. 321', 'GB', 321),
 ('211-4', 'It. pp. 321 and 322', 'GB', 321),
 ('211-4', 'It. p. 321', 'GB', 321),
 ('211-4', 'It. p. 322', 'GB', 322),
 ('211-4', 'It. pp. 321 to 328', 'GB', 321),
 ('211-5', 'It. p. 323', 'GB', 323),
 ('211-5', 'It. p. 324', 'GB', 324),
 ('211-6', 'It. p. 323', 'GB', 323),
 ('211-10', 'It. p. 366', 'GB', 366),
 ('211-10', 'It. p. 367', 'GB', 367),
 ('211-12', 'It. p. 324', 'GB', 324),
 ('211-14', 'It. p. 321', 'GB', 321),
 ('211-14', 'It. p. 322', 'GB', 322),
 ('211-14', 'It. p. 323', 'GB', 323),
 ('211-14', 'It. pp. 323 to 324', 'GB', 323),
 ('211-14', 'It. p. 324', 'GB', 324),
 ('211-14', 'It. p. 366', 'GB', 366),
 ('212-1', 'It. p. 324', 'GB', 324),
 ('212-1', 'It. pp. 325 to 328', 'GB', 325),
 ('212-2', 'It. p. 325', 'GB', 325),
 ('212-2', 'It. p. 326', 'GB', 326),
 ('212-3', 'It. p. 325', 'GB', 325),
 ('212-4', 'It. p. 325', 'GB', 325),
 ('212-5', 'It. p. 326', 'GB', 326),
 ('212-5', 'It. p. 327', 'GB', 327),
 ('212-5', 'It. p. 325', 'GB', 325),
 ('212-6', 'It. p. 327', 'GB', 327),
 ('212-6', 'It. pp. 325 to 328', 'GB', 325),
 ('212-6', 'It. p. 324', 'GB', 324),
 ('212-7', 'It. p. 327', 'GB', 327),
 ('212-8', 'It. p. 328', 'GB', 328),
 ('212-10', 'It. pp. 325 and 328', 'GB', 325),
 ('212-11', 'It. p. 328', 'GB', 328),
 ('213-1', 'It. pp. 328 to 329', 'GB', 328),
 ('213-1', 'It. pp. 354, 356 to 361 and 363', 'GB', 354),
 ('213-2', 'It. pp. 333, 340, 349', 'GB', 333),
 ('213-2', 'It. p. 340', 'GB', 340),
 ('213-2', 'It. p. 349', 'GB', 349),
 ('213-2', 'It. pp. 340, 349, 355', 'GB', 340),
 ('213-2', 'It. pp. 348 and 366', 'GB', 348),
 ('213-3', 'It. p. 328', 'GB', 328),
 ('213-4', 'It. p. 330', 'GB', 330),
 ('213-4', 'It. p. 331', 'GB', 331),
 ('213-4', 'It. p. 339', 'GB', 339),
 ('213-5', 'It. p. 329', 'GB', 329),
 ('213-5', 'It. p. 330', 'GB', 330),
 ('213-6', 'It. p. 327', 'GB', 327),
 ('213-6', 'It. pp. 329 and 330', 'GB', 329),
 ('213-6', 'It. p. 332', 'GB', 332),
 ('213-6', 'It. p. 334', 'GB', 334),
 ('213-6', 'It. p. 337', 'GB', 337),
 ('213-6', 'It. p. 347', 'GB', 347),
 ('213-7', 'It. p. 325', 'GB', 325),
 ('213-7', 'It. pp. 327 to 334 and 337', 'GB', 327),
 ('213-8', 'It. pp. 331 and 332', 'GB', 331),
 ('213-8', 'It. p. 332', 'GB', 332),
 ('213-9', 'It. pp. 337, 338 and 340', 'GB', 337),
 ('213-9', 'It. p. 338', 'GB', 338),
 ('213-9', 'It. p. 341', 'GB', 341),
 ('213-10', 'It. pp. 343, 345, 347 and 353', 'GB', 343),
 ('213-10', 'It. p. 346', 'GB', 346),
 ('213-10', 'It. p. 347', 'GB', 347),
 ('213-10', 'It. p. 353', 'GB', 353),
 ('213-11', 'It. p. 331', 'GB', 331),
 ('213-12', 'It. pp. 330 and 331', 'GB', 330),
 ('213-12', 'It. p. 330', 'GB', 330),
 ('213-13', 'It. pp. 349, 350 and 351', 'GB', 349),
 ('213-14', 'It. p. 333', 'GB', 333),
 ('213-14', 'It. p. 340', 'GB', 340),
 ('213-14', 'It. p. 349', 'GB', 349),
 ('213-14', 'It. p. 355', 'GB', 355),
 ('213-15', 'It. p. 355', 'GB', 355),
 ('214-1', 'It. p. 346', 'GB', 346),
 ('214-2', 'It. p. 339', 'GB', 339),
 ('214-2', 'It. pp. 348, 366', 'GB', 348),
 ('214-2', 'It. pp. 349, 366', 'GB', 349),
 ('214-2', 'It. pp. 365 to 366', 'GB', 365),
 ('214-3', 'It. p. 338', 'GB', 338),
 ('214-3', 'It. p. 339', 'GB', 339),
 ('214-4', 'It. p. 339', 'GB', 339),
 ('214-4', 'It. p. 340', 'GB', 340),
 ('214-5', 'It. p. 339', 'GB', 339),
 ('214-6', 'It. p. 339', 'GB', 339),
 ('214-7', 'It. pp. 342 and 343', 'GB', 342),
 ('214-7', 'It. p. 342', 'GB', 342),
 ('214-7', 'It. p. 343', 'GB', 343),
 ('214-8', 'It. p. 346', 'GB', 346),
 ('214-8', 'It. pp. 346 and 347', 'GB', 346),
 ('214-8', 'It. p. 337', 'GB', 337),
 ('214-9', 'It. pp. 348 and 349', 'GB', 348),
 ('214-9', 'It. p. 347', 'GB', 347),
 ('214-9', 'It. p. 337', 'GB', 337),
 ('214-9', 'It. p. 341', 'GB', 341),
 ('214-10', 'It. p. 348', 'GB', 348),
 ('214-10', 'It. p. 366', 'GB', 366),
 ('214-11', 'It. p. 349', 'GB', 349),
 ('214-11', 'It. p. 366', 'GB', 366),
 ('214-12', 'It. pp. 344 to 346', 'GB', 344),
 ('215-9', 'It. pp. 339 and 343 to 346', 'GB', 339),
 ('219-16', 'It. pp. 321 to 322', 'GB', 321),
]

def leaf(key, page):
    """The leaf of the image service for a printed page (None for an item link)."""
    if page is None:
        return None
    return LEHR_LEAF[page] if key == 'LEHR' else page + OFF[key]

# (item, leaf) -> viewer index N: the output of code/ch21/check_links.py --table
TABLE = {
    ('ANN', 479): 476,
    ('ANN', 487): 484,
    ('ANN', 489): 486,
    ('CN', 558): 558,
    ('CN', 559): 559,
    ('CR10', 698): 667,
    ('CR10', 699): 668,
    ('CR10', 700): 669,
    ('CR10', 701): 670,
    ('CR10', 702): 671,
    ('CR10', 703): 672,
    ('CR10', 704): 673,
    ('CR11', 75): 74,
    ('CR12', 66): 65,
    ('CR12', 67): 66,
    ('CR12', 70): 69,
    ('CR12', 74): 73,
    ('CR12', 82): 81,
    ('CR12', 83): 82,
    ('CR12', 85): 84,
    ('CR12', 86): 85,
    ('CR12', 87): 86,
    ('CR12', 90): 89,
    ('CR13', 1241): 1194,
    ('CR46', 1129): 1128,
    ('CR46', 1163): 1162,
    ('CR46', 1164): 1163,
    ('CR47', 367): 366,
    ('CR47', 384): 383,
    ('CR47', 385): 384,
    ('CR47', 386): 385,
    ('FAR', 954): 954,
    ('FAR', 959): 959,
    ('FAR', 960): 960,
    ('FAR', 968): 968,
    ('LEHR', 6): 6,
    ('LEHR', 10): 10,
    ('LEHR', 117): 117,
    ('LEHR', 183): 183,
    ('MEYER', 32): 29,
    ('MEYER', 41): 38,
    ('MEYER', 114): 111,
    ('MON', 1002): 1001,
    ('MON', 1003): 1002,
    ('MON', 1004): 1003,
    ('PIRIA', 53): 52,
    ('PIRIA', 55): 54,
    ('PIRIA', 58): 57,
    ('PIRIA', 59): 58,
    ('PIRIA', 75): 74,
    ('REV', 732): 732,
    ('REV', 733): 733,
    ('REV', 734): 734,
    ('REV', 735): 735,
    ('REV', 736): 736,
    ('REV', 737): 737,
    ('TR', 12): 11,
    ('TR', 14): 13,
    ('TR', 19): 18,
    ('TR', 63): 62,
    ('WURTZ', 228): 227,
    ('WURTZ', 229): 228,
    ('WURTZ', 239): 238,
    ('WURTZ', 245): 244,
}

def url(key, page):
    if key == 'GB':
        return f"https://books.google.com/books?id={GBID}&pg=PA{page}"
    if key in EXT:
        return EXT[key]
    sid = ITEMS[key]
    assert ID_RE.fullmatch(sid), ("bad archive identifier", sid)
    lf = leaf(key, page)
    return AO + sid + ("" if lf is None else f"/page/n{TABLE[(key, lf)]}")

LINK = re.compile(r"\[[^\]]*\]\([^)\s]*\)")

def main():
    lines = P.read_bytes().decode("utf-8").split("\n")      # bytes in and out: LF stays LF on Windows
    idx = {}
    for i, l in enumerate(lines):
        m = re.match(r"\[\^(\d+-\d+)\]:", l)
        if m:
            idx[m.group(1)] = i
    added = skipped = corrected = 0
    for nid, text, key, page in RULES:
        i = idx[nid]
        line = lines[i]
        target = url(key, page)
        linked = f"[{text}]({target})"
        if linked in line:
            skipped += 1
            continue
        old = re.search(re.escape(f"[{text}](") + r"[^)\s]*\)", line)
        if old:                                   # linked with another target: the target is replaced
            assert line.count(f"[{text}](") == 1, (nid, text)
            lines[i] = line.replace(old.group(0), linked, 1)
            corrected += 1
            continue
        spans = [(m.start(), m.end()) for m in LINK.finditer(line)]
        hit = None
        for m in re.finditer(r"(?<!\w)" + re.escape(text) + r"(?!\w)", line):
            if not any(s <= m.start() < e or s < m.end() <= e for s, e in spans):
                hit = m
                break
        assert hit, ("text not found outside a link", nid, text)
        lines[i] = line[:hit.start()] + linked + line[hit.end():]
        added += 1
    P.write_bytes("\n".join(lines).encode("utf-8"))
    notes = [l for l in lines if re.match(r"\[\^\d+-\d+\]:", l)]
    print(f"links added {added}; target corrected {corrected}; already present {skipped}; notes {len(notes)}; with a link {sum('](http' in l for l in notes)}")

if __name__ == "__main__":
    main()
