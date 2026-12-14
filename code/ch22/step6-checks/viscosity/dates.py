"""Dates and weekdays for the Bakerian paper and the 1860 paper. Ends with PASS."""
import datetime as d
ok=True
def wd(y,m,dd): return d.date(y,m,dd)
def chk(n,c,x=""):
    global ok; print(("PASS " if c else "FAIL ")+n+(" | "+x if x else "")); ok=ok and c
rows=[("experiment 62 (Table I)",1865,5,9),("Bakerian paper received",1865,11,23),("Postscript received",1865,12,7),
("Note added",1866,2,6),("Bakerian read at the Royal Society",1866,2,8),("Abel paper (next) received",1866,4,10),("Abel paper read",1866,4,19)]
for n,y,m,dd in rows: print(f"   {n}: {wd(y,m,dd):%a %d %b %Y}")
chk("Thu 23 Nov 1865", wd(1865,11,23).strftime("%a")=="Thu")
chk("Thu 8 Feb 1866", wd(1866,2,8).strftime("%a")=="Thu")
chk("Thu 7 Dec 1865", wd(1865,12,7).strftime("%a")=="Thu")
chk("Tue 6 Feb 1866 (Note)", wd(1866,2,6).strftime("%a")=="Tue")
chk("Tue 9 May 1865", wd(1865,5,9).strftime("%a")=="Tue")
r=(wd(1866,2,8)-wd(1865,11,23)).days
chk("23 Nov 1865 to 8 Feb 1866 = 77 days", r==77, str(r))
print("   7 Dec 1865 - 23 Nov 1865 =",(wd(1865,12,7)-wd(1865,11,23)).days,"; 8 Feb 1866 - 7 Dec 1865 =",(wd(1866,2,8)-wd(1865,12,7)).days,"; 8 Feb - 6 Feb =",(wd(1866,2,8)-wd(1866,2,6)).days)
print("   9 May 1865 to 23 Nov 1865:",(wd(1865,11,23)-wd(1865,5,9)).days,"days")
# Phil. Mag. 1860: January issue (day not printed on the pages read) -> days from 1 Jan 1860 and from 31 Jan 1860 to 8 Feb 1866
a=(wd(1866,2,8)-wd(1860,1,1)).days; b=(wd(1866,2,8)-wd(1860,1,31)).days
print(f"   1 Jan 1860 -> 8 Feb 1866: {a} days = {a/365.25:.2f} years; 31 Jan 1860 -> 8 Feb 1866: {b} days = {b/365.25:.2f} years; Jan 1860 -> 23 Nov 1865: {(wd(1865,11,23)-wd(1860,1,15)).days} days from 15 Jan")
chk("Jan 1860 to Feb 1866 is 6 years and 1 month in calendar terms (6 years from Jan to Jan, plus 1 month)", 6.0< b/365.25 <6.1)
# Stokes: printed date and the date read: filled in below when source 3 is read
chk("Mon 9 Dec 1850 (Stokes memoir: [Read December 9, 1850.] read on the image, leaf 216)", wd(1850,12,9).strftime("%a")=="Mon")
print("   Dec 1850 -> 23 Nov 1865 (Bakerian received):",(wd(1865,11,23)-wd(1850,12,9)).days,"days;  9 Dec 1850 -> Jan 1860:",(wd(1860,1,15)-wd(1850,12,9)).days,"days from 15 Jan")
print("PASS" if ok else "FAIL")
