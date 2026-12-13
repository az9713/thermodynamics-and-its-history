"""Episode 13.2 (Paris, 12 June 1824: the book and the theorem of p. 38).
Every number printed in ch13/ep132.md comes from this script. Run: python -X utf8 -I code/ch13/ep132_numbers.py
Sections: A dates and sheets; B the argument of pp. 20 to 22 with numbers (caloric model and first-law model);
C the air engine of pp. 32 to 36; D the proposition of p. 46 and the table of p. 47; E p. 49 and p. 54;
F the ratio of the specific heats; G the departure from proportion and the closure with the modern relation.
No modern constant is used except what the script states."""
from fractions import Fraction as F
from datetime import date
import math
import sympy as sp

FAILS = []; N = 0; OUT = []
def say(*a): OUT.append(" ".join(str(x) for x in a))
def truth(label, cond):
    global N; N += 1
    if not cond: FAILS.append(label)
def chk(label, got, want, tol=0.0):
    global N; N += 1
    if abs(float(got) - float(want)) > tol: FAILS.append(f"{label}: got {got}, want {want}")

# ---------------- A dates and sheets
d_bib = date(1824, 6, 12); d_girard = date(1824, 6, 14); d_report = date(1824, 7, 26)
say("A", d_bib, d_bib.strftime("%A"), "|", d_girard, d_girard.strftime("%A"), "|", d_report, d_report.strftime("%A"))
truth("A 12 June 1824 is a Saturday", d_bib.weekday() == 5)
truth("A 14 June 1824 is a Monday", d_girard.weekday() == 0)
truth("A 26 July 1824 is a Monday", d_report.weekday() == 0)
say("A days 12 June -> 14 June:", (d_girard - d_bib).days, "; 14 June -> 26 July:", (d_report - d_girard).days)
chk("A 2 days", (d_girard - d_bib).days, 2); chk("A 42 days", (d_report - d_girard).days, 42)
# the sheets: 7 5/8 sheets of 16 pages (octavo) against 118 printed pages
pages = F(7) + F(5, 8)
say("A 7 5/8 sheets x 16 pages =", pages * 16, "; 118 printed pages + 4 pages (half-title and title, each with a blank back) =", 118 + 4)
chk("A sheets", pages * 16, 122); chk("A pages", 118 + 4, 122)
# the span back to 13.1: from Penydarren 21 Feb 1804 and the carriage 24 Dec 1801 (see ep131 section A)
say("A 24 Dec 1801 -> 12 Jun 1824:", (d_bib - date(1801, 12, 24)).days, "days")
chk("A 8206", (d_bib - date(1801, 12, 24)).days, 8206)
# leaf = page + 11
for p, leaf in ((6, 17), (20, 31), (37, 48), (38, 49), (46, 57), (47, 58), (54, 65), (60, 71)):
    truth(f"A leaf of p. {p}", leaf == p + 11)

# ---------------- B the proof of pp. 20 to 22 with numbers
# caloric model (Layer 1): engine 1 takes q from A and gives q to B, work W1; engine 2 reversed takes q from B and gives q to A, work -W2.
q = F(100); W1 = F(30); W2 = F(25)
net_work = W1 - W2; heat_A = -q + q; heat_B_caloric = q - q
say("B caloric model: q =", q, "W1 =", W1, "W2 =", W2, "-> net work", net_work, ", caloric from A", heat_A, ", caloric to B", heat_B_caloric)
truth("B caloric: bodies restored, work positive", heat_A == 0 and heat_B_caloric == 0 and net_work == 5)
# first-law model (Layer 2): engine k takes qA from A, gives qA - Wk to B. Run 1 forward and 2 backward.
qB1 = q - W1; qB2 = q - W2
heat_to_B = qB1 - qB2          # B receives qB1 from engine 1 and gives qB2 to engine 2
heat_to_A = -q + q
say("B first-law model: B gives engine 1", qB1, "and takes back", qB2, "-> net heat to B", heat_to_B, "; net heat to A", heat_to_A, "; work", net_work)
truth("B first-law: all of the net work comes from B alone", heat_to_A == 0 and -heat_to_B == net_work == 5)
# Layer 2 symbolic: W1 > W2 at the same qA gives work from B alone; so W1 = W2 (and by symmetry equal efficiency)
WA, WB, qa = sp.symbols("W_1 W_2 q_A", positive=True)
net_from_B = sp.simplify(((qa - WB) - (qa - WA)))   # heat taken from B by the combination: (qA-W2) - (qA-W1) = W1 - W2
truth("B symbolic: heat taken from B = W1 - W2", sp.simplify(net_from_B - (WA - WB)) == 0)
# scaling (gap 5): engines run n1 and n2 times so that n1*qA1 = n2*qA2 exactly when qA1/qA2 is rational
qa1 = F(100); qa2 = F(150); n1, n2 = 3, 2
say("B scaling: n1 qA1 =", n1 * qa1, " n2 qA2 =", n2 * qa2)
truth("B scaling", n1 * qa1 == n2 * qa2)

