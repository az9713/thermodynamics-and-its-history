"""Cambridge and Dublin Mathematical Journal vol. 5 (1850): metadata, page_numbers, leaf images of pp. 247 to 256. Prints PASS."""
import json, time, urllib.request
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/freezing/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) book-research"}
ID = "sim_cambridge-and-dublin-mathematical-journal_the-cambridge-and-dublin-mathematical-jour_1850_5"
def fetch(url, tries=3):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read()
        except Exception as e:
            print("retry", url[-60:], e)
            time.sleep(4 * (i + 1))
m = json.loads(fetch(f"https://archive.org/metadata/{ID}").decode("utf-8-sig"))
md = m["metadata"]
print({k: md.get(k) for k in ("title", "date", "volume", "issue", "licenseurl", "rights", "possible-copyright-status", "imagecount", "contributor")})
pn = json.loads(fetch(f"https://archive.org/download/{ID}/{ID}_page_numbers.json").decode("utf-8-sig"))
pages = {p["pageNumber"]: p["leafNum"] for p in pn["pages"] if p.get("pageNumber")}
print({k: pages.get(k) for k in ("245", "246", "247", "248", "249", "255", "256")})
for page in range(247, 257):
    leaf = pages.get(str(page))
    if leaf is None:
        print("no leaf for", page)
        continue
    data = fetch(f"https://archive.org/download/{ID}/page/leaf{leaf}_w1800.jpg")
    open(S + f"img/cdmj_p{page}.jpg", "wb").write(data)
    print(page, leaf, len(data))
print("PASS")
