"""usage: leaf.py ID PAGE [PAGE...]  -> leaf numbers (0-based leaf index as in page_numbers.json) whose printed page = PAGE"""
import sys, json
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch15/joule")
ID = sys.argv[1]
d = json.load(open(f"{SCR}/{ID}_page_numbers.json", encoding="utf-8"))
pages = d["pages"] if isinstance(d, dict) else d
for want in sys.argv[2:]:
    hits = [p for p in pages if str(p.get("pageNumber")) == want]
    print(want, [(h.get("leafNum"), h.get("confidence")) for h in hits])
