"""Dates of the valence task: weekday tests and day counts between day-exact dates. Prints PASS last.
Every date below carries its source and its label (IMG = read on the page image; GIVEN = stated in the task brief, not re-read).
Month-only prints (Annales Aout 1858, Phil. Mag. No. CV August 1858, Phil. Mag. Dec. 1858) are given as the first and the last day of the month: an interval, not a day.
usage: python -X utf8 -I dates.py"""
from datetime import date

D = {  # key: (date, weekday the source states or None, source, label)
    "sunto":        (date(1858, 3, 12), "Fri", "Cannizzaro, Sunto: date from the task brief (ch21-sunto.md not re-read)", "GIVEN"),
    "kek1857":      (date(1857, 8, 15), None,  "Kekule, Annalen Bd. 104, p. 150: 'Heidelberg, 15. August 1857.'", "IMG"),
    "kek1858":      (date(1858, 3, 16), None,  "Kekule, Annalen Bd. 106, p. 159: 'Heidelberg, 16. Maerz 1858.'", "IMG"),
    "kek1858_pub":  (date(1858, 5, 19), None,  "Kekule's own words, Comptes rendus t. 47 p. 378: 'publie le 19 mai 1858'", "IMG"),
    "couper_cr":    (date(1858, 6, 14), "Mon", "Comptes rendus t. 46 p. 1123: seance du lundi 14 juin 1858", "IMG"),
    "kek_reply":    (date(1858, 8, 30), "Mon", "Comptes rendus t. 47 p. 361 (leaf 367): 'SEANCE DU LUNDI 30 AOUT 1858'", "IMG"),
    "lehr_preface": (date(1859, 5, 21), None,  "Kekule, Lehrbuch Bd. 1, Vorwort p. IV: 'Gent, 21. Mai 1859.'", "IMG"),
    "clausius_ms":  (date(1858, 8, 14), "Sat", "Clausius mean-path paper date: from the task brief / BRIEF-common (chapter 20), not re-read", "GIVEN"),
    "karlsruhe58":  (date(1858, 9, 18), "Sat", "Clausius read at Karlsruhe (naturalists' meeting): from the task brief (general sessions 16, 18, 22 Sept.; Section V 17, 18 Sept.), not re-read", "GIVEN"),
    "benzolfest":   (date(1890, 3, 11), None,  "Kekule's speech, Ber. 23, 1302 (date from the transcription's heading)", "OCR/secondary"),
}
MONTH = {  # month-only prints -> (first day, last day)
    "annales_aout1858": (date(1858, 8, 1), date(1858, 8, 31), "Annales de chimie et de physique, 3e serie t. 53, 'Aout 1858' at the foot of p. 481 (IMG)"),
    "philmag_CV_aug":   (date(1858, 8, 1), date(1858, 8, 31), "Phil. Mag. ser. 4 vol. 16, No. CV, August 1858 (OCR; day not printed)"),
    "philmag_dec":      (date(1858, 12, 1), date(1858, 12, 31), "Phil. Mag. vol. 16, December 1858 number, Intelligence item (OCR)"),
}
TITLE_YEAR_LEHRBUCH = (date(1861, 1, 1), date(1861, 12, 31))  # title page 1861 (IMG): year only

names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print("== weekday tests")
for k, (d, wd, src, lab) in D.items():
    got = names[d.weekday()]
    if wd:
        assert got == wd, (k, got, wd)
    print("%-13s %s %s %s%s | %s" % (k, d.isoformat(), got, lab, " (stated %s: OK)" % wd if wd else "", src))

def gap(a, b):
    return (D[b][0] - D[a][0]).days

pairs = [("kek1857", "kek1858"), ("sunto", "kek1858"), ("kek1858", "couper_cr"), ("sunto", "couper_cr"),
         ("kek1858", "kek1858_pub"), ("kek1858_pub", "couper_cr"), ("couper_cr", "kek_reply"),
         ("kek1858_pub", "kek_reply"), ("kek1858", "kek_reply"), ("kek1857", "couper_cr"),
         ("kek_reply", "lehr_preface"), ("sunto", "clausius_ms"), ("kek_reply", "clausius_ms"), ("clausius_ms", "kek_reply"),
         ("kek_reply", "karlsruhe58"), ("couper_cr", "karlsruhe58")]
print("== day counts between day-exact dates (later minus earlier)")
for a, b in pairs:
    print("%-12s -> %-12s : %4d days" % (a, b, gap(a, b)))

print("== month-only prints against Couper's seance of 14 June 1858 (interval: first and last day of the month)")
for k, (lo, hi, src) in MONTH.items():
    c = D["couper_cr"][0]
    print("%-17s %s..%s : %d to %d days after the seance | %s" % (k, lo, hi, (lo - c).days, (hi - c).days, src))
print("Lehrbuch: preface 1859-05-21 to the first day of the title year 1861-01-01: %d days; to the last day: %d days (publication day not read)"
      % ((TITLE_YEAR_LEHRBUCH[0] - D["lehr_preface"][0]).days, (TITLE_YEAR_LEHRBUCH[1] - D["lehr_preface"][0]).days))

# fixed expectations (the numbers the report quotes)
assert gap("kek1858", "couper_cr") == 90
assert gap("couper_cr", "kek_reply") == 77
assert gap("kek1858_pub", "couper_cr") == 26
assert gap("kek1857", "kek1858") == 213
assert gap("sunto", "kek1858") == 4
assert gap("sunto", "couper_cr") == 94
assert gap("sunto", "clausius_ms") == 155      # agrees with S6a's 155 days (BRIEF-common)
assert gap("sunto", "karlsruhe58") == 190      # agrees with S6a's 190 days
assert gap("clausius_ms", "kek_reply") == 16 and gap("kek_reply", "karlsruhe58") == 19
# the print says 'before' only where the count is positive: Kekule's date line (16 Mar) precedes Couper's seance (14 Jun) by 90 days;
# Kekule's stated day of publication (19 May) precedes it by 26 days. Both Kekule dates are Kekule's own statements (print), not outside witnesses.
print("PASS")
