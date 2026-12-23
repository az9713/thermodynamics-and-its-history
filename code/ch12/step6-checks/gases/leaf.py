"""Locate leaves in the OCR text (split on form feed). Usage: leaf.py ID  pattern [pattern...]  or  leaf.py ID show N [M]"""
import sys, re
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/gases/")
ident = sys.argv[1]
txt = open(S + ident + "_djvu.txt", encoding="utf8").read()
leaves = txt.split("\f")
print("leaves:", len(leaves))
if sys.argv[2] == "show":
    a = int(sys.argv[3]); b = int(sys.argv[4]) if len(sys.argv) > 4 else a
    for i in range(a, b + 1):
        print(f"=== leaf {i} ===")
        print(leaves[i - 1] if i - 1 < len(leaves) else "(none)")
else:
    for pat in sys.argv[2:]:
        for i, l in enumerate(leaves, 1):
            if re.search(pat, l):
                head = l.strip().replace("\n", " | ")[:100]
                print(pat, "-> leaf", i, ":", head)
