"""ep202_herapath.py: dates, ratios and algebra of episode 20.2 (ch20/ep202.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch20/ep202_herapath.py   (SymPy 1.x and the standard library).
Section 1: weekdays and day counts of the dates of Herapath.
Section 2: the proof in the smallest setting (one particle, two walls), in SymPy and by hand steps written in the comments.
Section 3: the four ratios of Prop. IX Cor. 3 (p. 347) and the scale of 100 degrees.
Section 4: the figure of Cor. 5 (BC : FC :: 11 : 8) on a scale of 100 degrees between freezing and boiling.
Section 5: the factor 1/3 for all directions (the step that Herapath does not print) and the reading of heat as vis viva.
Marks: PRINTED = a number that the page image shows; RECOMPUTED = computed here; TEST = a reading of the book, not printed."""
import datetime as dt
from fractions import Fraction as Fr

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
memoir = D(1820, 5, 23)        # "May 23, 1820", end of the print, p. 416 (page image)
memoir_brush = D(1820, 5, 24)  # Brush by extract (SEC)
davy_pres = D(1820, 11, 30)    # Davy elected President of the Royal Society (Brush, SEC)
letter = D(1821, 3, 21)        # "March 21, 1821", head of the print, p. 273 (page image)
waterston = D(1845, 9, 1)
joule_read = D(1848, 10, 3)
gas_paper = D(1857, 1, 5)
born = D(1790, 5, 30)
died = D(1868, 2, 24)
for name, d, w in [("memoir", memoir, "Tue"), ("memoir_brush", memoir_brush, "Wed"), ("davy_pres", davy_pres, "Thu"),
                   ("letter", letter, "Wed"), ("waterston", waterston, "Mon"), ("joule_read", joule_read, "Tue"),
                   ("gas_paper", gas_paper, "Mon"), ("born", born, "Sun"), ("died", died, "Mon")]:
    chk("weekday of %s is %s" % (name, w), WD[d.weekday()] == w)
cnt = lambda a, b: (b - a).days
chk("302 days memoir to letter", cnt(memoir, letter) == 302)
chk("301 days Brush's date to letter", cnt(memoir_brush, letter) == 301)
chk("191 days memoir to Davy", cnt(memoir, davy_pres) == 191)
chk("111 days Davy to letter", cnt(davy_pres, letter) == 111)
chk("191 + 111 = 302", 191 + 111 == 302)
chk("1 day between the two dates of the memoir", cnt(memoir, memoir_brush) == 1)
chk("302 days is 9.92 months of 30.44 days", near(302 / 30.44, 9.92, 0.005))
chk("9 months of 30.44 days is 273.96 days, below 302", 9 * 30.44 < 302 < 10 * 30.44)
chk("13376 days memoir to gas paper", cnt(memoir, gas_paper) == 13376)
chk("13376 days is 36.62 years", near(13376 / 365.25, 36.62, 0.005))
chk("13074 days letter to gas paper", cnt(letter, gas_paper) == 13074)
chk("13074 days is 35.79 years", near(13074 / 365.25, 35.79, 0.005))
chk("10058 days letter to Joule's reading", cnt(letter, joule_read) == 10058)
chk("8930 days letter to Waterston", cnt(letter, waterston) == 8930)
chk("8930 days is 24.45 years", near(8930 / 365.25, 24.45, 0.005))
chk("Herapath is 29 years old on 23 May 1820 (birthday 30 May)", memoir.year - born.year - ((memoir.month, memoir.day) < (born.month, born.day)) == 29)
chk("Herapath lived 28393 days, 77 years 8 months 25 days (30 May 1790 to 24 Feb 1868)",
    cnt(born, died) == 28393 and died.year - born.year == 78 and (died.month, died.day) < (born.month, born.day))

