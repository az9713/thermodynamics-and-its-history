"""Dates of the scale task (chapter 16): weekdays by Python (Gregorian). Each date is one printed in a page that the agent read on the image."""
import datetime as d
rows = [
 ("Cambridge Phil. Soc. meeting, head 'June 5, 1848.' (Proc. p. 64 IMG; Phil. Mag. p. 311 'June 5.'; reprint p. 100 bracket)", d.date(1848,6,5), "Monday"),
 ("Cambridge Phil. Soc. 'Dec. 6, 1847.' (Phil. Mag. p. 309 IMG; first meeting of the Phil. Mag. series 'continued from vol. xxxii. p. 144')", d.date(1847,12,6), "Monday"),
 ("'May 22, 1848.' (Proc. p. 63/64 IMG: item before the meeting of June 5)", d.date(1848,5,22), "Monday"),
 ("'May 8, 1848.' (Proc. OCR p. 63)", d.date(1848,5,8), "Monday"),
 ("'March 6, 1848.' (Proc. OCR, Challis, in the Part after p. 72)", d.date(1848,3,6), "Monday"),
 ("'Sept. 2, 1848' (letter of Heineken on Phil. Mag. p. 318 IMG, the item after Thomson's paper)", d.date(1848,9,2), "Saturday"),
 ("Note of Nov. 4, 1881 (reprint pp. 105, 106 IMG)", d.date(1881,11,4), "Friday"),
 ("Note of Nov. 5, 1881 (reprint p. 100 IMG)", d.date(1881,11,5), "Saturday"),
 ("9 Dec. 1848 letter of Joule (reuse, chapter 17; ledger L-T5)", d.date(1848,12,9), "Saturday"),
]
for name, dt, want in rows:
    wd = dt.strftime("%A")
    print(("OK  " if wd == want else "FLAG"), dt.isoformat(), wd, "|", name)
    assert wd == want, (name, wd)
# the Phil. Mag. number: "No. 222. Oct. 1848" (p. 313 IMG) -- no day of issue printed
print("Phil. Mag. S. 3. Vol. 33. No. 222. Oct. 1848 (p. 313 foot IMG): day of issue not printed")
# 22 days from the meeting to the end of June; no more is printed. The meeting was in the Easter term? (agent: not tested)
print("days from 5 June 1848 to 1 Oct. 1848:", (d.date(1848,10,1)-d.date(1848,6,5)).days)
print("PASS")
