import urllib.request, sys, os
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
def get(url, out):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=300) as r:
        data = r.read()
    open(out, "wb").write(data)
    return len(data)
# usage: dl2.py URL OUT
print(get(sys.argv[1], S + sys.argv[2]))
