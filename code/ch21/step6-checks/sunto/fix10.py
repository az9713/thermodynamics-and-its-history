"""Record the Italian first-printing images (Google scan VQOrAAAAIAAJ, pp. 321, 322, 323, 325, 326, 327, 328, 366, 367 head) in the parts."""
R = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/")

def load(fn):
    return open(R + fn, encoding="utf-8", newline="").read().split("\n")

def save(fn, lines):
    open(R + fn, "w", encoding="utf-8", newline="\n").write("\n".join(lines))

def line_replace(lines, startswith, new):
    idx = [i for i, l in enumerate(lines) if l.startswith(startswith)]
    assert len(idx) == 1, (startswith, len(idx))
    lines[idx[0]] = new

def sub(lines, old, new):
    n = 0
    for i, l in enumerate(lines):
        if old in l:
            assert l.count(old) == 1, old
            lines[i] = l.replace(old, new)
            n += 1
    assert n == 1, (old, n)

# ---------- part 01
L = load("01-sources-heads.md")
sub(L, "I have not seen the 1858 Italian page images, so the Italian marks are SEC, never IMG (hard rule 4 cannot be met for Italian: see section 2b).",
    "I saw the 1858 Italian page images (Google scan `VQOrAAAAIAAJ`) only for Italian pp. 321, 322, 323, 325, 326, 327, 328 and 366 (and the head of p. 367); Italian words taken from those images carry the mark IMG-IT. Every other Italian word is SEC (see section 2b).")
line_replace(L, "**Italian original of the first printing: NOT SEEN.",
    "**Italian original of the first printing: SEEN ON THE IMAGE IN PART (IMG-IT). Source: the Google scan `VQOrAAAAIAAJ` (Il Nuovo cimento, vol. 7, 1858; the images carry the mark \"Digitized by Google\"). Pages looked at: Italian pp. 321 (head of the letter and its first paragraphs), 322, 323 (the sentence with Clausius), 325 (the unit, table T1), 326, 327 (table T2), 328 (the law of atoms) and 366 (end of the letter and date line), and the head of p. 367 (another article). Pages 324 and 329 to 365 were not looked at (329 and 330 were downloaded, not viewed). Every Italian word of any other page is SEC (Liber Liber text).**")
line_replace(L, "4. **First-printing scan found, not opened:**",
    "4. **First-printing scan, opened in part (IMG-IT):** Google Books id `VQOrAAAAIAAJ`, \"Il Nuovo cimento, Volume 7\", \"Società italiana di fisica., 1858\", original from the University of California, digitised 28 May 2008, the Google feed says `viewability = view_all_pages`, `openAccess = enabled`, 526 pages. The first tries (page images, `output=text`, the PDF) gave HTTP 429 or 403 (5 tries, one pause of 60 s). **What worked:** the book page `https://www.google.com/books/edition/_/VQOrAAAAIAAJ?hl=en&gbpv=1&pg=PA321` carries signed image links `books/content?id=VQOrAAAAIAAJ&pg=PA321&img=1&zoom=3&hl=en&sig=...`; the script `gb_page.py LABEL [ZOOM]` (scripts folder) fetches the page image. The label `PA<n>` is the printed Italian page n (checked on pp. 321, 322, 323, 325, 326, 327, 328, 366, 367). Zoom 3 gives 575 x 958 px; zoom 4 and zoom 5 gave no larger usable image (9103 and 1782 bytes). The front-matter labels PR1, PR3, PP7 and PP9 gave no image link (0 signed urls), so the title page of the volume and the names of the editors were not seen. A second record, HathiTrust `chi.39184695`, gave curl 403 and was not tried again. Both are scans of 1858 (allowed by the brief: the Google usage note is a request, not a licence). I keep the images only in the scratch folder.")
line_replace(L, "**Decision (pipeline rule 8):**",
    "**Decision (pipeline rule 8):** Italian words of pp. 321 to 323, 325 to 328 and 366 are given from the images (IMG-IT); every other Italian word is SEC from the Liber Liber text. For any other Italian page, the chapter must fetch the page with `gb_page.py PA<page>` and read it, or open the German of 1891 at BiPaDi.")
