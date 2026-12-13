"""Licence details of chosen Commons files (ch15 lives, images).
Reads commons_cats.json (argv[1]) from commons_list.py, picks titles that contain one of KEYS,
asks the API (plain client name, 4 s wait) for licence name, credit, artist, date, templates and
categories with 'PD' or 'Public domain' in the name, and writes argv[2] (JSON). Prints PASS.
"""
import json, sys, time, urllib.parse, urllib.request, re

UA = "history-book-image-check/1.0"
API = "https://commons.wikimedia.org/w/api.php"
KEYS = [
    "Berrer", "Julius Robert von Mayer 1878", "PSM V15 D302", "Julius Robert Meyer", "Julius Robert von Mayer.jpg",
    "Familie-mayer-heilbronn", "Mayer'sche Apotheke", "Heilbronn-hafenmarkt1868", "Stadtplan von Heilbronn aus dem Jahre 1877",
    "Eckarth 1801",
    "ETH-BIB-Joule", "Alfred Brothers", "John Collier, 1882", "Joule James Jeens", "Joule James sitting",
    "Portrait of Dr. James P. Joule (4670370)", "ante 1880", "PSM V05 D008 James", "Joule's Apparatus (Harper", "JouleWater-Changing",
    "Joule-1.jpg", "Joule-3.jpg", "Joule.jpg", "James Joule.jpg", "SS-joule",
    "Helmholtz 1848", "Hermann von Helmholtz Litho", "Hermann von Helmholtz photographed in 1884", "Reichard & Lindner",
    "Plate 08 Hermann von Helmholtz", "Hermann von Helmholtz 01", "PSM V71 D290", "Hermann von Helmholtz4", "Hermann von Helmholtz by Hans Schadow",
    "Hermann von Helmholtz photographed by Brady", "Die Gartenlaube (1891) 593",
    "Baron Gustus von Liebig and the Giessen", "Trautschold liebig laboratorium", "Justus von Liebigs Labor, 1840", "Liebig 1839.jpg",
    "Justus von Liebig by Trautschold", "Justus von Liebig Litho", "Hanfstaengl", "Chemischen Instituts von Liebich", "Justus von Liebig um 1853",
    "Young-Justus-Liebig", "Albert, Joseph", "Kopp Wöhler Buff",
    "Marc Seguin, par Hippolyte Flandrin", "Seguin.jpg", "Marc Seguin, par Daniel Nemoz",
    "Poggendorff Litho", "Johann Christian Poggendorff.jpg",
]
d = json.load(open(sys.argv[1], encoding="utf-8"))
titles = []
for rows in d.values():
    for r in rows:
        if any(k in r["title"] for k in KEYS) and r["title"] not in titles:
            titles.append(r["title"])
print(len(titles), "titles")


def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except Exception as e:
            print("retry", e)
            time.sleep(10)
    return {}


strip = lambda s: re.sub(r"<[^>]+>", "", s or "").replace("\n", " ").strip()
out = []
for i in range(0, len(titles), 8):
    chunk = titles[i:i + 8]
    r = get({"action": "query", "format": "json", "titles": "|".join(chunk),
             "prop": "imageinfo|templates|categories", "iiprop": "extmetadata|url",
             "tllimit": "60", "cllimit": "80",
             "iiextmetadatafilter": "LicenseShortName|UsageTerms|Artist|DateTimeOriginal|Credit|ImageDescription|Attribution"})
    for p in r.get("query", {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        em = ii.get("extmetadata", {})
        g = lambda k: strip((em.get(k) or {}).get("value", ""))
        tpl = [t["title"][9:] for t in p.get("templates", []) if re.search(r"PD|Public|cc-|CC|Copyright|Licen|Anonymous|Old|old", t["title"])]
        cats = [c["title"][9:] for c in p.get("categories", []) if re.search(r"PD|Public domain|CC|Copyright", c["title"])]
        out.append({"title": p["title"], "lic": g("LicenseShortName"), "terms": g("UsageTerms")[:120], "date": g("DateTimeOriginal")[:50],
                    "artist": g("Artist")[:110], "credit": g("Credit")[:160], "templates": tpl[:12], "cats": cats[:8],
                    "url": ii.get("descriptionurl", "")})
    time.sleep(4)
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "records")
print("PASS")
