"""Find which archive.org 'Die Fortschritte der Physik' items hold the volumes for 1850, 1851 and 1852
(the volumes that may review Waterston's abstract of 1851) by reading the first 12000 bytes of the OCR text
of each candidate item.  Ids come from advancedsearch and are validated.  Output: id, year-on-title-page."""
import re, json, urllib.request, urllib.parse
UA = {"User-Agent": "Mozilla/5.0 (history-book-research)"}
OK = re.compile(r"[A-Za-z0-9._-]+")
def js(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
q = 'title:(Fortschritte der Physik) AND creator:(Physikalische Gesellschaft)'
u = "https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) + "&fl[]=identifier&rows=120&output=json"
ids = [d["identifier"] for d in js(u)["response"]["docs"]]
q2 = 'title:(Fortschritte der Physik) AND year:[1845 TO 1860]'
u2 = "https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q2) + "&fl[]=identifier&rows=120&output=json"
ids += [d["identifier"] for d in js(u2)["response"]["docs"]]
ids = sorted(set(i for i in ids if OK.fullmatch(i)))
print(len(ids), "candidates")
found = {}
for i in ids:
    try:
        req = urllib.request.Request(f"https://archive.org/download/{i}/{i}_djvu.txt", headers={**UA, "Range": "bytes=0-14000"})
        t = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    except Exception as e:
        continue
    m = re.search(r"Fortschritte\s+der\s+Physik\s+im\s+Jahre\s+(18\d\d)", t)
    if m:
        found.setdefault(m.group(1), []).append(i)
for y in sorted(found):
    print(y, found[y])
print("PASS")