# ---------------------------------------------------------------- 2. the smallest setting (Layer 2)
# Premises, each used at the step that names it:
#  P1 one particle of mass m moves with speed u along the line normal to two parallel walls a distance l apart;
#  P2 each impact is elastic and reverses the velocity (the Scholium of p. 345 allows other kinds; this is the simplest);
#  P3 the walls do not move.
m, u, l, A, Nn, k, c = sp.symbols("m u l A N k c", positive=True)
impulse = 2 * m * u                    # step 1 (P2): momentum change at one impact, from +m u to -m u
returns = u / (2 * l)                  # step 2 (P1): the particle crosses 2 l between two impacts on the same wall
force = sp.simplify(impulse * returns)  # step 3: mean force = impulse x impacts per unit time
chk("one particle: mean force m u^2 / l", sp.simplify(force - m * u ** 2 / l) == 0)
chk("the same force as 2 x momentum x returns (Herapath's words, p. 346)",
    sp.simplify(force - 2 * (m * u) * returns) == 0)
V = l * A
p_one = sp.simplify(Nn * force / A)    # step 4: N particles all on the normal; pressure = force / area
chk("pressure of N particles on the normal: p = N m u^2 / V", sp.simplify(p_one - Nn * m * u ** 2 / V) == 0)
# Herapath's premise (p. 281, definition): temperature proportional to the momentum of one particle.
# step 5 (premise T = k m u, with equal masses): u = T / (k m)
T = sp.symbols("T", positive=True)
p_T = sp.simplify(p_one.subs(u, T / (k * m)))
chk("p = N T^2 / (k^2 m V): pressure as N and the square of T", sp.simplify(p_T - Nn * T ** 2 / (k ** 2 * m * V)) == 0)
chk("Prop. VIII: p V / (N T^2) is the constant 1/(k^2 m)", sp.simplify(p_T * V / (Nn * T ** 2) - 1 / (k ** 2 * m)) == 0)
# Prop. IX: p and N fixed, so V is as T^2
T1, T2 = sp.symbols("T1 T2", positive=True)
V_of_T = sp.solve(sp.Eq(sp.Symbol("p", positive=True), Nn * T ** 2 / (k ** 2 * m * sp.Symbol("V", positive=True))), sp.Symbol("V", positive=True))[0]
chk("Prop. IX: V(T2) / V(T1) = (T2 / T1)^2", sp.simplify(V_of_T.subs(T, T2) / V_of_T.subs(T, T1) - (T2 / T1) ** 2) == 0)
# Cor. 4 (p. 347): V as the square of the velocity (T is as u)
chk("Cor. 4: V(u2) / V(u1) = (u2 / u1)^2", sp.simplify((Nn * m * sp.Symbol("u2", positive=True) ** 2) / (Nn * m * sp.Symbol("u1", positive=True) ** 2)
                                                      - (sp.Symbol("u2", positive=True) / sp.Symbol("u1", positive=True)) ** 2) == 0)

# ---------------------------------------------------------------- 3. Prop. IX Cor. 3, the four ratios (p. 347)
# PRINTED: volumes at freezing and boiling "as 8 to 11"; temperatures "nearly" 6 to 7, "more nearly" 100 to 117, or 579 to 679.
s = sp.sqrt(sp.Rational(8, 11))
chk("sqrt(8/11) = 0.852803 (RECOMPUTED; the decimal is not printed)", near(s, 0.852803, 5e-7))
chk("sqrt(8/11) rounds to 0.8528 at four places", round(float(s), 4) == 0.8528)
for name, r, want in [("6/7", Fr(6, 7), 0.857143), ("100/117", Fr(100, 117), 0.854701), ("579/679", Fr(579, 679), 0.852725)]:
    chk("%s = %.6f" % (name, want), near(r, want, 5e-7))
