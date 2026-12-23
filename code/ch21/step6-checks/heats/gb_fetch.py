"""Fetch page images of Google Books id VQOrAAAAIAAJ (Il Nuovo cimento vol. 7, 1858) for page labels, via the signed
URLs of the book page (method of ../sunto/gb_page.py, which found the route). Added here: the parameter &w=1400 gives a
1400 px wide image (the sunto helper's zoom=4 and 5 gave no larger image; w= does).
usage: python -X utf8 -I gb_fetch.py W LABEL [LABEL ...]   (LABEL like PA339; W 600 to 1600)
Output: scratch/gb_<label>_w<W>.png ; prints PASS when every label gave an image."""
import re, sys, time, urllib.request, html, os
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/heats/")
os.makedirs(SCR, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept-Language": "en"}
W = sys.argv[1]
labels = sys.argv[2:]
assert re.fullmatch(r"\d{3,4}", W)
for l in labels:
    assert re.fullmatch(r"P[A-Z]\d{1,4}", l)

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()

ok = 0
for label in labels:
    out = SCR + "gb_" + label + "_w" + W + ".png"
    if os.path.exists(out) and os.path.getsize(out) > 50000:
        print(label, "cached", os.path.getsize(out)); ok += 1; continue
    try:
        page = get("https://www.google.com/books/edition/_/VQOrAAAAIAAJ?hl=en&gbpv=1&pg=" + label).decode("utf-8", "replace")
        urls = re.findall(r"books/content\?id=VQOrAAAAIAAJ&amp;pg=" + label + r"&amp;img=1&amp;zoom=\d&amp;hl=en&amp;sig=[A-Za-z0-9_-]+", page)
        if not urls:
            print(label, "no signed url"); continue
        u = "https://books.google.com/" + html.unescape(urls[0]) + "&w=" + W
        d = get(u)
        open(out, "wb").write(d)
        print(label, "OK", len(d), d[:4])
        ok += 1
    except Exception as e:
        print(label, "FAIL", e)
    time.sleep(3)
print("PASS" if ok == len(labels) else "FAIL: %d of %d" % (ok, len(labels)))
