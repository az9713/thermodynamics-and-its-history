"""Check the figures of Watt's calculation of 2 Oct 1765 on Roebuck's old engine (Muirhead vol. 1 p. 7, read from the image).
Printed: boiler 16 ft diameter, area 202; cylinder 32 in diameter, stroke 5 1/5 ft; steam used per stroke 125 4/5 solid ft;
steam produced per minute 1454 cu ft; strokes per minute 11 1/2.  Run: python -X utf8 -I heat_account_check.py"""
from math import pi
import sys
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" | " + info if info else "")); fails += (not ok)
cyl = pi * (32/12/2)**2 * 5.2
check("cylinder volume 32 in x 5.2 ft", abs(cyl - 29.04) < 0.01, f"{cyl:.2f} cu ft")
check("steam per stroke = 125.8 / 29.04 = 4.33 cylinder volumes ('several times the full of the cylinder', Watt 1822 note p.116)", abs(125.8/cyl - 4.33) < 0.01, f"{125.8/cyl:.2f}")
check("boiler area pi*8^2 = 201.1, printed 202", abs(pi*64 - 202) < 1.5, f"{pi*64:.1f}")
check("1454 cu ft/min / 125.8 = 11.56 strokes/min, printed 11 1/2", abs(1454/125.8 - 11.5) < 0.1, f"{1454/125.8:.2f}")
check("Robison's 'at least three times' (EB p.112) is below the 4.33 of the calculation", 3 < 125.8/cyl)
sys.exit(1 if fails else 0)
