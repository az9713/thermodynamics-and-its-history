"""Download the OCR text (ID_djvu.txt) of archive.org items to the scratch folder.
usage: python -X utf8 -I dlocr.py ID [ID ...]   Prints sizes and PASS."""
import sys, os, urllib.request, time
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/lives/ocr")
os.makedirs(OUT, exist_ok=True)
ok = True
for item in sys.argv[1:]:
    fn = f"{OUT}/{item}_djvu.txt"
    if os.path.exists(fn) and os.path.getsize(fn) > 1000:
        print("have", item, os.path.getsize(fn)); continue
    url = f"https://archive.org/download/{item}/{item}_djvu.txt"
    for attempt in range(3):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=180).read()
            open(fn, "wb").write(data)
            print("saved", item, len(data)); break
        except Exception as e:
            print("retry", item, e); time.sleep(5)
    else:
        ok = False
print("PASS" if ok else "FAIL")