save("01-sources-heads.md", L)

# ---------- part 02
L = load("02-dates-printings.md")
sub(L, "the Google scan `VQOrAAAAIAAJ` was not opened (section 2b item 4).", "the Google labels PR1, PR3, PP7 and PP9 gave no image (section 2b item 4).")
line_replace(L, "- **Table of differences (rule F)",
    "- **Table of differences (rule F): translation of 1910 (IMG) against the Italian text of the Sellerio edition (Liber Liber, SEC) and, for Italian pp. 321, 322, 323, 325, 326, 327, 328 and 366, against the 1858 page images (IMG-IT).** The note column says what the 1858 image shows where I looked. For every other page I cannot say if a difference is in the 1858 print, in the 1991 edition, in the e-text or in the translation. Differences found (the rest is the same sense; the numbers of the unit are the same):")
sub(L, "same; \"Sunto\" = \"summary\"", "same; \"Sunto\" = \"summary\"") if False else None
line_replace(L, "| title |",
    "| title | \"Sketch of a course of chemical philosophy\" (title page); head \"LETTER OF Professor STANISLAO CANNIZZARO TO Professor S. DE LUCA\" | \"Sunto di un corso di filosofia chimica, fatto nella R. Università di Genova\"; \"Lettera del professor Stanislao Cannizzaro al professor S. De Luca\" | same sense; \"Sunto\" = \"summary\" in the Springer record and in the Faraday Lecture (\"Summary of a Course of Chemical Philosophy\", p. 955); \"Sketch\" is the translator's word. **1858 image p. 321 (IMG-IT):** \"LETTERA DEL PROF. STANISLAO CANNIZZARO AL PROF. S. DE LUCA; SUNTO DI UN CORSO DI FILOSOFIA CHIMICA, FATTO NELLA R. UNIVERSITA' DI GENOVA.\" (small capitals; the page number 321 at the top right; the signature \"Vol. VII\" at the foot). No month, no editors' name on this page |")
line_replace(L, "| unit sentence (p. 6)",
    "| unit sentence (p. 6) | \"the weight of a half and not of a whole molecule of hydrogen\"; multipliers 14.438 and 28.87 | \"il peso non di una intera ma di mezza molecola d'idrogeno\"; \"14,438\" and \"28,87\" | same. **1858 image p. 325 (IMG-IT):** \"Siccome io preferisco prendere per unità comune ai pesi delle molecole e delle loro frazioni il peso non di una intera ma di mezza molecola d'idrogeno\"; \"basta moltiplicarle per 14,438 per mutarle in quelle riferite a quella dell'idrogeno = 1; e per = 28,87 per aver quelle riferite alla densità dell'idrogeno = 2\" (the print has \"per = 28,87\") |")
line_replace(L, "| footnote on sulphur (p. 7)",
    "| footnote on sulphur (p. 7) | \"This determination was made by Bineau, but I believe it requires confirmation\" (the print has a letter \"k\" for \"it\" in this footnote) | \"Questa determinazione è stata fatta da Bineau, ma credo richieda una conferma\" | same. **1858 image p. 325 (IMG-IT):** footnote (1) reads \"Questa determinazione è stata fatta da Bineau, ma credo richieda una conferma.\" |")
line_replace(L, "| footnote on 36.50 (p. 7)",
    "| footnote on 36.50 (p. 7) | \"The numbers expressing the densities are approximate: we arrive at a closer approximation by comparing them with those derived from chemical data, and bringing the two into harmony.\" | \"I numeri esprimenti la densità, sono approssimativi; si giunge ad una approssimazione maggiore, confrontandoli con quelli dedotti dai dati chimici, e ponendoli d'accordo.\" | same sense. **1858 image p. 325 (IMG-IT):** footnote (2) reads \"I numeri esprimenti le densità, sono approssimativi; ...\" (\"le densità\"; the e-text has \"la densità\": a one-word difference of the e-text) |")
