"""After reading the required Italian pages (pp. 321-338, 350-352, 356, 359, 365-367): fix the page lists and the English page mapping."""
R = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/")
def load(fn):
    return open(R + fn, encoding="utf-8", newline="").read()
def save(fn, t):
    open(R + fn, "w", encoding="utf-8", newline="\n").write(t)
def rep(t, old, new, n=1):
    assert t.count(old) == n, (old, t.count(old))
    return t.replace(old, new)

# ---- 02c: English page mapping (by the running heads, heads.py) and the T10 row
t = load("02c-italian-images.md")
t = rep(t, "| 321 to 323 | head of the letter; the hypothesis; lectures 1 to 3; the priority sentence; \"da Gay-Lussac a Clausius\" | pp. 1 to 4 |", "| 321 to 323 | head of the letter; the hypothesis; lectures 1 to 3; the priority sentence; \"da Gay-Lussac a Clausius\" | pp. 1 to 5 |")
t = rep(t, "| p. 13 to 14 |", "| pp. 13 to 14 |")
t = rep(t, "| p. 16 | same citation; the title in italics is French |", "| pp. 15 to 16 | same citation; the title in italics is French |")
t = rep(t, "| p. 20 (sideways) | the numbers agree", "| pp. 19 to 20 (the table is on p. 20, sideways) | the numbers agree")
t = rep(t, "| pp. 20 to 21 | same sense; no new number |", "| pp. 21 to 22 | same sense; no new number |")
t = rep(t, "| pp. 35 to 36 | same sense; \"devono essere\"", "| pp. 34 to 37 | same sense; \"devono essere\"")
t = rep(t, "| pp. 36 to 37 | same sense |", "| pp. 37 to 38 | same sense |")
t = rep(t, "| pp. 41 to 42 (table T11) | the table agrees with the description of T11 in section 5 |",
        "| pp. 42 to 43 (table T10, p. 43) | **the table agrees with T10 of section 5, row by row, in every formula and every note** (the two footnote marks are \"(1)\" and \"(2)\" in the Italian and \"*\" and \"†\" in the translation; the notes: \"La combinazione diretta dell'idrogeno col cloro è da alcuni espressa così H+Cl=HCl; nelle equazioni da me usate pongo sempre le molecole.\" and \"Questa diretta combinazione pare che in pratica riesca difficilmente, avendo il cloro un'azione sull'idrogeno del radicale; è stata indicata per porla in confronto con quella dell'eterene.\") |")
t = rep(t, "| p. 46 (table T12) |", "| pp. 45 to 46 (table T12, p. 46) |")
t = rep(t, "| pp. 52 to 53 | same sense; table of double decompositions", "| pp. 52 to 53 | same sense; table of double decompositions")
t = rep(t, "(T1 to T9, T11 to T12 in part)", "(T1 to T9, T10 in full, T12 in part)")
save("02c-italian-images.md", t)

NEW = "Italian pp. 321 to 338, 350, 351, 352, 356, 359, 365 and 366 (and the head of p. 367)"
OLD = "Italian pp. 321, 322, 323, 325, 326, 327, 328 and 366 (and the head of p. 367)"

# ---- 01
t = load("01-sources-heads.md")
t = rep(t, OLD, NEW)
old5 = t[t.index("**Italian original of the first printing: SEEN ON THE IMAGE IN PART"):]
old5 = old5[:old5.index("\n")]
new5 = ("**Italian original of the first printing: SEEN ON THE IMAGE for the required pages (IMG-IT). Source: the Google scan `VQOrAAAAIAAJ` (Il Nuovo cimento, vol. 7, 1858; the images carry the mark \"Digitized by Google\"). Pages looked at: Italian pp. 321 to 338 (all), 350, 351, 352, 356, 359, 365, 366, and the head of p. 367 (another article): 27 pages, each opened as an image (section 2h). Not looked at: pp. 339 to 349 and p. 362 (the heat pages: task `heats`), and pp. 353 to 355, 357, 358, 360, 361, 363, 364 (survey pages, read in the translation only). Every Italian word of any other page is SEC (Liber Liber text).**")
t = rep(t, old5, new5)
t = rep(t, "The label `PA<n>` is the printed Italian page n (checked on pp. 321, 322, 323, 325, 326, 327, 328, 366, 367).", "The label `PA<n>` is the printed Italian page n (the printed number is on every image that I opened).")
t = rep(t, "Italian words of pp. 321 to 323, 325 to 328 and 366 are given from the images (IMG-IT)", "Italian words of pp. 321 to 338, 350 to 352, 356, 359, 365 and 366 are given from the images (IMG-IT)")
save("01-sources-heads.md", t)

# ---- 02
t = load("02-dates-printings.md")
t = rep(t, "for Italian pp. 321, 322, 323, 325, 326, 327, 328 and 366, against the 1858 page images (IMG-IT).**", "for the Italian pages listed in section 2h, against the 1858 page images (IMG-IT).**")
t = rep(t, "For every other page I cannot say", "Section 2h (after 2g) gives the other required pages. For every page not looked at I cannot say")
save("02-dates-printings.md", t)

# ---- 03
t = load("03-inventory-symbols.md")
t = rep(t, "pp. 321, 322, 323, 325, 326, 327, 328, 366, 367 (head) on the Google scan", "pp. 321 to 338, 350 to 352, 356, 359, 365 to 367 (head) on the Google scan")
save("03-inventory-symbols.md", t)

# ---- 12
t = load("12-episodes-notfound-sites.md")
t = rep(t, "The Italian first printing outside the 9 pages listed in section 2b: Italian pp. 324 and 329 to 365 were not looked at (pp. 329 and 330 were downloaded and not viewed);",
        "Italian first printing, pages not looked at: pp. 339 to 349 and 362 (the heat pages: task `heats`), pp. 353 to 355, 357, 358, 360, 361, 363, 364 (survey pages, read in the translation only);")
t = rep(t, "  - Italian first printing: pp. 324 and 329 to 365 (see above).", "  - Italian first printing: pp. 339 to 349, 353 to 355, 357, 358, 360 to 364 (see above).")
t = rep(t, "the Italian pages other than the 9 listed (time; the Liber Liber text is given as SEC);", "the Italian pages not listed in section 2h (the heat pages are task `heats`'s; the survey pages were read in the translation);")
t = rep(t, "(IMG-IT: p. 321 and p. 366; p. 367 begins another article)", "(IMG-IT: p. 321 and p. 366; p. 367 begins another article)")
save("12-episodes-notfound-sites.md", t)

# ---- 11
t = load("11-ledger.md")
t = rep(t, "rows L-S21-1 to 4, 5, 6 and 7 also carry", "rows L-S21-1 to 7 also carry")
save("11-ledger.md", t)
print("ok")
