"""Fetch the page image of Google Books id VQOrAAAAIAAJ (Il Nuovo cimento vol. 7, 1858) for a page label, using the signed
URL that the book page gives. usage: python -X utf8 -I gb_page.py PA321 [ZOOM]  (ZOOM 1 to 6; default 3)
Output: scratch/gb_<label>_z<zoom>.png"""
import re, sys, urllib.request, html
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept-Language": "en"}
label = sys.argv[1]
zoom = sys.argv[2] if len(sys.argv) > 2 else "3"
assert re.fullmatch(r"P[A-Z]\d{1,4}", label)
assert zoom in ("1", "2", "3", "4", "5", "6")
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
page = get("https://www.google.com/books/edition/_/VQOrAAAAIAAJ?hl=en&gbpv=1&pg=" + label).decode("utf-8", "replace")
urls = re.findall(r"books/content\?id=VQOrAAAAIAAJ&amp;pg=" + label + r"&amp;img=1&amp;zoom=\d&amp;hl=en&amp;sig=[A-Za-z0-9_-]+", page)
print("signed urls:", len(urls))
if urls:
    u = "https://books.google.com/" + html.unescape(urls[0]).replace("zoom=3", "zoom=" + zoom)
    try:
        d = get(u)
        open(SCR + "gb_" + label + "_z" + zoom + ".png", "wb").write(d)
        print("OK", len(d), d[:8])
    except Exception as e:
        print("FAIL", e)
