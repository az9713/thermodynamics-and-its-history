"""Download djvu texts and page-number maps of archive.org items into the scratch folder (skips files present). usage: python -X utf8 -I dl_texts.py ID [ID ...]"""
import sys, os, urllib.request, json
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch06/lives/")
UA = {"User-Agent": "Mozilla/5.0"}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()
for item in sys.argv[1:]:
    try:
        meta = json.loads(get(f"https://archive.org/metadata/{item}"))
    except Exception as e:
        print("META FAIL", item, e); continue
    files = [f["name"] for f in meta.get("files", [])]
    restricted = meta.get("metadata", {}).get("access-restricted-item")
    title = meta.get("metadata", {}).get("title"); date = meta.get("metadata", {}).get("date") or meta.get("metadata", {}).get("year")
    print(item, "| title:", title, "| date:", date, "| restricted:", restricted)
    txt = [n for n in files if n.endswith("_djvu.txt")]
    pn = [n for n in files if n.endswith("_page_numbers.json")]
    for n in txt[:1]:
        out = S + "t_" + item + ".txt"
        if not os.path.exists(out):
            try:
                open(out, "wb").write(get(f"https://archive.org/download/{item}/{n}")); print("  ok text", n, os.path.getsize(out))
            except Exception as e: print("  FAIL text", n, e)
        else: print("  have text", out)
    for n in pn[:1]:
        out = S + "pn_" + item + ".json"
        if not os.path.exists(out):
            try: open(out, "wb").write(get(f"https://archive.org/download/{item}/{n}")); print("  ok pn")
            except Exception as e: print("  FAIL pn", e)
    if not txt: print("  no djvu text; files:", files[:8])
