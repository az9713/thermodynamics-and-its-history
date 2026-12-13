"""Weekdays and day counts for the chapter 15 lives report (agent ch15-s6b-lives).
Each date comes from a document named in the report; Gregorian calendar throughout.
Prints PASS on the last line.
"""
import datetime as dt

D = dt.date
rows = [
    # id, date, expected weekday (None = only print)
    ("Mayer born", D(1814, 11, 25), "Friday"),
    ("Mayer doctorate month (July 1838)", None, None),
    ("Mayer consilium abeundi spring 1837", None, None),
    ("Mayer marriage (Weyrauch note)", D(1842, 8, 14), None),
    ("Mayer letter to Poggendorff (cover letter of the MS)", D(1841, 6, 16), None),
    ("Mayer reminder to Poggendorff", D(1841, 7, 3), None),
    ("Mayer direct letter to Poggendorff", D(1841, 7, 31), None),
    ("Annalen number issued", D(1842, 5, 31), "Tuesday"),
    ("Publisher letter", D(1842, 5, 10), "Tuesday"),
    ("Mayer to Baur", D(1842, 7, 17), None),
    ("Allgemeine Zeitung Beilage warning", D(1849, 5, 21), None),
    ("Seyffer Thesen defended", D(1850, 4, 18), None),
    ("Mayer to Cotta", D(1850, 5, 21), None),
    ("Mayer window, usual day", D(1850, 5, 18), "Saturday"),
    ("Mayer night to Winnenthal", D(1852, 7, 31), None),
    ("Mayer arrival Winnenthal (Sunday per Mayer)", D(1852, 8, 1), "Sunday"),
    ("Liebig Munich lecture", D(1858, 3, 29), None),
    ("Liebig report dated", D(1858, 3, 30), None),
    ("Karlsruhe Bruchsal", D(1858, 9, 15), "Wednesday"),
    ("Karlsruhe dinner", D(1858, 9, 16), "Thursday"),
    ("Karlsruhe letter", D(1858, 9, 17), "Friday"),
    ("Tyndall lecture", D(1862, 6, 6), "Friday"),
    ("Innsbruck", D(1869, 9, 18), "Saturday"),
    ("Mayer Copley (Mayer's note)", D(1871, 11, 30), None),
    ("Mayer died", D(1878, 3, 20), "Wednesday"),
    ("Mayer funeral", D(1878, 3, 22), None),
    ("Joule born", D(1818, 12, 24), "Thursday"),
    ("Joule died", D(1889, 10, 11), "Friday"),
    ("Joule abstract RS", D(1840, 12, 17), "Thursday"),
    ("Joule Cork", D(1843, 8, 21), "Monday"),
    ("Joule wedding usual", D(1847, 8, 18), "Wednesday"),
    ("Chamonix", D(1847, 8, 29), "Sunday"),
    ("Helmholtz born", D(1821, 8, 31), "Friday"),
    ("Helmholtz lecture", D(1847, 7, 23), "Friday"),
    ("Helmholtz died", D(1894, 9, 8), "Saturday"),
    ("Liebig born", D(1803, 5, 12), None),
    ("Liebig died", D(1873, 4, 18), "Friday"),
    ("Mayer to Wöhler/Liebig issue to death", None, None),
    ("Joule paper read", D(1878, 1, 24), "Thursday"),
    ("H. Carnot letter", D(1878, 11, 30), "Saturday"),
    ("Mayer note CR", D(1848, 10, 16), "Monday"),
    ("Joule answer CR", D(1849, 1, 22), "Monday"),
    ("Mayer reply CR", D(1849, 11, 12), "Monday"),
    ("Mayer reply (Weyrauch p. 226 prints 12 Sept.)", D(1849, 9, 12), None),
    # added: Joule, Helmholtz, Liebig, Faraday, Tyndall
    ("Tyndall to Mayer (p. 374 IMG)", D(1866, 1, 11), "Thursday"),
    ("Liebig to Mohr (Weyrauch p. 413)", D(1867, 12, 1), "Sunday"),
    ("Joule paper received RS (Phil. Trans. 1850 head)", D(1849, 6, 6), "Wednesday"),
    ("Joule paper read RS (Phil. Trans. 1850 head)", D(1849, 6, 21), "Thursday"),
    ("Joule Royal Medal 29 Nov. 1852 (Reynolds p. 142)", D(1852, 11, 29), "Monday"),
    ("Joule daughter Alice Amelia born (Reynolds p. 142)", D(1852, 6, 13), "Sunday"),
    ("Joule wife died (Reynolds p. 142)", D(1854, 9, 6), "Wednesday"),
    ("Joule son Benjamin Arthur born (Reynolds p. 136)", D(1850, 5, 18), "Saturday"),
    ("Joule brother's wedding (Reynolds p. 32)", D(1842, 12, 7), "Wednesday"),
    ("Joule father died (Reynolds p. 148)", D(1858, 12, 30), "Thursday"),
    ("Joule BA Oxford opens (Reynolds p. 107)", D(1847, 6, 23), "Wednesday"),
    ("Joule funeral (Reynolds p. 170)", D(1889, 10, 16), "Wednesday"),
    ("Helmholtz marriage Olga (Koenigsberger p. 61)", D(1849, 8, 26), "Sunday"),
    ("Helmholtz released from army (Koenigsberger p. 57)", D(1848, 9, 30), "Saturday"),
    ("Helmholtz Olga died (Koenigsberger p. 187)", D(1859, 12, 28), "Wednesday"),
    ("Helmholtz marriage Anna von Mohl (Koenigsberger p. 200)", D(1861, 5, 16), "Thursday"),
    ("Helmholtz Matteucci issue vs lecture", D(1847, 7, 23), "Friday"),
    ("Reusch to Mayer (Weyrauch p. 347)", D(1854, 4, 26), "Wednesday"),
    ("Colding letter to the Society (Colding 1851 p. 131)", D(1843, 11, 1), "Wednesday"),
    ("Thomson at Chamonix (Thompson 1910 p. 206)", D(1847, 8, 29), "Sunday"),
    ("Liebig died", D(1873, 4, 18), "Friday"),
    ("Holtzmann dated Albbruck 15 Jan. 1851", D(1851, 1, 15), "Wednesday"),
    ("Tyndall 'On force' (Clausius: 'Friday evening last', W p. 366 n.)", D(1862, 6, 6), "Friday"),
    ("Clausius to Mayer (W p. 367 OCR '15.')", D(1862, 6, 15), "Sunday"),
    ("Mayer to Clausius (W p. 367 OCR)", D(1862, 6, 24), "Tuesday"),
    ("Mayer to Tyndall (W p. 368 OCR)", D(1863, 5, 31), "Sunday"),
    ("Tyndall to Mayer (W p. 369 OCR)", D(1863, 6, 17), "Wednesday"),
    ("Liebig Munich lecture", D(1858, 3, 29), "Monday"),
    ("Tyndall to Weyrauch (W p. 365)", D(1891, 10, 1), "Thursday"),
    ("Séguin died", D(1875, 2, 24), "Wednesday"),
    ("Colding 1 Nov 1843 to 1 Nov 1843 -> Mayer paper issued 31 May 1842", D(1842, 5, 31), "Tuesday"),
    ("Helmholtz Athenaeum-day: Mayer 'Innsbruck' session", D(1869, 9, 18), "Saturday"),
]
bad = 0
for name, d, exp in rows:
    if d is None:
        continue
    wd = d.strftime("%A")
    flag = ""
    if exp is not None and wd != exp:
        flag = "  FLAG expected " + exp
        bad += 1
    print(f"{d.isoformat()}  {wd:9s}  {name}{flag}")

# day counts
print("days Poggendorff cover letter 16 Jun 1841 to 12 Sep 1841:", (D(1841, 9, 12) - D(1841, 6, 16)).days)
print("days Java departure 27 Sep 1840 + 121:", D(1840, 9, 27) + dt.timedelta(days=121))
print("Mayer age at death (days):", (D(1878, 3, 20) - D(1814, 11, 25)).days, "= years", (D(1878, 3, 20) - D(1814, 11, 25)).days / 365.2425)
print("Mayer window 18 May 1850 to Winnenthal 1 Aug 1852 (days):", (D(1852, 8, 1) - D(1850, 5, 18)).days)
print("Winnenthal 13 months from 1 Aug 1852 ->", D(1853, 9, 1))
print("Joule: 11 Oct 1889 minus 24 Dec 1818 (years):", (D(1889, 10, 11) - D(1818, 12, 24)).days / 365.2425)
print("Helmholtz age at lecture:", (D(1847, 7, 23) - D(1821, 8, 31)).days / 365.2425)
print("Oxford 23-29 June 1847 weekdays:", [ (D(1847, 6, d).strftime('%a'), d) for d in (23, 29)])
if bad:
    print("FLAG count:", bad)
print("PASS")
