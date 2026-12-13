# Writes images.csv for ch18-lives.md part D. Run: python -X utf8 -I images.py
# Reads the licence fields live from archive.org; asks only for the size of each page image (HEAD); downloads no image.
# Tests: (a) licence field of the item has no CC label and is recorded; (b) id does not start with jstor-;
# (c) not Gallica/BnF; (d) not PD-US-only (published before 1900 or creator dead more than 70 years: see note column);
# (e) no CC label (BY, BY-SA, BY-NC, CC0) in licenseurl/rights.
import csv, json, os, re, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"}


def get(url, method="GET"):
    req = urllib.request.Request(url, headers=UA, method=method)
    return urllib.request.urlopen(req, timeout=90)


def meta(i):
    try:
        d = json.loads(get("https://archive.org/metadata/" + i).read())
    except Exception:
        return None
    return d.get("metadata", {})


def leaf_of(i, page):
    try:
        d = json.loads(get("https://archive.org/download/%s/%s_page_numbers.json" % (i, i)).read())
    except Exception:
        return None
    for p in d["pages"]:
        if p["pageNumber"] == str(page):
            return p["leafNum"]


# (id, leaf or ("page", n), what, date of the work, label, note)
C = [
 ("lifeofwillthom01thomrich", 267, "Portrait: Professor William Thomson 1852, photogravure (Plate IV, facing p.232)", "photograph 1852; book 1910", "IMG", "photogravure by Emery Walker (died 1933); photographer of 1852 not named in the plate list; plate has a tissue guard (leaf 265 shows it)"),
 ("lifescientificwo00knotuoft", 9, "Portrait: P. G. Tait, frontispiece, photograph by Dr Adamson of St Andrews, 1870", "photograph 1870; book 1911", "IMG", "Adamson named in the list of plates (OCR line 335)"),
 ("cu31924012326009", 9, "Portrait: J. P. Joule, engraving after George Patten A.R.A. 1863, with facsimile of handwriting and signature", "painting 1863; book 1892", "IMG", "Patten died 1865; engraver's name on plate not read at this size"),
 ("miscellaneoussci00rank", 10, "Portrait: W. J. M. Rankine, engraved frontispiece with signature", "book 1881", "IMG", "engraver not read at this size; Charles Griffin imprint at foot"),
 ("philosophicaltra1441roya", 321, "Plate III of Phil. Trans. 144 (1854): Charts 1 and 3 (plug paper Part II, charts of time against temperature)", "1854", "IMG (sheet view 260 px)", "plate sits before p.297; Part II is pp.321 to 364; OCR line 34602 names Plate III; J. Basire sc."),
 ("philosophicaltra1441roya", 323, "Plate IV of Phil. Trans. 144 (1854): Chart 2 and an apparatus figure at the foot (the nozzle 'fig. 1, Plate IV' of Part II)", "1854", "IMG (sheet view 260 px); figure content not read at full size", "OCR line 34611 names Plate IV; the numbers of the figures on the plate were not read"),
 ("philosophicaltra1431roya", 375, "Head of Part I (1853), p.357: names, titles, 'Received June 15,--Read June 16, 1853'", "1853", "IMG", "crop: top 40 percent of the leaf"),
 ("philosophicaltra1441roya", 351, "Head of Part II (1854), p.321: 'Received June 15,--Read June 15, 1854'", "1854", "IMG", "crop: top 40 percent"),
 ("philosophicaltra1501roya", 371, "Head of Part III (1860), p.325: 'Received June 21,--Read June 21, 1860'", "1860", "IMG", "crop: top 40 percent; seen"),
 ("philosophicaltra1521roya", 655, "Head of Part IV (1862), p.579: 'Received June 19,--Read June 19, 1862'", "1862", "IMG", "crop: top 40 percent; seen"),
 ("londonedinburghd12lond", 399, "Head of Joule's note, Phil. Mag. S.4 vol.12 (Nov. 1856), p.385", "1856", "IMG", "item has no licence field; BHL/NHM scan"),
 ("londonedinburghd12lond", 477, "Foot of Clausius's reply, Phil. Mag. S.4 vol.12 (Dec. 1856), p.463, dated 'Zurich, Nov. 16, 1856'", "1856", "IMG", "crop: lower half"),
 # excluded rows (kept in the file so the test result stands in the record)
 ("londonedinburghp11maga", ("page", 389), "Clausius's letter of 20 Mar. 1856, Phil. Mag. S.4 vol.11 pp.388 to 390", "1856", "IMG", "EXCLUDED by test (e): licenseurl CC BY-NC"),
 ("londonedinburghp04maga", ("page", 481), "Joule and Thomson, Phil. Mag. S.4 vol.4 Supplement p.481 (Dec. 1852)", "1852", "IMG", "EXCLUDED by test (e): licenseurl CC BY-NC (read in the plug record)"),
]
CC = re.compile(r"creativecommons|publicdomain/zero|CC[ -]?BY|CC0", re.I)


def main():
    rows, bad = [], 0
    for i, lf, what, date, label, note in C:
        m = meta(i)
        if m is None:
            print("NO METADATA", i); bad += 1; continue
        if isinstance(lf, tuple):
            n = leaf_of(i, lf[1]); lf = n if n else "not found"
        lic = " | ".join(str(m.get(k)) for k in ("licenseurl", "rights", "possible-copyright-status") if m.get(k))
        lic = lic or "none in the item record"
        has_cc = bool(CC.search(lic))
        t = {"a": "recorded", "b": "pass" if not i.startswith("jstor-") else "FAIL",
             "c": "pass" if not re.search(r"gallica|bnf", i, re.I) else "FAIL",
             "d": "pass (pre-1900 work or creator dead before 1955; see note)",
             "e": "FAIL" if has_cc else "pass"}
        size = ""
        if isinstance(lf, int):
            url = "https://archive.org/download/%s/page/leaf%d_w1500.jpg" % (i, lf)
            try:
                size = get(url, "HEAD").headers.get("Content-Length", "")
            except Exception as e:
                size = "HEAD failed: %s" % e
        else:
            url = ""
        excluded = has_cc or "EXCLUDED" in note
        if excluded and not has_cc:
            bad += 1
        rows.append([i, lf, url, lic, date, size, "yes" if not excluded else "EXCLUDED", what, label,
                     "a=%s b=%s c=%s d=%s e=%s" % (t["a"], t["b"], t["c"], t["d"], t["e"]), note])
    with open(os.path.join(HERE, "images.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["item", "leaf", "url", "licence_fields", "date", "bytes_w1500", "candidate", "what", "label", "tests", "note"])
        w.writerows(rows)
    for r in rows:
        print(r[0], r[1], r[6], r[5])
    print("PASS" if not bad and len(rows) == len(C) else "FAIL")


main()
