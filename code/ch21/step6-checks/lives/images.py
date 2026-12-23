"""Build images.csv for the report ch21-lives.md (part D) and check the five tests on every row.
usage: python -X utf8 -I images.py        (downloads a leaf from archive.org only when no file of that leaf is in the scratch folder)
Columns: id, status (USE or EXCLUDED), file_or_page, url, rights_as_read, date, maker, width, height, caption, t_a_licence_field, t_b_not_jstor,
t_c_not_gallica_bnf, t_d_not_us_only, t_e_no_cc_label, reason.
A row with status USE must pass all five tests; a row with status EXCLUDED must fail at least one test or carry a reason. Last line: PASS."""
import csv, glob, os, re, sys, urllib.request
from PIL import Image
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/lives/")
OUT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/code/ch21/step6-checks/lives/images.csv")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
T = (True,) * 5
CM = "https://commons.wikimedia.org/wiki/File:"

def leaf_size(i, n):
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
    fs = sorted(glob.glob(SCR + "%s_leaf%d_w*.jpg" % (i, n)), key=lambda f: -os.path.getsize(f))
    if not fs or Image.open(fs[0]).size[0] < 1500:
        f = SCR + "%s_leaf%d_w4000.jpg" % (i, n)
        open(f, "wb").write(urllib.request.urlopen(urllib.request.Request("https://archive.org/download/%s/page/leaf%d_w4000.jpg" % (i, n), headers=UA), timeout=120).read())
        fs = [f]
    return Image.open(fs[0]).size

R = []  # (id, status, file, url, rights, date, maker, size, caption, tests, reason)
def com(i, st, name, rights, date, maker, size, cap, tests=T, reason=""):
    R.append((i, st, name, CM + name.replace(" ", "_"), rights, date, maker, size, cap, tests, reason))
def arc(i, st, aid, leaf, page, rights, date, maker, cap, tests=T, reason=""):
    R.append((i, st, "%s leaf %d (%s)" % (aid, leaf, page), "https://archive.org/details/%s" % aid, rights, date, maker, leaf_size(aid, leaf), cap, tests, reason))

