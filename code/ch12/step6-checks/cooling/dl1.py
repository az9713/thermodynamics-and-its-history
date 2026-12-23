import urllib.request, json, sys, os
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
def get(url, out, binary=True):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    open(out, "wb").write(data)
    return len(data)
ID = sys.argv[1]
os.makedirs(S, exist_ok=True)
print(get("https://archive.org/metadata/" + ID, S + ID + "_meta.json"))
m = json.load(open(S + ID + "_meta.json", encoding="utf-8"))
print(m.get("metadata", {}).get("title"), m.get("metadata", {}).get("date"), m.get("metadata", {}).get("year"))
for f in m.get("files", []):
    print(f["name"], f.get("size"))
