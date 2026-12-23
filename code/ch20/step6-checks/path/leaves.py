"""Download page images of an archive.org item and crop/zoom. Usage:
  python -X utf8 -I leaves.py get ID FIRST LAST [W]
  python -X utf8 -I leaves.py crop ID LEAF X0 Y0 X1 Y1 [ZOOM]   (fractions 0..1 of the image; output PNG in scratch)
Ids validated. Output paths printed. PASS last."""
import re, sys, os, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/path/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"}
def ok(s):
    assert re.fullmatch(r"[A-Za-z0-9._-]+", s), s
    return s
def leaf(ID, n, w=1300):
    out = f"{SCR}{ID}_leaf{n}_w{w}.jpg"
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return out
    req = urllib.request.Request(f"https://archive.org/download/{ID}/page/leaf{n}_w{w}.jpg", headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    open(out, "wb").write(data)
    return out
if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    cmd = sys.argv[1]; ID = ok(sys.argv[2])
    if cmd == "get":
        a, b = int(sys.argv[3]), int(sys.argv[4]); w = int(sys.argv[5]) if len(sys.argv) > 5 else 1300
        for n in range(a, b + 1):
            print(leaf(ID, n, w))
    elif cmd == "crop":
        from PIL import Image
        n = int(sys.argv[3]); x0, y0, x1, y1 = [float(v) for v in sys.argv[4:8]]
        z = float(sys.argv[8]) if len(sys.argv) > 8 else 2
        w = 1800
        src = leaf(ID, n, w)
        im = Image.open(src); W, H = im.size
        c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
        c = c.resize((int(c.size[0] * z), int(c.size[1] * z)), Image.LANCZOS)
        out = f"{SCR}{ID}_crop{n}_{int(x0*100)}_{int(y0*100)}_{int(x1*100)}_{int(y1*100)}_z{z}.png"
        c.save(out); print(out, c.size)
    print("PASS")
