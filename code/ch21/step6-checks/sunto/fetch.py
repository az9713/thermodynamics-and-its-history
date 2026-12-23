"""Download files of an archive.org item into the scratch folder (ids validated).
usage: python -X utf8 -I fetch.py ID FILENAME [FILENAME...]
"""
import re, sys, os, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
def ok(s): return re.fullmatch(r"[A-Za-z0-9._-]+", s) is not None
def get(url, dest):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    with open(dest, "wb") as f:
        f.write(data)
    return len(data)
if __name__ == "__main__":
    item = sys.argv[1]
    assert ok(item)
    for fn in sys.argv[2:]:
        assert ok(fn), fn
        url = f"https://archive.org/download/{item}/{fn}"
        os.makedirs(SCR + item, exist_ok=True)
        try:
            n = get(url, SCR + item + "/" + fn)
            print("OK", fn, n)
        except Exception as e:
            print("FAIL", fn, e)
    print("DONE")
