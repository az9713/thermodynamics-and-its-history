"""Fetch helper for task forerunners (chapter 20). Usage:
  python -X utf8 -I fetch.py meta ID
  python -X utf8 -I fetch.py text ID
  python -X utf8 -I fetch.py pn ID
  python -X utf8 -I fetch.py leaf ID N [W]
  python -X utf8 -I fetch.py file ID NAME      (a file inside an item; NAME validated)
Files go to the scratch folder. Ids and names are validated. Prints the path, then PASS."""
import re, sys, os, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/forerunners/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"}
def ok(s):
    assert re.fullmatch(r"[A-Za-z0-9._-]+", s), s
    return s
def get(url, out):
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return out
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=180) as r:
        data = r.read()
    with open(out, "wb") as f:
        f.write(data)
    return out
if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    cmd, ID = sys.argv[1], ok(sys.argv[2])
    if cmd == "meta":
        print(get(f"https://archive.org/metadata/{ID}", f"{SCR}{ID}_meta.json"))
    elif cmd == "text":
        print(get(f"https://archive.org/download/{ID}/{ID}_djvu.txt", f"{SCR}{ID}_djvu.txt"))
    elif cmd == "pn":
        print(get(f"https://archive.org/download/{ID}/{ID}_page_numbers.json", f"{SCR}{ID}_pn.json"))
    elif cmd == "leaf":
        n = int(sys.argv[3]); w = int(sys.argv[4]) if len(sys.argv) > 4 else 1300
        print(get(f"https://archive.org/download/{ID}/page/leaf{n}_w{w}.jpg", f"{SCR}{ID}_leaf{n}_w{w}.jpg"))
    elif cmd == "file":
        nm = ok(sys.argv[3])
        print(get(f"https://archive.org/download/{ID}/{nm}", f"{SCR}{nm}"))
print("PASS")
