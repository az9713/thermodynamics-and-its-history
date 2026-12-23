R = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/")
def load(fn):
    return open(R + fn, encoding="utf-8", newline="").read()
def save(fn, t):
    open(R + fn, "w", encoding="utf-8", newline="\n").write(t)
def rep(t, old, new):
    assert t.count(old) == 1, (old, t.count(old))
    return t.replace(old, new)

t = load("01-sources-heads.md")
t = rep(t, "and the head of p. 367 (another article): 27 pages, each opened as an image (section 2h).", "and the head of p. 367 (another article): 26 images, each opened and read (section 2h).")
# title line moves to part 00
lines = t.split("\n")
assert lines[0].startswith("# ch21-sunto: report of agent")
title = lines[0]
assert lines[1] == ""
t = "\n".join(lines[2:])
save("01-sources-heads.md", t)

t = load("02c-italian-images.md")
t = rep(t, "The pages below were opened and read after the first version of this report; they are the required pages of the task (Italian pp. 321 to 338, 350 to 352, 356, 359, 365, 366).", "The pages below are the required pages of the task (Italian pp. 321 to 338, 350 to 352, 356, 359, 365, 366).")
save("02c-italian-images.md", t)

t = load("11-ledger.md")
t = rep(t, "Italian is SEC)", "Italian words are IMG-IT where the row says so, SEC otherwise)")
save("11-ledger.md", t)

summary = title + """

## 1. Summary (300 words or less)
The source is Cannizzaro's letter to Professor S. De Luca, dated Genoa, Friday 12 March 1858, printed in Il Nuovo Cimento vol. 7, pp. 321 to 366 (Italian p. 366 ends it; p. 367 starts another article). I read the required Italian pages on the 1858 Google scan and the translation of 1910 (Alembic Club Reprint No. 18, "J. W.", CC BY-NC 3.0: text only) on 42 of its 55 pages; the other 13 pages are OCR only.

R1, the law of atoms, is printed in three forms: molecules (Italian p. 328, English p. 11), volumes (Italian p. 330, English p. 12: the wording of step 5) and "must" (Italian p. 351, English p. 36). Cannizzaro says it contains multiple proportions and simple volume relations and that he demonstrates this in his lecture; the letter does not print that demonstration.

R2: unit = half a molecule of hydrogen = 1; air factors 14.438 and 28.87 (14.438 x 2 = 28.876: the print cuts). Tables T1 to T9 (92 rows) pass `law_of_atoms.py` and `molecular_weights.py`. One FLAG: free phosphorus 124 against P = 32 in compounds gives 31/8, not whole; the print does not remark on it.

The print names its own gaps: Bineau's sulphur density "requires confirmation"; densities "approximate"; no molecule of free carbon; Hg atom indivisible "in the sphere of chemical actions actually known"; K, Na, Li, Ag by belief "until there is proof to the contrary".

Priority: the print says "not immediately accepted by the majority of chemists". "Forgotten" is in the preface of 1910 and in the Faraday Lecture of 1872 (type R), not in the letter. Deville, dissociation, "abnormal": 0 hits in the letter. Clausius: named once ("from Gay-Lussac to Clausius"), no paper named; the letter is 431 days after his paper of 5 Jan. 1857 and 155 days before that of 14 Aug. 1858.

Rule F: the Italian e-text differs from the translation in 3 table rows; on the 1858 image all 3 agree with the translation, but one digit (nitric oxide weight, 3 or 5) is not settled. Word-level differences: "congegno" and "substance"; "puo ignorarsi" and "may be ignored".
"""
summary = summary.replace("puo ignorarsi", "può ignorarsi")
open(R + "00-summary.md", "w", encoding="utf-8", newline="\n").write(summary)
import re
body = summary.split("\n", 2)[2]
print("summary words:", len(re.findall(r"\S+", body)))
print("ok")
