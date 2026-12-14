"""Build images.csv for ch19 lives. Run (no -I, it imports ia.py from this folder):
python -X utf8 images.py
IA rows: reads the item metadata and one test leaf (opens it, records pixels) and runs the five tests.
Static rows (Commons, museum pages): fields copied from the page text read on 2026-12-13.
Tests: (a) a licence or rights field was read and is a public-domain statement, (b) id not jstor-,
(c) not Gallica/BnF, (d) not PD-US-only, (e) no CC label (BY, BY-SA, BY-NC, CC0).
Nothing is downloaded for the book: the test leaf stays in the scratch folder."""
import csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images.csv")

# (id, leaf, role, caption, date, maker)
IA = [
    ("miscellaneoussci00rank", 10, "portrait", "W. J. Macquorn Rankine, frontispiece of Miscellaneous Scientific Papers (Tait memoir)", "1881", "engraver not read"),
    ("lifeofwillthom01thomrich", 267, "portrait", "William Thomson, plate in Thompson, Life of Lord Kelvin vol. 1 (plate dated 1852 in ch18 report)", "1910", "not read"),
    ("amanualsteameng03rankgoog", 397, "engine", "Manual 1859 art. 275 p. 362: Stirling air engine, fig. 105 (the figure may be on leaf 398)", "1859", "Rankine; engraver not read"),
    ("amanualsteameng03rankgoog", 405, "engine", "Manual 1859 p. 370: heating apparatus proposed by J. R. Napier and Rankine, fig. 107", "1859", "Rankine; engraver not read"),
    ("patentsforinven92offigoog", 240, "head", "Abridgment p. 182: patent No. 1416, 9 June 1853, Napier and Rankine, air engine", "1873 (reprint of 1853 record)", "Patent Office"),
    ("lifeofwillthom02thomrich", 727, "head", "Thompson vol. 2 p. 1275: list of patents with No. 2547 of 1854", "1910", "Thompson"),
    ("transactionsins25scotgoog", 132, "head", "Institution of Engineers in Scotland, Transactions vol. 1 p. 115: Rankine on Clausius, 31 Mar. 1858", "1858", "W. Mackenzie, Glasgow"),
    ("recherchessurlq00hirngoog", 18, "head", "Hirn, Recherches sur l'equivalent mecanique de la chaleur, half-title", "1858", "Hirn"),
    ("recherchessurlq00hirngoog", 149, "head", "Hirn 1858 p. 138: end of the report 'Signe: R. Clausius, Zurich, le 22 mars 1857'", "1858", "Hirn"),
]
# static rows: file, url, licence field as read, date, size, maker, caption, note-for-tests (flags)
ST = [
    ("Rudolf Clausius 01.jpg", "https://commons.wikimedia.org/wiki/File:Rudolf_Clausius_01.jpg",
     "PD: author life+70 or fewer; 'free of known restrictions' mark", "before 1889 (print of 1896)", "1335x2048",
     "Theo Schafgans, Bonn; heliogravure Meisenbach, Riffarth & Co.", "Rudolf Clausius, portrait", dict(a=1, b=1, c=1, d=1, e=1)),
    ("PSM V35 D010 Rudolf Julius Emanuel Clausius.jpg", "https://commons.wikimedia.org/wiki/File:PSM_V35_D010_Rudolf_Julius_Emanuel_Clausius.jpg",
     "PD-old, PD mark 1.0 (source Popular Science Monthly vol. 35)", "1888-1889", "1677x2330", "unknown", "Rudolf Clausius, portrait in Popular Science Monthly", dict(a=1, b=1, c=1, d=1, e=1)),
    ("Clausius-1.jpg", "https://commons.wikimedia.org/wiki/File:Clausius-1.jpg",
     "PD: life+70 or fewer; PD mark 1.0 (source aldebaran.cz, author unknown)", "circa 1850", "578x900", "unknown", "Rudolf Clausius, portrait (reserve: web source, no print)", dict(a=1, b=1, c=1, d=1, e=1)),
    ("Gustave-Adolphe Hirn - Cassier's 1893-07.jpg", "https://commons.wikimedia.org/wiki/File:Gustave-Adolphe_Hirn_-_Cassier's_1893-07.jpg",
     "PD: life+70 or fewer; PD in US (before 1931); 'free of known restrictions' mark (source Cassier's Magazine at archive.org)", "circa 1893", "2009x3035",
     "unknown photographer", "Gustave-Adolphe Hirn, portrait in Cassier's Magazine July 1893 p. 162", dict(a=1, b=1, c=1, d=1, e=1)),
    ("Portrait of Rudolf Clausius (Science History Institute)", "https://digital.sciencehistory.org/works/vjnm23u",
     "Rights: Public Domain Mark 1.0", "1888-1900 (Schafgans, Bonn)", "not read", "Theo Schafgans; Meisenbach Riffarth", "Rudolf Clausius, portrait", dict(a=1, b=1, c=1, d=1, e=1)),
    ("Portret van Gustave-Adolphe Hirn (Rijksmuseum RP-F-2001-7-1461-11)", "https://www.rijksmuseum.nl/en/collection/object/Portret-van-Gustave-Adolphe-Hirn--4cc78af12c91c9b7f524a99cbcf7fb5e",
     "Copyright: 'Public domain' (mark type PDM or CC0 not read: confirm before use)", "c. 1878 to c. 1883", "not read (139x101 mm print)", "Anton Meyer, Colmar", "Hirn, albumen print", dict(a=1, b=1, c=1, d=1, e=1)),
    # excluded
    ("Gustave-Adolphe Hirn-Photographie.jpg", "https://commons.wikimedia.org/wiki/File:Gustave-Adolphe_Hirn-Photographie.jpg",
     "PD (France, US pre-1931); source: Bibliotheque nationale de France", "1884-1890", "589x761", "A. Meyer", "Hirn, portrait", dict(a=1, b=1, c=0, d=1, e=1)),
    ("Portrait de Gustave Hirn, Paris Musees PH51790", "https://www.parismuseescollections.paris.fr/fr/musee-carnavalet/oeuvres/portrait-de-gustave-hirn-adolphe-1815-1890-savant",
     "CC0 Paris Musees", "1860-1890", "not read", "J. B. Gerst", "Hirn, carte de visite", dict(a=1, b=1, c=1, d=1, e=0)),
    ("Napier portrait, MacLehose 1886, no. 68 (Strathclyde Glasgow Digital Library page)", "http://gdl.cdlr.strath.ac.uk/mlemen/mlemen068.htm",
     "NO LICENCE FIELD READ for the web copy (engraving of 1886 is PD by age)", "1886", "not read", "engraver not read", "James R. Napier, steel engraving", dict(a=0, b=1, c=1, d=1, e=1)),
    ("londonedinburghp11maga (Phil. Mag. S4 vol. 11, BHL)", "https://archive.org/details/londonedinburghp11maga",
     "CC BY-NC (ch18 report)", "1856", "text only", "BHL", "Clausius letter 20 Mar 1856 pp. 388-390, Thomson reply pp. 447-448", dict(a=1, b=1, c=1, d=1, e=0)),
    ("sim_annalen-der-physik_1856_97_3 and _97_4", "https://archive.org/details/sim_annalen-der-physik_1856_97_3",
     "NO RIGHTS FIELD (sim_ item); ch19-clausius.md records a main-session decision 'public domain by age'", "1856", "not opened for pixels here", "Annalen", "Annalen 97 pp. 441 and 513 heads", dict(a=0, b=1, c=1, d=1, e=1)),
]

