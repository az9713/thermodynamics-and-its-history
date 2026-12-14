"""ep194_hirn.py: checks for section 19.4 (Hirn: the balance of heat, the seven cases, the partial condensation).
Run from ROOT: python -X utf8 code/ch19/ep194_hirn.py   (needs sympy). Prints PASS on the last line.
Sections: 1 dates and day counts; 2 the balance q0, q1, dq and the seven cases (two values of the coefficient of S);
3 the case 1C, the case 3A and the sign of the definition; 4 how much the coefficient of S moves dq; 5 the quotients F/dq;
6 the steam weights and the spread of dq; 7 the equation of 1865 p. 140 (m1) and Clausius's form; 8 numbers of the Bulletin
133, pp. 137 to 140.
PRINTED numbers were read on the page images (1858 pp. 21 and 22; 1865 pp. 44 to 47 and 140; Bulletin 133 pp. 137 to 140).
COMPUTED numbers are the book's own arithmetic. No modern table is used."""
import math
import datetime as dt
import sympy as sp

N = 0
FAILS = []


def chk(name, cond):
    global N
    N += 1
    if not bool(cond):
        FAILS.append(name)
        print("FAIL", name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(float(got) - float(want)) <= tol)


def d(y, m, dd):
    return dt.date(y, m, dd)


# ---------------------------------------------------------------- 1. dates
wd = lambda x: x.strftime("%A")
chk("Thursday 19 January 1854", wd(d(1854, 1, 19)) == "Thursday")
chk("Wednesday 25 April 1855", wd(d(1855, 4, 25)) == "Wednesday")
chk("Thursday 20 March 1856", wd(d(1856, 3, 20)) == "Thursday")
chk("19 Jan 1854 to 25 Apr 1855 = 461 days", (d(1855, 4, 25) - d(1854, 1, 19)).days == 461)
chk("25 Apr 1855 to 20 Mar 1856 = 330 days", (d(1856, 3, 20) - d(1855, 4, 25)).days == 330)
chk("461 + 330 = 791 = 19 Jan 1854 to 20 Mar 1856", (d(1856, 3, 20) - d(1854, 1, 19)).days == 791 == 461 + 330)
# Hirn's life (secondary sources, label H): born Monday 21 August 1815, died Tuesday 14 January 1890
chk("Monday 21 August 1815", wd(d(1815, 8, 21)) == "Monday")
chk("Tuesday 14 January 1890", wd(d(1890, 1, 14)) == "Tuesday")
age = (d(1855, 4, 25) - d(1815, 8, 21)).days / 365.2425
print("Hirn's age on 25 April 1855: %.2f years" % age)
chk("Hirn was 39 years old (39.68) on 25 April 1855", int(age) == 39)
print("days from Hirn's birth to 25 April 1855:", (d(1855, 4, 25) - d(1815, 8, 21)).days)
chk("21 Aug 1815 to 25 Apr 1855 = 14,492 days", (d(1855, 4, 25) - d(1815, 8, 21)).days == 14492)
# numbers of 1858 p. 26 (machine text only; not used in the section)
near("1/0.002691 = 371.6", 1 / 0.002691, 371.6, 0.05)
near("1/0.00262 = 381.7 (the frame has 381.2)", 1 / 0.00262, 381.68, 0.01)
near("1/0.00278 = 359.7", 1 / 0.00278, 359.7, 0.05)
near("400 x 0.28 = 112 and 112 x 1.8 = 201.6", 400 * 0.28 * 1.8, 201.6, 1e-9)
near("201.6 / 371.6 = 0.5425 (the frame has 0.542)", 201.6 / 371.6, 0.54252, 0.00001)
near("1 - 0.015 = 0.985", 1 - 0.015, 0.985, 1e-12)

