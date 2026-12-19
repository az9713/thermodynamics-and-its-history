r"""Add online links to the sources named in the notes of ch22/chapter22.md (stage W4). Only link targets are added: the words
of a note never change.
Item link: the identifier of an archive.org item in backticks, as in the note, is linked to https://archive.org/details/ID
(the first occurrence in each note; ITEMS_ONLY lists items that no leaf of a rule uses).
Page link: a rule is (note id, exact words of the note that give leaf numbers, item key). Each whole number in the words is a LEAF of
the image service of the item (leaf = printed page + OFF[key], as the note says: read on the running heads of the pages and
tested by the scripts of the sections). The link carries the VIEWER index N of the leaf (https://archive.org/details/ID/page/nN),
which is not always the leaf; code/ch22/check_links.py --table finds N for each (item, leaf) as the index whose page image is
the same file as the image of the leaf (MD5 at the first width that both have), and the plain run asserts TABLE.
Not linked (no item identifier or no image read): Poggendorff's Annalen 125 (OCR items, leaves 66 and 86), the Boston copy of
Scientific Papers (leaf 457), and every source that a note names without an archive.org identifier.
Usage: python -X utf8 code/ch22/add_links.py   (idempotent: a link with the right target is kept, one with another target is
corrected, a citation not yet linked is linked; prints the number of links added)
"""
import re, pathlib, sys
P = pathlib.Path(__file__).resolve().parents[2] / "ch22" / "chapter22.md"
AO = "https://archive.org/details/"
ID_RE = re.compile(r"[A-Za-z0-9._-]+")
ITEMS = {'PM19': 'londonedinburghp19maga', 'PM20': 'bub_gb_UFRGAAAAcAAJ', 'MEM': 'memoirscientific02stokuoft',
         'LIFE': 'lifeofjamesclerk00campuoft', 'SP1': 'scientificpapers01maxw', 'SP2': 'scientificpapers02maxwuoft',
         'RBA60': 'reportofbritisha60adva', 'RBA61': 'reportofbritisha61brit',
         'PT156': 'per_abstracts-of-the-papers-printed-in-the-philoso_1866_156',
         'PT157': 'per_abstracts-of-the-papers-printed-in-the-philoso_1867_157', 'ANN': 'sim_annalen-der-physik_1862_115_1'}
ITEMS_ONLY = ['transactionsofca09camb', 'londonedinburghd20lond', 'londonedinburghd42318lond', 'philtrans00461941',
              'philosophicaltra1571roya', 'philtrans09804550', 'sim_annalen-der-physik_1865_125_6']
