import re, sys, json
d = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/enquiry/")
t = open(d + "s3id13528420_djvu.txt", encoding="utf-8", errors="replace").read()
print(len(t))
for pat in [r"Enquiry concerning the Nature of Heat", r"Inquiry concerning the Nature of Heat", r"Nature of Heat, and the Mode", r"cooling emanations", r"frigorific", r"Chamouny", r"thermoscope"]:
    ms = [m.start() for m in re.finditer(pat, t, re.I)]
    print(pat, len(ms), ms[:12])
print(t[:1500])
m = json.load(open(d + "meta_s3id13528420.json", encoding="utf-8"))
print([f["name"] for f in m["files"] if not f["name"].startswith("logs")])
print(m["metadata"].get("title"), m["metadata"].get("date"), m["metadata"].get("imagecount"))
print("PASS")