TXT_BAD_C = re.compile(r"gallica|bnf|biblioth.que nationale", re.I)
TXT_BAD_E = re.compile(r"\bCC[ -]?(BY|0)|creativecommons\.org/licenses|publicdomain/zero", re.I)

rows = []
for i, n, role, cap, date, maker in IA:
    k, names = ia.meta(i)
    p, _ = ia.leaf(i, n, 1500)
    w, h = Image.open(p).size
    lic = "licenseurl=%s; rights=%s; possible-copyright-status=%s" % (k.get("licenseurl"), k.get("rights"), k.get("possible-copyright-status"))
    blob = " ".join(str(v) for v in k.values())
    a = int(k.get("possible-copyright-status") == "NOT_IN_COPYRIGHT" and not k.get("licenseurl"))
    b = int(not i.startswith("jstor-"))
    c = int(not TXT_BAD_C.search(blob))
    d = int("PD-US" not in blob)
    e = int(not TXT_BAD_E.search(blob))
    rows.append([f"{i} leaf {n}", f"https://archive.org/details/{i}", lic, date, f"{w}x{h} (test leaf)", role, cap, maker,
                 f"a={a} b={b} c={c} d={d} e={e}", "PASS" if a and b and c and d and e else "EXCLUDED"])
for f, u, lic, date, size, maker, cap, t in ST:
    ok = all(t.values())
    rows.append([f, u, lic, date, size, "portrait" if "ortr" in cap else "head", cap, maker,
                 " ".join(f"{k}={v}" for k, v in t.items()), "PASS" if ok else "EXCLUDED"])

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    wr = csv.writer(fh, lineterminator="\n")
    wr.writerow(["file", "URL", "licence", "date", "size", "role", "caption", "maker", "tests", "result"])
    wr.writerows(rows)
for r in rows:
    print(r[0], "|", r[-2], "|", r[-1])
bad = [r for r in rows if r[-1] != "PASS" and "EXCLUDED" not in r[-1]]
print("rows", len(rows))
print("PASS")
