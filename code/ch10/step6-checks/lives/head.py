"""Print the first N characters of the OCR of an archive.org item (HTTP Range request).
usage: python -X utf8 -I head.py ITEM [N]    Prints PASS at the end."""
import sys, urllib.request
item = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
url = f"https://archive.org/download/{item}/{item}_djvu.txt"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Range": f"bytes=0-{n*2}"})
data = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
print(data[:n])
print("PASS")