# portraits and groups (Commons; rights read by commons.py info / commons_desc.py)
com("P1", "USE", "Stanislao Cannizzaro 01.jpg", "Commons licence template PD-old; copyrighted: False", "prior 1907 (printed in Zeitschrift fuer Physikalische Chemie vol. 56, 1906)", "maker not named (scan by Armin Kuebelbeck)", (1003, 1500), "Stanislao Cannizzaro, portrait photograph printed in 1906")
com("P2", "USE", "A. Kekule ca1856.jpg", "Commons licence template PD-old; copyrighted: False", "date field 1862 (the file name says ca. 1856)", "maker not named", (993, 1403), "August Kekule at Heidelberg (date doubtful: 1856 or 1862)")
com("P3", "USE", "AK Bunsen-Heidelberg 1857.jpg", "Commons licence template PD-old; copyrighted: False", "1857", "maker not named; source University and State Library Bonn (page 999424)", (3069, 2176), "Lunch-table group of Bunsen's co-workers, Heidelberg, 1857: 12 men named on the Commons page, among them Kekule, L. Meyer and Pavesi (names from the Commons description)")
com("P4", "USE", "Lothar Meyer 1883.jpg", "Commons licence template PD-old-100; copyrighted: False", "11 Jan. 1883", "Wilhelm Hornung", (693, 1033), "Lothar Meyer, portrait photograph, Tuebingen, 1883")
com("P5", "USE", "L. Meyer - 1877.jpg", "Commons licence template PD-old; copyrighted: False", "20 Feb. 1877", "Schulz & Suck", (649, 981), "Lothar Meyer, portrait photograph, 1877")
com("P6", "USE", "Charles-Adolphe Wurtz2.jpg", "Commons licence template PD-old; copyrighted: False", "circa 1870", "maker not named; source BIU Sante (Paris), not BnF", (618, 796), "Adolphe Wurtz, portrait, circa 1870")
com("P7", "USE", "Chimiste Jean Baptiste Dumas.jpg", "Commons licence templates PD-US-expired and PD-old-70; copyrighted: False; source: La France illustree, 11e annee, no. 491, 26 Apr. 1884, p. 261", "26 Apr. 1884 (date of the magazine number; Dumas died 10 Apr. 1884)", "maker not named (a printed illustration)", (2848, 3496), "Jean-Baptiste Dumas the chemist (1800 to 1884), illustration in La France illustree, 26 Apr. 1884; not the Lyon namesake")
com("X12", "EXCLUDED", "Jean Baptiste André Dumas.jpg", "Commons licence template PD-old (msg); source Smithsonian Libraries Scientific Identity", "not stated", "maker not named", (1088, 1340), "Dumas portrait, no date", T, "HELD: no date and no maker; replaced by P7 which has a dated source")
com("X13", "EXCLUDED", "Friedrich Wöhler.jpg", "Commons licence template PD-old-100-expired; source line is a blogspot image file", "1841 (uploader field)", "C. Cook (uploader field)", (891, 1158), "Woehler portrait dated 1841 on the Commons page", T, "HELD: the source is a blog file and the maker and date are the uploader fields; P9 covers Woehler")
com("P9", "USE", "AK Friedrich Wöhler - Juni 1863.jpg", "Commons licence template PD; copyrighted: False", "June 1863", "Atelier Gebr. Steuber, Goettingen", (3744, 2958), "Woehler with his doctoral students and guest lecturers at Goettingen, June 1863 (names from the Commons description)")
com("X14", "EXCLUDED", "Raffaele Piria.jpg", "Commons licence template PD-old; source torinoscienza.it gallery; Permission field empty", "not stated", "maker not named", (863, 1450), "Raffaele Piria, portrait", T, "HELD: no date and no maker on the file page (the rule asks both); no other Piria portrait passes; ch10 precedent: excluded until a date is found")
com("P11", "USE", "Kekulé, Friedrich August – Lehrbuch der Organischen Chemie, 1861 – BEIC 6594362.jpg", "Commons licence template PD-old-70-expired; BEIC digital library partnership", "1861", "Friedrich August Kekule; printer Enke, Erlangen", (1183, 1979), "Title page, Lehrbuch der organischen Chemie, vol. 1, Erlangen, Enke, 1861")
com("P12", "USE", "Karlsruhe Staendehaus 1822.jpg", "Commons licence template PD-old-70-expired; source Sander, Karlsruhe einst und jetzt, 1911, p. 88", "before 1911 (Commons Date field)", "maker not named", (1436, 1034), "The Staendehaus at Karlsruhe in a print of 1911; the link to the sessions of 1860 (the Chamber of Deputies named by the Revue germanique) is H (see D4)")
# excluded
com("X1", "EXCLUDED", "Cannizzaro Stanislao.jpg", "Commons licence template PD-US", "6 May 1897 (Nature supplement)", "maker not named", (421, 642), "Cannizzaro, scan of the photograph in Nature, 1897", (True, True, True, False, True), "licence template is PD-US only")
com("X2", "EXCLUDED", "Portrait of Stanislao Cannizzaro - DPLA.jpg", "Commons licence template PD-US (Science History Institute via DPLA)", "undated", "maker not named", (2602, 3520), "Cannizzaro portrait, DPLA", (True, True, True, False, True), "licence template is PD-US only")
com("X3", "EXCLUDED", "Raffaele Piria (1814-1865).tiff", "CC BY-SA 4.0 (Museo Galileo)", "2016 scan", "Museo Galileo", (3669, 4908), "Piria, Museo Galileo scan", (True, True, True, True, False), "CC BY-SA label")
com("X4", "EXCLUDED", "RaffaelePiria.jpg", "Commons licence template PD-old|100; source a personal blog post (liveinternet.ru/users/kakula)", "upload date 2014 (no date of the picture)", "maker not named", (539, 699), "Piria portrait from a blog", T, "source is a personal blog post; no date and no maker; a lower-grade source than P10, not used")
com("X5", "EXCLUDED", "Couper Archibald Scott.jpg", "Commons licence template PD-old, with the uploader's remark that the scan 'would seem to qualify as fair use'", "picture of 1857 or 1858 per Dobbin 1934 (J. Chem. Educ., June 1934, p. 332); scan from J. Chem. Educ. Dec. 1930, p. 2819", "photographer not named (Artist field: James C. Irvine, the 1930 journal author)", (298, 511), "Couper portrait scanned from the Journal of Chemical Education, 1930", (False, True, True, True, True), "rights not clear: the file page says 'a small, grainy, low-resolution scan would seem to qualify as fair use' next to the PD-old template; 298 x 511 pixels")
com("X6", "EXCLUDED", "Sitzungssaal der 2. Kammer des Badischen Landtags - LABW - Generallandesarchiv Karlsruhe J-B Karlsruhe 245.jpeg", "CC BY 4.0", "1898", "Jakob Dolland", (1474, 1831), "Meeting room of the Second Chamber, photograph of 1898", (True, True, True, True, False), "CC BY label")
com("X7", "EXCLUDED", "Ständehaus (in Karlsruhe) - LABW - Generallandesarchiv Karlsruhe J-B Karlsruhe 110.jpeg", "CC BY 4.0", "between 1826 and 1870", "Wilhelm Scheuchzer (1803 to 1866)", (728, 529), "Staendehaus print", (True, True, True, True, False), "CC BY label")
com("X8", "EXCLUDED", "Kekule-Benzene-1865.svg", "CC BY-SA 4.0", "2019", "Popocatomar", (744, 850), "benzene formula of 1865, redrawn", (True, True, True, True, False), "CC BY-SA label; a modern redrawing")
com("X9", "EXCLUDED", "Ad. Wurtz - btv1b10535183q.jpg", "Commons licence: public domain; file name carries the BnF Gallica ark btv1b10535183q", "between 1854 and 1860", "Nadar (1820 to 1910)", (3187, 3933), "Wurtz portrait photograph by Nadar, from Gallica", (True, True, False, True, True), "Gallica or BnF source (ark btv1b)")
com("X10", "EXCLUDED", "Jean-Baptiste Dumas, le chimiste-portrait.jpg", "Commons licence: public domain; source line links to Gallica (ch14/img/MANIFEST.md)", "1905", "maker not named (auteur inconnu)", (4697, 5291), "Dumas 1905 reproduction", (True, True, False, True, True), "Gallica source (ch14/img/MANIFEST.md)")
com("X11", "EXCLUDED", "Weltzien Karl.jpg", "Commons licence template PD", "circa 1865", "maker not named", (164, 210), "Karl Weltzien portrait", T, "164 x 210 pixels: too small to print")
# archive.org pages (image source by age or by PD mark; rights fields as read by ia.py meta)
PDM = "rights field: Creative Commons Public Domain Mark"
arc("A1", "USE", "s696id13664690", 479, "p. 469", PDM + " (Wellcome Library)", "Aug. 1858", "Archibald Scott Couper (printer: Crochard, Paris)", "First page of Couper's paper in the Annales de chimie et de physique, 3rd series, vol. 53")
arc("A2", "USE", "s696id13664690", 490, "p. 480", PDM + " (Wellcome Library)", "Aug. 1858", "Archibald Scott Couper", "Couper's drawn formulae of wood spirit and alcohol, Annales vol. 53, p. 480")
arc("A3", "USE", "s696id13664690", 491, "p. 481", PDM + " (Wellcome Library)", "Aug. 1858", "Archibald Scott Couper", "Couper's drawn formulae of alcohol and ether, Annales vol. 53, p. 481")
arc("A4", "USE", "b22371333", 114, "p. 106", PDM + " (Wellcome Library)", "1864", "Lothar Meyer (Breslau, Maruschke & Berendt)", "L. Meyer, Die modernen Theorien der Chemie, p. 106: Cannizzaro, Kopp and Kekule named for one view; footnote to Cannizzaro's Sunto and Nuovo Cimento")
arc("A12", "USE", "b22371333", 4, "title page", PDM + " (Wellcome Library)", "1864", "Lothar Meyer (Breslau, Maruschke & Berendt)", "Title page of Meyer, Die modernen Theorien der Chemie und ihre Bedeutung fuer die chemische Statik, 'Dr. phil. et med. u. Priv. doc. in Breslau', Breslau, 1864 (faint print under the archive's overlay)")
arc("A5", "USE", "revuegermanique00onzigoog", 733, "p. 727", "no licence field; possible-copyright-status NOT_IN_COPYRIGHT (Google scan); a print of 1860", "1860", "L. Grandeau (printer of the Revue germanique)", "Revue germanique, tome 11, p. 727: the circular of 15 June 1860 introduced")
arc("A6", "USE", "revuegermanique00onzigoog", 732, "p. 726", "no licence field; possible-copyright-status NOT_IN_COPYRIGHT (Google scan); a print of 1860", "1860", "L. Grandeau", "Revue germanique, tome 11, p. 726: the letter from Carlsruhe about the congress")
arc("A7", "USE", "lemoniteurscient2185unse", 1002, "p. 984", "no licence field (Getty/americana scan); a print of 1860", "15 Oct. 1860", "Moniteur scientifique, Quesneville", "Moniteur scientifique, 92nd livraison: 'Congres des chimistes a Carlsruhe', p. 984")
arc("A8", "USE", "chemicalnewsand05croogoog", 558, "p. 226", "no licence field; possible-copyright-status NOT_IN_COPYRIGHT (Google scan); a print of 1860", "20 Oct. 1860", "Chemical News", "Chemical News, 20 Oct. 1860, p. 226: 'The Congress of Chemists at Carlsruhe'")
arc("A9", "USE", "histoiredesdoctr00wurt", 245, "p. 231", "no licence field (University of Toronto scan); a print of 1869", "1869", "Ad. Wurtz", "Wurtz, Histoire des doctrines chimiques, p. 231: diatomic metals 'pour la premiere fois en 1858 par M. Cannizzaro'")
arc("A10", "USE", "orazioneinaugura00cann", 3, "title page", "no licence field; a print of 1863 by an author who died in 1910 (70 years passed in 1980)", "1863", "Stanislao Cannizzaro (Palermo, Tipografia Morvillo)", "Title page of Cannizzaro's inaugural oration at Palermo for the school year 1864")
arc("A11", "USE", "sim_journal-of-the-chemical-society-1862_1872_25", 954, "p. 941", "no licence field (SIM, image source by age); a print of 1872", "1872", "Journal of the Chemical Society", "First page of the Faraday Lecture, 30 May 1872 (see ch21-sunto.md)")
# not images
R.append(("N1", "EXCLUDED", "b21687158 (Alembic Club translation, 1910)", "https://archive.org/details/b21687158", "rights statement CNE (copyright not evaluated)", "1910", "Alembic Club translation", (0, 0), "Sketch of a course of chemical philosophy", (False, True, True, True, True), "translation of 1910 with no mark: text only"))
R.append(("N2", "EXCLUDED", "Kekule, Annalen 106 (1858), p. 129 ff.", "https://zenodo.org/records/1427102", "Creative Commons Zero v1.0 on the deposit; HathiTrust copy is full view in the US only", "1858", "August Kekule", (0, 0), "Kekule's paper of 16 Mar. 1858", (False, True, True, False, False), "CC0 deposit (text reading only) and a PD-US-only copy"))
R.append(("N3", "EXCLUDED", "comptesrendusheb46acad (Couper's note, p. 1157)", "https://archive.org/details/comptesrendusheb46acad", "metadata: no licence field; 'Public domain. The BHL considers...'; the brief rules BHL Comptes rendus volumes as CC BY-NC", "1858", "Couper", (0, 0), "Comptes rendus 46, first page of Couper's note", (False, True, True, True, False), "treated as BHL volume (CC BY-NC per the brief): text only until the BHL page is read"))
R.append(("N4", "EXCLUDED", "amtlicherbericht33gese", "https://archive.org/details/amtlicherbericht33gese", "CC BY-NC (per ch20 manifest)", "1858", "Gesellschaft deutscher Naturforscher und Aerzte", (0, 0), "Amtlicher Bericht, 34th meeting, Karlsruhe 1858", (False, True, True, True, False), "CC BY-NC label: text only"))
R.append(("N5", "EXCLUDED", "Anschuetz 1929 b29931654_0001", "https://archive.org/details/b29931654_0001", "rights statement InC", "1929", "Richard Anschuetz", (0, 0), "August Kekule, 2 vols.", (False, True, True, True, True), "in copyright: not opened"))

