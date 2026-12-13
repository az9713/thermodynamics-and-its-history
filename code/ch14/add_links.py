r"""Link the archive.org item ids that ch14/chapter14.md prints in backticks (adapted from code/ch13/add_links.py).
Usage: python -X utf8 code/ch14/add_links.py [path]   (default ch14/chapter14.md; idempotent: a second run adds 0)

In a note (a line that starts with "[^14") or in the body, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id).
Item links only. The notes print leaves (leaf = page + an offset that differs from item to item); the page index of the
archive.org viewer is another number, and no mapping has been proved for these scans, so no page link is made.
The chapter prints ten ids in backticks (found with a regex over the whole file: the set of backticked strings of the notes and of the
body was printed and read; the other backticked strings are ledger ids such as `14:L-A14-1`). Each id was opened once at
https://archive.org/metadata/<id> in this stage and answered with a title:
  comptes-rendus-hebdomadaires-academie-des-sciences_1853-04-18_36_16   Comptes rendus, 1853-04-18, vol. 36 no. 16
  comptesrendusheb11acad, comptesrendusheb12acad, comptesrendusheb13sean, comptesrendusheb18acad   Comptes rendus, tomes 11, 12, 13 and 18
  mmoiresdelacad21memo, mmoiresdelacad26memo                            Memoires de l'Academie (tomes 21 and 26)
  relationdesexpr00regngoog                                             Relation des experiences (Google scan)
  sim_annalen-der-physik_1842_55_1, sim_annalen-der-physik_1842_57_10   Annalen der Physik und Chemie 1842, vol. 55 no. 1 and vol. 57 no. 10
The metadata of comptesrendusheb12acad, comptesrendusheb13sean, mmoiresdelacad21memo and mmoiresdelacad26memo carry a licence URL
CC BY-NC 3.0. The links are links to the item pages: no file of these items is copied into this book, and no page of them is an image of it.
None is a `jstor-*` item. Not linked on purpose: ledger ids (`14:L-...`, `13:L-...` and the like) and the ids of other chapters.
The run asserts that the backticked strings that look like archive ids are all in IDS, that every id of IDS is used, and that no link is
nested. The file is written with LF line ends (newline="\n"), as the chapter file of chapter 13 is.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch14" / "chapter14.md"
AO = "https://archive.org/details/"
IDS = """comptes-rendus-hebdomadaires-academie-des-sciences_1853-04-18_36_16 comptesrendusheb11acad comptesrendusheb12acad
comptesrendusheb13sean comptesrendusheb18acad mmoiresdelacad21memo mmoiresdelacad26memo relationdesexpr00regngoog
sim_annalen-der-physik_1842_55_1 sim_annalen-der-physik_1842_57_10""".split()
alt = "|".join(re.escape(i) for i in sorted(IDS, key=len, reverse=True))
TICKED = re.compile(r"(?<!\[)`(" + alt + r")`(?!\]\()")
URLTICK = re.compile(r"(?<!\[)`(" + re.escape(AO) + "(" + alt + r"))`(?!\]\()")
def do_line(line, count):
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
lines = [do_line(l, count) for l in src.split("\n")]
with open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines))
c2 = [0]
assert [do_line(l, c2) for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^14")]
# every backticked string that is not linked and not a ledger id is listed; none may be an archive id
LIKE = re.compile(r"(?<!\[)`([^`]+)`(?!\]\()")
loose = sorted({m for l in lines for m in LIKE.findall(l)})
archive_like = [m for m in loose if re.fullmatch(r"[A-Za-z0-9_\-]{12,}", m) and not m.startswith(("code/",))]
assert not archive_like, archive_like
assert not any("jstor" in i for i in IDS), "a jstor item"
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(lines))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert set(urls) == set(IDS), sorted(set(IDS) - set(urls))
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(lines)), "nested link"
inbody = [l for l in lines if not l.startswith("[^14") and "archive.org/details/" in l]
print(f"links added {count[0]}; item links in the chapter {len(urls)} (in notes {sum(len(re.findall('archive.org/details/', l)) for l in notes)}, in the body {sum(len(re.findall('archive.org/details/', l)) for l in inbody)}); notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
