"""Make per-leaf OCR text of the volume from djvu.xml. Writes leaves.json {leafnum: text} and paper pages file."""
import re, json, html
d = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/enquiry/")
x = open(d + "djvu.xml", encoding="utf-8", errors="replace").read()
objs = x.split("<OBJECT ")[1:]
print("leaf objects:", len(objs))
leaves = {}
for i, o in enumerate(objs, 1):
    lines = re.findall(r"<LINE>(.*?)</LINE>", o, re.S)
    txt_lines = []
    for ln in lines:
        words = re.findall(r"<WORD[^>]*>(.*?)</WORD>", ln, re.S)
        txt_lines.append(" ".join(html.unescape(w) for w in words))
    leaves[i] = "\n".join(txt_lines)
json.dump(leaves, open(d + "leaves.json", "w", encoding="utf-8"))
# find paper leaves 97.. : print first words of each leaf 95..225
for i in list(range(95, 100)) + list(range(195, 215)):
    print(i, repr(leaves[i][:90]))
with open(d + "paper1804_leaves.txt", "w", encoding="utf-8") as f:
    for i in range(97, 205):
        f.write(f"\n=== leaf {i} (p.{i-20}?) ===\n{leaves[i]}\n")
print("PASS")
