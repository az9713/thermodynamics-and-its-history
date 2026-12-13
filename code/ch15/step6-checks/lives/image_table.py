"""Build the image table of the lives report from commons_info.json (argv[1]); writes markdown to argv[2].
Selection and the identification notes are in SEL. A file with a PD-US-only template or a CC licence is not selected.
Prints PASS when every selected key matched exactly one record and none carries a CC or PD-US licence name.
"""
import json, re, sys, urllib.parse

recs = json.load(open(sys.argv[1], encoding="utf-8"))
strip = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()

SEL = [  # (key in title, subject, identification basis)
    ("Julius Robert Mayer von Friedrich Berrer (portrait)", "Mayer, engraved portrait", "the Commons title and the credit (a print dealer's page); the image was not opened in this task"),
    ("Julius Robert Mayer von Friedrich Berrer 2", "Mayer, same portrait", "Commons title; credit Clendening library page; the image was not opened in this task"),
    ("Julius Robert von Mayer 1878", "Mayer, portrait of 1878", "Commons title and date; credit 'zvab' (a book dealer)"),
    ("PSM V15 D302", "Mayer, wood engraving", "Popular Science Monthly vol. 15 caption (title of the file)"),
    ("Familie-mayer-heilbronn", "Mayer family of Heilbronn, painting 1820/25", "Commons title only: whether Robert Mayer is shown is not stated in the fields read"),
    ("Mayer'sche Apotheke, Geburtshaus", "house of birth, Heilbronn, Rosengasse (photograph before 1882)", "holder record: Stadtarchiv Heilbronn, signature D032-441, in the credit line"),
    ("Stadtplan von Heilbronn aus dem Jahre 1877", "map of Heilbronn 1877", "title of the file and credit (Denkmaltopographie)"),
    ("Heilbronn-hafenmarkt1868", "Heilbronn, harbour market (19th century)", "title of the file only"),
    ("Eckarth 1801 10 Heilbronn", "Heilbronn, view of 1801", "holder: SLUB Dresden digital collection (credit line)"),
    ("James Prescott Joule by Alfred Brothers", "Joule, photograph c. 1875", "file title; credit: the Metropolitan Museum of Art"),
    ("Portrait of Dr. James P. Joule (4670370)", "Joule, photograph c. 1875", "file title; holder: National Library of Wales (credit line)"),
    ("James Prescott Joule by John Collier, 1882", "Joule, painting 1882", "file title; credit 'ssplprints' (Science and Society Picture Library)"),
    ("James Prescott Joule, ante 1880 - Accademia delle Scienze di Torino 0158.jpg", "Joule, photograph before 1880", "holder record: Archivio storico dell'Accademia delle Scienze, Turin; artist Barraud and Jerrard"),
    ("ETH-BIB-Joule, James Prescott (1818-1889)-Portrait-Portr 08162", "Joule, portrait c. 1860", "holder catalogue title: ETH-Bibliothek"),
    ("ETH-BIB-Joule, James Prescott (1818-1889)-Portrait-Portr 09531", "Joule, portrait c. 1870", "holder catalogue title: ETH-Bibliothek"),
    ("PSM V05 D008 James Prescott Joule", "Joule, wood engraving 1874", "Popular Science Monthly vol. 5 caption"),
    ("Helmholtz 1848.jpg", "Helmholtz at 27, 1848 (printed 1906)", "taken from Koenigsberger 1906 on the Internet Archive (credit line)"),
    ("Hermann von Helmholtz Litho", "Helmholtz, lithograph 1857", "file title; credit: own photograph of an original lithograph of the Austrian National Library (ONB), Vienna; artist Rudolf Hoffmann"),
    ("Plate 08 Hermann von Helmholtz, Photograph album", "Helmholtz, photograph before 1877", "holder: Darwin Correspondence Project / Cambridge (credit line); artist Emil Rade"),
    ("Hermann von Helmholtz photographed in 1884", "Helmholtz, carte de visite 1884", "file title; artist Julius Cornelius Schaarwaechter"),
    ("Hermann von Helmholtz by Hans Schadow", "Helmholtz, painting 1891", "holder: BBAW archive (credit line)"),
    ("Hermann von Helmholtz 01", "Helmholtz, heliogravure (before 1894)", "source: Zeitschrift fuer Physikalische Chemie vol. 15 (1894), credit line"),
    ("Hermann von Helmholtz photographed by Brady", "Helmholtz, photograph Sept. 1893", "holder: Library of Congress (credit line)"),
    ("Die Gartenlaube (1891) 593", "Helmholtz article, Gartenlaube 1891 p. 593", "the page of the periodical (title of the file); contents not viewed"),
    ("Trautschold liebig laboratorium 1841", "Liebig laboratory, Giessen, 1841", "file title; artist Wilhelm Trautschold"),
    ("Justus von Liebigs Labor, 1840", "Liebig laboratory, Giessen (1841)", "file title; artist Wilhelm Trautschold"),
    ("Justus von Liebig by Trautschold", "Liebig, painting c. 1846", "file title; artist Wilhelm Trautschold"),
    ("Liebig 1839", "Liebig, portrait 1839", "file title; credit: a Giessen University publication (PDF)"),
    ("Justus von Liebig um 1853 001", "Liebig, salt-paper photograph c. 1853", "credit: Zeno.org; artist Alois Loecherer"),
    ("Hanfstaengl, Franz (1804-1877) - Justus von Liebig", "Liebig, photograph c. 1866", "file title; artist Franz Hanfstaengl"),
    ("Albert, Joseph - Justus von Liebig mit Freunden", "Liebig with friends, 1865", "credit: Zeno.org image 20001843761"),
    ("File:Seguin.jpg", "Seguin, portrait by Hippolyte Flandrin", "file title; artist named in the file"),
    ("Poggendorff Litho", "Poggendorff, lithograph", "credit: own photograph of an original lithograph of the ONB, Vienna; artist Rudolph Hoffmann"),
    ("Johann Christian Poggendorff.jpg", "Poggendorff, portrait", "file title only"),
]
CC = re.compile(r"CC[ -]BY|CC0|cc-by|NC", re.I)
rows, bad = [], 0
for key, subj, basis in SEL:
    m = [r for r in recs if key in r["title"]]
    if len(m) != 1:
        print("MATCH", len(m), key)
        bad += 1
        continue
    r = m[0]
    if CC.search(r["lic"]) or any("PD-US" in c and "PD-old" not in " ".join(r["cats"]) for c in r["cats"]):
        print("LICENCE FLAG", r["title"], r["lic"], r["cats"])
        bad += 1
    name = r["title"][5:]
    url = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(r["title"].replace(" ", "_"), safe=":_(),'")
    pd = ", ".join(c for c in r["cats"] if re.search(r"PD|CC-PD", c))
    date = strip(r["date"]).split("date QS")[0][:40]
    rows.append(f"| {name} | {subj} | {date} | {strip(r['artist']).replace('Unknown authorUnknown author','unknown')[:70]} | {strip(r['credit'])[:90]} | {url} | {r['lic']} ({pd}) | {basis} |")
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(rows) + "\n")
print(len(rows), "rows;", bad, "problems")
print("PASS" if bad == 0 else "FAIL")
