import re, json
d = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/enquiry/")
raw = open(d + "s3id13528420_djvu.txt", encoding="utf-8", errors="replace").read()
t = re.sub(r"\s+", " ", raw)
open(d + "s3id_norm.txt", "w", encoding="utf-8").write(t)
for pat in [r"Enquiry concerning", r"Inquiry concerning", r"Nature of Heat", r"Mode of its Communication", r"Read Feb", r"Read December", r"Chamouny", r"Receiv"]:
    ms = [m.start() for m in re.finditer(pat, t, re.I)]
    print(pat, len(ms), ms[:20])
    for s in ms[:3]:
        print("   ...", t[max(0, s-150):s+250])
print("PASS")
