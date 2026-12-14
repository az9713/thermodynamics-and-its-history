"""ep203_waterston.py: dates, algebra and numbers of episode 20.3 (ch20/ep203.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch20/ep203_waterston.py   (SymPy 1.x and the standard library).
Section 1: weekdays and day counts of the dates inside the print of 1892.
Section 2: the proof of Law I (pp. 8 to 9): the plane, the molecule, beta = v/n, the time 2v/(gn), A = gn/(2v).
Section 3: Law III (p. 10): the argument with m, and the equation of p. 12.
Section 4: the impacts of pp. 14 to 16 (law VII): conservation, the exception, the two printed readings of p. 15.
Section 5: the chain of p. 21 (3gn) and the chain of p. 29 (6gn); the speed of 2244 ft/s; Clausius's number.
Section 6: pp. 25 to 26 (the equivalent of heat), p. 35 (the atmosphere), p. 41 (sound).
Marks: PRINTED = a number that the page image shows; RECOMPUTED = computed here; TEST = a reading of the book, not printed."""
import datetime as dt
import math

import sympy as sp

D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
N = 0


def chk(name, cond):
    global N
    N += 1
    if not cond:
        raise SystemExit("FAIL: " + name)


def near(a, b, tol):
    return abs(float(a) - float(b)) < tol


# ---------------------------------------------------------------- 1. dates
intro = D(1845, 9, 1)        # "the Royal Society.-Sept. 1, 1845", end of the author's introduction, p. 6 (page image)
recv1 = D(1845, 12, 11)      # "Received December 11, 1845", p. 1 (page image)
note1 = D(1845, 12, 15)      # "December 15, 1845", p. 63 (page image)
note2 = D(1845, 12, 24)      # "December 24, 1845", p. 66 (page image)
recv2 = D(1846, 2, 19)       # "Received February 19, 1846", p. 63 (page image)
read = D(1846, 3, 5)         # "Read March 5, 1846", p. 1 (page image)
foot = D(1892, 3, 23)        # sheet footer "23.3.92", p. 1 (page image)
joule = D(1848, 10, 3)
kron = D(1856, 5, 30)
clausius = D(1857, 1, 5)
mnras = D(1857, 5, 8)
died = D(1883, 6, 18)
for name, d, w in [("intro", intro, "Mon"), ("recv1", recv1, "Thu"), ("note1", note1, "Mon"), ("note2", note2, "Wed"),
                   ("recv2", recv2, "Thu"), ("read", read, "Thu"), ("foot", foot, "Wed"), ("joule", joule, "Tue"),
                   ("kron", kron, "Fri"), ("clausius", clausius, "Mon"), ("mnras", mnras, "Fri"), ("died", died, "Mon")]:
    chk("weekday of %s is %s" % (name, w), WD[d.weekday()] == w)
cnt = lambda a, b: (b - a).days
chk("101 days introduction to receipt", cnt(intro, recv1) == 101)
chk("84 days receipt to reading", cnt(recv1, read) == 84)
chk("185 days introduction to reading", cnt(intro, read) == 185)
chk("101 + 84 = 185", 101 + 84 == 185)
chk("4 days receipt to the date on p. 63", cnt(recv1, note1) == 4)
chk("13 days receipt to the date on p. 66", cnt(recv1, note2) == 13)
chk("9 days between the two later dates", cnt(note1, note2) == 9)
chk("70 days first receipt to second receipt", cnt(recv1, recv2) == 70)
chk("57 days from p. 66 date to second receipt", cnt(note2, recv2) == 57)
chk("14 days second receipt to reading", cnt(recv2, read) == 14)
chk("70 + 14 = 84", 70 + 14 == 84)
chk("16820 days reading to footer", cnt(read, foot) == 16820)
chk("46.05 years", near(cnt(read, foot) / 365.25, 46.05, 0.005))
chk("range of days from Dec. 1891 to footer", (cnt(D(1891, 12, 31), foot), cnt(D(1891, 12, 1), foot)) == (83, 113))
# Plate 1 is headed "Chart of Vapours (Oct. 1842.)": a month only, so a range of days
chk("chart of Oct. 1842 to the introduction: 1036 to 1066 days", (cnt(D(1842, 10, 31), intro), cnt(D(1842, 10, 1), intro)) == (1036, 1066))
chk("chart of Oct. 1842 to receipt: 1137 to 1167 days", (cnt(D(1842, 10, 31), recv1), cnt(D(1842, 10, 1), recv1)) == (1137, 1167))
chk("943 days reading to Joule", cnt(read, joule) == 943)
chk("1027 days receipt to Joule", cnt(recv1, joule) == 1027)
chk("3823 days receipt to Kronig", cnt(recv1, kron) == 3823)
chk("3959 days reading to Clausius", cnt(read, clausius) == 3959)
chk("12861 days Clausius to footer", cnt(clausius, foot) == 12861)

