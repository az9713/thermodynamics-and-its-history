"""Search the OCR of the printed papers of chapter 20 for 'Fig', 'Taf', 'Plate' inside the paper's own line window.
The window starts at the first line (after line 300, past the contents) that matches the title words and runs pages*75 lines.
Items: Herapath (Annals of Philosophy n.s. 1, pp. 273 to 293, 340 to 351, 401 to 416: three parts, one window each);
Waterston (Phil. Trans. 183 pp. 1 to 79); Clausius 1857 (Annalen 100 pp. 353 to 380); Clausius 1858 (Annalen 105 pp. 239 to 258);
Kroenig 1856 (Annalen 99 pp. 315 to 322); Buijs-Ballot 1858 (Annalen 103 pp. 240 to 259).
Downloads go to the scratch folder through fetch.py. Prints counts and the first hit lines; the last line is PASS."""
import re, sys, pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent
SCR = pathlib.Path((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/lives"))
S = r"\s+"
ITEMS = [
    ("annalsofphilosop01lond", "Herapath part 1", S.join(["MATHEMATICAL", "INQUIRY"]), 21),
    ("philosophicaltra183roya", "Waterston", S.join(["Physics", "of", "Media"]), 80),
    ("sim_annalen-der-physik_1857_100_3", "Clausius 1857", S.join(["Ueber", "die", "Art", "der", "Bewegung"]), 28),
    ("sim_annalen-der-physik_1858_105_10", "Clausius 1858", S.join(["mittlere", "L.nge", "der", "Wege"]), 20),
    ("sim_annalen-der-physik_1856_99_10", "Kroenig 1856", S.join(["Grundz.ge", "einer", "Theorie", "der", "Gase"]), 8),
    ("sim_annalen-der-physik_1858_103_2", "Buijs-Ballot 1858", S.join(["Buijs", "Ballot"]), 20),
]
PAT = re.compile(r"Fig\.|Taf\.|Tafel|\bPlate\b|\bPLATE\b")
for ident, name, anchor, pages in ITEMS:
    assert re.fullmatch(r"[A-Za-z0-9._-]+", ident)
    p = SCR / f"{ident}.txt"
    if not p.exists():
        subprocess.run([sys.executable, "-X", "utf8", "-I", str(HERE / "fetch.py"), "text", ident], check=True, capture_output=True)
    L = p.read_text(encoding="utf-8", errors="replace").splitlines()
    starts = [i for i, l in enumerate(L) if i > 300 and re.search(anchor, l)]
    print(f"== {name} ({ident}): {len(L)} lines; title-word hits after line 300: {[s + 1 for s in starts[:5]]}")
    for s in starts[:2]:
        hits = [i for i in range(s, min(len(L), s + pages * 75)) if PAT.search(L[i])]
        print(f"   window {s + 1} to {s + pages * 75}: {len(hits)} figure-word hits", [(i + 1, L[i].strip()[:60]) for i in hits[:5]])
print("PASS")
