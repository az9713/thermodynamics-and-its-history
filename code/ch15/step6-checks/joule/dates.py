import datetime as d
for label, (y, m, dd) in [
 ("Joule 1841 abstract, Royal Society, 17 Dec. 1840", (1840, 12, 17)),
 ("Joule read at Cork 21 Aug. 1843", (1843, 8, 21)),
 ("Joule Royal Society 20 June 1844", (1844, 6, 20)),
 ("Joule 1849 received 6 June", (1849, 6, 6)),
 ("Joule 1849 read 21 June", (1849, 6, 21)),
 ("Joule 1878 read 24 Jan.", (1878, 1, 24)),
 ("Experiment July 4 1843", (1843, 7, 4)),
 ("Experiment July 5 1843", (1843, 7, 5)),
 ("Joule, Oxford 23 June 1847", (1847, 6, 23)),
 ("1841 paper dateline, Broom Hill, 25 Mar. 1841", (1841, 3, 25)),
 ("1841 paper postscript, 11 Aug. 1841", (1841, 8, 11)),
 ("1845 letter dateline, 6 Aug. 1845", (1845, 8, 6)),
 ("1850 paper dateline, 4 June 1849", (1849, 6, 4)),
 ("1878 paper received 15 Nov. 1877", (1877, 11, 15)),
 ("Hippolyte Carnot letter 30 Nov. 1878", (1878, 11, 30)),
]:
    print(label, "->", d.date(y, m, dd).strftime("%A"))
print("PASS")
