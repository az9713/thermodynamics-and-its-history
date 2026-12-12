"""Ask the Wikimedia Commons API for the PDFs of Annales de chimie tome 81 (1812) and 85 (1813).
Plain client name, 5 s between calls. Prints url and size."""
import json, time, urllib.parse, urllib.request

UA = "history-book-source-check/1.0"
names = ["File:Annales de chimie, Tome 81, 1812.pdf", "File:Annales de chimie, tome 81-82, 1812.pdf", "File:Annales de chimie, Tome 85, 1813.pdf"]
for n in names:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "titles": n, "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "format": "json"})
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60))
        for pid, p in d["query"]["pages"].items():
            ii = p.get("imageinfo")
            if not ii:
                print(n, "MISSING")
                continue
            ii = ii[0]
            em = ii.get("extmetadata", {})
            print(n, ii["url"], ii["size"], ii.get("mime"), "| source:", em.get("Credit", {}).get("value", "")[:200], "| licence:", em.get("LicenseShortName", {}).get("value"))
    except Exception as e:
        print("ERR", n, e)
    time.sleep(5)
