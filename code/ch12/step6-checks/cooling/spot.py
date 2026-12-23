"""Source 3 vs tome 7: spot-check printed numbers in the Journal de l'Ecole polytechnique OCR (pp.189-294)
against the Annales tome 7 OCR. Prints count of each token in each text (OCR noise possible)."""
import re
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
j = open(S + "jep.txt", encoding="utf-8", errors="replace").read()
m0 = re.search(r"LA\s+MESURE\s+DES\s+TEMPERATURES", j)
m1 = re.search(r"294\s+PHYSIQUE", j)
assert m0 and m1
j = j[m0.start():m1.end() + 4000]
a = open(S + "t7.txt", encoding="utf-8", errors="replace").read()
norm = lambda s: s.replace("o,", "0,").replace("O,", "0,")
j, a = norm(j), norm(a)
toks = ["0,1098", "0,1150", "0,1218", "0,1255", "0,0355", "317,9", "7,30", "4,95", "5,83", "8,23", "10,00", "5550", "1,0077", "2,037", "2,374", "5,707",
        "1,233", "2,35", "1,366", "1,301", "1,431", "1,415", "0,45", "0,38", "0,315", "0,517", "0,501", "0,00857", "2,61", "0,00919", "0,0318", "0,01227",
        "1,165", "0,416", "3,45", "0,965", "0m,76", "Note ajoutée", "16 mars 1818", "Dalton", "Leslie", "Rumford", "Newton", "Richmann", "Martine"]
print("%-14s %5s %5s" % ("token", "jep", "tome7"))
for k in toks:
    print("%-14s %5d %5d" % (k, len(re.findall(re.escape(k), j)), len(re.findall(re.escape(k), a))))
print("length of the memoir text in jep:", len(j), " (tome 7 volume text is longer: it holds other memoirs)")
print("PASS")
