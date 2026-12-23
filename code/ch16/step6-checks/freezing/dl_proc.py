"""Download the OCR text, page_numbers.json and the PDF of the Proceedings RSE issues (scratch folder).
Usage: python dl_proc.py ID [ID ...] . Prints PASS."""
import sys, json, time, urllib.request
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/freezing/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) book-research"}
def get(url, dest, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=300) as r:
                data = r.read()
            open(dest, "wb").write(data)
            return len(data)
        except Exception as e:
            print("retry", url[-60:], e)
            time.sleep(4 * (i + 1))
    return 0
for ident in sys.argv[1:]:
    short = ident.split("_")[-3] + "_" + ident.split("_")[-2] + "_" + ident.split("_")[-1]
    m = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://archive.org/metadata/{ident}", headers=UA), timeout=60).read())
    md = m["metadata"]
    print(ident, "|", md.get("title"), "|", md.get("date"), "| licenseurl:", md.get("licenseurl"), "| rights:", md.get("rights"), "| images:", md.get("imagecount"))
    names = [f["name"] for f in m["files"]]
    print("  files:", [n for n in names if n.endswith((".pdf", "_djvu.txt", "_page_numbers.json"))])
    for suf, ext in (("_djvu.txt", ".txt"), ("_page_numbers.json", "_pn.json"), (".pdf", ".pdf")):
        n = ident + suf
        if n in names:
            print("  ", suf, get(f"https://archive.org/download/{ident}/{n}", S + "proc_" + short + ext))
print("PASS")
