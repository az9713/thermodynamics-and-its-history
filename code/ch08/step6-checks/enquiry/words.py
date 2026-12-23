"""Occurrences of key words in pp. 77-182 of the OCR (per leaf; page = leaf - 20). Prints a table."""
import json, re
d = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/enquiry/")
leaves = {int(k): v for k, v in json.load(open(d + "leaves.json", encoding="utf-8")).items()}
terms = {
 "caloric": r"calori[ce]\b", "latent": r"latent", "capacity": r"capacit", "specific heat": r"specific\s+heat", "frigorific": r"frigorif",
 "undulation(s)": r"undulat", "vibrat": r"vibrat", "ether/ethereal": r"ether", "motion(s)": r"\bmotions?\b", "material": r"materiali|material\b",
 "substance (of heat)": r"substance", "radiant heat": r"radiant\s+heat", "phlogiston": r"phlogist",
 "Pictet": r"Pictet", "Saussure": r"Saussure", "Senebier": r"Senebier", "Leslie": r"Leslie", "Prevost": r"Prevost|Pr[eé]vost", "Davy": r"Davy",
 "Lavoisier": r"Lavoisier", "Black": r"\bBlack\b", "Crawford": r"Crawford", "Irvine": r"Irvine", "Newton": r"Newton", "Bacon": r"Bacon", "Banks": r"Banks",
 "Berthollet": r"Berthollet", "Euler": r"Euler", "Lambert": r"Lambert", "Herschel": r"Herschel", "Royal Institution": r"Royal\s+Institution", "managers": r"managers",
 "Florence": r"Florence|Florentine", "Geneva": r"Geneva", "Munich": r"Munich", "Paris": r"Paris", "Institute": r"Institute", "Count": r"Count\b(?!\s+Rumford)",
 "friction": r"friction", "cannon": r"cannon", "energy": r"energy", "work": r"\bwork\b", "force": r"\bforce\b", "living forces": r"living\s+forces",
 "chemists": r"chemists", "hypothesis": r"hypothes",
}
for name, pat in terms.items():
    hits = []
    for lf in range(97, 203):
        n = len(re.findall(pat, leaves[lf], re.I))
        if n: hits.append(f"{lf-20}" + (f"x{n}" if n > 1 else ""))
    print(f"{name}: {len(hits)} pages: {', '.join(hits)}")
print("PASS")
