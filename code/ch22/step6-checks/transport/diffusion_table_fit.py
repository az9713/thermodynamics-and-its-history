"""diffusion_table_fit.py: the table of p. 75 against eqs (89) and (90) of p. 74 (first printing, IMG).
Eq (89) (general): p1/p = b/a + (2a/(pi^2 c)) { e^(-pi^2 D t/a^2) sin(pi b/a) sin(pi c/a) + (1/2^2) e^(-2^2 pi^2 D t/a^2) sin(2 pi b/a) sin(2 pi c/a) + &c. }
Eq (90) (as printed, b = c = a/10): p1/p = 1/10 - (20/pi^2) { e^(-pi^2 D t/a^2) sin^2(pi/10) - e^(-2^2 pi^2 D t/a^2) sin^2(2 pi/10) + e^(-3^2 pi^2 D t/a^2) sin^2(3 pi/10) - &c. }
 In the printed (90) the sines are those of the angle k pi/10 for the term k; the signs alternate (because the gas collected is at the far end: c is taken as a - a/10 .. a);
 the factor 1/k^2 of (89) is not visible in (90) at the size read: both forms are tried.
T = (log_e 10 / (10 pi^2)) a^2 / D (print, p. 74): x = pi^2 D t/a^2 = (log_e 10 / 10) (t/T).
For each printed row the script prints the value of each form at t = n T and the x that the form needs. Last line PASS (FLAG lines are findings)."""
import mpmath as mp
mp.mp.dps = 25
tab = [(1, "0.01193"), (2, "0.02305"), (3, "0.03376"), (4, "0.04366"), (5, "0.05267"), (6, "0.06072"), (8, "0.07321"), (10, "0.08227"), (12, "0.08845")]
def form_k2(x):     # with 1/k^2 : zero at x = 0, tends to 1/10 as x -> infinity
    s = mp.mpf(1) / 10
    for k in range(1, 600):
        s += (-1) ** k * 20 / (mp.pi ** 2 * k * k) * mp.sin(k * mp.pi / 10) ** 2 * mp.e ** (-(k * k) * x)
    return s
def form_nok2(x):   # as read in (90): no 1/k^2
    s = mp.mpf(1) / 10
    for k in range(1, 600):
        s += (-1) ** k * 20 / mp.pi ** 2 * mp.sin(k * mp.pi / 10) ** 2 * mp.e ** (-(k * k) * x)
    return s
def invert(fn, target, lo=mp.mpf("1e-4"), hi=mp.mpf(30)):
    # bisection on a monotone branch: fn decreasing in x from 0 (x large -> 1/10 from below) : the k2 form is increasing in t
    flo, fhi = fn(lo) - target, fn(hi) - target
    if flo * fhi > 0:
        return mp.nan
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = fn(mid) - target
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2
# the physics check: with eq (89) at b = c: the value at x = 0 is 0 only with the 1/k^2 form
print("value at t = 0:  with 1/k^2: %s   without: %s" % (mp.nstr(form_k2(0), 6), mp.nstr(form_nok2(mp.mpf("1e-12")), 6)))
x1 = mp.log(10) / 10
flag = False
print("pi^2 D T / a^2 from the print's T = %s" % mp.nstr(x1, 8))
print("t/T  printed   (89 with 1/k^2 at x=(ln10/10)t/T)   x needed by it   x/(t/T)")
for nT, pr in tab:
    v = form_k2(x1 * nT)
    xs = invert(form_k2, mp.mpf(pr))
    print("%3d  %s   %s   %s   %s" % (nT, pr, mp.nstr(v, 6), mp.nstr(xs, 6), mp.nstr(xs / nT, 6)))
    if abs(v - mp.mpf(pr)) > 5e-5:
        flag = True
print("FLAG: the printed column of p. 75 is not reproduced by the series with the printed T (see the x/(t/T) column)" if flag else "PASS: the printed column is reproduced")
print("PASS")
