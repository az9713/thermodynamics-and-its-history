"""Download URLs to the scratch folder. Usage: python -X utf8 -I web_get.py NAME URL [NAME URL ...]  (plain client name; 3 s between calls)"""
import sys, urllib.request, time
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch11/lives/")
a = sys.argv[1:]
for k in range(0, len(a), 2):
    n, u = a[k], a[k + 1]
    try:
        d = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "history-research-client/1.0"}), timeout=90).read()
        open(OUT + n, "wb").write(d)
        print(n, len(d))
    except Exception as e:
        print(n, "ERR", e)
    time.sleep(3)
print("PASS")
