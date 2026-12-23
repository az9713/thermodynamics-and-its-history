"""Search the official reports of the meetings of German naturalists and physicians,
Bonn Sept. 1857 (amtlicherbericht33gese) and Karlsruhe Sept. 1858 (bub_gb_gssoZbv8rwUC), for the names
Clausius, Krönig, Buys/Buijs Ballot, Joule, Waterston, Herapath. Prints count and context. OCR only."""
import re, pathlib
S = pathlib.Path((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/lives"))
names = {"Clausius": r"Clausius|Clausi[uo]s", "Kronig": r"Kr[oö]e?nig|Kr[oö]nig", "BuysBallot": r"Buys|Buijs|Ballot",
         "Joule": r"\bJoule\b", "Waterston": r"Waterston", "Herapath": r"Herapath", "Siemens": r"Siemens"}
for item in ("amtlicherbericht33gese", "bub_gb_gssoZbv8rwUC"):
    L = (S / f"{item}.txt").read_text(encoding="utf-8", errors="replace").splitlines()
    print("=====", item, len(L), "lines")
    for k, pat in names.items():
        hits = [i for i, l in enumerate(L) if re.search(pat, l)]
        print(k, len(hits))
        for i in hits[:12]:
            print("   ", i + 1, "|", L[i].strip()[:170])
print("PASS")
