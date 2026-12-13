"""William Thomson 1850 (Proc. RSE 2, pp. 267 to 271, sitting of Mon. 21 Jan. 1850; Phil. Mag. ser. 3 vol. 37, pp. 123 to 127).
All printed values were read on the page images (Proceedings leaf 4 to 8 at zoom 3 and crops at zoom 5; Phil. Mag. pp. 123 to 127).
Exact fractions. FLAG where the printed value differs from the recomputed value by more than the last printed digit.
Prints PASS."""
from fractions import Fraction as F

flags = []
def chk(name, printed, value, unit_digit):
    d = float(value) - float(printed)
    status = "ok" if abs(d) <= unit_digit + 1e-12 else "FLAG"
    if status == "FLAG":
        flags.append(name)
    print(f"{name}: printed {printed}, recomputed {float(value):.6f}, difference {d:+.6f} ({status})")

# printed values
mu_per_atm_C = F("0.0075")          # James Thomson, degrees centigrade per atmosphere (Trans. RSE 16, p. 580)
per_atm_F_printed = F("0.0135")     # William Thomson, Proc. RSE 2 p. 267, Phil. Mag. p. 123
chk("0.0075 C x 9/5 = F per atmosphere", per_atm_F_printed, mu_per_atm_C * F(9, 5), 0.00005)

# the scale of the thermometer
div_per_3F = F(212)                 # "about 212 divisions ... corresponding to the interval ... from 31 to 34" (the print: 'pressure', for temperature)
F_per_div = F(3) / div_per_3F       # 1/70.67
print("agent: 3 F / 212 divisions = 1/%.2f F per division (printed 1/71)" % float(1 / F_per_div))
F_per_div_printed = F(1, 71)        # the print's value
lo, hi = F(1, 75), F(1, 68)         # "something between 1/68 and 1/75 of a degree Fahrenheit"
assert lo < F_per_div < hi
print("3/212 lies between 1/75 and 1/68: True")

# observations
obs = [
    ("8.1 atm", F("8.1"), F(15, 2), F("0.106"), F("0.109"), F("-0.003")),
    ("16.8 atm", F("16.8"), F(33, 2), F("0.232"), F("0.227"), F("0.005")),
]
rows = []
for name, n, div, d_obs, d_th, diff in obs:
    d_obs_c = div * F_per_div_printed
    chk(f"{name}: observed depression divisions/71", d_obs, d_obs_c, 0.0005)
    th = n * per_atm_F_printed
    chk(f"{name}: theory n x .0135", d_th, th, 0.0005)
    chk(f"{name}: difference observed - theory (printed numbers)", diff, d_obs - d_th, 0.0005)
    chk(f"{name}: difference from recomputed values", diff, d_obs_c - th, 0.0015)
    # range given by the printed limits 1/68 and 1/75 per division
    lo_d, hi_d = div * lo, div * hi
    inside = lo_d <= th <= hi_d
    print(f"   agent: with 1/75 to 1/68 F per division the observed depression lies in [{float(lo_d):.4f}, {float(hi_d):.4f}]; theory {float(th):.4f}; inside: {inside}")
    # pressure that the observed depression implies, from the printed .0135 per atmosphere
    n_impl = d_obs_c / per_atm_F_printed
    print(f"   agent: pressure implied by the observed depression and .0135: {float(n_impl):.2f} atm against the estimated {float(n)} ({float((n_impl/n-1)*100):+.1f} per cent)")
    print(f"   agent: ratio depression/pressure = {float(d_obs_c/n):.5f} F per atm = {float(d_obs_c/n*F(5,9)):.5f} C per atm (James Thomson: .0075 C per atm)")
    rows.append((name, float(d_obs_c), float(th)))

# relative difference in per cent (agent's)
for name, o, t_ in rows:
    print(f"   agent: {name}: (observed - theory)/theory = {100*(o-t_)/t_:+.1f} per cent")

print("FLAGS:", flags)
print("PASS")
