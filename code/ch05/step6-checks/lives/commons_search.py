"""Search Wikimedia Commons files (namespace 6) and print title, licence, date, artist/credit, size, URL.
usage: python -X utf8 -I commons_search.py > out.txt   (queries are listed in Q below)"""
import urllib.request, urllib.parse, json, re, sys, time
Q = [
 "Henry Cavendish portrait watercolour Alexander", "Lord Charles Cavendish", "Peterhouse Cambridge old print", "Great Marlborough Street London 18th century",
 "Cavendish Clapham Common house", "Devonshire House Piccadilly print",
 "Jacques-Louis David Portrait of Monsieur Lavoisier and his wife", "Marie-Anne Paulze Lavoisier portrait", "Lavoisier portrait engraving",
 "Arsenal Paris Lavoisier laboratory", "Madame Lavoisier drawing respiration experiment", "Academie des sciences Louvre 18th century",
 "Joseph Priestley portrait Ellen Sharples", "Joseph Priestley portrait Rembrandt Peale", "Priestley Fieldhead birthplace",
 "Warrington Academy", "Bowood House Shelburne", "William Petty Earl of Shelburne portrait",
 "Pierre Bayen", "Carl Wilhelm Scheele portrait", "Scheele pharmacy Koping", "Torbern Bergman portrait", "Benjamin Franklin portrait Duplessis",
 "Lavoisier balance Musee des arts et metiers", "Lavoisier Traite elementaire de chimie planche apparatus", "Priestley pneumatic trough Experiments and Observations plate",
 "Philosophical Transactions 1766 title page", "Opuscules physiques et chimiques Lavoisier 1774", "Scheele Chemische Abhandlung von der Luft und dem Feuer 1777 title",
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
    time.sleep(1)
