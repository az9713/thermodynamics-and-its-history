"""Search Wikimedia Commons files (namespace 6) and print title, licence, date, artist/credit, size, URL.
usage: python -X utf8 -I commons_search.py > out.txt   (queries are listed in Q below)"""
import urllib.request, urllib.parse, json, re, sys, time
Q = [
 "Henry Cavendish 1731-1810", "Henry Cavendish", "Madame Lavoisier drawing respiration experiment", "Academie des sciences Louvre 18th century",
 "Joseph Priestley portrait", "Priestley Ellen Sharples", "Priestley Fieldhead birthplace",
 "Warrington Academy", "Bowood House", "Earl of Shelburne portrait Gainsborough",
 "Pierre Bayen", "Carl Wilhelm Scheele", "Scheele Koping apotek", "Torbern Bergman", "Benjamin Franklin Duplessis",
 "Lavoisier balance Musee des arts et metiers", "Traite elementaire de chimie Lavoisier planche", "Priestley Experiments and Observations pneumatic trough",
 "Philosophical Transactions 1766 Cavendish factitious air", "Opuscules physiques et chimiques Lavoisier", "Scheele Chemische Abhandlung Luft Feuer 1777",
]
for q in Q:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrsearch":q,"gsrnamespace":6,"gsrlimit":4,"prop":"imageinfo","iiprop":"url|extmetadata|size","iiextmetadatafilter":"LicenseShortName|DateTimeOriginal|Artist|Credit|ObjectName"})
    try:
        req = urllib.request.Request(url, headers={"User-Agent":"book-research-bot/1.0 (generic client)"})
        d = json.load(urllib.request.urlopen(req, timeout=60))
    except Exception as e:
        print("##", q, "ERR", e); continue
    print("##", q)
    pages = d.get("query", {}).get("pages", {})
    for p in sorted(pages.values(), key=lambda x: x.get("index", 0)):
        ii = (p.get("imageinfo") or [{}])[0]; em = ii.get("extmetadata", {})
        g = lambda k: re.sub(r"<[^>]+>", "", em.get(k, {}).get("value", ""))[:70]
        print("  ", p["title"], "|", g("LicenseShortName"), "|", g("DateTimeOriginal"), "|", g("Artist"), "|", ii.get("width"), "x", ii.get("height"))
    time.sleep(8)