line_replace(L, "| table T1 (12 rows)",
    "| table T1 (12 rows) | 1 / 2, 16 / 32, 64 / 128, 96 / 192, 32 / 64, 35.5 / 71, 80 / 160, 150 / 300, 100 / 200, 9 / 18, 18.25 / 36.50, 30 / 60 | the same numbers | same. **1858 image p. 325 (IMG-IT):** 12 rows, the same numbers; the sulphur row above 1000 carries the footnote mark (1) and the row of hydrochloric acid carries (2) after 36,50 |")
line_replace(L, "| table T2, row \"Binoxide",
    "| table T2, row \"Binoxide of Nitrogen\" | 30 = O 16 + N 14 | \"Biossido d'azoto 50, 16, 14\"; the editors' note \"Così nel testo. Più correttamente Biossido d'azoto 46 32 » 14\" | **FLAG, not settled.** 1858 image p. 327 (IMG-IT): the weight cell shows a two-digit number; its first digit has the same flat-topped shape as the first digit of \"300\" (arsenic), \"32\" (oxygen) and \"35\" (phosphuretted hydrogen) and it also resembles the \"5\" of \"35\"; at 575 x 958 px I cannot tell 3 from 5 in this type. The component cells print \"16 »\" and \"14 »\" (sum 30). The e-text editors' note (\"so in the text\") says the 1858 text reads 50. The translation prints 30 |")
line_replace(L, "| table T2, row \"Hydriodic",
    "| table T2, row \"Hydriodic Acid\" | I 127, H 1 (128) | \"Acido iodidrico 128, 127 d'iodio, 2 d'idrogeno\" | **1858 image p. 327 (IMG-IT):** the row reads \"128 | 127 d'iodo 1 »\" (iodine 127; hydrogen \"1\", clear; the ditto mark means d'idrogeno). The e-text \"2 d'idrogeno\" is not on the 1858 page; the 1858 print agrees with the translation. FLAG cleared for the print (the error is the e-text's) |")
line_replace(L, "| table T2, row \"Ether\"",
    "| table T2, row \"Ether\" | H 10, O 16, C 48 (74) | \"Etere 74, 10 d'idrogeno, [blank], 24\" with the note \"Così nel testo. Più correttamente Etere 74 10 » 16 » 48 »\" | **1858 image p. 327 (IMG-IT):** the row reads \"74 | 10 » 16 48\" (H 10, O 16, C 48; sum 74), the same as the translation. The e-text row (no oxygen, C 24) is not on the 1858 page. FLAG cleared for the print |")
line_replace(L, "| table T2, row \"Ethylene\"",
    "| table T2, row \"Ethylene\" | \"Ethylene\" | \"Eterene\" | a form of the name in the Italian. **1858 image p. 327 (IMG-IT):** the row reads \"Eterene\" (the e-text agrees with the print; \"Ethylene\" is the translator's word); \"4 d'idrogeno 24 »\" |")
line_replace(L, "| the artifice of the millionth",
    "| the artifice of the millionth (p. 10) | \"the half molecule of hydrogen weighs a millionth of a milligram ... in millionths of a milligram the concrete weights\" | \"pesasse un milionesimo di milligrammo ... esprimendo in milionesimi di grammi\" | **1858 image p. 328 (IMG-IT):** \"supponete che si dimostrasse che la mezza molecola dell'idrogeno pesasse un milionesimo di milligrammo, allora tutti i numeri del quadro precedente divengono numeri concreti, esprimendo in milionesimi di milligrammi i pesi concreti delle molecole e dei loro componenti\". The print has \"milligrammi\", as the translation; the e-text \"grammi\" is not on the 1858 page. FLAG cleared for the print |")
line_replace(L, "| law sentence (p. 11 and p. 12)",
    "| law sentence (p. 11 and p. 12) | molecule form and volume form | the Italian lines are in section 4 (p. 11, p. 12 entries) | same sense. **1858 image p. 328 (IMG-IT, italics):** \"le varie quantità dello stesso elemento contenute in diverse molecole son tutte multiple intere di una medesima quantità, la quale, entrando sempre intera, deve a ragione chiamarsi atomo.\" (the molecule form; the volume form is on the next Italian pages, not looked at) |")
