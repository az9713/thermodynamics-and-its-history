"""Per-page text of the PDF layer of b21687158: pdf index, first 70 chars, page heads. Writes pages_tr.json"""
import fitz, re, json
pdf = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/b21687158/b21687158.pdf")
d = fitz.open(pdf)
out = []
for i, p in enumerate(d):
    t = p.get_text()
    heads = re.findall(r"\[?\s*[Pp][Pp]?\.\s*\d{3}[-\d]*\s*\]?", t)
    first = re.sub(r"\s+", " ", t.strip())[:60]
    out.append({"idx": i, "len": len(t), "heads": [h.strip() for h in heads], "first": first})
    print(i, len(t), [h.strip() for h in heads][:4], "|", first)
json.dump(out, open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/pages_tr.json"), "w", encoding="utf-8"), ensure_ascii=False)
