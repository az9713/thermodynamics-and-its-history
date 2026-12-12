"""Gay-Lussac 1812, Extrait d'un Memoire sur la capacite des gaz pour le calorique, Annales de chimie t.81, pp. 98-108
(PDF Commons 'Annales de chimie, Tome 81, 1812.pdf', index = printed page + 3). Data copied from page images:
pp. 102-103 (mixing experiments) and p. 105 (oxygen from lead and tin).
Mixing rule (agent's, not printed): equal volumes of gas 1 at T1 and gas 2 at T2 (degrees from ambient) mix to Tm with
c1*T1 + c2*T2 = (c1 + c2)*Tm, c = capacity per equal volume (the paper's 'meme volume'). The printed zero for
T1 + T2 = 0 gives c1 = c2.  Signs of Tm not printed for three rows: both signs are computed."""
from fractions import Fraction as F
import datetime


def ratio(T1, T2, Tm):
    """c1/c2 from c1*(T1-Tm) = c2*(Tm-T2)"""
    return (Tm - T2) / (T1 - Tm)


print("pair | T1 | T2 | Tm printed | c1/c2 (Tm as +) | c1/c2 (Tm as -) | note")
rows = [
    ("air at -21 and +21 (p.102)", F(-21), F(21), F(0), "printed: 'ne variait pas sensiblement'"),
    ("hydrogen(-22) / air(+22) (p.102), mean of 12 expts", F(-22), F(22), F(0), "printed '= 0'"),
    ("CO2(-24) / air(+25.5) (p.102), mean of 4", F(-24), F("25.5"), F("0.4"), "Tm sign not printed"),
    ("hydrogen(+23) / CO2(-23) (p.103), mean of 4", F(23), F(-23), F("0.2"), "Tm printed '+ 0,2'"),
    ("air(+22) / oxygen(-21) (p.103), mean of 4", F(22), F(-21), F("0.8"), "Tm sign not printed"),
    ("air(-21) / nitrogen(+21) (p.103), mean of 4", F(-21), F(21), F("0.4"), "Tm sign not printed"),
]
for name, T1, T2, Tm, note in rows:
    rp = ratio(T1, T2, Tm)
    rm = ratio(T1, T2, -Tm)
    print(f"{name} | {float(T1)} | {float(T2)} | {float(Tm)} | {float(rp):.4f} | {float(rm):.4f} | {note}")
print("The author's statement (p.103): the gases have 'sous le même volume, et des pressions semblables, la même capacité pour le calorique'.")
print("Departures of the capacity ratio from 1, in the extreme case, are at most: ", end="")
dev = []
for name, T1, T2, Tm, note in rows[2:]:
    dev += [abs(float(ratio(T1, T2, Tm)) - 1), abs(float(ratio(T1, T2, -Tm)) - 1)]
print(f"{max(dev)*100:.1f} per cent (when the sign of Tm is the unfavourable one); with the favourable sign {min(dev)*100:.1f} per cent")

print()
print("Oxygen capacity 'minimum' from a metal and its oxide (p.105), capacity of oxide taken as the mean of its components weighted by weight:")
print("  c_oxide = (1-x) c_metal + x c_O   ->  x = (c_oxide - c_metal)/(c_O - c_metal), x = weight fraction of oxygen in the oxide (NOT printed)")
for name, cm, co, cO in [("lead / yellow oxide", F("0.042"), F("0.068"), F("0.4241")), ("tin / its oxide", F("0.069"), F("0.100"), F("0.21"))]:
    x = (co - cm) / (cO - cm)
    print(f"  {name}: c_metal {cm}, c_oxide {co}, printed c_oxygen {cO}: implied oxygen fraction x = {float(x):.4f}")
print("  The paper prints no composition of either oxide; the implied fractions are the agent's check, not data.")
print("  Printed oxygen capacities: 0,4241 (lead), 0,21 (tin); 0,64 is the value that the paper credits to Laplace and Lavoisier (p.104, IMG).")

print()
for lab, d in [("read at the Institut", (1812, 1, 20)), ("date of the first cahier on the title leaf", (1812, 1, 31))]:
    dd = datetime.date(*d)
    print(lab, dd.isoformat(), dd.strftime("%A"))
assert datetime.date(1812, 1, 20).weekday() == 0
print("leaf rule: PDF index = printed page + 3 (p.98 = index 101); paper pp. 98-108 = index 101-111")
print("PASS")