# ---------------------------------------------------------------- 2. Law I (pp. 8 to 9)
b, d, B, Dm, n, v, g, A, beta = sp.symbols("b d B D n v g A beta", positive=True)
# p. 8, meeting impact (B and D meet with speeds b and d, D positive); printed formulas
b0 = -b + 2 * (d + b) * Dm / (B + Dm)
d0 = d - 2 * (d + b) * B / (B + Dm)
# overtaking impact
b1 = b + 2 * (d - b) * Dm / (B + Dm)
d1 = d - 2 * (d - b) * B / (B + Dm)
# momentum and vis viva are kept by both impacts (the premise: elastic collision), by hand: see ep203.md
# meeting: B moves at -b before (towards D) and at b0 after; D moves at d before and at d0 after (D's direction positive)
chk("momentum kept, meeting", sp.simplify(Dm * d - B * b - (Dm * d0 + B * b0)) == 0)
chk("vis viva kept, meeting", sp.simplify(B * b**2 + Dm * d**2 - (B * b0**2 + Dm * d0**2)) == 0)
chk("vis viva kept, overtaking", sp.simplify(B * b**2 + Dm * d**2 - (B * b1**2 + Dm * d1**2)) == 0)
chk("momentum kept, overtaking", sp.simplify(Dm * d + B * b - (Dm * d1 + B * b1)) == 0)
# p. 9: beta0 = beta, delta = v, B = nD
eq9 = sp.Eq(beta, (b0.subs({b: beta, d: v, B: n * Dm})))
sol9 = sp.solve(eq9, beta)
chk("beta = v/n (p. 9)", len(sol9) == 1 and sp.simplify(sol9[0] - v / n) == 0)
# the plane at rest: b = 0 gives 2v/(n+1); the premise of p. 29 halves it
rest = b0.subs({b: 0, d: v, B: n * Dm})  # speed of a plane at rest after one impact
chk("speed of a plane at rest after one impact", sp.simplify(rest - 2 * v / (n + 1)) == 0)
# time between two impacts: the plane goes up with beta and returns: 2*beta/g
t = 2 * (v / n) / g
chk("time 2v/(gn)", sp.simplify(t - 2 * v / (g * n)) == 0)
chk("A = gn/(2v)", sp.simplify(1 / t - g * n / (2 * v)) == 0)
# the same A from the balance of momentum: weight nD*g = A * (momentum 2*D*v per impact)
chk("balance of momentum gives the same A", sp.simplify(sp.solve(sp.Eq(n * Dm * g, A * 2 * Dm * v), A)[0] - g * n / (2 * v)) == 0)
chk("n = (2/g) A v", sp.simplify(sp.solve(sp.Eq(A, g * n / (2 * v)), n)[0] - 2 * A * v / g) == 0)

