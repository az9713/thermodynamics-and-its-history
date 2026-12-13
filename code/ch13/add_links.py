r"""Link the archive.org item ids that the notes of ch13/chapter13.md print in backticks (adapted from code/ch12/add_links.py).
Usage: python -X utf8 code/ch13/add_links.py [path]   (default ch13/chapter13.md; idempotent: a second run adds 0)

A note is a line that starts with "[^13". In it, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id).
Item links only. The notes print leaves (leaf = page + an offset that differs from item to item); the page index of the
archive.org viewer is another number, and no mapping has been proved for these scans, so no page link is made.
The notes print eleven ids in backticks (found with a regex over the notes: the set of backticked strings of the notes was
printed and read). Each id was opened once at https://archive.org/metadata/<id> in this stage and answered with a title:
  bibliographie-nationale-francaise-livres_1824-06-12_13_24  Bibliographie Nationale Francaise, Livres, 1824-06-12
  bub_gb_QX9iIWF3yOMC                                         Reflexions sur la puissance motrice du feu (Google scan; Public Domain Mark 1.0)
  bulletindesscien79plas                                      Bulletin des sciences
  lifeofrichardtre02trevrich, liferichardtrev00trevgoog, liferichardtrev01trevgoog   Life of Richard Trevithick (1872)
  per_academie-des-sciences_academie-des-sciences_1824_8      Academie des Sciences 1824, vol. 8 (the minutes)
  philtrans06993060                                           Gilbert 1830, Philosophical Transactions (Public Domain Mark 1.0)
  s3id13208210                                                Annales de chimie et de physique, vol. 52 (1833)
  sim_annalen-der-physik_1837_41_7, sim_annalen-der-physik_1843_59_7   Annalen der Physik und Chemie 1837 and 1843
None is a `jstor-*` item. Not linked on purpose: ledger ids (`13:L-...` and the like), file names (`clapeyron1834.pdf`) and
the ids of other chapters (`11:L-...`, `12:G12-...`).
The run asserts that the backticked strings of the notes that look like archive ids are all in IDS, that every id of IDS is
used in a note, and that no link is nested. The file is written with LF line ends (newline="\n"), as the chapter file has them.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch13" / "chapter13.md"
AO = "https://archive.org/details/"
IDS = """bibliographie-nationale-francaise-livres_1824-06-12_13_24 bub_gb_QX9iIWF3yOMC bulletindesscien79plas
lifeofrichardtre02trevrich liferichardtrev00trevgoog liferichardtrev01trevgoog per_academie-des-sciences_academie-des-sciences_1824_8
philtrans06993060 s3id13208210 sim_annalen-der-physik_1837_41_7 sim_annalen-der-physik_1843_59_7""".split()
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
lines = [do_note(l, count) if l.startswith("[^13") else l for l in src.split("\n")]
with open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines))
c2 = [0]
assert [do_note(l, c2) if l.startswith("[^13") else l for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^13")]
# every backticked string of a note that is not linked and not a ledger id or a file name is listed; none may be an archive id
LIKE = re.compile(r"(?<!\[)`([^`]+)`(?!\]\()")
loose = sorted({m for l in notes for m in LIKE.findall(l)})
archive_like = [m for m in loose if re.fullmatch(r"[A-Za-z0-9_\-]{12,}", m) and not m.startswith(("11:", "12:", "13:", "4:", "code/"))]
assert not archive_like, archive_like
assert not any("jstor" in i for i in IDS), "a jstor item"
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(notes))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert set(urls) == set(IDS), sorted(set(IDS) - set(urls))
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
print(f"links added {count[0]}; item links in notes {len(urls)}; notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
