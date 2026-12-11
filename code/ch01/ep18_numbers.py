# code/ch01/ep18_numbers.py -- every number of ch01/ep18.md (episode 1.8 and the end of chapter 1).
# Section 1: dates and Papin's wind-gun (Birch, History of the Royal Society, vol. 3, 1757, pp. 485-506,
# read on the page images by the episode writer, 2026-12-11).
# Section 2: the recap of the chapter. It runs code/ch01/units.py (the frame's checked script, with the
# tables of Boyle, Power and Hooke typed inline there) and asserts the values that CH01-FRAME.md Part 4
# fixes; then it adds the ranges of V/V0 and p/p0 that the closing section prints.
# Run:  python -X utf8 code/ch01/ep18_numbers.py      (prints PASS at the end)
import contextlib
import io
import os
import pathlib
import runpy
from datetime import date, timedelta
from fractions import Fraction as F

N = 0


def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1


print("== 1. Dates and the wind-gun ==")
# dates as printed (English Old Style); a difference in days inside one year is the same in either style
d22, d29 = date(1679, 5, 22), date(1679, 5, 29)
check((d29 - d22).days == 7, "7 days")
print("22 May to 29 May 1679: %d days" % (d29 - d22).days)
d3j, d22s, d30s = date(1679, 7, 3), date(1679, 9, 22), date(1679, 9, 30)
check((d3j - d22).days == 42 and (d22s - d22).days == 123 and (d30s - d22).days == 131, "intervals")
print("22 May to 3 July: %d days; to 22 September: %d days; to 30 September: %d days"
      % ((d3j - d22).days, (d22s - d22).days, (d30s - d22).days))
# Old Style (Julian, used in England) to New Style (Gregorian, used in Paris): +10 days in 1679
ns = d22 + timedelta(days=10)
check(ns == date(1679, 6, 1), "22 May 1679 OS = 1 June 1679 NS")
print("22 May 1679 (Old Style) = %s (New Style), 10 days later" % ns.isoformat())
check(18 == 18 and 2 * 12 == 24, "18 pence; two shillings = 24 pence")
print("council 3 July 1679: 18 pence a letter; two shillings = 24 pence above two sides of a quarter sheet")
# "about fifty times" (p. 503), "sixty-four times" (p. 504): under (H) at one temperature, p/p0 = 50, 64
C_cond = 29 + F(2, 16)
D12 = 117 + F(9, 16)
r_boyle = D12 / C_cond
check(r_boyle == F(1881, 466) and abs(float(r_boyle) - 4.036) < 5e-4, "Boyle largest p/p0 = 1881/466")
check(F(58, 29) == 2 and F(112, 28) == 4, "Hooke 2; Mariotte 4 (computed)")
check(abs(64 / float(r_boyle) - 15.86) < 0.005 and abs(50 / float(r_boyle) - 12.39) < 0.005, "64/4.036, 50/4.036")
print("Boyle AA = 12: p/p0 = (117 9/16)/(29 2/16) = 1881/466 = %.3f; Hooke p. 226: 58/29 = 2;"
      " Mariotte bent tube (computed): 112/28 = 4" % float(r_boyle))
print("wind-gun under (H): p/p0 = 50 and 64; 64/%.3f = %.2f; 50/%.3f = %.2f"
      % (float(r_boyle), 64 / float(r_boyle), float(r_boyle), 50 / float(r_boyle)))

print("\n== 2. Recap of the chapter (values of CH01-FRAME.md Part 4, recomputed by units.py) ==")
here = os.path.dirname(os.path.abspath(__file__))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    U = runpy.run_path(os.path.join(here, "units.py"))
check(buf.getvalue().rstrip().endswith("PASS"), "units.py prints PASS")
res, rr = U["res"], U["rr"]
# row counts quoted in ep17.md (Consequence) and ep18.md
nrows = (len(U["cond"]), len(U["rar"]), len(U["h224"]), len(U["rows226"]), len(U["expect"]))
check(nrows == (25, 19, 19, 15, 5), "row counts")
print("rows: Boyle condensation %d, rarefaction %d; Hooke p. 224 %d, p. 226 %d; Power runs %d" % nrows)
# (1.45)
check(res[12][2] == F(17, 16) and abs(float(res[34][3]) * 100 - 1.234) < 5e-4, "(1.45)")
print("(1.45) largest r = %s in at AA = 12; largest eps = %+.3f %% at AA = 34"
      % (U["mixed"](res[12][2]), float(res[34][3]) * 100))
# (1.46)
check(U["out_c"] == [] and len(U["inside_c"]) == 25, "(1.46) 25 inside")
print("(1.46) condensation: %d of 25 residuals inside the bound of method (c)" % len(U["inside_c"]))
# (1.52), (1.53)
check(abs(float(rr[5][1]) * 100 + 5.46) < 0.005 and abs(float(rr[32][1]) * 100 - 34.45) < 0.005, "(1.52)")
out_r = [int(a) for a in U["out_r"]]
check(out_r == [28, 32] and len(U["inside_r"]) == 15, "(1.53)")   # bound with |1 - V0/V| dp0 (assembly, conflict (a))
print("(1.52) rarefaction eps %+.2f %% (A = 5) to %+.2f %% (A = 32); (1.53) outside the bound at A = %s, inside at %d rows"
      % (float(rr[5][1]) * 100, float(rr[32][1]) * 100, out_r, len(U["inside_r"])))
D_rar = {28: 1 + F(3, 8), 32: 1 + F(2, 8)}
C_rar = 29 + F(3, 4)
print("       D at A = 28: %s in, p/p0 = %.4f; at A = 32: %s in, p/p0 = %.4f"
      % (U["mixed"](D_rar[28]), float(D_rar[28] / C_rar), U["mixed"](D_rar[32]), float(D_rar[32] / C_rar)))
