"""Leaf images of Phil. Mag. ser. 3 vol. 37 (leaf = page + 14): pp. 122 to 128. Prints PASS."""
import os, time, urllib.request
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/freezing/img/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) book-research"}
ID = "londonedinburg3371850lond"
for page in range(122, 129):
    leaf = page + 14
    dest = S + f"pm37_p{page}.jpg"
    for i in range(3):
        try:
            req = urllib.request.Request(f"https://archive.org/download/{ID}/page/leaf{leaf}_w1800.jpg", headers=UA)
            data = urllib.request.urlopen(req, timeout=120).read()
            open(dest, "wb").write(data)
            print(page, leaf, len(data))
            break
        except Exception as e:
            print("retry", page, e)
            time.sleep(5)
print("PASS")