# date line and last sentence rows: replace the final cell
for key, extra in [("| date line |", " **1858 image p. 366 (IMG-IT):** \"Genova, 12 Marzo 1858.\" (capital M in the print; the OCR of Springer read \"Matzo\")."),
                   ("| last sentence |", " **1858 image p. 366 (IMG-IT):** \"Ma di tutto ciò ti darò un sunto in un' altra lettera.\"; the OCR errors \"ei5 ti darb\" are the OCR's.")]:
    idx = [i for i, l in enumerate(L) if l.startswith(key)]
    assert len(idx) == 1, key
    l = L[idx[0]]
    assert l.endswith(" |")
    L[idx[0]] = l[:-2] + ";" + extra + " |" if not l.endswith("same |") else l[:-len("same |")] + "same." + extra + " |"
# new rows after the page-marks row: p. 322, 323, 326, 366, 367
idx = [i for i, l in enumerate(L) if l.startswith("| page marks |")]
assert len(idx) == 1
new_rows = [
    "| priority sentence (p. 2) | \"was not immediately accepted by the majority of chemists\" | \"non fu immediatamente accettata dalla maggioranza dei chimici\" | **1858 image p. 322 (IMG-IT):** \"per cui questa ipotesi d'Avogadro e d'Ampère non fu immediatamente accettata dalla maggioranza dei chimici\"; no word for \"forgotten\", \"ignored\" or \"revived\" on pp. 321 to 323 (read in full) |",
    "| Clausius sentence (p. 4) | \"from Gay-Lussac to Clausius\" | \"da Gay-Lussac a Clausius\" | **1858 image p. 323 (IMG-IT):** \"Nella terza lezione passo in rassegna gli studii dei fisici intorno ai corpi aeriformi e dimostro che tutti i nuovi studii, da Gay-Lussac a Clausius, confermano la ipotesi di Avogadro e di Ampère\"; the name stands on the 1858 page; no paper, no year |",
    "| allotropic weights (p. 8) | the weight of one substance in different allotropic states | see section 4 | **1858 image p. 326 (IMG-IT):** \"Dai pochi esempii contenuti nella tavola dimostro che il medesimo corpo nei suoi varii stati allotropici può aver pesi molecolari diversi, non tacendo che i dati sperimentali, su cui ciò si fonda, richiedono ancora nuova conferma.\" (a gap named by the print) |",
    "| end of the letter and the next page | the translator's last marker \"P. 366]\" | \"[366]\" | **1858 images p. 366 and p. 367 (IMG-IT):** the letter ends on p. 366 (the four points, the sentence on the other letter, the date); p. 367 begins another article: \"SOPRA UN NUOVO TERMOMETROGRAFO; DI GIUSEPPE SERRA.\" So the Crossref range to p. 368 is not the letter's end |",
]
L[idx[0] + 1:idx[0] + 1] = new_rows
sub(L, "the Italian rows were read against the translation by eye, row by row (not by script): the differences above are all I found; the three FLAG rows are the only Italian rows that I found not to add up. A script comparison of every Italian cell was not done.",
    "the Italian e-text rows were read against the translation by eye, row by row (not by script). The 1858 image of the table (p. 327, 34 rows) was read row by row against T2 of `law_of_atoms.py`: all 34 rows agree in every number except the weight cell of the nitric oxide row (digit 3 or 5, not settled; the components print 16 and 14). A script comparison of every cell was not done.")
save("02-dates-printings.md", L)

# ---------- part 03
L = load("03-inventory-symbols.md")
sub(L, "| first printing, scans of 1858 | Italian pp. 321 to 366 | **not opened** (HTTP 429, 403) | NO |",
    "| first printing, scans of 1858 | Italian pp. 321 to 366 | **opened in part**: pp. 321, 322, 323, 325, 326, 327, 328, 366, 367 (head) on the Google scan by `gb_page.py` (earlier tries HTTP 429, 403); Hathi not opened | IMG-IT |")
