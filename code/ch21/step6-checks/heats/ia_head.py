"""For the archive.org items named annalesdechimie* (Google scans), fetch the first 6000 bytes of the OCR text and report which
carry "LXXIII" / "TOME PREMIER" with 1840/1841 (the volumes with Regnault's memoirs on specific heats).
usage: python -X utf8 -I ia_head.py   (flushes each line; last line PASS)"""
import re, sys, json, urllib.request, urllib.parse
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
def get(u, rng=None, t=40):
    h = dict(UA)
    if rng: h["Range"] = rng
    return urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=t).read()
ids = []
for q in ('identifier:annalesdechimie*', 'identifier:annalesdechim*'):
    u = "https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) + "&fl[]=identifier&rows=300&output=json"
    ids += [d["identifier"] for d in json.loads(get(u))["response"]["docs"]]
ids = sorted(set(i for i in ids if re.fullmatch(r"[A-Za-z0-9._-]+", i)))
print(len(ids), "ids", flush=True)
for i in ids:
    try:
        t = get("https://archive.org/download/%s/%s_djvu.txt" % (i, i), "bytes=0-7000", 25).decode("utf-8", "replace")
    except Exception as e:
        print("%-34s error %s" % (i, str(e)[:40]), flush=True); continue
    t1 = re.sub(r"\s+", " ", t)
    m = re.findall(r"(?:TOME|Tome)\s+[IVXLC]+|T\.\s*[IVXLC]+|TROISI[EÈ]ME S[EÉ]RIE|SECONDE S[EÉ]RIE|DEUXI[EÈ]ME S[EÉ]RIE|18[3-5]\d", t1)
    print("%-34s %s" % (i, " | ".join(dict.fromkeys(m))[:110]), flush=True)
print("PASS")
