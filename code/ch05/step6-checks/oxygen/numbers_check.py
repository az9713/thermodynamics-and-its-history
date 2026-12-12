# Number checks for the oxygen report. Run: python -X utf8 -I numbers_check.py
from fractions import Fraction as F
# --- Paris units: ratios used only where the page printing the numbers fixes them
# Bayen 1775 p.156: "une once" in; "sept gros dix-huit grains" out; "cinquante-quatre grains" loss.
out_gr = 7*72 + 18            # assumes 1 gros = 72 grains (NOT printed on p.156)
print("Bayen 1775 p.156: out =", out_gr, "gr; once implied =", out_gr + 54, "gr =", F(out_gr+54, 72), "gros")
# Lavoisier 1775 p.432: same 'une once' -> '7 gros 18 grains'; 78 pouces cubiques; 'un peu moins de deux tiers de grain'
loss = 54
per = F(loss, 78)
print("Lavoisier: loss/78 pouces =", per, "=", float(per), " vs 2/3 =", float(F(2,3)), " ratio", float(per/F(2,3)))
# Bayen 1774 (Rozier III, p.284) exp. II
calx = 2*72+63; merc = 2*72+44
print("Bayen 1774: calx", calx, "mercury", merc, "loss", calx-merc, "minus carbon loss 4 =", calx-merc-4)
water = (13*8+6)*72
print("Bayen 1774: 15 gr vs water displaced", water, "gr (if 1 once = 8 gros, 1 gros = 72 gr): 1 /", float(F(water,15)))
# Priestley vol.2 (2nd ed. 1776) p.45: 4 1/2 -> 3 1/2
print("Priestley p.45: diminution", F(1)/F(9,2), "= 2/9 ?", F(1)/F(9,2) == F(2,9))
# p.47-48: 5 measures nitrous air to 2 measures of the air; common air takes about 1/2 of its bulk
per_measure = F(5,2); common = F(1,2)
print("Priestley p.48: nitrous air per measure of new air", per_measure, "vs common", common, "ratio", per_measure/common)
# Priestley vol.2 section V weighing (Troy: 20 dwt = 1 oz, 24 gr = 1 dwt; ratio fixed by his own printed 7 dwt 6 gr)
start = 2*20+4; resid = 1*20+16
res_gr = resid*24 + 18; start_gr = start*24
print("Priestley weighing 1: loss", start_gr-res_gr, "gr =", (start_gr-res_gr)//24, "dwt", (start_gr-res_gr)%24, "gr (printed 7 dwt 6 gr)")
print("  per ounce-measure (20):", F(start_gr-res_gr,20), float(F(start_gr-res_gr,20)), "gr; bladder 55 ounce-measures = 1 dwt 9 gr =", 24+9, "gr ->", float(F(33,55)), "gr per ounce-measure; ratio", float(F(start_gr-res_gr,20)/F(33,55)))
print("  second: 22 ounce-measures vs 19 gr ->", float(F(19,22)), "gr per ounce-measure; ratio to bladder", float(F(19,22)/F(33,55)))
# mouse times
print("mouse: 1/2 h vs 1/4 h =", F(1,2)/F(1,4), "; 3/4 h vs 1/4 h =", F(3,4)/F(1,4))
# Dates
import datetime as d
print("Priestley 1 Aug 1774 -> Lavoisier Easter reading 26 Apr 1775:", (d.date(1775,4,26)-d.date(1774,8,1)).days, "days")
print("Scheele letter 30 Sep 1774 -> Bergman Vorbericht 13 Jul 1777:", (d.date(1777,7,13)-d.date(1774,9,30)).days, "days")
print("Priestley Mar 1 1775 (nitrous test) -> PT letter 15 Mar 1775:", (d.date(1775,3,15)-d.date(1775,3,1)).days, "days; read 25 May 1775:", (d.date(1775,5,25)-d.date(1775,3,15)).days, "days after")