save("03-inventory-symbols.md", L)

# ---------- part 09
L = load("09-chain.md")
sub(L, "(the Italian page was not seen)", "(Italian p. 366 seen on the 1858 image: the letter ends there with \"Genova, 12 Marzo 1858.\"; p. 367 begins another article, \"Sopra un nuovo termometrografo; di Giuseppe Serra\")")
save("09-chain.md", L)

# ---------- part 10
L = load("10-names.md")
sub(L, "the Italian text of 1991 (SEC) has \"da Gay-Lussac a Clausius\"; the 1858 page image was not seen, so for the first printing: not checked",
    "**yes, on the 1858 image:** Italian p. 323 (IMG-IT) reads \"da Gay-Lussac a Clausius, confermano la ipotesi di Avogadro e di Ampère\"; the Italian text of 1991 (SEC) has the same words")
save("10-names.md", L)

# ---------- part 11
L = load("11-ledger.md")
sub(L, "the Italian text (SEC) has \"Genova, 12 marzo 1858.\"",
    "Italian 1858 image p. 366 (IMG-IT): \"Genova, 12 Marzo 1858.\"; Italian 1858 image p. 321 (IMG-IT) head: \"LETTERA DEL PROF. STANISLAO CANNIZZARO AL PROF. S. DE LUCA; SUNTO DI UN CORSO DI FILOSOFIA CHIMICA, FATTO NELLA R. UNIVERSITA' DI GENOVA.\"")
sub(L, "Italian SEC \"Io credo che i progressi della scienza, fatti in questi ultimi anni, abbiano confermato l'ipotesi di Avogadro, di Ampère e di Dumas\"",
    "Italian 1858 image p. 321 (IMG-IT): \"Io credo che i progressi della scienza, fatti in questi ultimi anni, abbiano confermato l'ipotesi di Avogadro, di Ampère e di Dumas sulla simile costituzione dei corpi allo stato aeriforme\"")
sub(L, "Italian SEC \"non fu immediatamente accettata dalla maggioranza dei chimici\"",
    "Italian 1858 images p. 321 and p. 322 (IMG-IT): \"che fu la prima volta annunziata d'Avogadro e poco dopo d'Ampère\"; \"non fu immediatamente accettata dalla maggioranza dei chimici\"")
sub(L, "Italian SEC \"da Gay-Lussac a Clausius\"",
    "Italian 1858 image p. 323 (IMG-IT): \"da Gay-Lussac a Clausius, confermano la ipotesi di Avogadro e di Ampère\"")
sub(L, "Italian SEC \"le varie quantità dello stesso elemento contenute in diverse molecole son tutte multiple intere di una medesima quantità, la quale, entrando sempre intera, deve a ragione chiamarsi atomo\"",
    "Italian 1858 image p. 328 (IMG-IT, in italics): \"le varie quantità dello stesso elemento contenute in diverse molecole son tutte multiple intere di una medesima quantità, la quale, entrando sempre intera, deve a ragione chiamarsi atomo.\"")
sub(L, "- edition opened: IMG idx 13, 14", "- edition opened: IMG idx 13, 14; Italian 1858 image p. 325 (IMG-IT): \"il peso non di una intera ma di mezza molecola d'idrogeno\", \"14,438\", \"28,87\"")
sub(L, "- edition opened: IMG idx 14, 16; arithmetic in `law_of_atoms.py` and `molecular_weights.py`",
    "- edition opened: IMG idx 14, 16; Italian 1858 image p. 327 (IMG-IT): the 34 rows read against T2, same numbers except the digit of the nitric oxide weight cell (3 or 5, section 2e); arithmetic in `law_of_atoms.py` and `molecular_weights.py`")
sub(L, "no row rests on an Italian page image (none was seen).", "rows L-S21-1 to 4, 5, 6 and 7 also carry the Italian words from the 1858 page images (IMG-IT); no other row rests on an Italian page image.")
save("11-ledger.md", L)
print("ok")
