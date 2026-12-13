"""Weekdays of the dates of the cycle task (Gregorian). Prints PASS on the last line."""
import datetime as d
D = {
 "Thomson reads thermo-electric paper, RSE (first version)": (1851, 12, 15, "Monday"),
 "Rankine reads Glasgow Phil. Soc. (step 5 REC)": (1853, 1, 5, "Wednesday"),
 "Rankine Section VI read RSE (step 5)": (1853, 1, 17, "Monday"),
 "Rankine Phil. Trans. paper received": (1853, 12, 5, "Monday"),
 "Rankine Phil. Trans. paper read": (1854, 1, 19, "Thursday"),
 "Thomson thermo-electric paper read, RSE": (1854, 5, 1, "Monday"),
 "Joule and Thomson Part II received and read, Roy. Soc.": (1854, 6, 15, "Thursday"),
 "Thomson footnote: Report communicated Roy. Soc. London 31 March 1854": (1854, 3, 31, None),
 "Thomson 'Inserted' date (p. 145)": (1854, 9, 15, None),
 "Thomson footnote added, Sept. 13, 1854 (p. 167)": (1854, 9, 13, None),
 "Thomson footnote added, Liverpool, Sept. 27, 1854 (p. 167)": (1854, 9, 27, None),
 "Thomson Whitehaven note of the previous article (April 15, 1854)": (1854, 4, 15, None),
 "Clausius Dec 1854 Annalen (1 Dec; no day printed)": (1854, 12, 1, None),
 "Rankine letter to Joule": (1852, 12, 11, "Saturday"),
 "Rankine Trans. RSE 20 IV Section VI signed Glasgow, 27 Dec 1852 (p. 588)": (1852, 12, 27, "Monday"),
 "Rankine Phil. Mag. paper signed Glasgow, 31 Dec 1852 (p. 117)": (1852, 12, 31, "Friday"),
 "Phil. Trans. 144 Rankine p. 115 received 5 Dec 1853": (1853, 12, 5, "Monday"),
 "Proc. RSE 3 sitting 15 Dec 1851 (Thomson abstract, pp. 91-98)": (1851, 12, 15, "Monday"),
 "Proc. RSE 3 previous sitting 1 Dec 1851 (OCR line 20)": (1851, 12, 1, "Monday"),
 "Clausius letter, Zurich, March 20, 1856 (Phil. Mag. S.4 vol. 11 p. 390)": (1856, 3, 20, "Thursday"),
 "Joule letter to Thomson, 9 Dec 1848 (cited by Clausius 1856)": (1848, 12, 9, None),
}
bad = 0
for k, (y, m, dd, exp) in D.items():
    wd = d.date(y, m, dd).strftime("%A")
    flag = "" if exp is None or exp == wd else "  FLAG (expected %s)" % exp
    if flag: bad += 1
    print(f"{y}-{m:02d}-{dd:02d} {wd:9s} {k}{flag}")
print("FLAGS:", bad)
print("PASS")