# ---------------------------------------------------------------- 2. the seven cases
# name, pi0, Pi, f (data), f in the written q0 expression, i (data), i in the written q1, S, t, printed q0, q1, dq,
# coefficient written in the printed expression of q0
rows = [
    ("1A", 0.34554, 5.8401, 37.28, 37.28, 5.1, 5.1, 91.7, 148.3, 228.16, 187.82, 40.34, 0.5),
    ("1B", 0.41111, 5.8401, 44.2, 44.2, 5.1, 5.1, 91.7, 148.3, 268.61, 228.35, 40.26, 0.5),
    ("1C", 0.46927, 6.0912, 42.51, 42.51, 5.03, 5.03, 0.0, 148.3, 286.38, 228.3, 38.08, None),
    ("2A", 0.23548, 5.8718, 25.05, 25.05, 3.2, 3.2, 93.0, 152.2, 158.81, 128.3, 30.51, 0.5),
    ("2B", 0.32307, 5.8718, 34.323, 34.32, 3.2, 3.2, 93.0, 152.2, 214.88, 182.75, 32.13, 0.44),
    ("3A", 0.1902, 5.8135, 27.03, 27.03, 9.0, 8.67, 100.0, 142.0, 127.96, 106.81, 21.5, 0.44),
    ("3B", 0.229, 5.8135, 31.54, 31.54, 9.24, 9.24, 93.0, 142.0, 152.23, 129.65, 22.58, 0.44),
]


def q0f(pi0, t, S, f, c):
    return pi0 * (606.5 + 0.305 * t + c * S - f)


def q1f(Pi, f, i):
    return Pi * (f - i)


res = {}
print("case: q0 with 0.5 | q0 with the coefficient written | printed q0 | q1 with the written i | printed q1")
for nm, pi0, Pi, f, fe, i, ie, S, t, q0p, q1p, dqp, cw in rows:
    a = q0f(pi0, t, S, fe, 0.5)
    b = q0f(pi0, t, S, fe, cw) if cw else a
    q1 = q1f(Pi, f, ie)
    res[nm] = dict(q0_05=a, q0_w=b, q1=q1, q0p=q0p, q1p=q1p, dqp=dqp, S=S, pi0=pi0, Pi=Pi, f=f, i=i, ie=ie, t=t, cw=cw)
    print("  %s: %.3f | %.3f | %.2f | %.3f | %.2f" % (nm, a, b, q0p, q1, q1p))

# with the coefficient 0.5 the printed q0 is reproduced (within 0.011) in six of the seven rows
ok05 = [nm for nm in res if abs(res[nm]["q0_05"] - res[nm]["q0p"]) <= 0.011]
print("rows whose printed q0 is reproduced by 0.5 within 0.011:", ok05)
chk("0.5 reproduces the printed q0 of 1A, 1B, 2A, 2B, 3A, 3B (and not 1C)", ok05 == ["1A", "1B", "2A", "2B", "3A", "3B"])
# with the coefficient written in the expressions (0.44) the rows 2B, 3A, 3B do not reproduce
bad_w = [nm for nm in ("2B", "3A", "3B") if abs(res[nm]["q0_w"] - res[nm]["q0p"]) > 0.011]
chk("0.44 written in 2B, 3A, 3B does not reproduce the printed q0", bad_w == ["2B", "3A", "3B"])
for nm, want in (("2B", -1.81), ("3A", -1.14), ("3B", -1.28)):
    near("%s: q0 with 0.44 less the printed q0" % nm, res[nm]["q0_w"] - res[nm]["q0p"], want, 0.006)
# the coefficient 0.45 of 1858 p. 21 does not reproduce them either
for nm in ("1A", "1B", "2A", "2B", "3A", "3B"):
    r = res[nm]
    chk("0.45 does not reproduce the printed q0 of " + nm, abs(q0f(r["pi0"], r["t"], r["S"], 34.32 if nm == "2B" else r["f"], 0.45) - r["q0p"]) > 0.011)
