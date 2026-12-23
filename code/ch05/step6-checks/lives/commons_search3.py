"""Two-step Wikimedia Commons lookup (search titles, then batched imageinfo with licence). Output: SCRATCH/commons_out3.txt"""
import urllib.request, urllib.parse, json, re, time
UA = {"User-Agent": "book-research-bot/1.0 (generic client)"}
def api(**kw):
    kw.update(action="query", format="json")
    for attempt in range(4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(kw), headers=UA), timeout=60))
        except Exception as e:
            time.sleep(10 * (attempt + 1)); err = e
    return {"error": str(err)}
Q = ["Henry Cavendish 1731-1810", "Henry Cavendish chemist portrait", "Madame Lavoisier respiration experiment drawing", "Academie des sciences Louvre 1700s",
 "Joseph Priestley portrait", "Joseph Priestley Ellen Sharples", "Priestley birthplace Fieldhead", "Warrington Academy",
 "Bowood House", "Earl of Shelburne portrait", "Pierre Bayen pharmacist", "Carl Wilhelm Scheele", "Scheele Koping pharmacy",
 "Torbern Bergman", "Benjamin Franklin Duplessis", "Lavoisier balance Musee arts et metiers", "Traite elementaire de chimie 1789 plate",
 "Priestley Experiments and Observations on Different Kinds of Air plate", "Cavendish Experiments on Factitious Air", "Opuscules physiques et chimiques 1774", "Scheele Chemische Abhandlung von der Luft und dem Feuer"]
out = open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch05/lives/commons_out3.txt"), "w", encoding="utf8")
titles = {}
for q in Q:
    d = api(list="search", srsearch=q, srnamespace=6, srlimit=5)
    for r in d.get("query", {}).get("search", []): titles.setdefault(q, []).append(r["title"])
    time.sleep(3)
alln = sorted({t for v in titles.values() for t in v})
info = {}
for i in range(0, len(alln), 20):
    d = api(titles="|".join(alln[i:i+20]), prop="imageinfo", iiprop="url|extmetadata|size", iiextmetadatafilter="LicenseShortName|DateTimeOriginal|Artist|Credit")
    for p in d.get("query", {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [{}])[0]; em = ii.get("extmetadata", {})
        g = lambda k: re.sub(r"<[^>]+>", "", em.get(k, {}).get("value", "")).replace("\n", " ")[:70]
        info[p["title"]] = f'{g("LicenseShortName")} | {g("DateTimeOriginal")} | {g("Artist")} | {ii.get("width")}x{ii.get("height")} | {ii.get("descriptionurl","")}'
    time.sleep(4)
for q in Q:
    out.write("## " + q + "\n")
    for t in titles.get(q, []): out.write("   " + t + " | " + info.get(t, "?") + "\n")
out.close(); print("done", len(alln))
