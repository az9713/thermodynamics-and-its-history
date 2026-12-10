"""Episode 17.8: every number that ch17/ep178.md prints.

Inputs: Clausius 1851, Annalen Bd. 82, p. 263-273 (t1 = 152,2 and 180,3;
t2 = 100; 5 and 10 atm); Clausius 1850 (23.), (23b.), (24.), (26a.), (33.);
Thomson art. XV, par. 60. As the page maps of EVIDENCE.md REPORT 5.1, 5.2 give them.
Run: python code/ch17/ep178_numbers.py   -> prints the numbers and PASS.
"""
import datetime as dt
import math
from scipy.integrate import quad, solve_ivp

checks = []


def check(name, value, target, tol):
    good = abs(value - target) <= tol
    checks.append(good)
    print("  %-62s %10.4f  target %10.4f  %s" % (name, value, target, "ok" if good else "FAIL"))
    return value


def show(name, value):
    print("  %-62s %10.4f" % (name, value))
    return value


a = 273.0
m26, n26, k26 = 31.549, 1.0486, 0.007138      # (26a.), p. 514
atm = 10333.0                                   # kg per m^2, p. 522
sigma = 0.001                                   # m^3 per kg [assumption]


def r24(t):
    return 606.5 - 0.695 * t - 0.00002 * t ** 2 - 0.0000003 * t ** 3


def c23b(t):
    return 1 + 0.00004 * t + 0.0000009 * t ** 2


def lam23(t):
    return 606.5 + 0.305 * t


def h33(t):
    return 0.305 - r24(t) / (a + t)


def Aps(t):                                     # A p (s - sigma) from (26.)
    return (m26 - n26 * math.exp(k26 * t)) * (a + t) / a


print("1. Dates")
check("days from 21 Apr 1851 to 10 May 1851", (dt.date(1851, 5, 10) - dt.date(1851, 4, 21)).days, 19, 0)
check("days from 17 Feb 1851 to 10 May 1851", (dt.date(1851, 5, 10) - dt.date(1851, 2, 17)).days, 82, 0)
check("days from 15 Oct 1850 to 17 Feb 1851", (dt.date(1851, 2, 17) - dt.date(1850, 10, 15)).days, 125, 0)

print("2. Clausius 1851, the three cases (t2 = 100)")
cases = [(152.2, 5, 52.1, 19.5, -15.9), (180.3, 10, 74.9, 17.0, -24.5)]
QI, QII, QIII = [], [], []
for t1, n_atm, pI, pII, pIII in cases:
    q1, _ = quad(h33, 100.0, t1)
    q1 = -q1                                    # int_{t1}^{t2} h dt with t2 < t1
    QI.append(check("Q_I, t1 = %.1f (printed %.1f)" % (t1, pI), q1, pI, 0.21))
    show("   difference printed - computed", pI - q1)
    aps = check("A p1 (s1 - sigma) from (26.), t1 = %.1f" % t1, Aps(t1), {152.2: 44.298, 180.3: 46.079}[t1], 0.001)
    q2 = -0.305 * (t1 - 100) + aps * (1 - 1.0 / n_atm)
    QII.append(check("Q_II, p2/p1 = 1/%d (printed %.1f)" % (n_atm, pII), q2, pII, 0.05))
    q3 = -0.305 * (t1 - 100)
    QIII.append(check("Q_III (printed %.1f)" % pIII, q3, pIII, 0.05))

print("3. The dropped term A sigma (p1 - p2), sigma = 0,001 m^3, 1/A = 421")
for t1, n_atm, *_ in cases:
    term = sigma * (n_atm - 1) * atm / 421.0
    show("A sigma (p1 - p2), %d atm" % n_atm, term)
    show("excess of heat content 0,305 (t1-100) + A sigma (p1-p2)", 0.305 * (t1 - 100) + term)
    show("same with 1/A = 423.55", 0.305 * (t1 - 100) + sigma * (n_atm - 1) * atm / 423.55)

