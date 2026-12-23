"""Helper: archive.org metadata, djvu text, page images for the joule task.
usage: python -X utf8 -I fetch.py meta ID
       python -X utf8 -I fetch.py txt ID
       python -X utf8 -I fetch.py img ID LEAF [W]
"""
import sys, os, json, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch15/joule")
UA = {"User-Agent": "Mozilla/5.0 (X11; research-client)"}

def get(url, out=None, timeout=120):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
    if out:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "wb").write(data)
    return data

if __name__ == "__main__":
    cmd, ID = sys.argv[1], sys.argv[2]
    if cmd == "meta":
        d = json.loads(get(f"https://archive.org/metadata/{ID}"))
        md = d.get("metadata", {})
        print(json.dumps({k: md.get(k) for k in ("title", "date", "year", "volume", "publisher", "licenseurl", "possible-copyright-status", "rights", "mediatype")}, ensure_ascii=False, indent=1))
        print([f["name"] for f in d.get("files", []) if f["name"].endswith(("djvu.txt", "page_numbers.json", ".pdf"))])
    elif cmd == "txt":
        out = f"{SCR}/{ID}_djvu.txt"
        data = get(f"https://archive.org/download/{ID}/{ID}_djvu.txt", out)
        print(len(data), out)
    elif cmd == "img":
        leaf = sys.argv[3]
        w = sys.argv[4] if len(sys.argv) > 4 else "1300"
        out = f"{SCR}/img/{ID}_{leaf}.jpg"
        try:
            data = get(f"https://archive.org/download/{ID}/page/leaf{leaf}_w{w}.jpg", out)
            print(len(data), out)
        except Exception as e:
            print("ERR", e)
