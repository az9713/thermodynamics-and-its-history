r"""Link the archive.org item ids that ch15/chapter15.md prints in backticks (adapted from code/ch14/add_links.py).
Usage: python -X utf8 code/ch15/add_links.py [path]   (default ch15/chapter15.md; idempotent: a second run adds 0)

In a note (a line that starts with "[^15") or in the body, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id).
Item links only. The notes print leaves (leaf = page + an offset that differs from item to item); the page index of the
archive.org viewer is another number, and no mapping has been proved for these scans, so no page link is made.
The chapter prints 20 archive ids in backticks (found with a regex over the whole file: the set of backticked strings of the notes and of
the body was printed and read). Each id was opened once at https://archive.org/metadata/<id> in this stage and answered with a title:
  bemerkungenberd00mayegoog                      Bemerkungen ueber das mechanische Aequivalent der Waerme (Mayer, 1851; Google scan)
  berdieerhaltung00berlgoog                      Ueber die Erhaltung der Kraft (Helmholtz; Google scan of the facsimile of 1966)
  bub_gb_D39EPLUgjMwC                            De l'Influence des chemins de fer ... (licence URL: public domain mark 1.0)
  comptes-rendus-hebdomadaires-academie-des-sciences_1849-01-22_28_4, ..._1849-11-12_29_20, ..._1855-01-29_40_5   Comptes rendus (issues)
  comptesrendusheb27acad                         Comptes rendus, tome 27
  cu31924012326009                               Memoir of James Prescott Joule
  detkongeligedans52kong                         Det Kongelige Danske videnskabernes selskabs skrifter
  hermannvonhelmho00koenuoft                     Hermann von Helmholtz (Koenigsberger)
  kleinereschrifte00mayeuoft                     Kleinere Schriften und Briefe (Mayer)
  londonedinburghp19lond, ...p23lond, ...p26lond, ...p27lond, ...p31lond   London and Edinburgh Philosophical Magazine (five volumes)
  philosophicaltra1401roya, philosophicaltra1692roya   Philosophical transactions of the Royal Society of London
  wissenschaftlic00helmgoog                      Wissenschaftliche Abhandlungen (Helmholtz; Google scan)
  11881866bsb                                    Die Mechanik der Waerme in gesammelten Schriften (Mayer, 3rd ed.)
Only bub_gb_D39EPLUgjMwC carries a licence URL in its metadata; the others carry none. The links are links to the item pages: no file of
these items is copied into this book, and no page of them is an image of it. None is a `jstor-*` item.
Not linked on purpose: ledger ids (`15:L-...`, `15:M23` and the like, `LI10`, and ids of other chapters) and the three Munich ids
(`bsb10134292`, `bsb10135208`, `bsb10285226`), which are no archive.org items.
The run asserts that the backticked strings that look like archive ids are all in IDS, that every id of IDS is used, and that no link is
nested. The file is written with LF line ends (newline="\n").
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch15" / "chapter15.md"
AO = "https://archive.org/details/"
IDS = """bemerkungenberd00mayegoog berdieerhaltung00berlgoog bub_gb_D39EPLUgjMwC
comptes-rendus-hebdomadaires-academie-des-sciences_1849-01-22_28_4 comptes-rendus-hebdomadaires-academie-des-sciences_1849-11-12_29_20
comptes-rendus-hebdomadaires-academie-des-sciences_1855-01-29_40_5 comptesrendusheb27acad cu31924012326009 detkongeligedans52kong
hermannvonhelmho00koenuoft kleinereschrifte00mayeuoft londonedinburghp19lond londonedinburghp23lond londonedinburghp26lond
londonedinburghp27lond londonedinburghp31lond philosophicaltra1401roya philosophicaltra1692roya wissenschaftlic00helmgoog
11881866bsb""".split()
MUNICH = ("bsb10134292", "bsb10135208", "bsb10285226")
alt = "|".join(re.escape(i) for i in sorted(IDS, key=len, reverse=True))
TICKED = re.compile(r"(?<!\[)`(" + alt + r")`(?!\]\()")
def do_line(line, count):
    def f(m):
        count[0] += 1
        return f"[`{m.group(1)}`]({AO}{m.group(1)})"
    return TICKED.sub(f, line)
with open(P, encoding="utf-8", newline="") as fh:
    src = fh.read()
# The working copy can have CRLF line ends (git autocrlf=true on this machine; the blob in git has LF). Read them as LF.
src = src.replace("\r\n", "\n")
assert "\r" not in src, "the chapter file has a lone CR character"
count = [0]
lines = [do_line(l, count) for l in src.split("\n")]
with open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines))
c2 = [0]
assert [do_line(l, c2) for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^15")]
LIKE = re.compile(r"(?<!\[)`([^`]+)`(?!\]\()")
loose = sorted({m for l in lines for m in LIKE.findall(l)})
archive_like = [m for m in loose if re.fullmatch(r"[A-Za-z0-9_\-]{11,}", m) and not m.startswith("code/") and m not in MUNICH]
assert not archive_like, archive_like
assert all(any(f"`{m}`" in l for l in lines) for m in MUNICH), "a Munich id is not printed any more"
assert not any("jstor" in i for i in IDS), "a jstor item"
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(lines))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert set(urls) == set(IDS), sorted(set(IDS) - set(urls))
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(lines)), "nested link"
inbody = [l for l in lines if not l.startswith("[^15") and "archive.org/details/" in l]
print(f"links added {count[0]}; item links in the chapter {len(urls)} (in notes {sum(len(re.findall('archive.org/details/', l)) for l in notes)}, in the body {sum(len(re.findall('archive.org/details/', l)) for l in inbody)}); notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