print("4. Thomson par. 60: ,305 (t - 100) per pound, t = t1")
for t1, *_ in cases:
    check("0,305 (t1 - 100), t1 = %.1f" % t1, 0.305 * (t1 - 100), {152.2: 15.921, 180.3: 24.4915}[t1], 0.001)

print("5. Exit temperature if the vapour is a perfect gas, H_v = const + c_p t, sigma neglected")
for t1, n_atm, *_ in cases:
    check("t at exit = 100 + 0,305 (t1-100)/0,305, t1 = %.1f" % t1,
          100 + 0.305 * (t1 - 100) / 0.305, t1, 1e-9)

print("6. Reversible adiabatic expansion from saturation at t1 to 100 (the fast jet)")


def rhs(t, x):
    return [-((1 - x[0]) * c23b(t) + x[0] * h33(t)) / r24(t)]


def S_l(t):
    v, _ = quad(lambda u: c23b(u) / (a + u), 0.0, t)
    return v


for t1, n_atm, *_ in cases:
    sol = solve_ivp(rhs, (t1, 100.0), [1.0], rtol=1e-11, atol=1e-12)
    x2 = sol.y[0, -1]
    # the same x2 from the function S = int c/T dt + x r/T, constant on the path
    x2s = (S_l(t1) + r24(t1) / (a + t1) - S_l(100.0)) * (a + 100.0) / r24(100.0)
    check("x2 by the ODE = x2 by the closed form, t1 = %.1f" % t1, x2, x2s, 1e-7)
    show("vapour fraction x2 at 100, t1 = %.1f" % t1, x2)
    show("liquefied 1 - x2", 1 - x2)
    liq, _ = quad(c23b, 0.0, 100.0)
    H1 = lam23(t1) + 421.0 ** -1 * sigma * n_atm * atm
    H2 = liq + x2 * r24(100.0) + 421.0 ** -1 * sigma * atm
    ke = show("A w^2/2g = H1 - H2 (heat units per kg)", H1 - H2)
    show("ratio to |Q_III|", ke / (0.305 * (t1 - 100)))
    check("H1 - H2 = lam(t1) - lam(100) + (1-x2) r(100) + A sig (p1-p2)",
          H1 - H2, lam23(t1) - lam23(100) + (1 - x2) * r24(100) + sigma * (n_atm - 1) * atm / 421.0, 1e-9)

print("7. lam(100) = 606,5 + 30,5 = 637 (Thomson p. 275)")
check("lam(100)", lam23(100), 637.0, 1e-9)

print("8. Thomson par. 58 table (printed): col. 2 and col. 3")
col2 = {0: 1.863, 50: 1.479, 100: 1.174, 150: 0.951, 200: 0.780}
col3 = {0: 1.916, 50: 1.465, 100: 1.133, 150: 0.879, 200: 0.676}
check("col. 3 recomputed from (33.) at 100", -h33(100), 1.133, 0.0005)
check("col. 2 - col. 3 at 100", col2[100] - col3[100], 0.041, 1e-9)
check("col. 2 / col. 3 at 100", col2[100] / col3[100], 1.036, 0.0005)

print("9. Word count of ch17/ep178.md (notes, comments and mathematics not counted)")
import re, os
here = os.path.dirname(os.path.abspath(__file__))
fn = os.path.join(here, "..", "..", "ch17", "ep178.md")
if os.path.exists(fn):
    txt = open(fn, encoding="utf-8").read()
    body = txt.split("<!-- Notes of episode 17.8 -->")[0]
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
    body = re.sub(r"\$\$.*?\$\$", " ", body, flags=re.S)
    body = re.sub(r"\$[^$]*\$", " ", body)
    body = re.sub(r"\[\^178-\d+\]", " ", body)
    words = re.findall(r"[A-Za-z\u00c0-\u017f][A-Za-z\u00c0-\u017f'\-]*", body)
    show("words in the episode body", len(words))

print()
print("PASS" if all(checks) else "FAIL")
assert all(checks)
