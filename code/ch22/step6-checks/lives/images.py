"""Image candidates of the ch22 lives task: read the archive.org rights fields, download one page image each (width 1800),
record the size in pixels, apply tests a to e of hard rule 1, and write images.csv.
usage: python -X utf8 -I images.py        Last line: PASS (every candidate that is listed as USED passes a to e)"""
import csv, json, os, re, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/lives/")
CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images.csv")
# id, leaf, viewer index (MD5 test, viewer.py), page, what, maker, date of the object, basis of the right
C = [
    ("lifeofjamesclerk00campuoft", 10, 9, "frontispiece", "Steel engraving of J. C. Maxwell (plate list p. xv: 'Engraved by Stodart, after a Photograph by Fergus of Greenock')", "G. J. Stodart (engraver); Fergus of Greenock (photographer)", "print 1882", "print dated before 1900 that contains the image: the frontispiece of the Life (1882)"),
    ("lifeofjamesclerk00campuoft", 11, 10, "title page", "Title page of the Life of James Clerk Maxwell (Campbell and Garnett, Macmillan, London, 1882)", "Macmillan (publisher)", "1882", "print dated before 1900"),
    ("lifeofjamesclerk00campuoft", 381, 376, "p. 341", "Letter of 5 Jan. 1865 to C. H. Cay with Maxwell's sketch of lines and reticulations", "J. C. Maxwell (d. 1879)", "5 Jan. 1865 (letter); print 1882", "maker died 1879; print dated before 1900"),
    ("lifeofjamesclerk00campuoft", 358, 353, "p. 318", "Page with 'Mrs. Maxwell acted as stoker'", "Campbell (d. 1908)", "print 1882", "print dated before 1900"),
    ("lifeofjamesclerk00campuoft", 375, 370, "p. 335", "Head of the letter to Campbell, 21 Apr. 1862", "J. C. Maxwell (d. 1879)", "21 Apr. 1862; print 1882", "maker died 1879; print dated before 1900"),
    ("per_abstracts-of-the-papers-printed-in-the-philoso_1866_156", 264, 264, "p. 249", "First page of the Bakerian lecture 'On the Viscosity or Internal Friction of Air and other Gases', Phil. Trans. 156", "J. C. Maxwell (d. 1879)", "read 8 Feb. 1866; print 1866", "maker died 1879; print dated before 1900"),
    ("per_abstracts-of-the-papers-printed-in-the-philoso_1867_157", 62, 62, "p. 49", "First page of 'On the Dynamical Theory of Gases', Phil. Trans. 157", "J. C. Maxwell (d. 1879)", "read 31 May 1866; print 1867", "maker died 1879; print dated before 1900"),
    ("sim_annalen-der-physik_1862_115_1", 12, 12, "p. 1", "First page of Clausius, 'Ueber die Waermeleitung gasfoermiger Koerper', Annalen der Physik und Chemie 115", "R. Clausius (d. 1888)", "print 1862 (end line: Zurich, October 1861)", "maker died 1888; print dated before 1900"),
    ("bub_gb_UFRGAAAAcAAJ", 35, 35, "p. 21", "First page of Part II of 'Illustrations of the Dynamical Theory of Gases', Phil. Mag. (4) 20", "J. C. Maxwell (d. 1879)", "print July 1860", "maker died 1879; print dated before 1900"),
    ("scientificpapers02maxwuoft", 35, 34, "Plate IX (vol. II)", "Plate of the apparatus of the Bakerian lecture (figs. 1 to 10; Phil. Trans. Plate XXI)", "J. C. Maxwell (d. 1879); ed. W. D. Niven (d. 1917)", "reprint 1890", "print dated before 1900; both died before 1956"),
    ("scientificpapers01maxw", 428, 427, "p. 380", "End of Prop. I and start of Prop. IV (x, y, z independent; N f(x) f(y) f(z)); no figure on this page (reprint of 1890)", "J. C. Maxwell (d. 1879); ed. W. D. Niven (d. 1917)", "reprint 1890", "print dated before 1900; both died before 1956"),
    ("scientificpapers01maxw", 425, 424, "p. 377 (number faint on the leaf; page + 48)", "First page of Part I, Illustrations of the Dynamical Theory of Gases (reprint of 1890)", "J. C. Maxwell (d. 1879); ed. W. D. Niven (d. 1917)", "reprint 1890", "print dated before 1900; both died before 1956"),
    ("transactionsofca09camb", 216, 215, "p. [8] of vol. IX part II (leaf = page + 208)", "First page of Stokes, On the Effect of the Internal Friction of Fluids on the Motion of Pendulums, [Read December 9, 1850.] (Trans. Cambridge Phil. Soc. 9, print 1851)", "G. G. Stokes (d. 1903)", "print 1851 (volume dated 1851 to 1856)", "maker died 1903; print dated before 1900"),
]
# candidates examined and excluded (no download): id or place, reason
X = [
    ("londonedinburghp19maga (Phil. Mag. 19 pp. 19 and 434 to 436)", "CC BY-NC (test e fails): text only"),
    ("reportofbritisha61brit (Report for 1860, p. 15)", "CC BY-NC 3.0 licenseurl (test e fails): text only"),
    ("reportofbritisha60adva (Report for 1859, p. 9)", "CC BY-NC (test e fails): text only"),
    ("paper-doi-10_1038_021043a0 (Nature 13 Nov. 1879)", "Public Domain Mark alone, a mirror with no maker: not enough alone; text only"),
    ("Zenodo copies of the Annalen", "CC0 (test e fails)"),
    ("jstor-* items", "test b fails by name; none used"),
    ("Commons search 14 Dec. 2026 (retry; four queries answered)", "Maxwell, Stokes, Graham and O. E. Meyer candidates examined by commons.py info and the extmetadata fields; results in the next rows"),
    ("Commons: Thomas Graham by Maull & Polybank, 1856 (credit Bonhams)", "Commons description: published in 'Photographic Portraits of Living Celebrities', December 1856; the page of that print was not seen and the makers' death years are not read: a Commons tag alone is not enough; LEAD ONLY"),
    ("Commons: James Clerk Maxwell, G.J. Stodart, 1890", "credit a Google Arts and Culture page; date and licence are the uploader's tags; no printed page seen: not accepted (the Life's frontispiece is used instead)"),
    ("Commons: George Gabriel Stokes 1874 by Lowes Dickinson; 1875 engraving by C H Jeans; 1880-89 by Mrs Eveleen Myers", "uploaded as CC BY-SA 2.0 by the uploader (Teresa Stokes): test e fails"),
    ("Commons: Oskar Emil Meyer by Nathan Raschkow Jr (Kunstbibliothek Berlin; Staatliche Museen zu Berlin, object 1817535)", "the Commons template says the maker died in 1929 (before 1956) but I found no source for the death year (one web search: nothing): not accepted; LEAD ONLY"),
    ("Commons: 'James Clark Maxwell and his wife by Jemima Blackburn.jpg' (credit ArtUK; 'attributed to Jemima Blackburn (1823-1909)'; date 'before 1879'; Katherine Maxwell seated beside Maxwell)", "Commons template says public domain by life plus 70; the attribution is 'attributed to', the death year is the Commons description's, and I did not open the ArtUK page: LEAD ONLY, not accepted"),
    ("Commons: KatherineClerkMaxwell-1869.jpg (149 x 172 px) and JamesClerkMaxwell-KatherineMaxwell-1869.jpg", "no maker, no source and no description in the extmetadata fields: no basis; not accepted"),
    ("Commons: Glenlair House - geograph.org.uk - 156704.jpg; Marischal College results", "geograph files are CC BY-SA; the Marischal results are PDFs or a modern photograph (tower detail, 2010): not accepted; D.4 not reached otherwise"),
    ("Clausius portrait (ch17 and ch20 MANIFEST.md)", "reuse by reference; not searched again"),
    ("Stokes portraits (ch16 MANIFEST.md)", "all candidates excluded there"),
]


