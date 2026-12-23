import re
t = open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/g1.txt"), encoding="utf-8", errors="replace").read()
print(len(t))
for rx in [r"books/content[^\"\\ ]{0,200}", r"sig=[A-Za-z0-9_-]+", r"PA3\d\d", r"pageId[^,]{0,80}", r"Lettera[^<]{0,100}"]:
    ms = re.findall(rx, t)
    print(rx, len(ms), ms[:4])
