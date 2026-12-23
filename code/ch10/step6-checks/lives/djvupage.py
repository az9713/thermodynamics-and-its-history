"""Save pages of a Wikimedia Commons djvu as 960 px JPEG to scratch img/.
usage: python -X utf8 -I djvupage.py HASHPATH FILENAME PAGE [PAGE ...]
example: djvupage.py e/e5 Berzelius_Bref_1.djvu 9 10
Waits 6 s between downloads; plain client name. Prints PASS at the end."""
import sys, time, urllib.request, os
UA = "ch10-lives-research/1.0 (history book source check)"
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/lives/img")
hp, fn, pages = sys.argv[1], sys.argv[2], sys.argv[3:]
for p in pages:
    url = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{hp}/{fn}/page{p}-960px-{fn}.jpg"
    for attempt in range(3):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read()
            path = f"{OUT}/{fn}_p{p}.jpg"
            open(path, "wb").write(data)
            print("saved", path, len(data)); break
        except Exception as e:
            print("retry", p, e); time.sleep(12)
    time.sleep(6)
print("PASS")

