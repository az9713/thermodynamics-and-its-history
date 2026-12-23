"""Download page images of an archive.org item (helper; reads and writes only the scratch folder).
usage: python -X utf8 -I fetch_leaf.py ID LEAF[,LEAF...] [width]
Saves ~/AppData/Local/Temp/claude/s/ch16/scale/img/ID_leafN.jpg
"""
import sys, os, subprocess
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/scale/img")
os.makedirs(OUT, exist_ok=True)
ident = sys.argv[1]
leaves = [int(x) for x in sys.argv[2].split(",")]
w = sys.argv[3] if len(sys.argv) > 3 else "1800"
for n in leaves:
    f = f"{OUT}/{ident}_leaf{n}.jpg"
    url = f"https://archive.org/download/{ident}/page/leaf{n}_w{w}.jpg"
    r = subprocess.run(["curl.exe", "-s", "-L", "-o", f, "-w", "%{http_code}", url], capture_output=True, text=True)
    print(n, r.stdout, os.path.getsize(f) if os.path.exists(f) else None)
print("PASS")
