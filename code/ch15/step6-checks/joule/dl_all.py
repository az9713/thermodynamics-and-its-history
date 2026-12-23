import sys, json
sys.path.insert(0, (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/code/ch15/step6-checks/joule"))
import fetch
ids = ["londonedinburghp23lond","londonedinburghp19lond","londonedinburghp26lond","londonedinburghp27lond","londonedinburghp31lond","philosophicaltra1691roya","philosophicaltra1401roya","scientificpapers01joul"]
for i in ids:
    for suffix in ("_djvu.txt", "_page_numbers.json"):
        try:
            d = fetch.get(f"https://archive.org/download/{i}/{i}{suffix}", f"{fetch.SCR}/{i}{suffix}")
            print(i, suffix, len(d))
        except Exception as e:
            print(i, suffix, "ERR", e)
d = json.loads(fetch.get("https://archive.org/metadata/philosophicaltra1401roya"))
md = d["metadata"]
print({k: md.get(k) for k in ("title","volume","year","licenseurl","possible-copyright-status")})
d = json.loads(fetch.get("https://archive.org/metadata/scientificpapers01joul"))
md = d["metadata"]
print({k: md.get(k) for k in ("title","volume","year","licenseurl","possible-copyright-status")})