# ---------------- C the air engine of pp. 32 to 36 (reconstruction: perfect gas, constant k)
k = F(383, 267); R = 1.0; TB = 267.0; TA = 367.0      # T = 267 + t, t = 0 and 100 degrees (Carnot's constant 267, p. 44)
km1 = float(k - 1)
r = 3.0                                              # ef / ik, volume ratio of the hot isotherm (3 > 2.08 = cd/ik, as in the figure: ik < cd < ef < gh)
V_ik = 1.0; V_ef = V_ik * r
s = (TA / TB) ** (1.0 / km1)
V_gh = V_ef * s; V_cd = V_ik * s                     # the adiabats T V^(k-1) = const
say("C volumes ik, ef, cd, gh:", V_ik, V_ef, round(V_cd, 4), round(V_gh, 4), "; gh/cd =", round(V_gh / V_cd, 6))
truth("C ik < cd < ef < gh (the order of the figure)", V_ik < V_cd < V_ef < V_gh)
W6 = R * TA * math.log(V_ef / V_ik)                  # 6: isotherm at A, ik -> ef
W3 = R * (TA - TB) / km1                             # 3: adiabat, ef -> gh
W4 = -R * TB * math.log(V_gh / V_cd)                 # 4: isotherm at B, gh -> cd
W5 = -R * (TA - TB) / km1                            # 5: adiabat, cd -> ik
net = W6 + W3 + W4 + W5
say("C works (R = 1):", round(W6, 3), round(W3, 3), round(W4, 3), round(W5, 3), "-> net", round(net, 3), "; R (TA-TB) ln 3 =", round(R * (TA - TB) * math.log(3), 3))
chk("C net work = R (TA - TB) ln r", net, R * (TA - TB) * math.log(r), 1e-9)
# adiabats: the work of the adiabat from the integral of p dV with p = c V^-k
def work_adiabat(Va, Vb, Ta):
    c = Ta * Va ** km1 * R                            # p V^k = R T V^(k-1) = const
    # integral of c V^(-k) dV from Va to Vb by Simpson
    n = 20000; h = (Vb - Va) / n
    f = lambda V: c * V ** (-float(k))
    sm = f(Va) + f(Vb) + sum((4 if i % 2 else 2) * f(Va + i * h) for i in range(1, n))
    return sm * h / 3
chk("C adiabat 3 by quadrature", work_adiabat(V_ef, V_gh, TA), W3, 1e-6)
chk("C adiabat 5 by quadrature", work_adiabat(V_cd, V_ik, TB), W5, 1e-6)
# the sign argument of p. 34: at equal volume the temperature is higher during the dilatation (periods 6 and 3) than during the compression (4 and 5)
def T_exp(V):   # dilatation: period 6 (V from ik to ef, T = TA) then period 3 (V from ef to gh, T = TA (ef/V)^(k-1))
    return TA if V <= V_ef else TA * (V_ef / V) ** km1
def T_comp(V):  # compression: period 4 (V from gh down to cd, T = TB) then period 5 (V from cd to ik, T = TB (cd/V)^(k-1))
    return TB if V >= V_cd else TB * (V_cd / V) ** km1
ok = True; cnt = 0
for i in range(0, 2001):
    V = V_ik + (V_gh - V_ik) * i / 2000
    cnt += 1
    if not (T_exp(V) >= T_comp(V) - 1e-12): ok = False
truth("C p. 34: at equal volume T(dilatation) >= T(compression) on a grid of 2001 volumes", ok)
say("C grid points tested:", cnt)
# the net work as the integral of the pressure difference over the common range of volume (the monotone lemma of 13.1)
def integ(f, a, b, n=20000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))
diff_work = integ(lambda V: R * (T_exp(V) - T_comp(V)) / V, V_ik, V_gh)
chk("C net = integral of (p_exp - p_comp) dV", diff_work, net, 1e-3)
say("C integral of (p_exp - p_comp) dV over ik..gh =", round(diff_work, 3))
# the heat taken at A and given at B (perfect gas: isothermal heat = work), the ratio against the work
QA = W6; QB = -W4
say("C heat taken at A:", round(QA, 3), "; heat given at B:", round(QB, 3), "; net work / heat taken at A:", round(net / QA, 6), "; 1 - TB/TA:", round(1 - TB / TA, 6))
chk("C efficiency = 1 - TB/TA", net / QA, 1 - TB / TA, 1e-9)
truth("C heat given at B is less than heat taken at A", QB < QA)
say("C QB/QA =", round(QB / QA, 6), "; TB/TA =", round(TB / TA, 6))

