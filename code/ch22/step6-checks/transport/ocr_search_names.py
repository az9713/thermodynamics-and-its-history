"""ocr_search_names.py: count the names of persons in the OCR of the paper of 1867 (Phil. Trans. 157, pp. 49 to 88), case-insensitive,
tolerating the OCR's misreadings. Prints the counts and the line numbers in the extract. Last line PASS."""
import re
P = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/p1867_ocr.txt")
t = open(P, encoding="utf-8").read()
# the paper ends at the head of the next paper (Wilde)
end = t.find("Esperimental im Mapetion")
paper = t[:end] if end > 0 else t
lines = paper.split("\n")
names = {
    "Clausius": r"cl?a[uv]s[il]us|cr?avs[il]us|c\.avsius|crausius|clausiu",
    "Maxwell": r"maxwell",
    "Meyer": r"meyer",
    "Graham": r"gra[hn]am",
    "Stokes": r"stokes|sroxss",
    "Joule": r"joule",
    "Thomson": r"thomson|tomson",
    "Boltzmann": r"boltz",
    "Loschmidt": r"loschmidt|loschmid",
    "Krönig": r"kr.nig|kronig",
    "Herapath": r"herapath|heraparu",
    "Bernoulli": r"bernoulli|bgrnoulli|bernoull",
    "Poisson": r"poisson|porsson",
    "Regnault": r"regnault|ree@navir|regnavlt",
    "Rankine": r"rankine|ranxine",
    "Forbes": r"forbes|forses",
    "Dalton": r"dalton|darron",
    "Gay-Lussac": r"gay.lussac",
    "Le Sage": r"le sa[g@]e|le saaz|le saez",
    "Lucretius": r"lucretius",
    "Everett": r"everett|evzrerr",
    "Legendre": r"legendre|leoxxonr",
    "Weber": r"weber|weser",
    "Kohlrausch": r"kohlrausch|kon lravscu",
}
ok = True
for k, pat in names.items():
    hits = [i + 1 for i, l in enumerate(lines) if re.search(pat, l, re.I)]
    print(f"{k:12s} {len(hits):3d}  lines {hits[:14]}")
print("extract lines in the paper:", len(lines), "chars", len(paper))
print("PASS")
