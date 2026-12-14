"""Episode 18.8: the letters and notes of 1855 and 1856, and the dispute of 1852 to 1854.

Run: python -X utf8 code/ch18/ep188_letters.py (from the book root). The last line is PASS.

Sections
A  dates, weekdays and day counts of the letters and notes
B  the relation between Carnot's function C, Thomson's mu and the divisor T
"""
from datetime import date

import sympy as sp

N = 0


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAILED: " + label


def day(label, d, name):
    chk(label + " " + d.isoformat() + " is " + name, d.strftime("%A") == name)


def days(label, d1, d2, n):
    chk(label + ": " + str((d2 - d1).days) + " days, expected " + str(n), (d2 - d1).days == n)


# ---------------------------------------------------------------- A dates
t_helm = date(1855, 7, 24)    # Thomson to Helmholtz, Creuznach
h_wife = date(1855, 8, 6)     # Helmholtz to his wife
ba = date(1855, 9, 12)        # British Association, Glasgow
c_let = date(1856, 3, 20)     # Clausius to the editors, Zurich
t_ans = date(1856, 5, 12)     # Thomson, Oakfield
j_not = date(1856, 10, 20)    # Joule, Oakfield
c_rep = date(1856, 11, 16)    # Clausius, Zurich
c_1865 = date(1865, 4, 24)    # Clausius reads in Zurich (episode 18.10)
c_1862 = date(1862, 1, 27)    # Clausius reads in Zurich (episode 18.9)
part2 = date(1854, 6, 15)     # Joule and Thomson, Part II, read
v21 = date(1854, 5, 1)        # Thomson, Part V (vol. 21), read
t1851 = date(1851, 4, 17)     # date that Thomson gives for his Trans. RSE paper
joule_letter = date(1848, 12, 9)   # Joule to Thomson, as quoted by Thomson
close_1853 = date(1853, 12, 29)    # "Geschlossen am 29. December 1853" (OCR order)

day("A", t_helm, "Tuesday")
day("A", h_wife, "Monday")
day("A", ba, "Wednesday")
day("A", c_let, "Thursday")
day("A", t_ans, "Monday")
day("A", j_not, "Monday")
day("A", c_rep, "Sunday")
day("A", c_1865, "Monday")
day("A", c_1862, "Monday")
day("A", part2, "Thursday")
day("A", v21, "Monday")
day("A", joule_letter, "Saturday")
day("A", close_1853, "Thursday")

days("A Creuznach letter to Helmholtz's letter home", t_helm, h_wife, 13)
days("A Creuznach letter to the Glasgow meeting", t_helm, ba, 50)
days("A Clausius to Thomson", c_let, t_ans, 53)
days("A Thomson to Joule's note", t_ans, j_not, 161)
days("A Joule's note to Clausius's reply", j_not, c_rep, 27)
days("A Clausius's reply to 24 April 1865", c_rep, c_1865, 3081)
days("A Part II read to Clausius's letter", part2, c_let, 644)

# the sentence of Trans. RSE 21 p. 124 against Thomson's "two years later"
d_1851_1854 = (v21 - t1851).days
chk("A 17 Apr 1851 to 1 May 1854 is 1110 days", d_1851_1854 == 1110)
chk("A that is 3 years and 14 days, not 2 years",
    date(1854, 4, 17).year - t1851.year == 3 and (v21 - date(1854, 4, 17)).days == 14)
days("A Clausius's reply to 27 January 1862", c_rep, c_1862, (c_1862 - c_rep).days)
chk("A 1856-11-16 to 1862-01-27 is 1898 days", (c_1862 - c_rep).days == 1898)

# ---------------------------------------------------------------- B C, mu, T
t, a, J = sp.symbols("t a J", positive=True)
A = 1 / J                          # heat equivalent of the unit of work (units rule of the chapter)
mu = J / (a + t)                   # Joule 1848, as Thomson quotes it: mu inversely as (a + t)
C = 1 / mu                         # Clausius's letter: Carnot's function C is Thomson's 1/mu
chk("B C = A (a + t)", sp.simplify(C - A * (a + t)) == 0)
chk("B mu (a + t) is constant in t", sp.simplify(sp.diff(mu * (a + t), t)) == 0)
T = a + t
chk("B (dT/dt)/T = A/C for T = a + t", sp.simplify(sp.diff(T, t) / T - A / C) == 0)
K = sp.symbols("K", positive=True)
chk("B (dT/dt)/T = A/C for T = K (a + t)", sp.simplify(sp.diff(K * T, t) / (K * T) - A / C) == 0)
chk("B C / A is the absolute temperature T", sp.simplify(C / A - T) == 0)

# Mayer's hypothesis (Q_v = A p) and Joule's conjecture (C = A (a + t)) for a gas with p = c (a + t) / v
v, c = sp.symbols("v c", positive=True)
p = c * (a + t) / v
# conjecture -> hypothesis: (dT/dt)/T = A/C = 1/(a + t) gives T = K (a + t); Q_v = A T (dp/dt)/(dT/dt)
Tk = K * (a + t)
Qv = A * Tk * sp.diff(p, t) / sp.diff(Tk, t)
chk("B conjecture gives Q_v = A p", sp.simplify(Qv - A * p) == 0)
chk("B T = K (a + t) solves (dT/dt)/T = 1/(a + t)",
    sp.simplify(sp.diff(Tk, t) / Tk - 1 / (a + t)) == 0)
# hypothesis -> conjecture: Q_v = A p with (13): Q_v dT/dt = A T dp/dt, so (dT/dt)/T = (dp/dt)/p = 1/(a + t)
chk("B hypothesis gives (dp/dt)/p = 1/(a + t)", sp.simplify(sp.diff(p, t) / p - 1 / (a + t)) == 0)
chk("B so A/C = 1/(a + t), C = A (a + t)", sp.simplify(A / (A * (a + t)) - 1 / (a + t)) == 0)
# the numbers of section 3
alpha = sp.Rational(3665, 1000000)
chk("B a = 1/.003665 = 272.851", round(float(1 / alpha), 3) == 272.851)
chk("B 273.7 - 272.851 = 0.849", round(273.7 - 272.851, 3) == 0.849)

print("checks:", N)
print("PASS")