def jget(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90))


def fetch(i, leaf):
    p = OUT + "%s_leaf%d_w1800.jpg" % (i, leaf)
    if not os.path.exists(p):
        u = "https://archive.org/download/%s/page/leaf%d_w1800.jpg" % (i, leaf)
        open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read())
    return p


rows, meta = [], {}
for i, leaf, vi, page, what, maker, date, basis in C:
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
    if i not in meta:
        m = jget("https://archive.org/metadata/" + i).get("metadata", {})
        meta[i] = m
    m = meta[i]
    lic = m.get("licenseurl") or ""
    rights = m.get("rights") or ""
    pcs = m.get("possible-copyright-status") or ""
    coll = m.get("collection") or []
    coll = coll if isinstance(coll, list) else [coll]
    try:
        from PIL import Image
        size = "%dx%d" % Image.open(fetch(i, leaf)).size
    except Exception as e:
        size = "download failed: %s" % str(e)[:60]
    a = "licence field: " + (lic or rights or "none") + ("; status " + pcs if pcs else "")
    b = not i.startswith("jstor-")
    c = not re.search(r"gallica|bnf", i + " ".join(coll), re.I)
    d = "PD-US" not in (rights + pcs + lic)
    e = not re.search(r"creativecommons.org/licenses/|publicdomain/zero", lic)
    ok = b and c and d and e
    rows.append([i, leaf, vi if vi is not None else "not tested", page, what, maker, date, basis, size, a,
                 "b %s" % ("pass" if b else "FAIL"), "c %s" % ("pass" if c else "FAIL"),
                 "d %s" % ("pass" if d else "FAIL"), "e %s" % ("pass" if e else "FAIL"),
                 "USED" if ok else "EXCLUDED", "https://archive.org/details/%s/page/n%s" % (i, vi if vi is not None else leaf)])
with open(CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "leaf", "viewer_index", "page", "object", "maker", "date", "basis", "size_px", "a_licence_field",
                "b", "c", "d", "e", "result", "url"])
    w.writerows(rows)
    for k, why in X:
        w.writerow([k, "", "", "", "", "", "", "", "", "", "", "", "", "", "EXCLUDED: " + why, ""])
for r in rows:
    print(r[0], r[1], "vi", r[2], r[3], r[8], "|", r[9], "|", " ".join(r[10:14]), r[14])
assert all(r[14] == "USED" for r in rows), "a candidate failed a test: see the rows"
print("PASS")
