"""Download the two Commons PDFs (text sources only; Gallica scans) into the scratch folder, with a plain client name."""
import time, urllib.request, sys

UA = "history-book-source-check/1.0"
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch11/heats/")
items = {
    "annales81_1812.pdf": "https://upload.wikimedia.org/wikipedia/commons/e/e6/Annales_de_chimie%2C_Tome_81%2C_1812.pdf",
    "annales85_1813.pdf": "https://upload.wikimedia.org/wikipedia/commons/e/e4/Annales_de_chimie%2C_Tome_85%2C_1813.pdf",
}
for fn, url in items.items():
    for k in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r, open(S + fn, "wb") as f:
                n = 0
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    f.write(b)
                    n += len(b)
            print(fn, n)
            break
        except Exception as e:
            print("ERR", fn, e)
            time.sleep(8 * (k + 1))
    time.sleep(5)
