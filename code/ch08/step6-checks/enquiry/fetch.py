"""Generic fetch helper for task enquiry. Usage: python -X utf8 -I fetch.py URL OUTFILE"""
import sys, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
def get(url, out):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    with open(out, "wb") as f:
        f.write(data)
    return len(data)
if __name__ == "__main__":
    n = get(sys.argv[1], sys.argv[2])
    print(n, "bytes ->", sys.argv[2])
    print("PASS")
