"""Recompute the duty and horse-rating figures of ch04-power.md. Exact fractions.
Every input is a number printed in the cited source, except where marked ASSUMED.
Run: python -X utf8 -I duty.py
"""
from fractions import Fraction as F

ok = True
def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# 1. Watt 1778 proposal (Farey 1827 p. 336-337): 500,000 cu ft of water per 112 lb of coal.
# ASSUMED (agent, not printed in this item): water 62.5 lb per cu ft; bushel 84 lb (Farey's own bushel footnote).
w = F(125, 2)  # 62.5
duty_watt = F(500000) * w * F(84, 112)
check("Watt 1778 proposal = Farey's 23.44 million per bushel", abs(float(duty_watt) / 1e6 - 23.44) < 0.005,
      "%.3f million" % (float(duty_watt) / 1e6))

# 2. Smeaton trial 1778, Birmingham canal engine (Farey): 232,937 lb ft/min printed; 65 lb Wednesbury coal in an hour.
work = F(232937)                     # lb ft per minute (printed)
hp = work / 33000
d = work * 60 / 65 * 84
check("Smeaton 1778 trial: about 7 hp", abs(float(hp) - 7) < 0.1, "%.3f hp" % float(hp))
check("Smeaton 1778 trial: about 18 million per bushel of 84 lb", abs(float(d) / 1e6 - 18) < 0.2, "%.2f million" % (float(d) / 1e6))

# 3. Smeaton Hull engine 1779 (Farey): "nearly 10 hp", 90 lb of coal an hour, printed 18.5 million.
d = F(10) * 33000 * 60 / 90 * 84
check("Smeaton 1779 Hull: 10 hp, 90 lb/h gives about 18.5 million", abs(float(d) / 1e6 - 18.5) < 0.1, "%.2f million (10 hp is 'nearly', so an upper bound)" % (float(d) / 1e6))

# 4. Hawkesbury 1778 (Farey): 406,000 cu ft per cwt (112 lb), printed "about 19 million per bushel".
d = F(406000) * w * F(84, 112)
check("Hawkesbury 1778: about 19 million", abs(float(d) / 1e6 - 19) < 0.1, "%.2f million" % (float(d) / 1e6))

# 5. Walker Colliery Newcomen engine 1782 (Farey): 36 cwt in 12 h = 4 bushels an hour.
check("Walker 1782: 36 cwt in 12 h = 4 bushels/h of 84 lb", F(36 * 112, 12) / 84 == 4)

# 6. Smeaton Long Benton 40-hp (Farey p. 181-182): 7.56 bushels = 635 lb per hour; 15.87 lb per hp-hour; 10.5 million.
check("Long Benton: 7.56 bushels of 84 lb = 635 lb", abs(float(F(756, 100) * 84) - 635) < 0.1)
check("Long Benton: 635 lb / 40 hp = 15.87 lb per hp-hour", abs(float(F(635, 40)) - 15.875) < 0.01)
d = F(40) * 33000 * 60 / F(756, 100)
check("Long Benton: 10.5 million per bushel", abs(float(d) / 1e6 - 10.5) < 0.1, "%.2f million" % (float(d) / 1e6))

# 7. Smeaton Chacewater estimate 1775 (Reports 1812 vol. 2, p. 77): 11 chaldrons in 24 h = 16.5 bushels/h;
#    new engine 9.5 bushels/h; ratio "nearly 7 to 4".  A chaldron of 36 bushels is Farey's footnote, not Smeaton's.
check("Chacewater 1775: 11 chaldrons of 36 bushels in 24 h = 16.5 bushels/h", F(11 * 36, 24) == F(33, 2))
r = F(33, 2) / F(19, 2)
check("Chacewater 1775: 16.5 : 9.5 = 1.737, 'nearly 7 to 4' (1.75)", abs(float(r) - 1.75) < 0.02, "%.3f" % float(r))

# 8. Watt to Boulton 1787 (Muirhead vol. 2, letter 289): 8/10 bushel = "about 66 pounds" an hour.
check("Whitbread 1787: 66 lb / 0.8 bushel = 82.5 lb per bushel", F(66) / F(8, 10) == F(165, 2))

# 9. Watt to Boulton 1784 (Muirhead letter 264): horse-mill horse "near 200 lbs" at 1.5 miles an hour; 5,280 ft per mile ASSUMED.
x = F(200) * F(3, 2) * 5280 / 60
check("Mill horse 1784: 200 lb x 1.5 mi/h = 26,400 ft lb/min (= 0.8 of 33,000)", x == 26400 and x / 33000 == F(4, 5))

# 10. Henwood 1830 (Phil. Mag. N.S. vol. 7): Watt's 23.44 million "= 84 pounds" a bushel; same constant as item 1.
check("Henwood 1830 repeats 23.44 million with the 84 lb bushel", abs(float(duty_watt) / 1e6 - 23.44) < 0.005)

# 11. Desaguliers 1744 vol. 2 p. 536: a horse raises a hogshead 50 ft in a minute; a man 10 ft: ratio 5.
check("Desaguliers: 50 ft / 10 ft = 5 (horse = 5 men)", F(50, 10) == 5)

print("ALL PASS" if ok else "SOME FAIL")
