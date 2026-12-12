"""Download leaves of archive.org scans for ch03/img (second image run, 2026-12-11).
Each entry: (file stem, archive.org item id, leaf number, width). The leaf numbers were found with the item's
_page_numbers.json (page -> leaf) and by looking at a contact sheet of w300 leaves; each image is opened with PIL after
saving and a failed file is deleted. User-Agent book-research-bot/1.0; 3 s between requests.
Item metadata (title, date, rights, licenseurl) goes to the results file given as argv[1].
Run: python -X utf8 code/ch03/get_ia_images.py <results.json>
"""
import io, json, os, pathlib, sys, time, urllib.error, urllib.request
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch03" / "img"
UA = "book-research-bot/1.0"
W = 1200
LEAVES = [
    ("newton-1701-pt270-p824", "jstor-102813", 1, W),
    ("newton-1701-pt270-p825", "jstor-102813", 2, W),
    ("taylor-1723-pt32-p291", "jstor-103619", 1, W),
    ("fahrenheit-1724-pt33-plate", "jstor-103744", 1, W),
    ("fahrenheit-1724-pt33-p78", "jstor-103744", 2, W),
    ("boerhaave-1732-elementa-title", "b3053219x_0001", 7, W),
    ("bernoulli-1738-sectio-x-p200", "bub_gb_VP5xrx373N4C", 210, W),
    ("bernoulli-1738-tab-fig56", "bub_gb_VP5xrx373N4C", 329, W),
    ("martine-1740-p227", "bim_eighteenth-century_essays-medical-and-philo_martine-george-md-o_1740", 244, W),
    ("martine-1740-p259-heating-table", "bim_eighteenth-century_essays-medical-and-philo_martine-george-md-o_1740", 276, W),
    ("martine-1740-p260-cooling-table", "bim_eighteenth-century_essays-medical-and-philo_martine-george-md-o_1740", 277, W),
    ("richmann-1750-title", "novicommentariac01impe", 11, W),
    ("richmann-1750-p158-table", "novicommentariac01impe", 256, W),
    ("enquiry-1770-title", "bim_eighteenth-century_an-enquiry-into-the-gene_1770", 2, W),
    ("enquiry-1770-p42", "bim_eighteenth-century_an-enquiry-into-the-gene_1770", 55, W),
    ("enquiry-1770-p49", "bim_eighteenth-century_an-enquiry-into-the-gene_1770", 62, W),
    ("black-1756-p157", "essaysobservatio00phil", 179, W),
    ("cullen-1756-p145", "essaysobservatio00phil", 167, W),
    ("black-1754-thesis-title", "b30353816", 3, W),
    ("black-1803-p122", "b22014366_0003", 204, W),
    ("black-1803-p124", "b22014366_0003", 206, W),
    ("black-1803-p158", "b22014366_0003", 240, W),
    ("irvine-1805-p47", "essayschieflyon00irvigoog", 88, W),
    ("irvine-1805-p107", "essayschieflyon00irvigoog", 146, W),
    ("wilcke-1776-p93", "dlibra.bibliotekaelblaska.pl.010547-34_300.211284067", 104, W),
    ("wilcke-1776-p96-table", "dlibra.bibliotekaelblaska.pl.010547-34_300.211284067", 107, W),
    ("cavendish-1783-pt73-p303", "jstor-106496", 1, W),
    ("cavendish-1783-pt73-p312", "jstor-106496", 10, W),
    ("cavendish-ms-1921-p346", "scientificpaper00cavegoog", 387, W),
    ("cavendish-ms-1921-p348", "scientificpaper00cavegoog", 389, W),
    ("black-watt-1780-p118", "india.history.resource.111621", 151, W),
    ("black-watt-1780-p119", "india.history.resource.111621", 152, W),
    ("hales-1727-title", "bim_eighteenth-century_vegetable-staticks-or-_hales-stephen_1727", 0, W),
    ("richmann-death-1755-pt49-p61", "jstor-104909", 1, W),
    ("richmann-death-1755-pt49-p69", "jstor-104909", 9, W),
]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or attempt == 3:
                raise
            time.sleep(30)

def main():
    res, meta = [], {}
    for stem, ident, leaf, w in LEAVES:
        path = OUT / (stem + ".jpg")
        rec = {"stem": stem, "id": ident, "leaf": leaf}
        try:
            if ident not in meta:
                m = json.loads(get("https://archive.org/metadata/" + ident)).get("metadata", {})
                meta[ident] = {k: m.get(k) for k in ("title", "date", "rights", "licenseurl", "creator", "publisher")}
                time.sleep(1)
            rec.update(meta[ident])
            if path.exists():
                im = Image.open(path); sz = im.size; im.close()
                if max(sz) > 2000:                 # a file written by the first run of this script
                    im = Image.open(path).convert("RGB"); im.thumbnail((2000, 2000), Image.LANCZOS); im.save(path, "JPEG", quality=88)
                    sz = im.size
                rec.update(status="exists", bytes=path.stat().st_size, px="%d x %d" % sz)
            else:
                data = get("https://archive.org/download/%s/page/leaf%d_w%d.jpg" % (ident, leaf, w))
                time.sleep(3)
                if data[:1] == b"<":
                    rec["status"] = "invalid (HTML)"
                else:
                    try:
                        Image.open(io.BytesIO(data)).verify()
                        im = Image.open(io.BytesIO(data)).convert("RGB")
                        if max(im.size) > 2000:        # the server gives a leaf up to 1542 x 2437: limit is 2000 px
                            im.thumbnail((2000, 2000), Image.LANCZOS)
                            buf = io.BytesIO(); im.save(buf, "JPEG", quality=88); data = buf.getvalue()
                        path.write_bytes(data)
                        rec.update(status="downloaded", bytes=len(data), px="%d x %d" % im.size)
                    except Exception as e:
                        rec["status"] = "invalid (%s)" % type(e).__name__
        except Exception as e:
            rec["status"] = "error %s" % e
        res.append(rec)
        print(stem, "|", rec["status"], "|", rec.get("px", ""), flush=True)
    pathlib.Path(sys.argv[1]).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    ok = [r for r in res if r["status"] in ("downloaded", "exists")]
    print("ok", len(ok), "of", len(res), "bytes", sum(r.get("bytes", 0) for r in ok))

if __name__ == "__main__":
    main()