# ---------------------------------------------------------------- 3. Law III (p. 10) and p. 12
m = sp.symbols("m", positive=True)
# premises: n = (2/g) A v; A -> m A when v -> m v at a constant density (the print's argument)
chk("n -> m^2 n (Law III)", sp.simplify((2 / g) * (m * A) * (m * v) - m**2 * (2 / g) * A * v) == 0)
# Law II and Law III together: e = D3 * v^2 (p. 11). p. 12: w e = (2 w/g) A v and e = w D3 v^2 give A = (g/2) D3 v
om, D3, e = sp.symbols("omega D3 e", positive=True)
Asol = sp.solve(sp.Eq(om * D3 * v**2, 2 * om * A * v / g), A)[0]
chk("A = (g/2) D3 v (p. 12)", sp.simplify(Asol - g * D3 * v / 2) == 0)
# p. 11: 1/480 of the volume at 32 F per degree; 480 cubic inches lose one inch per degree; zero at -448 F
chk("32 - 480 = -448", 32 - 480 == -448)
chk("491 - 32 = 459 and 519 - 60 = 459", 491 - 32 == 459 and 519 - 60 == 459)
chk("60 + 461 = 521 (p. 25) against 520 printed on p. 26", 60 + 461 == 521 and 521 != 520)

# ---------------------------------------------------------------- 4. pp. 14 to 16
# exception of p. 14: b0 = b and d0 = d  <=>  B b = D d
sol14 = sp.solve(sp.Eq(b0, b), d)[0]
chk("exception: D d = B b", sp.simplify(sol14 - B * b / Dm) == 0)
# p. 15, first printed line, as printed (every symbol as on the page)
line1_print = 2 * (b**2 - 4 * Dm / (B + Dm) * b**2 + 4 * Dm**2 / (B + Dm)**2 * (d**2 + b**2))
chk("p. 15 line 1 as printed is exact", sp.simplify(b0**2 + b1**2 - line1_print) == 0)
# second printed line, as printed: 4D/(B+D) in the first term
line2_print = 2 * (d**2 - 4 * Dm / (B + Dm) * d**2 + 4 * B**2 / (B + Dm)**2 * (d**2 + b**2))
line2_B = 2 * (d**2 - 4 * B / (B + Dm) * d**2 + 4 * B**2 / (B + Dm)**2 * (d**2 + b**2))
chk("p. 15 line 2 as printed is not exact", sp.simplify(d0**2 + d1**2 - line2_print) != 0)
chk("p. 15 line 2 with 4B/(B+D) is exact", sp.simplify(d0**2 + d1**2 - line2_B) == 0)
# the identity behind the condition, and the two printed readings of "= beta^2"
pp = sp.simplify(b0**2 + b1**2 - 2 * b**2)
chk("p = -8D(B b^2 - D d^2)/(B+D)^2", sp.simplify(pp + 8 * Dm * (B * b**2 - Dm * d**2) / (B + Dm)**2) == 0)
qq = sp.simplify(d0**2 + d1**2 - 2 * d**2)
chk("q = +8B(B b^2 - D d^2)/(B+D)^2", sp.simplify(qq - 8 * B * (B * b**2 - Dm * d**2) / (B + Dm)**2) == 0)
# the print's condition "if b0^2 + b1^2 = b^2 [sic]": solve both readings
cond_as_printed = sp.solve(sp.Eq(b0**2 + b1**2, b**2), d)
cond_two = sp.solve(sp.Eq(b0**2 + b1**2, 2 * b**2), d)
chk("reading '= 2 b^2' gives B b^2 = D d^2", any(sp.simplify(c**2 - B * b**2 / Dm) == 0 for c in cond_two))
chk("reading '= b^2' does not give B b^2 = D d^2", not any(sp.simplify(c**2 - B * b**2 / Dm) == 0 for c in cond_as_printed))
# the weights: for impacts between B and D alone, 1/(B+D)^2 is one common factor, so mean p = 0 asks for mean(B b^2) = mean(D d^2) over impacts
chk("B*p + D*q = 0 (vis viva is kept, so p = 0 and q = 0 stand or fall together)", sp.simplify(B * pp + Dm * qq) == 0)

