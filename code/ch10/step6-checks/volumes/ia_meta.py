import sys, json, urllib.request
# usage: python -X utf8 -I ia_meta.py id1 id2 ...   prints title/volume/date or "none"
for i in sys.argv[1:]:
    try:
        d = json.load(urllib.request.urlopen("https://archive.org/metadata/" + i, timeout=60))
        m = d.get("metadata")
        print(i, "|", m.get("title") if m else None, "|", m.get("volume") if m else None, "|", m.get("date") if m else None) if m else print(i, "none")
    except Exception as e:
        print(i, "ERR", e)
