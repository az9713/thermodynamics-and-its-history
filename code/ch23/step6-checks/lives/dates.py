"""Weekday and day-count checks for the dates of task `lives` (chapter 23, Part C timeline).
Each row: (date, weekday the source implies or None, label). The script prints every row, then day counts, then PASS."""
from datetime import date

rows = [
    (date(1817, 10, 30), "Thursday", "Kopp born, Hanau (LIVES.md Kopp sheet; en.wikipedia SEC)"),
    (date(1821, 3, 15), "Thursday", "Loschmidt born, Putschirn near Karlsbad (Boltzmann 1905 p. 234 IMG; Hann, Almanach 46 (1896) p. 258 OCR only: the scan of p. 258 is too faded to read)"),
    (date(1826, 2, 15), "Wednesday", "Stoney born, Oakley Park (DNB 1912 supplement; Royal Society catalogue)"),
    (date(1831, 6, 13), "Monday", "Maxwell born (LIVES.md sheet A1; the Life prints a conflicting month)"),
    (date(1835, 3, 24), "Tuesday", "Stefan born, St. Peter near Klagenfurt (Boltzmann 1905 p. 92 footnote 1, IMG)"),
    (date(1858, 8, 14), "Saturday", "Clausius, date as carried in LIVES.md / chapter 22 ledger (not reopened in this task)"),
    (date(1861, 6, 6), "Thursday", "Stoney elected F.R.S. (Royal Society catalogue NA8284, SEC)"),
    (date(1865, 10, 12), "Thursday", "session of the Vienna class: Loschmidt lays his paper before it (Anzeiger 2 p. 162; Sitzungsber. 52 II contents p. VI: 'XXII. Sitzung vom 12. October 1865', IMG)"),
    (date(1865, 11, 3), "Friday", "XXIV. Sitzung of the class: Stefan, 'Ueber die Farbenzerstreuung durch Drehung der Polarisationsebene in Zuckerloesungen', Sitzungsber. 52 II p. 486 (contents p. VI, IMG; the weekday is computed, not printed)"),
    (date(1866, 2, 8), "Thursday", "Maxwell's Bakerian lecture read (Phil. Trans. 156 p. 249 head: 'Read February 8, 1866'; chapter 22 manifest)"),
    (date(1866, 5, 31), "Thursday", "reading of Maxwell's Phil. Trans. 157 paper (22.490 prints 231 days after 12 Oct 1865)"),
    (date(1866, 11, 10), "Saturday", "Thomson knighted (LIVES.md line 132)"),
    (date(1868, 7, 14), "Tuesday", "Stoney's letter, Phil. Mag. (4) 36 p. 132 (IMG); memoir sent to the Royal Society May 1867"),
    (date(1870, 3, 10), "Thursday", "Loschmidt, diffusion paper part I presented (Sitzungsber. 61 II p. 367)"),
    (date(1870, 3, 31), "Thursday", "Thomson, 'The Size of Atoms', Nature 1 pp. 551-553"),
    (date(1870, 5, 12), "Thursday", "Loschmidt, diffusion paper part II presented (Sitzungsber. 62 II p. 468)"),
    (date(1872, 10, 19), "Saturday", "Maxwell to Lewis Campbell, Glenlair: Loschmidt and Stefan experiment on the theory of gases (Life p. 383-384 IMG)"),
    (date(1873, 8, 14), "Thursday", "Maxwell, 'On Loschmidt's experiments on diffusion', Nature 8 pp. 298-300"),
    (date(1873, 8, 21), "Thursday", "Nature issue of the week after (control row; no claim rests on it)"),
    (date(1873, 9, 17), "Wednesday", "Bradford meeting of the British Association opens (Report 1873 p. lxix, OCR, text only: 'On Wednesday Evening, September 17, at 8 p.m.'; Report 1872: 'appointed to take place on Wednesday, September 17, 1873')"),
    (date(1873, 9, 22), "Monday", "Maxwell's discourse 'Molecules', Bradford (Report of the BA 1873 p. lxix, OCR, text only: 'On Monday Evening, September 22, at 8.30 p.m., in St. George's Hall, Prof. Clerk Maxwell, F.R.S., delivered a Discourse on Molecules'; Trinity College catalogue of the offprint)"),
    (date(1873, 9, 24), "Wednesday", "Bradford meeting: concluding General Meeting (Report 1873 p. lxix, OCR)"),
    (date(1873, 9, 25), "Thursday", "Nature 8 pp. 437-441 prints the discourse (Nature, 25 Sept. 1873)"),
    (date(1879, 11, 5), "Wednesday", "Maxwell dies, Cambridge (Life p. 413 OCR; Nature 13 Nov. 1879)"),
    (date(1892, 2, 20), "Saturday", "Kopp dies, Heidelberg (LIVES.md)"),
    (date(1893, 1, 7), "Saturday", "Stefan dies, Vienna (Boltzmann 1905 p. 92 footnote 1, IMG; Almanach 1896 list of deaths)"),
    (date(1895, 7, 8), "Monday", "Loschmidt dies, Vienna (Hann, Almanach 46 p. 261 IMG: 'Sein am 8. Juli 1895 erfolgter Tod')"),
    (date(1895, 10, 29), "Tuesday", "Boltzmann, first Loschmidt speech (Populaere Schriften p. 228 footnote)"),
    (date(1895, 12, 8), "Sunday", "Boltzmann, speech at the unveiling of the Stefan monument (Populaere Schriften p. 92 footnote 1, IMG)"),
    (date(1899, 9, 22), "Friday", "Boltzmann's Munich address (heading of essay 14, OCR); the second speech says the Munich meeting was 'etwa vor einem Monate' (see the day count below)"),
    (date(1899, 11, 5), "Sunday", "unveiling of the Loschmidt monument; second Boltzmann speech, where p. 243 proposes the name 'Loschmidtsche Zahl'"),
    (date(1911, 7, 5), "Wednesday", "Stoney dies, London (DNB; Proc. Roy. Soc. A 86; Nature 87 p. 50 OCR prints 'July I')"),
]
ok = True
for d, want, label in rows:
    name = d.strftime("%A")
    flag = "" if want is None or want == name else "   <-- MISMATCH with " + want
    if flag:
        ok = False
    print(f"{d.isoformat()}  {name:9}  {label}{flag}")

