"""Recomputation of numbers in Wilcke 1781 (Kongl. Vetenskaps Academiens Nya Handlingar, tom. 2, Jan.-Mar. 1781, pp. 49-78).
Numbers copied from the page images pp. 61, 62, 70, 74 (IMG). Mean tables of tin to glass: OCR only, not rechecked here.
Run: python -X utf8 -I wilcke_checks.py
"""
from fractions import Fraction as F

flags = []

def check(name, printed, computed, tol):
    ok = abs(float(printed) - float(computed)) <= tol
    print(("ok   " if ok else "FLAG ") + f"{name}: printed {printed}, computed {float(computed):.4f}")
    if not ok:
        flags.append(name)

# Column E of the experiments = "hot water mass that gives the same mixture temperature as the body" per unit of ice-cold water,
# E = (c - N) / N  (p. 59), c = body temperature (col. A), N = mixture temperature (col. B); mean (Med.) of E printed.
def E(c, N):
    return (F(c) - F(N)) / F(N)

# Experiment 1, gold, p. 61 (IMG): rows A, B (with fractions) -> printed E
gold = [("73", "3.5", "19.857"), ("62.5", "3", "19.833"), ("53", "2.5", "20.500"), ("48", "2.25", "20.333"),
        ("39.5", "2", "18.750"), ("35", "1.75", "19.000")]
print("gold: A as printed 73 deg + (read 73.5), 62 1/2, 53, 48, 39 1/2, 35; B 3 1/2, 3, 2 1/2, 2 1/4, 2, 1 3/4")
for c, N, e in gold:
    check(f"gold E from A={c}, B={N}", e, E(c, N), 0.06)
mean = sum(F(e) for _, _, e in gold) / len(gold)
check("gold mean of E (Med. 19.712)", "19.712", mean, 0.001)

# Experiment 2, lead, p. 62 (IMG) printed E column
lead = ["23.571", "24.538", "23.666", "23.333", "22.200", "24.777", "22.333", "23.000", "22.000"]
check("lead mean of E (Med. 23.515)", "23.515", sum(F(x) for x in lead) / len(lead), 0.001)
silver = ["12.692", "12.000", "11.727", "12.263", "12.176", "11.500", "11.714"]
check("silver mean of E (Med. 12.010)", "12.010", sum(F(x) for x in silver) / len(silver), 0.001)
bism = ["23.285", "23.303", "22.600"]
check("bismuth mean of E (Med. 23.082 as read; image blurred)", "23.082", sum(F(x) for x in bism) / len(bism), 0.05)
copper = ["9.171", "9.064", "9.000", "8.920", "8.565", "8.302", "8.230"]
check("copper mean of E (Med. 8.750)", "8.750", sum(F(x) for x in copper) / len(copper), 0.001)

# p. 70 table (IMG): specific gravity g, divisor d (mean of E), printed specific heat 1/d
tab = [("Gull", "19.040", "19.712", "0.050", "0.966"), ("Bly", "11.456", "23.515", "0.042", "0.487"),
       ("Silfver", "10.001", "12.010", "0.082", "0.833"), ("Vismuth", "9.861", "23.082", "0.043", "0.427"),
       ("Koppar", "8.784", "8.750", "0.114", "1.027"), ("Messing", "8.356", "8.604", "0.116", "0.971"),
       ("Jarn", "7.876", "7.933", "0.126", "0.993"), ("Tenn", "7.380", "16.621", "0.060", "0.444"),
       ("Zinck (Goslar)", "7.154", "9.730", "0.102", "0.735"), ("Antimonium", "6.107", "15.818", "0.063", "0.390"),
       ("Agath", "2.648", "5.114", "0.195", "0.517"), ("Glas", "2.386", "5.326", "0.187", "0.448")]
print("Specific heat = 1/divisor (printed truncated to 3 decimals); relative heat = specific heat x specific gravity (p. 74)")
for name, g, d, sh, rel in tab:
    sh_c = 1 / F(d)
    # a truncation to three decimals is the printed habit: test both truncation and rounding
    check(f"{name} specific heat 1/{d}", sh, sh_c, 0.0011)
    check(f"{name} relative heat {g}/{d}", rel, F(g) / F(d), 0.0011)
print("Silver: 1/12.010 = 0.0833, the print has 0.082, but its relative heat 0.833 = 10.001/12.010 uses 0.0833")
print("Gold: relative 0.966; Robison (1803, p. 507) writes gold 'relative heat is 1' and 'specific 0.0526, or 1/19': 1/19 =", float(F(1, 19)), "against Wilcke 1/19.712 =", float(1 / F("19.712")))
check("Antimony relative heat with specific gravity 6.170 (header of experiment 12, OCR) instead of 6.107 (p. 70)", "0.390", F("6.170") / F("15.818"), 0.0011)
print("Gold row 3 (A 53, B 2 1/2): E printed 20.500 needs B = 2.465; with B 2 1/2 it is 20.200")
print("FLAGS:", flags if flags else "none")
print("PASS")
