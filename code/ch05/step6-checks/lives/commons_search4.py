"""Two-step Wikimedia Commons lookup (search titles, then batched imageinfo with licence). Output: SCRATCH/commons_out4.txt"""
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
Q = ["Henry Cavendish William Alexander watercolour", "Henry Cavendish portrait British Museum", "Charles Cavendish 1704-1783 Royal Society", "Cavendish Clapham house 1810", "Devonshire House Piccadilly London", "Lavoisier laboratory Arsenal Paris", "Academie royale des sciences Louvre", "College des Quatre-Nations Mazarin Paris engraving", "Calne Wiltshire Lansdowne", "Bayen 1725 1798", "Lavoisier Wilson portrait 1743-1794", "Lavoisier medal balance apparatus Musee des arts et metiers", "Priestley Rembrandt Peale 1801", "Joseph Priestley engraving 1783", "Marie-Anne Paulze Lavoisier Jacques-Louis David detail", "Hackney Newcome school", "Antoine Lavoisier Edouard Grimaux Lavoisier 1743-1794 book", "Cavendish Wilson Life of the Honourable Henry Cavendish 1851"]
out = open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch05/lives/commons_out4.txt"), "w", encoding="utf8")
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
