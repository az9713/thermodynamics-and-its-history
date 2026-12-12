"""Date arithmetic for the 1769 and 1782 patents, the Act of 1775 and the cases. Run: python -X utf8 -I dates_check.py"""
from datetime import date
import sys
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" | " + info if info else "")); fails += (not ok)
def plus4(d):  # four calendar months
    m = d.month + 4; return date(d.year + (m - 1)//12, (m - 1) % 12 + 1, d.day)
g69, s69, e69 = date(1769,1,5), date(1769,4,25), date(1769,4,29)
check("1769: signed 25 Apr and enrolled 29 Apr are within 4 months of 5 Jan (limit 5 May)", e69 <= plus4(g69), f"limit {plus4(g69)}")
g82, s82, e82 = date(1782,3,12), date(1782,7,3), date(1782,7,4)
check("1782: acknowledged 3 Jul, enrolled 4 Jul, within 4 months of 12 Mar (limit 12 Jul)", e82 <= plus4(g82), f"limit {plus4(g82)}")
check("1782: enrolment is one day after signing (3 Jul to 4 Jul)", (e82 - s82).days == 1)
check("1769 term 14 years from 5 Jan 1769 ends 5 Jan 1783", date(1783,1,5).year - g69.year == 14)
check("Act 25 years from May 1775 ends 1800 (Farey: expired 1800)", 1775 + 25 == 1800)
check("16 May 1795 was a Saturday (Blackstone: 'Saturday, May 16th')", date(1795,5,16).weekday() == 5)
check("16 Dec 1796 weekday (Friday=4)", date(1796,12,16).weekday() == 4, str(date(1796,12,16).strftime('%A')))
check("22 Jun 1793 weekday (Saturday=5)", date(1793,6,22).weekday() == 5, str(date(1793,6,22).strftime('%A')))
check("Watt letter 8 May 1775: Bill in Parliament since 22 Feb = 75 days", (date(1775,5,8) - date(1775,2,22)).days == 75, str((date(1775,5,8)-date(1775,2,22)).days))
check("Hornblower patent 13 Jul 1781 to Watt 12 Mar 1782 patent is 242 days", (date(1782,3,12)-date(1781,7,13)).days == 242, str((date(1782,3,12)-date(1781,7,13)).days))
check("25 Jan 1799 was a Friday (8 TR 95: Friday, Jan. 25th, Hilary Term 39 Geo. III)", date(1799,1,25).weekday() == 4, date(1799,1,25).strftime("%A"))
sys.exit(1 if fails else 0)
