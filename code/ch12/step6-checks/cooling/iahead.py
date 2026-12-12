"""usage: iahead.py ID [ID...] : fetch first 6000 bytes of each item's djvu.txt (HTTP Range) and print the TOME / year line"""
import sys, re, urllib.request
for i in sys.argv[1:]:
    u = "https://archive.org/download/%s/%s_djvu.txt" % (i, i)
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Range": "bytes=0-9000"})
        s = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
        s = re.sub(r"\s+", " ", s)
        m = re.search(r"(TOME|Tome|VOLUME|Volume)[^.]{0,40}", s)
        y = re.findall(r"1[78]\d\d", s)
        print(i, "|", m.group(0) if m else "-", "|", y[:6], "|", s[300:420])
    except Exception as e:
        print(i, "ERR", e)
