"""Rights tests and leaf size for the archive.org image candidates of chapter 20 lives; writes images.csv.
Tests: (a) licence field, (b) id not jstor-*, (c) not Gallica/BnF, (d) not PD-US-only, (e) no CC label.
Leaf size comes from <id>_scandata.xml (w, h of the original scan, in pixels); no image is downloaded.
Commons rows are filled in from commons.py / commons_desc.py runs (hard-coded below with the run's values)."""
import re, csv, json, pathlib, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (history-book-research)"}
OK = re.compile(r"[A-Za-z0-9._-]+")
HERE = pathlib.Path(__file__).resolve().parent
SCR = pathlib.Path((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/lives"))

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()

# (what, id, leaf, printed page, date of object)
IA = [
    ("Clausius 1857, Annalen 100 p. 353 (head)", "sim_annalen-der-physik_1857_100_3", 0, "353", "1857"),
    ("Clausius 1858, Annalen 105 p. 239 (head)", "sim_annalen-der-physik_1858_105_10", 78, "239", "1858"),
    ("Kroenig 1856, Annalen 99 p. 315 (head)", "sim_annalen-der-physik_1856_99_10", 138, "315", "1856"),
    ("Buijs-Ballot 1858, Annalen 103 p. 240 (head)", "sim_annalen-der-physik_1858_103_2", 63, "240", "1858"),
    ("Joule 1848, Memoirs Manchester vol. 9 p. 107 (head)", "memoirsofliterar09lite", 121, "107", "1851 vol.; read 1848"),
    ("Herapath 1821, Annals of Philosophy n.s. 1 p. 273 (head)", "annalsofphilosop01lond", 297, "273", "1821"),
    ("Waterston 1845/1892, Phil. Trans. 183 p. 1 (head)", "philosophicaltra183roya", 29, "1", "1892"),
    ("Waterston 1892, Phil. Trans. 183 A, Plate 1, Chart of Vapours (foldout; read on the image)", "philosophicaltra183roya", 109, "Plate 1", "1892 (print; the chart carries an October date of the 1840s)"),
    ("Waterston 1892, Phil. Trans. 183 A, second foldout (Plate 2 by the volume contents; not viewed)", "philosophicaltra183roya", 111, "Plate 2?", "1892"),
]
rows, bad = [], []
for what, ident, leaf, page, date in IA:
    assert OK.fullmatch(ident), ident
    mp = SCR / f"{ident}.meta.json"
    if not mp.exists():
        mp.write_bytes(get(f"https://archive.org/metadata/{ident}"))
    md = json.loads(mp.read_text(encoding="utf-8")).get("metadata", {})
    names = [f["name"] for f in json.loads(mp.read_text(encoding="utf-8")).get("files", []) if f["name"].lower().endswith("scandata.xml")]
    w = h = pn = None
    sizenote = ""
    if names:
        assert OK.fullmatch(names[0]), names[0]
        sp = SCR / f"{ident}_scandata.xml"
        if not sp.exists():
            sp.write_bytes(get(f"https://archive.org/download/{ident}/{names[0]}"))
        txt = sp.read_text(encoding="utf-8", errors="replace")
        m = re.search(r'<page leafNum="%d">(.*?)</page>' % leaf, txt, re.S)
        if m:
            g = lambda tag: (re.search(rf"<{tag}>(.*?)</{tag}>", m.group(1)) or [None, None])[1]
            w, h, pn = g("origWidth"), g("origHeight"), g("pageNumber")
    if not w:
        # no scandata: open the leaf once at width 1000 and read the JPEG header (scaled size, not the original)
        jp = SCR / f"{ident}_leaf{leaf}_probe.jpg"
        jp.write_bytes(get(f"https://archive.org/download/{ident}/page/leaf{leaf}_w1000.jpg"))
        b = jp.read_bytes(); i = 2
        while i < len(b):
            if b[i] != 0xFF: i += 1; continue
            mk = b[i + 1]
            if mk in (0xC0, 0xC1, 0xC2):
                h, w = int.from_bytes(b[i + 5:i + 7], "big"), int.from_bytes(b[i + 7:i + 9], "big"); break
            i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
        sizenote = "; no scandata in the item: size is that of the JPEG returned for a request at w1000 (scale rule of the service not checked)"
        jp.unlink()
    lic = md.get("licenseurl") or ""
    rights = md.get("rights") or ""
    coll = md.get("collection"); coll = ";".join(coll) if isinstance(coll, list) else str(coll)
    contrib = str(md.get("contributor", "")); sponsor = str(md.get("sponsor", ""))
    a = f"licenseurl={lic or 'none'}; rights={rights or 'none'}"
    b = not ident.startswith("jstor")
    c = not re.search(r"gallica|bnf|biblioth.que nationale", " ".join([contrib, sponsor, coll, ident]), re.I)
    d = not re.search(r"US only|PD-US", " ".join([lic, rights]), re.I)
    e = not re.search(r"creativecommons\.org/(licenses|publicdomain/zero)|CC[ -]BY|CC0", lic + " " + rights, re.I)
    ok = b and c and d and e
    url = f"https://archive.org/download/{ident}/page/leaf{leaf}_w1000.jpg"
    rows.append([what, ident, leaf, page, url, a, date, f"{w}x{h}", f"b={b} c={c} d={d} e={e}", "CANDIDATE" if ok else "EXCLUDED",
                 f"contributor={contrib[:40]}; scandata pageNumber of this leaf={pn}{sizenote}"])
    print(rows[-1])
    if not ok: bad.append(ident)

# Commons rows: values as printed by commons.py info / commons_desc.py (run 2026-12-13)
COMMONS = [
    ("Herapath portrait (painting of 1815, destroyed 1951)", "File:John herapath.jpg", "https://commons.wikimedia.org/wiki/File:John_herapath.jpg",
     "PD-old-70", "1815", "294x357", "CANDIDATE (weak provenance: source is a Substack page; no CC label; pd by age)"),
    ("Buijs-Ballot portrait, before 1923", "File:Christophorus Henricus Diedericus Buys-Ballot.jpg",
     "https://commons.wikimedia.org/wiki/File:Christophorus_Henricus_Diedericus_Buys-Ballot.jpg", "PD-old-100-1923", "before 1923", "1024x1342",
     "CANDIDATE (source: Museum Boerhaave press photo page; no author named)"),
    ("Buijs-Ballot portrait, about 1857", "File:Buys-Ballot 1857.png", "https://commons.wikimedia.org/wiki/File:Buys-Ballot_1857.png",
     "PD-old", "1857 (from a 1953 book)", "320x394", "CANDIDATE (small; reproduced from a 1953 book at dbnl.org; author unknown)"),
    ("Waterston portrait, before 1883", "File:Waterston.jpg", "https://commons.wikimedia.org/wiki/File:Waterston.jpg",
     "cc-by-4.0 and PD-old both on the file page", "before 1883", "240x240", "EXCLUDED by test (e): the file page carries a CC BY 4.0 label"),
    ("Buijs-Ballot portrait", "File:Christophorus Buys Ballot.jpg", "https://commons.wikimedia.org/wiki/File:Christophorus_Buys_Ballot.jpg",
     "CC BY-SA 4.0", "2022", "1676x1983", "EXCLUDED by test (e)"),
    ("Buijs-Ballot portraits, Rijksmuseum (3 files)", "File:C.H.D. Buys Ballot ... RP-P-1906-940.jpg and two more", "commons.wikimedia.org",
     "CC0", "1860-1898", "various", "EXCLUDED by test (e): CC0"),
    ("Buijs-Ballot portrait by G.L. Mulder, 1883", "File:Christophorus Henricus Didericus Buys Ballot - G.L. Mulder - btv1b84502538 (1 of 4).jpg",
     "commons.wikimedia.org", "PD", "1883", "1544x2518", "EXCLUDED by test (c): the id btv1b... is a Gallica/BnF ark"),
    ("Waterston, MNRAS 17 no. 7 pp. 205-206 (page images)", "paper-doi-10_1093_mnras_17_7_205", "https://archive.org/details/paper-doi-10_1093_mnras_17_7_205",
     "Public Domain Mark; description: 'public domain in USA'", "1857-05-08 (Crossref)", "not measured", "EXCLUDED by test (d): the item's own text says public domain in USA"),
    ("Official report of the German naturalists, Bonn 1857 and Karlsruhe 1858", "amtlicherbericht33gese", "https://archive.org/details/amtlicherbericht33gese",
     "CC BY-NC 3.0 (BHL)", "1857-1858", "not measured", "EXCLUDED by test (e): text read only"),
    ("Phil. Mag. volumes 12, 14, 16 (BHL, Waterston 1858; Clausius, Joule 1857)", "londonedinburghp14maga and others", "archive.org",
     "CC BY-NC (BHL)", "1857-1858", "not measured", "EXCLUDED by test (e): text read only"),
    ("Kroenig grave, Berlin?", "File:Grabstaette Prof. Dr. August Kroenig und Familie.jpg", "commons.wikimedia.org", "CC BY-SA 4.0", "2026", "3000x1999",
     "EXCLUDED by test (e); also a photograph of a grave, not of the physicist"),
]
for what, f, url, lic, date, size, verdict in COMMONS:
    rows.append([what, f, "", "", url, lic, date, size, "", verdict, ""])

# By reference: rights tests were made in the chapter that holds the image (manifest named in the note); nothing is searched again here.
REFS = [
    ("Bernoulli, Hydrodynamica 1738, title leaf", "ch03/img/bernoulli-hydrodynamica-1738-title-leaf.jpg", "1010x1250"),
    ("Bernoulli, Hydrodynamica 1738, Sectio X p. 200", "ch03/img/bernoulli-1738-sectio-x-p200.jpg", "1611x2000"),
    ("Bernoulli, Hydrodynamica 1738, fold-out plate with Fig. 56 (cylinder and piston)", "ch03/img/bernoulli-1738-tab-fig56.jpg", "1592x2000"),
    ("Bernoulli portraits (Huber, ETH, Rijksmuseum 1744, Grooth, Haid)", "ch03/img/MANIFEST.md section F and H", "see manifest"),
    ("Clausius portrait, ETH-Bibliothek, about 1865", "ch17/img/MANIFEST.md", "see manifest"),
    ("Clausius portraits: Schafgans (Commons Rudolf Clausius 01.jpg), Popular Science Monthly 1888", "ch19/img/MANIFEST.md rows 23, 24", "see manifest"),
    ("Clausius, Annalen 79 p. 368 (1850 head)", "ch17/img/MANIFEST.md", "see manifest"),
    ("Joule portraits (PSM 1874, Brothers c1875, Collier 1882, ETH c1870, NLW c1875)", "ch15/img/MANIFEST.md rows 20 to 24", "see manifest"),
    ("Zuerich Polytechnic (Semper building)", "ch19/img/MANIFEST.md: grep for Polytechni, Zuerich, Semper finds no image", "none"),
]
for what, f, size in REFS:
    rows.append([what, f, "", "", "", "by reference", "", size, "", "BY REFERENCE (tests made in that chapter)", ""])

out = HERE / "images.csv"
with out.open("w", encoding="utf-8", newline="") as fh:
    wr = csv.writer(fh, lineterminator="\n")
    wr.writerow(["what", "file_or_id", "leaf", "page", "URL", "licence", "date", "size_px", "tests_b_c_d_e", "verdict", "note"])
    wr.writerows(rows)
print("rows:", len(rows), "excluded among archive items:", bad)
print("PASS")
