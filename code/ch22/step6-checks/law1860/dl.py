"""Download helper: dl.py text ID | dl.py pn ID | dl.py img ID LEAF [W] | dl.py meta ID. Output to the scratch folder."""
import re, sys, os, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/law1860/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"}
def ok(s):
    assert re.fullmatch(r"[A-Za-z0-9._-]+", s), s
    return s
def get(url, out):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    with open(out, "wb") as f:
        f.write(data)
    return len(data)
def main(a):
    cmd, id_ = a[0], ok(a[1])
    os.makedirs(SCR + id_, exist_ok=True)
    d = SCR + id_ + "/"
    if cmd == "text":
        print(get(f"https://archive.org/download/{id_}/{id_}_djvu.txt", d + "djvu.txt"))
    elif cmd == "pn":
        print(get(f"https://archive.org/download/{id_}/{id_}_page_numbers.json", d + "pn.json"))
    elif cmd == "meta":
        print(get(f"https://archive.org/metadata/{id_}", d + "meta.json"))
    elif cmd == "img":
        w = a[3] if len(a) > 3 else "1800"
        assert re.fullmatch(r"\d+", w)
        for leaf in a[2].split(","):
            assert re.fullmatch(r"\d+", leaf)
            print(leaf, get(f"https://archive.org/download/{id_}/page/leaf{leaf}_w{w}.jpg", d + f"leaf{leaf}_w{w}.jpg"))
main(sys.argv[1:])
