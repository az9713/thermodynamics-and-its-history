"""Print the extmetadata description fields and the first 700 characters of the file page wikitext (source and licence template)
for Commons files given as arguments. Uses commons.call (4 s wait)."""
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import commons
for t in sys.argv[1:]:
    d = commons.call({"action": "query", "titles": t, "prop": "imageinfo|revisions", "iiprop": "extmetadata",
                      "iiextmetadatafilter": "ImageDescription|Credit|Source|Attribution|ObjectName|DateTimeOriginal|Artist",
                      "rvprop": "content", "rvslots": "main"})
    for p in d["query"]["pages"].values():
        em = p["imageinfo"][0]["extmetadata"]
        print("##", t)
        for k, v in em.items():
            print("  ", k, ":", re.sub(r"<[^>]+>", "", str(v["value"]))[:300])
        c = p["revisions"][0]["slots"]["main"]["*"]
        print("  WIKITEXT:", c[:700].replace("\n", " | "))
print("PASS")
