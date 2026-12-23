"""Probe: does the signed Google Books page URL give a larger image with &w=? usage: python -X utf8 -I gb_probe.py LABEL W"""
import re, sys, urllib.request, html
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/heats/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept-Language": "en"}
label, w = sys.argv[1], sys.argv[2]
assert re.fullmatch(r"P[A-Z]\d{1,4}", label) and re.fullmatch(r"\d{3,4}", w)
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
page = get("https://www.google.com/books/edition/_/VQOrAAAAIAAJ?hl=en&gbpv=1&pg=" + label).decode("utf-8", "replace")
urls = re.findall(r"books/content\?id=VQOrAAAAIAAJ&amp;pg=" + label + r"&amp;img=1&amp;zoom=\d&amp;hl=en&amp;sig=[A-Za-z0-9_-]+", page)
print(len(urls))
base = "https://books.google.com/" + html.unescape(urls[0])
for suffix in ("&w=" + w,):
    try:
        d = get(base + suffix)
        open(SCR + "probe_%s_w%s.png" % (label, w), "wb").write(d)
        print(suffix, len(d), d[:4])
    except Exception as e:
        print(suffix, "FAIL", e)
