# Weekdays of the dates that the Account and its sources print.
import datetime as d
for label,(y,m,dd) in [("Account read (Trans. head, p. 541)",(1849,1,2)),("Appendix read (p. 564)",(1849,4,30)),("Joule letter to Thomson (BRIEF)",(1848,12,9)),
                       ("Monday after 2 Jan. 1849",(1849,1,1)),("Monday 8 Jan. 1849",(1849,1,8)),("Proc. RSE 1849-50 sittings (chapter 17)",(1850,1,7)),("Proc. RSE 1849-50 sittings (chapter 17)",(1850,2,4)),
                       ("Clausius, Pogg. Ann. 79 (Feb. 1850)",(1850,2,1))]:
    print("%-45s %s  %s"%(label,d.date(y,m,dd).isoformat(),d.date(y,m,dd).strftime("%A")))
assert d.date(1849,1,2).weekday()==1 and d.date(1849,4,30).weekday()==0
print("PASS: 2 Jan. 1849 is a Tuesday; 30 Apr. 1849 is a Monday")