# 1C: S = 0, the coefficient is not involved
near("1C q0 = 0.46927 (606.5 + 0.305 x 148.3 - 42.51) = 285.889", res["1C"]["q0_05"], 285.889, 0.001)
near("1C printed q0 less the value from the data = 0.491", 286.38 - res["1C"]["q0_05"], 0.491, 0.001)
# q1 against the print
for nm, want in (("1A", 0.114), ("1B", -0.002), ("1C", -0.002), ("2A", -0.001), ("2B", -0.002), ("3B", -0.009)):
    near("%s: q1 from the data less the printed q1" % nm, res[nm]["q1"] - res[nm]["q1p"], want, 0.0006)
near("3A: q1 with the i of the expression, 8.67, less the printed q1", res["3A"]["q1"] - res["3A"]["q1p"], -0.074, 0.001)
near("1A: the f - i that would give the printed 187.82 is 32.160 (data give 32.18)", 187.82 / 5.8401, 32.160, 0.001)
near("1A with the Pi of the data line, 5.84004: q1 = 187.932 (still +0.112 above the print)", 5.84004 * (37.28 - 5.1), 187.932, 0.001)
# the printed subtractions q0 - q1 = dq
for nm, q0p, q1p, dqp in (("1A", 228.16, 187.82, 40.34), ("1B", 268.61, 228.35, 40.26), ("2A", 158.81, 128.3, 30.51),
                          ("2B", 214.88, 182.75, 32.13), ("3B", 152.23, 129.65, 22.58)):
    near("printed q0 - q1 = printed dq in " + nm, q0p - q1p, dqp, 0.0051)
near("1C: printed q0 - q1 = 58.08 (printed dq 38.08)", 286.38 - 228.3, 58.08, 1e-9)
near("3A: printed q0 - q1 = 21.15 (printed dq 21.5)", 127.96 - 106.81, 21.15, 1e-9)

# ---------------------------------------------------------------- 3. the three readings of 1C and of 3A
dq1c_data = res["1C"]["q0_05"] - res["1C"]["q1"]
print("1C: dq from the data %.2f; from the printed q0 and q1 %.2f; printed %.2f" % (dq1c_data, 286.38 - 228.3, 38.08))
near("1C dq from the data = 57.59", dq1c_data, 57.59, 0.005)
near("58.08 / 40.34 = 1.440", 58.08 / 40.34, 1.440, 0.0005)
near("38.08 / 40.34 = 0.944 (5.6 per cent below)", 38.08 / 40.34, 0.944, 0.0005)
near("(40.34 - 38.08)/40.34 = 5.60 per cent", (40.34 - 38.08) / 40.34 * 100, 5.60, 0.005)
dq3a_8 = res["3A"]["q0_05"] - res["3A"]["q1"]
dq3a_9 = res["3A"]["q0_05"] - q1f(5.8135, 27.03, 9.0)
print("3A: dq with i = 8.67 %.3f; with i = 9 %.3f; printed 21.5; printed q0 - q1 21.15" % (dq3a_8, dq3a_9))
near("3A dq with the i of the expression (8.67) = 21.23", dq3a_8, 21.227, 0.002)
near("3A q1 with i = 9 (the data line) = 104.82", q1f(5.8135, 27.03, 9.0), 104.817, 0.001)
near("3A dq with i = 9 = 23.15", dq3a_9, 23.146, 0.002)

# ---------------------------------------------------------------- 4. how much the coefficient of S moves dq
print("0.5 against 0.44: change of q0 (and of dq) per case, as a share of the printed dq")
for nm in ("1A", "1B", "2A", "2B", "3A", "3B"):
    r = res[nm]
    shift = 0.06 * r["pi0"] * r["S"]
    print("  %s: %.2f calories, %.1f per cent of the printed dq" % (nm, shift, 100 * shift / r["dqp"]))
    chk("shift of %s between 1.1 and 2.3 calories" % nm, 1.1 <= shift <= 2.3)
    chk("shift of %s between 4 and 6 per cent of the printed dq" % nm, 4.0 <= 100 * shift / r["dqp"] <= 6.0)
