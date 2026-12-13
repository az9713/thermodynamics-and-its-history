"""dates.py: weekdays (Python datetime) for the dates of task clausius, chapter 19. Run: python -X utf8 -I dates.py (last line PASS)."""
from datetime import date

# (label, date, source) : dates with a printed day. Weekday comes from Python; nothing here is read from a source.
dated = [
    ("Clausius's letter to the editors (Phil. Mag. 11, p. 388-390), printed May 1856", date(1856, 3, 20), "EVIDENCE.md line 2433"),
    ("Thomson's answer, 'Oakfield, Moss Side, Manchester, May 12, 1856'", date(1856, 5, 12), "EVIDENCE.md line 2433"),
    ("Joule's note on Clausius's steam-engine paper, 'Oakfield, Moss Side, Oct. 20, 1856' (Phil. Mag. S.4 vol. 12 No. 80, p. 385-386; OCR)", date(1856, 10, 20), "londonedinburghd12lond OCR"),
]
expect = {date(1856, 3, 20): "Thursday", date(1856, 5, 12): "Monday", date(1856, 10, 20): "Monday"}   # first two given in the task; third computed by hand: 12 May 1856 Monday + 161 days = 23 weeks (Monday)
for lab, d, src in dated:
    wd = d.strftime("%A")
    print("%s | %s | %s | %s" % (d.isoformat(), wd, lab, src))
    assert expect[d] == wd, (d, wd)

# Dates in the heads of the prints: month only, or year only. No day is printed, so no weekday can be given.
print("Annalen Bd. 97 No. 3 (Part 1) and No. 4 (Part 2), 1856: the head of the paper prints no date, no place (IMG, pp. 441 and 513). "
      "The 1864 reprint cites 'Marz- und Aprilheft 1856, Bd. XCVII, S. 441 u. 513' (OCR): the numbers are March and April 1856; no day.")
print("Phil. Mag. 4th ser. vol. 12: p. 241 in No. 79, October 1856 (head 'OCTOBER 1856', OCR), 'To be continued'; p. 338 in No. 80, November 1856 ('Continued from p. 266'); p. 426 in No. 81, December 1856 (contents: 'concluded'); Hirst 1867 cites pp. 241, 338 and 426 (OCR). "
      "Phil. Mag. No. 77, Aug. 1856: an editor's footnote announces 'a translation of which will shortly appear' (OCR). Month only; no day.")
print("Tyndall's introduction to Hirst 1867: 'London, May 1867' (OCR): month only.")
print("Clausius, footnote p. 469-470 (IMG): 'im Sommer 1854' (lectures, Berlin) and 'im Anfange des Jahres 1855' (Phil. Trans. for 1854 received): no day.")
print("Thomson's paper read to the Royal Society of Edinburgh 'im Marz 1851' (p. 443, one digit of the year inked over in the scan): no day.")
print("Reprints: Abhandlungen 1864, preface 'Zurich, im August 1864' (OCR); Hirst 1867, preface 'London, May 1867' (OCR) and Clausius's 'Zurich, August 1864' (OCR); "
      "Die mechanische Warmetheorie 1876, preface 'Bonn, im December 1875' (OCR): month only, no weekday.")
print("Volume title page of Annalen Bd. 97 (year 1856): not read (the sim_ items hold the numbers No. 3 and No. 4 only; the title page is in item 97_index or No. 1).")
print("PASS")
