"""Retry the 11 public-domain Commons images of ch03 that failed with HTTP 429 in get_images.py (2026-12-11).
Uses get_images.do_commons, with a slower http_get: 45 s wait before each request after the first, up to 5 tries on 429.
Output: ch03/img/ (a file that exists is skipped); results in a JSON file in the scratch folder given as argv[1].
Run: python -X utf8 code/ch03/get_images_retry.py <results.json>
"""
import importlib.util, json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("get_images", HERE / "get_images.py")
gi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gi)

WANT = {27, 28, 38, 44, 46, 53, 54, 55, 57, 59, 60}   # rows of ch03-lives.md section 9 (MANIFEST "Not used", HTTP 429)
WAIT = 45
_last = [0.0]

def slow_get(url, params=None):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": gi.UA})
    for attempt in range(6):
        gap = WAIT - (time.time() - _last[0])
        if gap > 0:
            time.sleep(gap)
        _last[0] = time.time()
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            _last[0] = time.time()
            return data
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 5:
                raise
            time.sleep(60)

gi.http_get = slow_get
out = pathlib.Path(sys.argv[1])
res = []
for row in gi.COMMONS:
    if row[0] not in WANT:
        continue
    stem = row[1]
    if any((pathlib.Path(gi.OUT_DIR) / (stem + e)).exists() for e in (".jpg", ".png")):
        print(row[0], "exists, skipped", flush=True)
        continue
    r = gi.do_commons(*row)
    res.append(r)
    print(r["no"], "|", r["status"], "|", r.get("file", ""), "|", r.get("px", ""), "|", r.get("licence", ""), flush=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("downloaded:", sum(r.get("status") == "downloaded" for r in res), "of", len(res))