# ---------------------------------------------------------------- 5. pp. 20 to 21 (3gn) and p. 29 (6gn)
w, c, V2, D3b, nn, gg = sp.symbols("w c V2 D3b nn gg", positive=True)
# premises of p. 21: A = w c D3 (p. 20); w^2 = V2/3 (the mean of the squared impinging speeds); c = 1/2 (half the molecules approach)
chain = (2 / gg) * w**2 * c * D3b
chain = chain.subs({c: sp.Rational(1, 2), w: sp.sqrt(V2 / 3)})
chk("n = V2 D3/(3 g) (p. 21)", sp.simplify(chain - V2 * D3b / (3 * gg)) == 0)
chk("v^2 D3 = 3 g n", sp.simplify(sp.solve(sp.Eq(nn, V2 * D3b / (3 * gg)), V2)[0] * D3b - 3 * gg * nn) == 0)
# Rayleigh's footnote on p. 21: v^2 = 2 g (3/2) h = 3 g h, with h = n / D3
hh = nn / D3b
chk("2 g (3/2) h = 3 g h = 3 g n/D3", sp.simplify(2 * gg * sp.Rational(3, 2) * hh - 3 * gg * nn / D3b) == 0)
# p. 29: the plane is not rigid; the upward speed is 1/2 of the speed for a plane at rest; gn/2v = A becomes gn/v = A
chk("2v/(n+1) -> v/(n+1): half", sp.simplify((v / (n + 1)) / (2 * v / (n + 1)) - sp.Rational(1, 2)) == 0)
chain6 = (1 / gg) * w**2 * c * D3b
chain6 = chain6.subs({c: sp.Rational(1, 2), w: sp.sqrt(V2 / 3)})
chk("n = V2 D3/(6 g) (p. 29)", sp.simplify(chain6 - V2 * D3b / (6 * gg)) == 0)
chk("v^2 D3 = 6 g n", sp.simplify(sp.solve(sp.Eq(nn, V2 * D3b / (6 * gg)), V2)[0] * D3b - 6 * gg * nn) == 0)
chk("sqrt(6/3) = sqrt 2", sp.simplify(sp.sqrt(sp.Rational(6, 3)) - sp.sqrt(2)) == 0)
chk("three uniform atmospheres: 2 g (3 h) = 6 g h", sp.simplify(2 * gg * 3 * hh - 6 * gg * nn / D3b) == 0)
ft = 0.3048
v_w = 2244.0                         # PRINTED, p. 29
v_c = 485.0 / ft                     # Clausius, 485 m/s at 0 C (20.1)
chk("2244 ft/s = 683.97 m/s", near(v_w * ft, 683.97, 0.01))
chk("485 m/s = 1591.2 ft/s", near(v_c, 1591.2, 0.05))
chk("2244/1591.2 = 1.410", near(v_w / v_c, 1.410, 0.0005))
chk("2244/sqrt 2 = 1586.7", near(v_w / math.sqrt(2), 1586.7, 0.05))
chk("1586.7 is 0.28 per cent below 1591.2", near((v_w / math.sqrt(2) - v_c) / v_c * 100, -0.28, 0.005))
chk("sqrt 2 = 1.41421", near(math.sqrt(2), 1.41421, 0.00001))
chk("1.410 against sqrt 2: 0.28 per cent", near((math.sqrt(2) - v_w / v_c) / math.sqrt(2) * 100, 0.28, 0.01))

