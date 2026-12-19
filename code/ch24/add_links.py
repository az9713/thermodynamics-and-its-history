r"""Add online links to the sources named in the notes of ch24/chapter24.md (stage W4). Only link targets are added: the words
of a note never change. As in code/ch23/add_links.py, an identifier of an archive.org item, as the note writes it, is linked
(the first occurrence in each note) to https://archive.org/details/ID, and a Bayerische Staatsbibliothek record bsbNNNNNNNN to
https://www.digitale-sammlungen.de/en/view/bsbNNNNNNNN. Chapter 23 links the identifier when it stands in backticks. The notes of
chapter 24 name their two items without backticks ("item paper-doi-10_1038_009441c0", "item bsb10535947"), so this program links
an identifier in backticks or a bare identifier that is not already part of a link or of a longer word.
No link to a page (leaf) is made: the viewer index of a leaf is not always the leaf; the notes give the leaf and the page in words.
The figure captions of ch24/chapter24.md link their items in the same way (written by w4_figures.py).
No link joins a citation of an earlier chapter to that chapter: chapter 23 makes none either (the chapters are separate files).
Usage: python -X utf8 code/ch24/add_links.py [--check]   (idempotent; --check sends one HEAD request to each target)
"""
import re, pathlib, sys
P = pathlib.Path(__file__).resolve().parents[2] / "ch24" / "chapter24.md"
AO = "https://archive.org/details/"
BSB = "https://www.digitale-sammlungen.de/en/view/"
ITEMS = ["paper-doi-10_1038_009441c0", "paper-doi-10_1038_008437a0", "cu31924064123148", "theoryheat02maxwgoog", "theoryheat00maxwgoog",
         "scientificpapers02maxwuoft", "sbaww_63_2_0397-0418", "sbaww_63_2_0679-0711", "sim_annalen-der-physik_1871_143_6",
         "sim_annalen-der-physik_1871_144_10", "lifeofjamesclerk00campuoft"]
BSBS = ["bsb10535947"]
ID_RE = re.compile(r"[A-Za-z0-9._-]+")


def targets():
    return {i: AO + i for i in ITEMS} | {i: BSB + i for i in BSBS}


def add(lines):
    n = 0
    T = targets()
    for ln, line in enumerate(lines):
        if not re.match(r"\[\^24\d-\d+\]:", line):
            continue
        for iid, u in T.items():
            assert ID_RE.fullmatch(iid), iid
            tick = f"`{iid}`"
            at = line.find(tick)
            if at >= 0:
                if line[max(0, at - 1):at] != "[":
                    line = line[:at] + f"[{tick}]({u})" + line[at + len(tick):]
                    n += 1
                continue
            m = re.search(r"(?<![A-Za-z0-9._\-/\[])" + re.escape(iid) + r"(?![A-Za-z0-9._\-\]])", line)
            if m and line[max(0, m.start() - 1):m.start()] != "[":
                line = line[:m.start()] + f"[{iid}]({u})" + line[m.end():]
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
    after = P.read_bytes().decode("utf-8")
    # only link targets were added: removing every "[x](url)" -> "x" must give back the text before
    undo = re.sub(r"\[(`?[A-Za-z0-9._-]+`?)\]\((?:" + re.escape(AO) + "|" + re.escape(BSB) + r")[A-Za-z0-9._-]+\)", r"\1", after)
    assert undo == re.sub(r"\[(`?[A-Za-z0-9._-]+`?)\]\((?:" + re.escape(AO) + "|" + re.escape(BSB) + r")[A-Za-z0-9._-]+\)", r"\1", text), "words changed"
    print(f"{n} links added; {len(ITEMS) + len(BSBS)} targets")
    if "--check" in sys.argv:
        bad = check()
        print("FAIL: %d targets" % bad if bad else "PASS")
        sys.exit(1 if bad else 0)
    print("PASS")
