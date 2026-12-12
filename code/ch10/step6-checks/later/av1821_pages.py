"""Avogadro 1821 (Guareschi reprint 1911, IA dbc.wroc.pl.003875): map OCR offsets (whitespace-collapsed text,
file guar_flat.txt) to the printed pages of the reprint (pp. 123-251), then print, for each target element, the
sentences with the molecule mass that Avogadro adopts. Usage: av1821_pages.py guar_flat.txt
Read only. The page map comes from running heads in the OCR; heads that the OCR garbled are filled by counting."""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
A, B = 541700, 810400
heads = []
for m in re.finditer(r"(\d{3}) NOUVELLES CONSID.RATIONS SUR LA TH.ORIE", t[A:B]):
    heads.append((A + m.start(), int(m.group(1))))
for m in re.finditer(r"PROPORTIONS D.TERMIN.ES DANS LES COMBINAISONS,? ?ETC\.? (\d{3})", t[A:B]):
    heads.append((A + m.start(), int(m.group(1))))
heads.sort()
# keep a head only when it continues the count within +-12 of the previous kept head and fits the offset spacing
good = []
cur = 123
last_off = A
for off, n in heads:
    if abs(n - cur) <= 12 and n >= cur - 1:
        good.append((off, n))
        cur = n
def page(o):
    p = 122
    for off, n in good:
        if off <= o:
            p = n
        else:
            break
    return p
if __name__ == "__main__":
    print("heads kept", len(good), "first", good[:3], "last", good[-3:])
    pats = {
        "oxygen/hydrogen 16.026": r"16,026",
        "azote 13,9733": r"13,9733",
        "chlorine": r"mol.cule du chlore[^.]{0,200}\d[,.]\d",
        "sulphur": r"mol.cule du soufre[^.]{0,200}\d[,.]\d",
        "carbon": r"mol.cule du carbone[^.]{0,200}\d[,.]\d",
        "phosphorus": r"mol.cule du phosphore[^.]{0,200}\d[,.]\d",
        "iodine": r"mol.cule de l.iode[^.]{0,200}\d[,.]\d",
        "mercury": r"mol.cule du mercure[^.]{0,200}\d[,.]\d",
        "iron": r"mol.cule du fer[^.]{0,200}\d[,.]\d",
    }
    for k, p in pats.items():
        ms = list(re.finditer(p, t[A:B]))
        print("==", k, len(ms))
        for m in ms[:4]:
            o = A + m.start()
            print("  off", o, "page", page(o), "|", t[max(0, o - 140): o + 330])