near("1858 coefficient 0.45: shift against 0.5 in 1A = 0.05 x 0.34554 x 91.7 = 1.58", 0.05 * 0.34554 * 91.7, 1.584, 0.001)
for nm, q0p, dqp in (("1A", 228.16, 40.34), ("1B", 268.61, 40.26), ("1C", 286.38, 38.08), ("2A", 158.81, 30.51),
                     ("2B", 214.88, 32.13), ("3A", 127.96, 21.5), ("3B", 152.23, 22.58)):
    print("  %s: dq / q0 = %.1f per cent" % (nm, 100 * dqp / q0p))
    chk("dq is 13 to 20 per cent of q0 in " + nm, 13.0 <= 100 * dqp / q0p <= 20.0)

# ---------------------------------------------------------------- 5. quotients F/dq (the book's own; Hirn's Sigma' = F/dq has no printed value)
F = {"1": 11250, "2": 8700, "3": 6750}
quo = [("1A", 11250, 40.34), ("1B", 11250, 40.26), ("1C", 11250, 38.08), ("1C (58.08)", 11250, 58.08), ("2A", 8700, 30.51),
       ("2B", 8700, 32.13), ("3A", 6750, 21.5), ("3A (21.15)", 6750, 21.15), ("3B", 6750, 22.58)]
for nm, f_, dq in quo:
    print("  %s: F/dq = %.1f kgm per calorie; against 424: %.3f; against 432: %.3f" % (nm, f_ / dq, f_ / dq / 424, f_ / dq / 432))
near("1A 278.9", 11250 / 40.34, 278.9, 0.05)
near("1B 279.4", 11250 / 40.26, 279.4, 0.05)
near("1C 295.4", 11250 / 38.08, 295.4, 0.05)
near("1C with 58.08: 193.7", 11250 / 58.08, 193.7, 0.05)
near("2A 285.2", 8700 / 30.51, 285.2, 0.05)
near("2B 270.8", 8700 / 32.13, 270.8, 0.05)
near("3A 314.0", 6750 / 21.5, 314.0, 0.05)
near("3A with 21.15: 319.1", 6750 / 21.15, 319.1, 0.05)
near("3B 298.9", 6750 / 22.58, 298.9, 0.05)
near("150 ch of 75 kgm per second = 11250", 150 * 75, 11250, 0)
near("116 ch = 8700", 116 * 75, 8700, 0)
near("90 ch = 6750", 90 * 75, 6750, 0)
qs = [f_ / dq for nm, f_, dq in quo if "(" not in nm]
chk("the seven printed-dq quotients lie between 270 and 315", 270 <= min(qs) and max(qs) <= 315)
near("the smallest quotient over 424 = 0.639", min(qs) / 424, 0.639, 0.001)
near("the largest quotient over 424 = 0.741", max(qs) / 424, 0.741, 0.001)

# ---------------------------------------------------------------- 6. steam weights of 1A, 1B, 1C
chk("steam spent rises 0.34554 < 0.41111 < 0.46927 (p. 44, p. 45)", 0.34554 < 0.41111 < 0.46927)
near("0.46927 / 0.34554 = 1.358", 0.46927 / 0.34554, 1.358, 0.0005)
near("0.46927 / 0.24554 = 1.911 (with the p. 46 text figure)", 0.46927 / 0.24554, 1.911, 0.0005)
near("0.41111 / 0.34554 = 1.190", 0.41111 / 0.34554, 1.190, 0.0005)
near("0.34554 - 0.24554 = 0.1 exactly (one digit of the print)", 0.34554 - 0.24554, 0.1, 1e-9)

