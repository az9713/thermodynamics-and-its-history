"""Helper of the engines task: validated downloads from archive.org into the scratch folder, page images, OCR search.
Usage (python -X utf8 -I arch.py ...):
  meta ID                      metadata fields and file names
  txt ID                       download ID_djvu.txt  (pages split by form feed)
  xml ID                       download djvu.xml and make djvu.txt of it (leaf = index)
  view ID WIDTH N [N ...]      page image(s): download leaf N (w1800), crop margins, scale to WIDTH, save vN_WIDTH.jpg
  crop ID N x0 y0 x1 y1 Z      crop of a leaf (fractions 0..1), scaled by Z, save crop...png
  grep ID REGEX [CONTEXT]      search the OCR; prints leaf index | context
  leaf ID N [N2]               print the OCR of leaf N..N2
  find QUERY                   advancedsearch on the title (ASCII only)
Every archive id is checked: letters, digits, dot, hyphen, underscore only. Last line PASS on success.
"""
import sys, re, os, json, time, urllib.request, urllib.error, urllib.parse

SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/engines/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
ID_RE = re.compile(r"^[A-Za-z0-9._-]+$")


def check_id(s):
    if not ID_RE.match(s):
        raise SystemExit("bad id: %r" % s)
    return s


def get(url, dest=None, tries=5):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=180) as r:
                data = r.read()
            if dest:
                with open(dest, "wb") as f:
                    f.write(data)
            return data
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 503):
                time.sleep(8 * (k + 1))
            else:
                raise
        except Exception as e:  # timeouts
            last = e
            time.sleep(5 * (k + 1))
    raise SystemExit("failed %s: %r" % (url, last))


def pages(ident):
    t = open(SCR + ident + "/djvu.txt", encoding="utf-8").read()
    return t.split("\f")


def leafpath(ident, n):
    d = SCR + ident + "/"
    src = d + "leaf%d.jpg" % n
    if not os.path.exists(src):
        get("https://archive.org/download/%s/page/leaf%d_w1800.jpg" % (ident, n), src)
    return src


def main():
    cmd = sys.argv[1]
    if cmd == "find":
        q = sys.argv[2]
        url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) +
               "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=date&rows=50&output=json")
        j = json.loads(get(url).decode("utf-8"))
        for d in j["response"]["docs"]:
            print(d.get("identifier"), "|", d.get("year"), "|", d.get("date"), "|", d.get("title"))
        print("PASS")
        return
    ident = check_id(sys.argv[2])
    d = SCR + ident + "/"
    os.makedirs(d, exist_ok=True)
    if cmd == "meta":
        get("https://archive.org/metadata/" + ident, d + "meta.json")
        m = json.load(open(d + "meta.json", encoding="utf-8"))
        md = m.get("metadata", {})
        for k in ("title", "creator", "date", "year", "volume", "publisher", "licenseurl", "rights",
                  "possible-copyright-status", "imagecount", "language"):
            print(k, "=", md.get(k))
        print("files:", [f["name"] for f in m.get("files", [])][:60])
    elif cmd == "txt":
        data = get("https://archive.org/download/%s/%s_djvu.txt" % (ident, ident), d + "djvu.txt")
        print("bytes", len(data), "pages", len(data.decode("utf-8", "replace").split("\f")))
    elif cmd == "xml":
        get("https://archive.org/download/%s/%s_djvu.xml" % (ident, ident), d + "djvu.xml")
        s = open(d + "djvu.xml", encoding="utf-8").read()
        out = []
        for o in s.split("<OBJECT ")[1:]:
            lines = []
            for ln in o.split("<LINE>")[1:]:
                ln = ln.split("</LINE>")[0]
                words = re.findall(r">([^<]*)</WORD>", ln)
                lines.append(" ".join(w.strip() for w in words))
            out.append("\n".join(lines))
        open(d + "djvu.txt", "w", encoding="utf-8").write("\f".join(out))
        print(len(out), "pages")
    elif cmd == "view":
        from PIL import Image
        width = int(sys.argv[3])
        for a in sys.argv[4:]:
            n = int(a)
            src = leafpath(ident, n)
            im = Image.open(src).convert("L")
            W, H = im.size
            c = im.crop((0, int(0.03 * H), W, int(0.97 * H)))
            h = int(c.height * width / c.width)
            c = c.resize((width, h), Image.LANCZOS)
            out = d + "v%d_%d.jpg" % (n, width)
            c.save(out, quality=82)
            print(out, c.size)
    elif cmd == "crop":
        from PIL import Image
        n = int(sys.argv[3]); x0, y0, x1, y1 = [float(v) for v in sys.argv[4:8]]; z = float(sys.argv[8])
        im = Image.open(leafpath(ident, n)).convert("L")
        W, H = im.size
        c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
        c = c.resize((int(c.width * z), int(c.height * z)), Image.LANCZOS)
        out = d + "crop%d_%d_%d_%d.png" % (n, int(y0 * 100), int(y1 * 100), int(z * 10))
        c.save(out)
        print(out, c.size)
    elif cmd == "grep":
        rx = re.compile(sys.argv[3], re.I)
        ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 70
        pg = pages(ident)
        cnt = 0
        for i, p in enumerate(pg):
            for m in rx.finditer(p):
                s = re.sub(r"\s+", " ", p[max(0, m.start() - ctx): m.end() + ctx])
                print(i, "|", s)
                cnt += 1
        print("hits", cnt, "of", len(pg), "pages")
    elif cmd == "leaf":
        a = int(sys.argv[3]); b = int(sys.argv[4]) if len(sys.argv) > 4 else a
        pg = pages(ident)
        for n in range(a, b + 1):
            s = re.sub(r"[ \t]+", " ", pg[n])
            s = re.sub(r"\n\s*\n+", "\n", s)
            print("=== leaf", n, "===")
            print(s)
    else:
        raise SystemExit("unknown command")
    print("PASS")


main()