R.append(("N6", "EXCLUDED", "Deutsches Museum NL 228/0202 (letter of 12 Jan. 1861)", "https://digital.deutsches-museum.de/item/NL-228-0202", "rights notice: CC BY-SA 4.0", "12 Jan. 1861", "Stanislao Cannizzaro", (0, 0), "Letter, Genoa, French, 2 sheets", (True, True, True, True, False), "CC BY-SA label on the record"))
rows = []
for (i, st, f, u, rt, d, m, sz, cap, tests, why) in R:
    if st == "USE":
        assert all(tests), i
    else:
        assert (not all(tests)) or why, i
    rows.append([i, st, f, u, rt, d, m, sz[0], sz[1], cap] + ["pass" if t else "FAIL" for t in tests] + [why])
with open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow("id status file_or_page url rights_as_read date maker width height caption t_a_licence_field t_b_not_jstor t_c_not_gallica_bnf t_d_not_us_only t_e_no_cc_label reason".split())
    w.writerows(rows)
n_use = sum(1 for r in rows if r[1] == "USE")
print(len(rows), "rows;", n_use, "USE;", len(rows) - n_use, "EXCLUDED; written", OUT)
for r in rows:
    if r[1] == "USE":
        print(" ", r[0], r[7], "x", r[8], r[2][:70])
print("PASS")
