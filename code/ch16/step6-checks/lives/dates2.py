"""Weekdays and intervals for the dates added after dates.py (Stokes, James Thomson, Gordon, Forbes, timeline).
Asserts every weekday or interval that a source prints. Last line: PASS."""
import datetime as dt
D = dt.date
def wd(d): return d.strftime("%a")
rows = [
 (D(1815,3,6), "Gordon born, Edinburgh (Memoir 1877 p. 1)"),
 (D(1786,11,13), "James Thomson sr born (Thompson p. 2)"),
 (D(1819,8,13), "Stokes born, own date (Memoir vol. 1 p. 404, IMG)"),
 (D(1819,8,18), "Stokes born, Mrs Humphry (vol. 1 p. 4?, OCR)"),
 (D(1845,1,31), "Thomson calls on Liouville (Thompson p. 115, letter 4 Feb. 1845)"),
 (D(1845,2,4),  "Thomson's letter from Paris, Mardi gras"),
 (D(1846,5,11), "Forbes to James Thomson sr (Thompson p. 162)"),
 (D(1846,7,1),  "Regnault testimonial"),
 (D(1846,7,6),  "Stokes testimonial"),
 (D(1847,2,1),  "Thomson FRSE"),
 (D(1847,2,5),  "Forbes at Glasgow College (letter 13 Feb. 1847: 'the Friday before last')"),
 (D(1847,2,13), "James Thomson's letter to Anna"),
 (D(1847,4,5),  "James's memorandum on glaciers"),
 (D(1847,4,12), "James to McClean, Thornliebank test"),
 (D(1847,6,11), "Thomson's letter to James, Faraday, Gordon"),
 (D(1847,7,12), "Thomson to James, Joule's papers"),
 (D(1847,7,22), "Thomson in Paris, Poncelet"),
 (D(1847,7,24), "Joule to Stokes"),
 (D(1848,3,6),  "James's paper on the Parallel Roads, RSE"),
 (D(1848,6,5),  "head of Thomson's paper in the Proceedings (ch16-scale)"),
 (D(1848,12,9), "Joule's letter to Thomson (LIVES.md)"),
 (D(1849,1,2),  "Account and James's paper read, RSE"),
 (D(1849,1,12), "father's death"),
 (D(1849,1,26), "James to McClean on the loss of the father"),
 (D(1849,4,30), "Proceedings of the RSE, Appendix"),
 (D(1849,6,21), "Joule's paper communicated to the Royal Society by Faraday (Larmor)"),
 (D(1850,1,10), "Thomson to Faraday"),
 (D(1850,1,14), "Thomson to Faraday"),
 (D(1850,1,21), "Thomson, Proc. RSE 2"),
 (D(1850,1,31), "Thomson to Mrs King"),
 (D(1850,8,15), "Thomson to Forbes; to Rankine"),
 (D(1851,3,17), "Thomson, Proc. RSE 3"),
 (D(1851,6,6),  "FRS elections"),
 (D(1855,3,1),  "month of Gordon senior's death (Memoir: March 1855)"),
]
for d, s in rows:
    print(d.isoformat(), wd(d), s)
W = {d: wd(d) for d, _ in rows}
assert wd(D(1907,12,23)) == "Mon"        # "Monday, December 23" (Thompson vol. 2 p. 1209, IMG)
assert wd(D(1907,12,17)) == "Tue"
print("1866-11-10", wd(D(1866,11,10)), "| 1892-02-23", wd(D(1892,2,23)), "(no weekday printed for these two)")
assert wd(D(1846,5,10)) == "Sun" and W[D(1846,5,11)] == "Mon"   # father's letter "May 10" is a Sunday; Forbes's reply is a Monday
assert W[D(1815,3,6)] == "Mon"
assert W[D(1819,8,13)] == "Fri" and W[D(1819,8,18)] == "Wed"
assert W[D(1845,1,31)] == "Fri"          # "I called on Liouville on Friday, Jan. 31"
assert W[D(1847,2,13)] == "Sat" and W[D(1847,2,5)] == "Fri"   # "Friday before last" = 5 Feb.
assert W[D(1847,7,12)] == "Mon"
assert W[D(1849,1,2)] == "Tue" and W[D(1849,1,12)] == "Fri"
assert W[D(1850,1,21)] == "Mon"           # Proc. RSE 2 "Monday, January 21, 1850"
assert W[D(1851,3,17)] == "Mon"           # "Monday, 17th March 1851"
assert (D(1849,1,12) - D(1786,11,13)).days // 365 == 62   # "aged 62"
assert (D(1849,1,26) - D(1849,1,12)).days == 14
assert (D(1850,1,21) - D(1849,1,2)).days == 384
assert (D(1851,3,17) - D(1850,1,21)).days == 420
age = (D(1846,9,11) - D(1824,6,26)).days / 365.25
print("Thomson age at election", round(age, 2))
assert 22.2 < age < 22.3
print("PASS")
