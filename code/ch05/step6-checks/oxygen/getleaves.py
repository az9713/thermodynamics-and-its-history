"""Download page images from archive.org to the scratch folder.
usage: python -X utf8 -I getleaves.py ITEM LEAF [LEAF ...]   (LEAF may be a-b range)
Saves SCRATCH/ITEM_leafN.jpg  (w1000)."""
import sys, os, subprocess
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch05/oxygen")
item = sys.argv[1]
leaves = []
for a in sys.argv[2:]:
    if '-' in a:
        x, y = a.split('-'); leaves += list(range(int(x), int(y)+1))
    else:
        leaves.append(int(a))
for n in leaves:
    out = f"{SCR}/{item}_leaf{n}.jpg"
    if os.path.exists(out) and os.path.getsize(out) > 5000:
        continue
    url = f"https://archive.org/download/{item}/page/leaf{n}_w1000.jpg"
    subprocess.run(["curl", "-s", "-L", "-o", out, url])
    print(out, os.path.getsize(out))
