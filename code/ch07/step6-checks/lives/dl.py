"""Download helper: python -X utf8 -I dl.py URL OUTFILE  (many pairs allowed). Prints size."""
import sys, urllib.request, time, os
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
args = sys.argv[1:]
for i in range(0, len(args), 2):
    url, out = args[i], args[i + 1]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            with open(out, "wb") as f:
                f.write(data)
            print("OK", len(data), out)
            break
        except Exception as e:
            print("ERR", attempt, url, e)
            time.sleep(4)
print("PASS")