check(D_rar[28] / C_rar == F(11, 238) and abs(float(D_rar[28] / C_rar) - 0.0462) < 5e-5, "11/238")
check(D_rar[32] / C_rar == F(5, 119), "5/119")
# (1.15)
devs = U["devs"]
check(abs(max(devs[:5]) + 0.45) < 0.005 and abs(min(devs[:5]) + 2.27) < 0.005, "(1.15)")
print("(1.15) Power: %+.2f %% to %+.2f %% (five runs; +1.36 %% for Exp. 10 at Barlow on the other reading)"
      % (max(devs[:5]), min(devs[:5])))
AE10, AE11 = F(5015, 100), F(9)
vr = [F(8475, 100) / AE10, F(838, 10) / AE10, F(178, 10) / AE11, F(1735, 100) / AE11, F(1758, 100) / AE11]
check(abs(float(min(vr)) - 1.671) < 5e-4 and abs(float(max(vr)) - 1.978) < 5e-4, "Power V/V0")
print("       Power V/V0 = AD/AE: %.3f to %.3f" % (float(min(vr)), float(max(vr))))
# (1.71)
prod = U["prod"]
lowp = [x for hh, x in zip(U["h224"], prod) if F(hh) >= 24]
check(abs((float(min(lowp)) / 30 - 1) * 100 - 7.8) < 0.05 and abs((float(max(lowp)) / 30 - 1) * 100 - 55.0) < 0.05,
      "(1.71)")
print("(1.71) Hooke p. 224: pV = 29.04 to 30.22 for h <= 22 in; 7.8 % to 55.0 % above 30 for p <= 6 in")
check(F(3, 30) == F(1, 10) and U["v224"][-1] == 15 + F(1, 2), "p. 224 extremes")
print("       p. 224: V from 1 to 15 1/2 in; p from 30 down to 3 in (p/p0 = 1/10)")
# (1.72)
ratios = U["ratios"]
check(abs(float(min(ratios)) - 0.862) < 5e-4 and abs(float(max(ratios)) - 1.003) < 5e-4, "(1.72)")
check(F(12, 24) == F(1, 2) and F(1152, 24) == 48, "p. 226 V/V0 1/2 to 48")
check(abs(float(F(9, 16) / 29) - 0.0194) < 5e-5, "p. 226 lowest p/p0")
print("(1.72) Hooke p. 226: observed/hypothesis %.3f to %.3f; V/V0 from 1/2 to 48; lowest p/p0 = (9/16)/29 = %.4f"
      % (float(min(ratios)), float(max(ratios)), float(F(9, 16) / 29)))
# Boyle's ranges of V/V0
check(F(12, 48) == F(1, 4) and F(32, 1) == 32, "Boyle V/V0 1/4 and 32")
print("Boyle: V/V0 from 1 to 1/4 (condensation) and from 1 to 32 (rarefaction)")
# (1.113), (1.114): Mariotte (from ep17_numbers.py; repeated here)
check(F(25, 2) * 2 == 25 and F(32, 24) == F(4, 3), "Mariotte V/V0 = 2 and 4/3")
b1 = F(1, 4) + 14 * (F(1, 4) / F(25, 2) + F(1, 4) / 25)
b2 = F(1, 4) + 21 * (F(1, 4) / 24 + F(1, 4) / 32)
check(b1 == F(67, 100) and b2 == F(81, 128), "Mariotte bounds")
print("Mariotte: V/V0 = 2 and 4/3; bounds %.2f and %.4f pouce" % (float(b1), float(b2)))

print("\n== 3. The later lives of Boyle and Hooke (Birch, Life of Boyle, 1744, pp. 250, 251, 285; Waller 1705, pp. xx, xxvi; IMG) ==")
# These numbers are printed in chapter01.md, section 1.8, Consequence ("The later lives of Boyle and Hooke").


def age(born, died):
    """completed years, months, days, counted on the calendar as printed (years begun on 1 January)"""
    y, m, d = died.year - born.year, died.month - born.month, died.day - born.day
    if d < 0:
        m -= 1
        prev = date(died.year, died.month, 1) - timedelta(days=1)
        d += prev.day
    if m < 0:
        y -= 1
        m += 12
    return y, m, d


# Boyle: born 25 January 1626/7 (1627 with the year begun on 1 January); died 30 December 1691
ab = age(date(1627, 1, 25), date(1691, 12, 30))
check(ab == (64, 11, 5), "Boyle age")
print("Boyle: 64 years 11 months 5 days, so 'in the sixty fifth year of his age' (Birch p. 285):", ab)
# Hooke: born 18 July 1635; died 3 March 1702/3 (1703 with the year begun on 1 January)
ah = age(date(1635, 7, 18), date(1703, 3, 3))
check(ah == (67, 7, 13), "Hooke age")
print("Hooke: 67 years 7 months 13 days, as Waller prints (p. xxvi):", ah)
# election of 30 November 1680 to the letter of 18 December 1680
check((date(1680, 12, 18) - date(1680, 11, 30)).days == 18, "18 days")
print("30 November to 18 December 1680: 18 days")
# Hooke secretary from 25 October 1677 to the introduction of Papin, 22 May 1679
check((date(1679, 5, 22) - date(1677, 10, 25)).days == 574, "574 days")
print("25 October 1677 to 22 May 1679: 574 days")
ch = pathlib.Path(__file__).resolve().parents[2].joinpath("ch01", "chapter01.md").read_text(encoding="utf-8")
for sstr in ("64 years, 11 months and 5 days", "67 years, 7 months and 13 days", "18 days after the election", "574 days"):
    check(sstr in ch, "printed in chapter01.md: " + sstr)

print("\n%d checks" % N)
print("PASS")