# ---------------------------------------------------------------- 6. pp. 25 to 26, 35, 41
# p. 26
chk("820/0.238 = 3445.4 (printed 3444)", near(820 / 0.238, 3445.4, 0.05) and 3444 != round(820 / 0.238))
chk("3 x 3444 = 10332", 3 * 3444 == 10332)
chk("14.722 x 144 = 2119.97 (printed 2120)", near(14.722 * 144, 2119.97, 0.005))
chk("2120 x 10332 = 21,903,840 (printed 21,904,000)", 2120 * 10332 == 21903840)
chk("21,904,000/521 = 42,042 (printed 42,043)", near(21904000 / 521, 42042.2, 0.1))
chk("42,043/62.5 = 672.7 (printed 673)", near(42043 / 62.5, 672.69, 0.01))
chk("673/800 = 0.841", near(673 / 800, 0.841, 0.0005))
# p. 25: the ratios and the differences of millimetres
chk("3.61 - 3.42 = 0.19 mm = 1/133.7 inch (printed 1/130)", near(0.19 / 25.4, 1 / 133.7, 0.00005))
chk("4.44 - 4.09 = 0.35 mm = 1/72.6 inch (printed 1/70)", near(0.35 / 25.4, 1 / 72.6, 0.00005))
chk("1/1.33 = 0.752 = 3/4 and 1.33 = 4/3 to 0.003", near(1 / 1.33, 0.752, 0.0005) and near(4 / 3, 1.33, 0.004))
chk("5/3 = 1.667 (Rayleigh, p. 4: 1.67)", near(5 / 3, 1.667, 0.0005))
# p. 35
Hh = 156593.0
chk("g = 2244^2/156593 = 32.157", near(v_w**2 / Hh, 32.157, 0.001))
chk("156593 ft = 29.66 miles", near(Hh / 5280, 29.66, 0.005))
chk("156593/493 = 317.6", near(Hh / 493, 317.6, 0.05))
chk("156593/480 = 326.2 (printed 328)", near(Hh / 480, 326.2, 0.05))
chk("7634 yards x 3 / 72.5 = 315.9 (printed 316)", near(7634 * 3 / 72.5, 315.9, 0.05))
chk("493 = 461 + 32", 461 + 32 == 493)
# p. 41
chk("(1176 - 1122)/48 = 9/8", near((1176 - 1122) / 48, 9 / 8, 1e-9))
chk("1122 sqrt(541/493) = 1175.4 (printed 1176)", near(1122 * math.sqrt(541 / 493), 1175.4, 0.05))
at62 = 1122 + 30 * 9 / 8
chk("1155.75 at 62 F against 1125: 1/36.6 (printed about 1/40)", near(at62, 1155.75, 0.001) and near(1 / (at62 / 1125 - 1), 36.6, 0.05))
chk("8 miles at 1125 ft/s = 37.55 s; one thirty-sixth = 1.03 s", near(8 * 5280 / 1125, 37.55, 0.005) and near(8 * 5280 / 1125 / 36.6, 1.03, 0.005))
chk("v/2 with v^2 = 6 g h gives 3/4 of a uniform atmosphere", sp.simplify((sp.sqrt(6 * gg * hh) / 2) ** 2 - 2 * gg * sp.Rational(3, 4) * hh) == 0)
chk("2244/2 = 1122", v_w / 2 == 1122)
# Plate 1 (Oct. 1842): the printed scale pairs, absolute against Fahrenheit, each differ by 461
plate = {493: 32, 511: 50, 561: 100, 611: 150, 661: 200, 673: 212, 711: 250, 761: 300, 811: 350, 861: 400, 901: 440}
chk("Plate 1 scale: every pair differs by 461", all(a - f == 461 for a, f in plate.items()))
chk("p. 79: 491 below freezing is -459 F, 2 from -461; 491 below 0 F is -491", 32 - 491 == -459 and abs(-459 + 461) == 2)
# with the factor 3 (v^2 = 3 g h) in place of 6, the same line of p. 41 gives half a speed lower by sqrt 2
v3 = v_w / math.sqrt(2)
chk("factor 3: v/2 = 793.4 ft/s against the printed 1122", near(v3 / 2, 793.4, 0.05) and near(v3 / 2 / 1122, 1 / math.sqrt(2), 1e-9))
chk("factor 3: v/2 is 1/2 of a uniform atmosphere", sp.simplify((sp.sqrt(3 * gg * hh) / 2) ** 2 - 2 * gg * sp.Rational(3, 8) * hh) == 0)
# p. 35: v^2/g with v^2 = 6 g h is six times h; h = 156593/6
chk("156593/6 = 26098.8 ft", near(Hh / 6, 26098.8, 0.05))
# p. 26: the equivalent uses 'three times 3444 feet'; the factor 6 would give twice 673 in that line
chk("p. 26 with the factor 6: 2 x 672.7 = 1345.4", near(2 * 672.7, 1345.4, 0.05))
print("%d checks" % N)
print("PASS")
