r"""Link the archive.org item ids that the notes of ch12/chapter12.md print in backticks (adapted from code/ch10/add_links.py).
Usage: python -X utf8 code/ch12/add_links.py [path]   (default ch12/chapter12.md; idempotent: a second run adds 0)

A note is a line that starts with "[^12". In it, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id).
Item links only. The notes print leaves (leaf = page + an offset that differs from item to item); the page index of the
archive.org viewer is another number, and no mapping has been proved for these scans, so no page link is made.
The notes print five ids in backticks (found with a regex over the notes: the set of backticked strings of the notes was
printed and read). Each id was opened once at https://archive.org/metadata/<id> and answered with a title:
  s3id13207740  Annales de chimie et de physique, vol. 7 (1817)        Wellcome Library
  bulletindesscien13181416plas  Bulletin des sciences                   Smithsonian Libraries
  dasausdehnungsg01goog  Das Ausdehnungsgesetz der Gase (1894)          Google (NOT_IN_COPYRIGHT)
  ComptesRendusAcademieDesSciences0007  Comptes rendus, tome 7 (1838)
  bub_gb_HUWJqZfgSrAC  Oeuvres completes de Francois Arago (1855)      Google
None is a `jstor-*` item. Not linked on purpose: ledger ids (`12:L-...` and the like) and file names.
The run asserts that the backticked strings of the notes that look like archive ids are all in IDS, that every id of IDS is
used in a note, and that no link is nested. The file is written with LF line ends (newline="\n"), as the chapter file has them.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch12" / "chapter12.md"
AO = "https://archive.org/details/"
IDS = """s3id13207740 bulletindesscien13181416plas dasausdehnungsg01goog ComptesRendusAcademieDesSciences0007
bub_gb_HUWJqZfgSrAC""".split()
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
# The working copy has CRLF line ends (git autocrlf=true on this machine; the blob in git has LF). Read them as LF, as the chapter
# files of earlier chapters are written; the text is the same and git sees no change. A lone CR would be a defect.
src = src.replace("\r\n", "\n")
assert "\r" not in src, "the chapter file has a lone CR character"
count = [0]
lines = [do_note(l, count) if l.startswith("[^12") else l for l in src.split("\n")]
with open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines))
c2 = [0]
assert [do_note(l, c2) if l.startswith("[^12") else l for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^12")]
# every backticked string of a note that is not linked and not a ledger id or a file name is listed; none may be an archive id
LIKE = re.compile(r"(?<!\[)`([^`]+)`(?!\]\()")
loose = sorted({m for l in notes for m in LIKE.findall(l)})
archive_like = [m for m in loose if re.fullmatch(r"[A-Za-z0-9_\-]{12,}", m) and not m.startswith(("12:", "code/"))]
assert not archive_like, archive_like
assert not any("jstor" in i for i in IDS), "a jstor item"
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(notes))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert set(urls) == set(IDS), sorted(set(IDS) - set(urls))
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
print(f"links added {count[0]}; item links in notes {len(urls)}; notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
