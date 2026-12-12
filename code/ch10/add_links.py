r"""Link the archive.org item ids that the notes of ch10/chapter10.md print in backticks (adapted from code/ch09/add_links.py).
Usage: python -X utf8 code/ch10/add_links.py [path]   (default ch10/chapter10.md; idempotent: a second run adds 0)

A note is a line that starts with "[^10". In it, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id),
and each `https://archive.org/details/id` in backticks becomes a link to itself.
Item links only. The notes print leaves (leaf = page + offset, with a different offset for each item); the viewer index
/page/nK of the archive.org viewer is another number, and no K has been proved for these scans, so no page link is made.
The ids are those that the 80 notes print in backticks (found with a regex over the notes; the list was printed and read,
and each id was opened once at https://archive.org/metadata/<id>: all 12 answered with a title; none is a `jstor-*` item).
Not linked on purpose: ledger ids (`10:L-V10-2` and the like), file names, and the Commons file `Berzelius_Bref_1.djvu`
(a Commons file, not an archive.org item; it is a scan of a BnF copy, so no link is made to it). `10072346bsb` is an
archive.org item (a copy of the Bayerische Staatsbibliothek; metadata title "A new system of chemical philosophy").
The run asserts that every archive-like id in a note is in IDS and that no link is nested.
The file is written with LF line ends (newline="\n"), as the chapter file has them.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch10" / "chapter10.md"
AO = "https://archive.org/details/"
IDS = """10072346bsb b33286206_0002 bub_gb_EWc7AAAAcAAJ bub_gb_J3bSo88Wd2AC bub_gb_MxgTAAAAQAAJ bub_gb_Nl87AAAAcAAJ_2
bub_gb_rzZuekJ_e6QC bub_gb_tVc7AAAAcAAJ journaldephysiqu78pari memoriedellaacca26real nouveaubulletind01phil
recueildeseloge3cuvi""".split()
alt = "|".join(re.escape(i) for i in sorted(IDS, key=len, reverse=True))
TICKED = re.compile(r"(?<!\[)`(" + alt + r")`(?!\]\()")
URLTICK = re.compile(r"(?<!\[)`(" + re.escape(AO) + "(" + alt + r"))`(?!\]\()")
def do_note(line, count):
    def f(m):
        count[0] += 1
        return f"[`{m.group(1)}`]({AO}{m.group(1)})"
    def g(m):
        count[0] += 1
        return f"[`{m.group(1)}`]({m.group(1)})"
    return TICKED.sub(f, URLTICK.sub(g, line))
with open(P, encoding="utf-8", newline="") as fh:
    src = fh.read()
assert "\r" not in src, "the chapter file has CR characters"
count = [0]
lines = [do_note(l, count) if l.startswith("[^10") else l for l in src.split("\n")]
with open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines))
c2 = [0]
assert [do_note(l, c2) if l.startswith("[^10") else l for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^10")]
# every archive-like id in backticks in a note is in IDS (an id outside the table would stay unlinked)
LIKE = re.compile(r"`((?:bub_gb_[A-Za-z0-9_\-]+|b\d{7,8}x?(?:_\d{4})?|\d{8}bsb|jstor-\d+|[a-z]{8,}\d{1,2}[a-z]{3,}\d*))`")
unknown = sorted({i for l in notes for i in LIKE.findall(l) if i not in IDS and "/" not in i})
assert not unknown, unknown
assert not any("jstor-" in i for i in IDS), "a jstor item"
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(notes))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
print(f"links added {count[0]}; item links in notes {len(urls)}; notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