# ---------------- D the proposition of p. 46 and the table of p. 47
x116 = F(1, 116); x267 = F(1, 267)
ratio_cp_cv = (x116 + x267) / x116
say("D (1/116 + 1/267) : 1/116 =", ratio_cp_cv, "=", float(ratio_cp_cv))
truth("D = (267 + 116) / 267", ratio_cp_cv == F(383, 267))
cv = F(267, 383); diff = 1 - cv
say("D cv/cp = 267/383 =", round(float(cv), 5), "; print 0,700 is", round((0.700 / float(cv) - 1) * 100, 2), "per cent above; 1 - cv/cp =", round(float(diff), 5), "; print 0,300 is", round((1 - 0.300 / float(diff)) * 100, 2), "per cent below")
chk("D 267/383", cv, 0.69713, 5e-6); chk("D 0.30287", diff, 0.30287, 5e-6)
chk("D 0,700 above by 0.41 per cent", (0.700 / float(cv) - 1) * 100, 0.41, 0.005)
chk("D 0,300 below by 0.95 per cent", (1 - 0.300 / float(diff)) * 100, 0.95, 0.01)
cp_print = {"air": "1.000", "hydrogen": "0.903", "carbonic acid": "1.258", "oxygen": "0.976", "azote": "1.000",
            "protoxide of azote": "1.350", "olefiant gas": "1.553", "oxide of carbon": "1.034"}
cv_print = {"air": "0.700", "hydrogen": "0.603", "carbonic acid": "0.958", "oxygen": "0.676", "azote": "0.700",
            "protoxide of azote": "1.050", "olefiant gas": "1.253", "oxide of carbon": "0.734"}
rise_print = {"air": "1.000", "hydrogen": "1.160", "carbonic acid": "0.730", "oxygen": "1.035", "azote": "1.000",
              "protoxide of azote": "0.667", "olefiant gas": "0.558", "oxide of carbon": "0.955"}
allok = True
for g in cp_print:
    cpv = F(cp_print[g]); cvv = F(cv_print[g])
    if cpv - cvv != F("0.300"): allok = False
truth("D p. 47: every second column value is the first minus 0.300 (8 rows)", allok)
mx = 0.0
for g in cp_print:
    cvv = float(F(cv_print[g])); calc = 0.700 / cvv; pr = float(rise_print[g]); mx = max(mx, abs(calc - pr))
    say("D rise p. 49", g, "print", rise_print[g], "0,700/cv =", round(calc, 4), "difference", round(pr - calc, 4))
say("D largest difference between print and 0,700/cv:", round(mx, 4))
truth("D p. 49 rises agree within 0.0015", mx < 0.0015 + 1e-9)
chk("D 0,558 against 0.5587", 0.700 / 1.253, 0.5587, 5e-5)
chk("D 0,955 against 0.9537", 0.700 / 0.734, 0.9537, 5e-5)
say("D last digits: 0.700/1.253 rounds to", round(0.700 / 1.253, 3), "(print 0,558); 0.700/0.734 rounds to", round(0.700 / 0.734, 3), "(print 0,955)")
truth("D the two last digits differ", round(0.700 / 1.253, 3) == 0.559 and round(0.700 / 0.734, 3) == 0.954)
# count of rows whose print differs in the last digit from the rule rounded to three decimals (text of 13.43: five rows)
diff_rows = [g for g in cp_print if round(0.700 / float(F(cv_print[g])), 3) != float(rise_print[g])]
say("D rows whose last digit differs from the rounded rule:", diff_rows)
truth("D five rows differ in the last digit (hydrogen, carbonic acid, oxygen, olefiant gas, oxide of carbon)", len(diff_rows) == 5)
import math as _m
cut_rows = [g for g in diff_rows if _m.floor(0.700 / float(F(cv_print[g])) * 1000) / 1000 == float(rise_print[g])]
truth("D four of the five equal the rule cut off at the third decimal; oxide of carbon does not", len(cut_rows) == 4 and "oxide of carbon" not in cut_rows)
# the equal-volume reading: per litre, cp - cv is the same for every gas; a modern check by n R / V with the same p and T
# sympy: cp - cv per volume from the first law and p V = n R T, same p, T, V -> same n
nn, Rg, TT, PP, VV = sp.symbols("n R T P V", positive=True)
truth("D Layer 2: n = p V / (R T) is the same for equal p, V, T", sp.simplify(PP * VV / (Rg * TT) - nn.subs(nn, PP * VV / (Rg * TT))) == 0)