chk("6/7 is above sqrt(8/11) by 0.004340", near(Fr(6, 7) - float(s), 0.004340, 5e-7))
chk("100/117 is above sqrt(8/11) by 0.001898", near(Fr(100, 117) - float(s), 0.001898, 5e-7))
chk("579/679 is below sqrt(8/11) by 0.000078", near(float(s) - Fr(579, 679), 0.000078, 5e-7))
chk("the order of nearness: 579/679 < 100/117 < 6/7", abs(Fr(579, 679) - float(s)) < abs(Fr(100, 117) - float(s)) < abs(Fr(6, 7) - float(s)))
chk("1 / sqrt(8/11) = 1.17260 and the print's 117 is 100 x that, rounded", near(1 / s, 1.172604, 5e-7) and round(100 / float(s)) == 117)
# TEST (the book's reading): the print gives the numbers 579 and 679, not the rule that fixes the scale.
# Rule: temperature T = a sqrt(V) with a fixed by T_B - T_F = 100.  Then T_F = 100 s / (1 - s), T_B = 100 / (1 - s).
T_F = 100 * s / (1 - s)
T_B = 100 / (1 - s)
chk("T_B - T_F = 100 exactly", sp.simplify(T_B - T_F - 100) == 0)
chk("T_F / T_B = sqrt(8/11)", sp.simplify(T_F / T_B - s) == 0)
chk("T_F = 579.36 on the scale of 100", near(T_F, 579.36, 0.005))
chk("T_B = 679.36 on the scale of 100", near(T_B, 679.36, 0.005))
chk("T_F is 0.36 above the printed 579 and T_B 0.36 above 679", near(T_F - 579, 0.36, 0.005) and near(T_B - 679, 0.36, 0.005))
chk("579 x 9/5 = 1042.2 (a Fahrenheit-size degree; RECOMPUTED)", Fr(579) * Fr(9, 5) == Fr(10422, 10))
chk("491 x 5/9 = 272.78 (Joule's 491 degrees on the scale of 100; chapter 15 and units.py)", near(Fr(491) * Fr(5, 9), 272.78, 0.005))

# ---------------------------------------------------------------- 4. Cor. 5: BC : FC :: 11 : 8 on the mercury scale (p. 347)
# PRINTED: "let AB be a common mercurial thermometer, of which F is the freezing and B the boiling point of water;
#  and let the tube ... be continued to the point C, so that BC : FC :: 11 : 8; and let CB be made the axis of a parabola, whose
#  vertex is C; then will any semiordinate MP ... represent the temperature ..., and CM the volume".
# TEST (the book's reading): the degrees of the mercury scale are 100 between F and B (standard scale; not printed in Cor. 5).
FC = sp.Rational(100) * 8 / (11 - 8)
BC = sp.Rational(100) * 11 / (11 - 8)
chk("FC = 800/3 = 266.67 degrees", FC == sp.Rational(800, 3) and near(FC, 266.667, 0.0005))
chk("BC = 1100/3 = 366.67 degrees", BC == sp.Rational(1100, 3) and near(BC, 366.667, 0.0005))
chk("BC - FC = 100", BC - FC == 100)
chk("BC : FC = 11 : 8", BC / FC == sp.Rational(11, 8))
chk("MP is as the square root of CM: sqrt(BC/FC) = sqrt(11/8) = 1.17260", near(sp.sqrt(BC / FC), 1.172604, 5e-7))
chk("the Gay-Lussac expansion 8 to 11 is a rise of 0.375 of the volume at freezing, so 100/0.375 = 266.67", near(100 / 0.375, 266.667, 0.0005))
chk("the modern value: 273.15 degrees below freezing is 6.48 degrees from 266.67", near(273.15 - float(FC), 6.483, 0.001))
chk("the modern expansion from 0 to 100 C at fixed pressure is 100/273.15 = 0.36610 of the volume at 0 C", near(100 / 273.15, 0.36610, 0.00001))

# ---------------------------------------------------------------- 5. the step that the print does not carry, and the other reading of heat
# Hand step (premise: the velocity directions are spread evenly, so the three squares of the components are equal on average):
# u^2 = ux^2 + uy^2 + uz^2, mean ux^2 = mean uy^2 = mean uz^2 = u^2 / 3.  Only the wall-normal component presses on the wall.
x, y, z = sp.symbols("x y z", real=True)
th, ph = sp.symbols("theta phi", positive=True)
mean_cos2 = sp.integrate(sp.integrate(sp.cos(th) ** 2 * sp.sin(th), (th, 0, sp.pi)), (ph, 0, 2 * sp.pi)) / (4 * sp.pi)
chk("mean of cos^2 over the sphere is 1/3 (check of the hand step; the hand step is the proof)", sp.simplify(mean_cos2 - sp.Rational(1, 3)) == 0)
p_all = sp.simplify(sp.Rational(1, 3) * Nn * m * u ** 2 / V)
chk("all directions: p V = N m u^2 / 3", sp.simplify(p_all * V - Nn * m * u ** 2 / 3) == 0)
chk("the factor 1/3 leaves the proportion p V as N T^2 unchanged",
    sp.simplify(p_all.subs(u, T / (k * m)) * V / (Nn * T ** 2) - 1 / (3 * k ** 2 * m)) == 0)