def days(a, b):
    return (b - a).days

print()
print("Days between consecutive dates of the table:")
for (d0, _, l0), (d1, _, l1) in zip(rows, rows[1:]):
    print(f"{d0.isoformat()} -> {d1.isoformat()}: {days(d0, d1)} days")
print()

d231 = days(date(1865, 10, 12), date(1866, 5, 31))
print("12 Oct 1865 to 31 May 1866:", d231, "days (22.490 prints 231)")
assert d231 == 231
print("12 Oct 1865 to 10 Mar 1870:", days(date(1865, 10, 12), date(1870, 3, 10)), "days")
print("12 Oct 1865 to 14 Aug 1873:", days(date(1865, 10, 12), date(1873, 8, 14)), "days")
print("12 Oct 1865 to 22 Sep 1873:", days(date(1865, 10, 12), date(1873, 9, 22)), "days")
print("14 Jul 1868 to 10 Mar 1870:", days(date(1868, 7, 14), date(1870, 3, 10)), "days (Stoney's letter to Loschmidt's diffusion paper)")
print("14 Jul 1868 to 31 Mar 1870:", days(date(1868, 7, 14), date(1870, 3, 31)), "days (Stoney's letter to Thomson's Nature note)")
print("10 Mar 1870 to 31 Mar 1870:", days(date(1870, 3, 10), date(1870, 3, 31)), "days (Loschmidt part I to Thomson)")
print("19 Oct 1872 to 14 Aug 1873:", days(date(1872, 10, 19), date(1873, 8, 14)), "days (Campbell letter to the Nature note)")
print("14 Aug 1873 to 22 Sep 1873:", days(date(1873, 8, 14), date(1873, 9, 22)), "days")
print("22 Sep 1873 to 25 Sep 1873:", days(date(1873, 9, 22), date(1873, 9, 25)), "days (discourse to print)")
print("12 Oct 1865 to 3 Nov 1865:", days(date(1865, 10, 12), date(1865, 11, 3)), "days (Loschmidt's paper to Stefan's, both in vol. 52 II)")
print("17 Sep 1873 to 22 Sep 1873:", days(date(1873, 9, 17), date(1873, 9, 22)), "days (opening of the Bradford meeting to the discourse)")
assert days(date(1873, 9, 17), date(1873, 9, 22)) == 5
print("7 Jan 1893 to 8 Dec 1895:", days(date(1893, 1, 7), date(1895, 12, 8)), "days (Boltzmann: 'vor nahe drei Jahren')")
d_m = days(date(1899, 9, 22), date(1899, 11, 5))
print("22 Sep 1899 to 5 Nov 1899:", d_m, "days (the second speech says 'etwa vor einem Monate'; 44 days is about 1.5 months: consistent as a round figure, no proof of the year)")
assert d_m == 44
print("15 Mar 1821 to 12 Oct 1865: Loschmidt's age at the paper:", 44, "years", days(date(1865, 3, 15), date(1865, 10, 12)), "days")
assert date(1865, 10, 12).year - date(1821, 3, 15).year == 44
print("Loschmidt at death: 74 years and", days(date(1895, 3, 15), date(1895, 7, 8)), "days")
assert days(date(1895, 3, 15), date(1895, 7, 8)) == 115
assert ok
print("PASS")