# ---------------------------------------------------------------- 7. the equation of 1865 p. 140
m1 = (372.85 / 536.5) * (464.3 / 472.85 + 1.026 * math.log(47285 / 37285))
print("m1 with the natural logarithm: %.5f (printed 0.85165); 1 - m1 = %.5f (printed 0.14835)" % (m1, 1 - m1))
near("m1 = 0.85182", m1, 0.85182, 6e-6)
near("m1 less the printed 0.85165 = 0.00017", m1 - 0.85165, 0.00017, 6e-6)
near("1 - 0.85165 = 0.14835 (printed)", 1 - 0.85165, 0.14835, 1e-9)
m10 = (372.85 / 536.5) * (464.3 / 472.85 + 1.026 * math.log10(47285 / 37285))
near("with the common logarithm the result is 0.756, far from the print", m10, 0.7559, 0.0005)
# effect of the rounding of the printed inputs (+- half a unit of the last printed digit)
sens_r0 = (372.85 / 536.5) / 472.85 * 0.05
sens_r1 = m1 / 536.5 * 0.05
sens_c = (372.85 / 536.5) * math.log(47285 / 37285) * 0.0005
print("rounding sensitivity: r(200) %.6f, r(100) %.6f, c %.6f, sum %.6f" % (sens_r0, sens_r1, sens_c, sens_r0 + sens_r1 + sens_c))
chk("the difference 0.00017 is below the sum of the three rounding effects (0.000235)",
    0.00017 < sens_r0 + sens_r1 + sens_c and abs((sens_r0 + sens_r1 + sens_c) - 0.000235) < 0.000002)
chk("the difference 0.00017 exceeds the rounding effect of r(200) alone", 0.00017 > sens_r0)
near("372.85 = 272.85 + 100 and 472.85 = 272.85 + 200", (272.85 + 100, 272.85 + 200)[0] + (272.85 + 200) * 0, 372.85, 1e-9)
near("47285/37285 = 472.85/372.85", 47285 / 37285, 472.85 / 372.85, 1e-12)
# Clausius's form (VII) for dry steam at the start, m = M = 1: m2 r2 / T2 = r1/T1 - c ln(T2/T1)
r1s, r2s, cs, T1s, T2s = sp.symbols("r1 r2 c T1 T2", positive=True)
clausius = (T2s / r2s) * (r1s / T1s - cs * sp.log(T2s / T1s))
hirn = (T2s / r2s) * (r1s / T1s + cs * sp.log(T1s / T2s))
chk("Hirn's form is Clausius's form with ln(T1/T2) = -ln(T2/T1) (symbolic)", sp.simplify(sp.expand_log(clausius - hirn, force=True)) == 0)
near("1.026 is the mean c between 200 and 100 and the log argument is T0/T1 = 472.85/372.85 = 1.26820", 472.85 / 372.85, 1.26820, 1e-5)
near("ln(1.26820) = 0.23760", math.log(472.85 / 372.85), 0.23760, 1e-5)

# ---------------------------------------------------------------- 8. Bulletin 133, pp. 137 to 140
near("p. 137 and p. 140: 2.2 - 1.62 = 0.58, which the page rounds to a gain of 0.6 atm", 2.2 - 1.62, 0.58, 1e-9)
near("p. 140: 182.34 x 4.3243 = 788.5", 182.34 * 4.3243, 788.5, 0.01)
near("p. 140: 788.5 / 182.34 = 4.3243", 788.5 / 182.34, 4.3243, 0.0001)
near("p. 140: with the jacket 0.81 less the tabular 0.759 = 0.051", 0.81 - 0.759, 0.051, 1e-9)
near("p. 140: without the jacket 0.685 less the tabular 0.759 = -0.074", 0.685 - 0.759, -0.074, 1e-9)
near("p. 140: 3.75 / 4.3243 = 0.867 (the pressure if it fell as the inverse of the volume)", 3.75 / 4.3243, 0.867, 0.0005)
chk("p. 137: the volume of 1 kilogram of saturated steam at 1 atm is printed 1696 litres; 1200 is the book's example", 1200 < 1696)

print("checks:", N)
if FAILS:
    print("FAILS:", FAILS)
    raise SystemExit(1)
print("PASS")