# The other reading of heat: Rankine's vis viva. If T' = c m u^2, then p V = N m u^2 / 3 = N T' / (3 c): V as T' at fixed p, N.
Tp = sp.symbols("Tp", positive=True)
chk("heat as vis viva: p V = N T' / (3 c)", sp.simplify(p_all.subs(u, sp.sqrt(Tp / (c * m))) * V - Nn * Tp / (3 * c)) == 0)
chk("the two scales are related by T' as T^2", sp.simplify((c * m * (T / (k * m)) ** 2) - c * T ** 2 / (k ** 2 * m)) == 0)

# ---------------------------------------------------------------- 6. the hand arithmetic and the modern comparison of the text
chk("hand count 23 May 1820 to 23 Mar 1821: 31+30+31+31+30+31+30+31+31+28 = 304, minus 2 = 302",
    31 + 30 + 31 + 31 + 30 + 31 + 30 + 31 + 31 + 28 == 304 and 304 - 2 == 302 and cnt(D(1820, 5, 23), D(1821, 3, 23)) == 304)
chk("302 = 43 x 7 + 1; 191 = 27 x 7 + 2; 111 = 15 x 7 + 6", 302 == 43 * 7 + 1 and 191 == 27 * 7 + 2 and 111 == 15 * 7 + 6)
for n, w_from, w_to in [(302, "Tue", "Wed"), (191, "Tue", "Thu"), (111, "Thu", "Wed"), (13376, "Tue", "Mon"), (10058, "Wed", "Tue"), (8930, "Wed", "Mon")]:
    chk("%d days move %s to %s" % (n, w_from, w_to), WD[(WD.index(w_from) + n) % 7] == w_to)
chk("13376 = 6 mod 7, 10058 = 6 mod 7, 8930 = 5 mod 7", (13376 % 7, 10058 % 7, 8930 % 7) == (6, 6, 5))
chk("born Sunday: 30 May 1790 to 23 May 1820 moves Sunday to Tuesday", WD[(WD.index("Sun") + cnt(born, memoir)) % 7] == "Tue")
modern = 373.15 / 273.15
chk("modern volume ratio 100 C to 0 C is 1.3661", near(modern, 1.3661, 5e-5))
chk("the print's 11/8 = 1.375 is 0.65 per cent above 1.3661", near((11 / 8 / modern - 1) * 100, 0.65, 0.005))
chk("sqrt(11/8) = 1.1726 and sqrt(373.15/273.15) = 1.1688", near(sp.sqrt(sp.Rational(11, 8)), 1.1726, 5e-5) and near(modern ** 0.5, 1.1688, 5e-5))
chk("the two temperature ratios differ by 0.33 per cent", near((float(sp.sqrt(sp.Rational(11, 8))) / modern ** 0.5 - 1) * 100, 0.33, 0.005))
chk("the square of Herapath's temperature is as the later temperature, T_C as T_H^2 (equal masses)",
    sp.simplify(c * m * (T / (k * m)) ** 2 - (c / (k ** 2 * m)) * T ** 2) == 0)
chk("the figure of Cor. 5: 266.67 degrees is 6.48 below the modern 273.15", near(273.15 - float(FC), 6.48, 0.005))
chk("the table: 579/679 is the nearest of the three to sqrt(8/11)",
    min([("6/7", abs(Fr(6, 7) - float(s))), ("100/117", abs(Fr(100, 117) - float(s))), ("579/679", abs(Fr(579, 679) - float(s)))], key=lambda t: t[1])[0] == "579/679")
chk("Bernoulli 1738 to the memoir 1820 is 82 years and to the print 1821 is 83 years", 1820 - 1738 == 82 and 1821 - 1738 == 83)

print("%d checks" % N)
print("PASS")