OFF = {'PM19': 16, 'PM20': 14, 'MEM': 16, 'LIFE': 40, 'SP1': 48, 'SP2': 10, 'RBA60': 398, 'RBA61': 336, 'PT156': 15, 'PT157': 13, 'ANN': 11}
RULES = [
 ('221-3', 'leaf 35', 'PM19'), ('221-7', 'leaf 425', 'SP1'), ('221-8', 'leaf 407', 'RBA60'),
 ('221-10', 'leaf 24', 'MEM'), ('221-10', 'leaf 25', 'MEM'), ('221-10', 'leaf 26', 'MEM'),
 ('221-14', 'leaf 37', 'PM19'), ('221-16', 'leaf 38', 'PM19'), ('221-26', 'leaf 46', 'PM19'),
 ('222-2', 'leaves 450 to 452', 'PM19'), ('222-3', 'leaf 450 and 451', 'PM19'), ('222-3', 'leaf 48', 'PM19'),
 ('222-3', 'leaf 35', 'PM20'), ('222-4', 'leaf 451', 'PM19'), ('222-6', 'leaves 451 and 452', 'PM19'),
 ('222-9', 'leaf 35', 'PM20'), ('222-10', 'leaf 41', 'PM20'), ('222-10', 'leaf 43', 'PM20'),
 ('222-12', 'leaf 351', 'RBA61'), ('222-13', 'leaf 435', 'SP1'),
 ('223-2', 'leaf 47', 'PM20'), ('223-3', 'leaf 49', 'PM20'), ('223-4', 'leaves 49 and 50', 'PM20'),
 ('223-6', 'leaf 50', 'PM20'), ('223-7', 'leaf 51', 'PM20'), ('223-8', 'leaf 351', 'RBA61'),
 ('224-2', 'leaf 47', 'PM19'), ('224-4', 'leaf 45', 'PM19'), ('224-5', 'leaf 48', 'PM19'), ('224-6', 'leaf 25', 'MEM'), ('224-6', 'leaf 26', 'MEM'),
 ('225-3', 'leaf 268', 'PT156'), ('225-3', 'leaf 281', 'PT156'), ('225-4', 'leaves 274 to 276', 'PT156'),
 ('225-6', 'leaves 381 and 382', 'LIFE'), ('225-7', 'leaf 358', 'LIFE'),
 ('226-2', 'leaves 278 and 279', 'PT156'), ('226-3', 'leaf 274', 'PT156'), ('226-3', 'leaf 24', 'SP2'),
 ('226-4', 'leaf 275', 'PT156'), ('226-5', 'leaf 10', 'SP2'), ('226-5', 'leaf 29', 'SP2'),
 ('226-6', 'leaves 273, 282 and 283', 'PT156'),
 ('227-2', 'leaf 16', 'ANN'), ('227-3', 'leaves 21, 24, 28, 52, 56 to 67', 'ANN'), ('227-3', 'leaves 37 and 46', 'PM20'),
 ('227-4', 'leaves 375 and 376', 'LIFE'),
 ('228-2', 'leaf 63', 'PT157'), ('228-3', 'leaves 63 and 64', 'PT157'), ('228-4', 'leaves 68 and 84', 'PT157'),
 ('228-4', 'leaf 64', 'PT157'), ('228-5', 'leaves 75 to 78', 'PT157'), ('228-6', 'leaves 65 to 67, 73, 95 and 96', 'PT157'),
 ('228-7', 'leaf 74', 'PT157'), ('228-8', 'leaves 86 to 89, 97 to 101', 'PT157'),
 ('229-1', 'leaves 62, 99 and 100', 'PT157'), ('229-2', 'leaves 98 to 100', 'PT157'),
 ('229-5', 'leaf 43', 'MEM'), ('229-5', 'leaf 81', 'PT157'), ('229-5', 'leaf 80', 'PT157'), ('229-5', 'leaf 99', 'PT157'),
]
TABLE = {
    # TABLE-BEGIN
    ('ANN', 16): 16,
    ('ANN', 21): 21,
    ('ANN', 24): 24,
    ('ANN', 28): 28,
    ('ANN', 52): 52,
    ('ANN', 56): 56,
    ('ANN', 67): 67,
    ('LIFE', 358): 353,
    ('LIFE', 375): 370,
    ('LIFE', 376): 371,
    ('LIFE', 381): 376,
    ('LIFE', 382): 377,
    ('MEM', 24): 21,
    ('MEM', 25): 22,
    ('MEM', 26): 23,
    ('MEM', 43): 40,
    ('PM19', 35): 32,
    ('PM19', 37): 34,
    ('PM19', 38): 35,
    ('PM19', 45): 42,
    ('PM19', 46): 43,
    ('PM19', 47): 44,
    ('PM19', 48): 45,
    ('PM19', 450): 447,
    ('PM19', 451): 448,
    ('PM19', 452): 449,
    ('PM20', 35): 35,
    ('PM20', 37): 37,
    ('PM20', 41): 41,
    ('PM20', 43): 43,
    ('PM20', 46): 46,
    ('PM20', 47): 47,
    ('PM20', 49): 49,
    ('PM20', 50): 50,
    ('PM20', 51): 51,
    ('PT156', 268): 268,
    ('PT156', 273): 273,
    ('PT156', 274): 274,
    ('PT156', 275): 275,
    ('PT156', 276): 276,
    ('PT156', 278): 278,
    ('PT156', 279): 279,
    ('PT156', 281): 281,
    ('PT156', 282): 282,
    ('PT156', 283): 283,
    ('PT157', 62): 62,
    ('PT157', 63): 63,
    ('PT157', 64): 64,
    ('PT157', 65): 65,
    ('PT157', 67): 67,
    ('PT157', 68): 68,
    ('PT157', 73): 73,
    ('PT157', 74): 74,
    ('PT157', 75): 75,
    ('PT157', 78): 78,
    ('PT157', 80): 80,
    ('PT157', 81): 81,
    ('PT157', 84): 84,
    ('PT157', 86): 86,
    ('PT157', 89): 89,
    ('PT157', 95): 95,
    ('PT157', 96): 96,
    ('PT157', 97): 97,
    ('PT157', 98): 98,
    ('PT157', 99): 99,
    ('PT157', 100): 100,
    ('PT157', 101): 101,
    ('RBA60', 407): 400,
    ('RBA61', 351): 342,
    ('SP1', 425): 424,
    ('SP1', 435): 434,
    ('SP2', 10): 9,
    ('SP2', 24): 23,
    ('SP2', 29): 28,
    # TABLE-END
}


def safe(i):
    assert ID_RE.fullmatch(i), ("bad archive identifier", i)
    return i


def n_of(key, leaf):
    return TABLE[(key, leaf)] if TABLE else leaf


def url(key, leaf):
    return f"{AO}{safe(ITEMS[key])}/page/n{n_of(key, leaf)}"


def leaves(phrase):
    return [int(x) for x in re.findall(r"\d+", phrase)]


def render(phrase, key):
    return re.sub(r"\d+", lambda m: f"[{m.group(0)}]({url(key, int(m.group(0)))})", phrase)


def linked_pattern(phrase):
    """the phrase as it stands plain or with any link on its numbers"""
    parts = re.split(r"(\d+)", phrase)
    return "".join(re.escape(p) if i % 2 == 0 else r"(?:\[" + p + r"\]\([^)\s]*\)|" + p + ")" for i, p in enumerate(parts))


def add(lines):
    added = 0
    for ln, line in enumerate(lines):
        m = re.match(r"\[\^(22\d+-\d+)\]:", line)
        if not m:
            continue
        nid = m.group(1)
        for rid, phrase, key in RULES:
            if rid != nid:
                continue
            new = render(phrase, key)
            pat = re.compile(r"(?<![\w\[])" + linked_pattern(phrase) + r"(?!\d)")
            mm = pat.search(line)
            assert mm, ("phrase not in note", nid, phrase)
            if mm.group(0) != new:
                line = line[:mm.start()] + new + line[mm.end():]
                added += 1
        for iid in list(ITEMS.values()) + ITEMS_ONLY:
            tick = f"`{iid}`"
            at = line.find(tick)
            if at >= 0 and line[max(0, at - 1):at] != "[":
                line = line[:at] + f"[{tick}]({AO}{safe(iid)})" + line[at + len(tick):]
                added += 1
        lines[ln] = line
    return added


if __name__ == "__main__":
    text = P.read_bytes().decode("utf-8")
    lines = text.split("\n")
    n = add(lines)
    P.write_bytes("\n".join(lines).encode("utf-8"))
    print(f"{n} links added or corrected; {len(RULES)} page rules, {len(ITEMS) + len(ITEMS_ONLY)} items")
