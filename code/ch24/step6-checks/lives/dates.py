# Weekday of each date used in ch24-lives.md. Expected weekdays are written by hand
# from the anchors already held in ch23 (Maxwell b. 13 Jun 1831 Mon; 8 Feb 1866 Thu;
# 31 May 1866 Thu; 22 Sep 1873 Mon; 25 Sep 1873 Thu; 19 Oct 1872 Sat) and from the
# prints that name the weekday (Knott p. 214 "Thursday, July 4, 1901").
import datetime as d
ROWS = [
 ("1831-04-28","Thu","Tait born, Dalkeith (Knott p. 1/2, OCR)"),
 ("1831-06-13","Mon","Maxwell born (ch22/ch23 anchor)"),
 ("1844-02-20","Tue","Boltzmann born, Vienna"),
 ("1866-02-08","Thu","Wien. Ber. 53 II contents: V. Sitzung vom 8. Februar 1866; Maxwell Bakerian read (ch22)"),
 ("1866-05-31","Thu","Maxwell, Phil. Trans. 157, read (ch22)"),
 ("1866-12-19","Wed","Boltzmann promoted Dr. phil. (Hoeflechner 2006, H, WEB)"),
 ("1867-12-11","Wed","Maxwell to Tait: finite being (Knott p. 213)"),
 ("1867-12-23","Mon","Maxwell to Tait: acknowledges pamphlets (Knott p. 215, OCR)"),
 ("1868-02-08","Sat","Boltzmann colloquium for habilitation (Hoeflechner, H, WEB)"),
 ("1868-02-27","Thu","Boltzmann trial lecture (H, WEB)"),
 ("1868-03-07","Sat","Faculty admits Boltzmann as Privatdozent (H, WEB)"),
 ("1868-03-19","Thu","Ministry confirms venia (H, WEB)"),
 ("1868-10-08","Thu","P1 date by Maxwell 1879 p. 713 (ch24-early)"),
 ("1869-06-17","Thu","Boltzmann named o. Prof. Graz (H, WEB)"),
 ("1870-06-25","Sat","Boltzmann letter from Heidelberg to Stefan (correspSearch, WEB)"),
 ("1870-11-07","Mon","Clausius reads paper, Niederrhein. Ges. (Boltzmann 1871 p. 211, IMG)"),
 ("1871-04-13","Thu","Boltzmann P3 presented (ch24-early)"),
 ("1871-05-16","Tue","Boltzmann signs priority note, Graz (Ann. 143 p. 230, IMG)"),
 ("1871-11-01","Wed","Boltzmann letter from Berlin to Toepler (correspSearch, WEB)"),
 ("1872-01-26","Fri","Boltzmann speaks in Berlin Physikalische Gesellschaft (H, WEB)"),
 ("1872-02-01","Thu","Boltzmann letter to Stefan (correspSearch, WEB)"),
 ("1872-10-10","Thu","Boltzmann 1872 paper presented (ch24-htheorem)"),
 ("1872-10-19","Sat","Maxwell to Lewis Campbell (ch23 anchor)"),
 ("1835-03-24","Tue","Stefan born (ch23 anchor)"),
 ("1893-01-07","Sat","Stefan dies (ch23 anchor)"),
 ("1871-08-31","Thu","event named inside Ann. 144 Heft 10 (OCR); lower bound for the print of Clausius"),
 ("2026-12-19","Sat","run date of this report"),
 ("1873-08-30","Sat","Boltzmann appointed Prof. of mathematics, Vienna (H, WEB)"),
 ("1873-09-17","Wed","Bradford meeting opens (ch23 anchor)"),
 ("1873-09-22","Mon","Maxwell discourse at Bradford (ch23 anchor)"),
 ("1873-09-25","Thu","date at head of Nature 8 p. 437 (ch24-early)"),
 ("1873-12-01","Mon","Maxwell to Tait (Knott p. 114, IMG)"),
 ("1874-04-09","Thu","Nature 9 p. 441 (Thomson), head 'April 9, 1874'"),
 ("1901-07-04","Thu","Tait dies; Knott pp. 39-41 (OCR) prints 'Thursday, July 4, 1901'"),
]
bad = 0
for iso, exp, what in ROWS:
    got = d.date.fromisoformat(iso).strftime("%a")
    ok = got == exp
    bad += not ok
    print(iso, got, "OK" if ok else "MISMATCH expected " + exp, "|", what)
# day counts used in the report
print("days 11 Dec 1867 -> 9 Apr 1874:", (d.date(1874,4,9)-d.date(1867,12,11)).days)
print("days 16 May 1871 -> Annalen priority note since 8 Feb 1866:", (d.date(1871,5,16)-d.date(1866,2,8)).days)
assert (d.date(1874,4,9)-d.date(1867,12,11)).days == 2311
# every "D Mon YYYY (Weekday)" and "Weekday D Mon YYYY" in the merged report must be right
import re, os
MON = {m:i+1 for i,m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
rp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", ".ignore", "step6", "ch24", "ch24-lives.md")
rp = os.path.normpath(rp)
n = 0
if os.path.exists(rp):
    txt = open(rp, encoding="utf-8").read()
    for m in re.finditer(r"(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (\d{4}) \((Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*\.?\)", txt):
        dd = d.date(int(m.group(3)), MON[m.group(2)], int(m.group(1)))
        n += 1
        if dd.strftime("%a") != m.group(4):
            bad += 1; print("REPORT MISMATCH", m.group(0), "is", dd.strftime("%a"))
    for m in re.finditer(r"(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*day,? (?:the )?(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (\d{4})", txt):
        dd = d.date(int(m.group(4)), MON[m.group(3)], int(m.group(2)))
        n += 1
        if dd.strftime("%a") != m.group(1):
            bad += 1; print("REPORT MISMATCH", m.group(0), "is", dd.strftime("%a"))
    print("weekday statements checked in the report:", n)
assert bad == 0
print("PASS")
