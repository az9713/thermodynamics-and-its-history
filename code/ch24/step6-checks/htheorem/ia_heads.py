# For each candidate id (Math.-Nat. Classe of the Sitzungsberichte), read the first 6000 bytes of the OCR text (Range request)
# and print volume cues. Output: heads.tsv (id, cues). Run: python -X utf8 -I ia_heads.py list.json outfile
import json, re, sys, time, urllib.request
UA = {"User-Agent": "book-research-client/1.0"}
d = json.load(open(sys.argv[1], encoding="utf-8"))
out = open(sys.argv[2], "w", encoding="utf-8")
ids = []
for x in d["response"]["docs"]:
    t = x.get("title", "")
    if "Philosoph" in t: continue
    i = x["identifier"]
    if i.startswith("biostor") or not re.fullmatch(r"[A-Za-z0-9._-]+", i): continue
    ids.append(i)
for i in ids:
    url = f"https://archive.org/download/{i}/{i}_djvu.txt"
    try:
        req = urllib.request.Request(url, headers={**UA, "Range": "bytes=0-7999"})
        with urllib.request.urlopen(req, timeout=60) as r:
            t = r.read().decode("utf-8", "replace")
        t = re.sub(r"\s+", " ", t)
        cues = re.findall(r"(?:[IVXL]{2,8}\.? ?Band|Band ?[IVXL0-9]+|Abtheilung|Jahrgang ?\d{4}|18[67]\d)", t)
        out.write(i + "\t" + " ".join(cues[:14]) + "\t" + t[:200] + "\n")
    except Exception as e:
        out.write(i + "\tERR " + str(e)[:60] + "\n")
    out.flush(); time.sleep(0.2)
out.write("DONE\n")
print("PASS")
