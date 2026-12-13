"""Fetch URLs to files. Usage: python -X utf8 -I fetch.py URL OUT [URL OUT ...]. Prints size or error."""
import sys, urllib.request, os
UA = "research-client/1.0"
a = sys.argv[1:]
for i in range(0, len(a), 2):
    url, out = a[i], a[i + 1]
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            d = r.read()
        open(out, "wb").write(d)
        print("OK", len(d), out)
    except Exception as e:
        print("FAIL", url, e)