# ---------------- E p. 49 and the footnote of p. 54
xx = math.log(14) / math.log(F(116, 115))
x2 = math.log(2) / math.log(F(116, 115))
say("E x for volume 1/14:", round(float(xx), 2), "(print 300 environ); x for 1/2:", round(float(x2), 2), "(print 80); 80 x 700/616 =", round(80 * 700 / 616, 2), "; 80.06 x 700/616 =", round(float(x2) * 700 / 616, 2), "(print 90)")
chk("E 304.8", xx, 304.8, 0.05); chk("E 80.06", x2, 80.06, 0.005); chk("E 90.91", 80 * 700 / 616, 90.91, 0.005)
say("E 300 is", round((300 / float(xx) - 1) * 100, 2), "per cent from", round(float(xx), 2), "; 90 is", round((90 / (80 * 700 / 616) - 1) * 100, 2), "per cent from", round(80 * 700 / 616, 2))
say("E 80 is", round((80 / float(x2) - 1) * 100, 3), "per cent from", round(float(x2), 3))
chk("E 80 vs 80.06 -0.07 per cent", (80 / float(x2) - 1) * 100, -0.075, 0.01)
chk("E 300 vs 304.8 -1.58 per cent", (300 / float(xx) - 1) * 100, -1.58, 0.01)
chk("E 90 vs 90.91 -1.0 per cent", (90 / (80 * 700 / 616) - 1) * 100, -1.0, 0.01)
say("E 700/616 =", round(700 / 616, 4), "; heat capacity reduced by", round((1 - 616 / 700) * 100, 1), "per cent")
chk("E 616/700", 616 / 700, 0.88, 1e-9)

# ---------------- F ratio of specific heats
k_carnot = F(383, 267); k_print = 1.44; k_gl = 1.3748
say("F 383/267 =", round(float(k_carnot), 5), "; print 1,44; Gay-Lussac and Welter 1,3748")
chk("F 1.43446", k_carnot, 1.43446, 5e-6)
d1 = (k_print - k_gl) / k_gl; d2 = (float(k_carnot) - k_gl) / k_gl
say("F (1,44 - 1,3748)/1,3748 =", round(d1, 5), "= 1/", round(1 / d1, 1), "; (383/267 - 1,3748)/1,3748 =", round(d2, 5), "= 1/", round(1 / d2, 1))
chk("F 1/21.1", 1 / d1, 21.1, 0.05); chk("F 1/23.0", 1 / d2, 23.0, 0.05)
say("F print 1,44 is", round((k_print / float(k_carnot) - 1) * 100, 2), "per cent above 383/267 (the rounded value is 1,43)")
chk("F 1,43", round(float(k_carnot), 2), 1.43)
say("F 1/20 =", 1 / 20, "; 1/21.1 =", round(d1, 4), "; 1/20 is", round(((1 / 20) / d1 - 1) * 100, 1), "per cent above it")

# ---------------- G departure from proportion; closure with the modern relation
for name, xv in (("compression 1/116", F(-1, 116)), ("expansion 1/267", F(1, 267))):
    ln1 = math.log(1 + float(xv)); dep = (ln1 / float(xv) - 1) * 100
    say("G", name, "ln(1+x) =", round(ln1, 7), "x =", round(float(xv), 7), "ln(1+x)/x - 1 =", round(dep, 3), "per cent")
chk("G 0.43 per cent", (math.log(1 - 1 / 116) / (-1 / 116) - 1) * 100, 0.433, 0.001)
chk("G -0.19 per cent", (math.log(1 + 1 / 267) / (1 / 267) - 1) * 100, -0.187, 0.001)
# dT = T (k - 1) dV/V with T = 267 and k = 383/267: for dV/V = 1/116
dT = 267 * (F(383, 267) - 1) * F(1, 116)
say("G dT = 267 (383/267 - 1)/116 =", dT)
truth("G = exactly 1", dT == 1)
# why it closes: (k-1) = 116/267 by construction
truth("G k - 1 = 116/267", F(383, 267) - 1 == F(116, 267))
print("\n".join(OUT)); print("checks:", N)
if FAILS:
    print("FAIL:"); [print("  ", f) for f in FAILS]; raise SystemExit(1)
print("PASS")
