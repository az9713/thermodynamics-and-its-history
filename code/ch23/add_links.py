r"""Add online links to the sources named in the notes of ch23/chapter23.md (stage W4). Only link targets are added: the words
of a note never change. An identifier in backticks, as the note writes it, is linked (the first occurrence in each note):
an archive.org item to https://archive.org/details/ID, a Bayerische Staatsbibliothek record bsbNNNNNNNN to
https://www.digitale-sammlungen.de/en/view/bsbNNNNNNNN. No link to a page (leaf) is made: the viewer index of a leaf is not
always the leaf, and ch22 needed a table of indexes to find it; the notes give the leaf and the page in words.
Usage: python -X utf8 code/ch23/add_links.py [--check]   (idempotent; --check sends one HEAD request to each target)
"""
import re, pathlib, sys
P = pathlib.Path(__file__).resolve().parents[2] / "ch23" / "chapter23.md"
AO = "https://archive.org/details/"
BSB = "https://www.digitale-sammlungen.de/en/view/"
ITEMS = ["lifeofjamesclerk00campuoft", "populreschrifte00boltgoog", "anzeigerderkaise21865kais", "theoryheat00maxwgoog",
         "scientificpapers02maxwuoft", "sbaww_61_2_0367-0380", "paper-doi-10_1038_008437a0", "paper-doi-10_1038_008298a0",
         "paper-doi-10_1038_001551a0", "londonedinburg4361868lond", "bub_gb_F_saAAAAYAAJ"]
BSBS = ["bsb10535933", "bsb10535955"]
ID_RE = re.compile(r"[A-Za-z0-9._-]+")


def targets():
    return {i: AO + i for i in ITEMS} | {i: BSB + i for i in BSBS}


def add(lines):
    n = 0
    T = targets()
    for ln, line in enumerate(lines):
        if not re.match(r"\[\^23\d-\d+\]:", line):
            continue
        for iid, u in T.items():
            assert ID_RE.fullmatch(iid), iid
            tick = f"`{iid}`"
            at = line.find(tick)
            if at >= 0 and line[max(0, at - 1):at] != "[":
                line = line[:at] + f"[{tick}]({u})" + line[at + len(tick):]
                n += 1
        lines[ln] = line
    return n


def check():
    import urllib.request
    bad = 0
    for iid, u in targets().items():
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, method="HEAD", headers={"User-Agent": "book-research-client/1.0"}), timeout=30)
            print(r.status, u)
        except Exception as e:
            bad += 1
            print("FAIL", u, e)
    return bad


if __name__ == "__main__":
    text = P.read_bytes().decode("utf-8")
    lines = text.split("\n")
    n = add(lines)
    P.write_bytes("\n".join(lines).encode("utf-8"))
    print(f"{n} links added; {len(ITEMS) + len(BSBS)} targets")
    if "--check" in sys.argv:
        sys.exit(1 if check() else 0)
