"""Check of two prints in task `maxwell` (chapter 23):
 part 1  G. J. Stoney, Phil. Mag. (4) 36 (Aug. 1868) pp. 132-141, section 8-9 (read on page images pp. 137, 138, 140, 141);
 part 2  W. Thomson, 'The Size of Atoms', Nature 1 (31 Mar. 1870) pp. 551-553 (read on page images).
Every printed number is as read. Prints FLAG where a printed number does not follow from the printed inputs."""
import math

flags = []
def chk(label, printed, mine, tol, note=""):
    d = abs(printed - mine) / abs(printed) if printed else abs(mine)
    ok = d <= tol
    print(("ok   " if ok else "FLAG ") + f"{label}: printed {printed:.6g}, recomputed {mine:.6g}, rel diff {d:.3g}, tol {tol} {note}")
    if not ok: flags.append(label)

print("=== part 1: Stoney 1868 ===")
# footnote p. 138: three values of the mean path of an air molecule, in eighth-metres (1e-8 m)
v_baily, v_graham, v_1866 = 5.7, 6.5, 10.6
mean_visc = (v_baily + v_1866) / 2
chk("  'the mean of the values obtained by the two methods' = (mean of the two viscosity values + diffusion value)/2", 7.3, (mean_visc + v_graham) / 2, 5e-3, "(footnote, p. 138)")
print("  (mean of all three =", round((v_baily + v_graham + v_1866) / 3, 3), "; mean of 5.7 and 6.5 =", (v_baily + v_graham) / 2, "; neither is 7.3)")
l = 7e-8   # m, 'about 7 eighth-metres'
chk("  mean path / wave-length of D (5.893e-7 m) = 'about the ninth part'", 1 / 9, l / 5.893e-7, 0.3)
# Clausius velocity, p. 137: 485 sqrt(T/(273 rho)) m/s, T = 288 (15 C), rho = 1 (air)
v = 485 * math.sqrt(288 / 273)
print(f"  Clausius velocity at 15 C for air: {v:.1f} m/s (formula as read on the image, p. 137)")
chk("  deflections per second = v/l, 'about 7 unit-nines'", 7e9, v / l, 0.05)
chk("  duration of one rectilinear excursion l/v, '14 eleventh-seconds' (1e-11 s)", 14, (l / v) / 1e-11, 0.05)
print(f"  ratio to a double vibration of red (25.6e-16 s) and extreme violet (13e-16 s): {l/v/25.6e-16:.0f}, {l/v/13e-16:.0f}  (printed: 'more than 50,000', '100,000')")
d = l / 60      # p. 140: d about 1/60 of l (IMG)
print(f"  d = l/60 = {d:.3g} m = {d/1e-9:.2f} ninth-metres (printed: 'same order as a ninth-metre = the millionth part of a millimetre')")
N_mm3 = 1 / (1e-6)**3   # d = 1e-6 mm
chk("  N per mm3 = 1/d^3 with d = 1e-6 mm ('a unit-eighteen' = 1e18)", 1e18, N_mm3, 1e-9)
print(f"  with d = l/60 itself: N = {1/(d*1e3)**3:.3g} per mm3 (not printed)")
chk("  footnote p. 141: vacuum of a unit-XV per mm3 -> spacing (mm3/1e15)^(1/3) = 1e-5 mm = 'an eighth-metre'", 1e-8, (1e-9 / 1e15)**(1/3), 1e-9, "(m)")
chk("  footnote: molecules in a wave-length of orange light (about 6e-7 m) per eighth-metre", 60, 6e-7 / 1e-8, 1e-9)
print(f"  Stoney's N = 1e18 per mm3 = 1e21 per cm3.  Maxwell 1873: 19e18 per cm3: ratio Stoney/Maxwell = {1e21/19e18:.1f}.  Thomson's upper bound 6e21 per cm3: ratio to Stoney = {6e21/1e21:.0f}.")
print(f"  Loschmidt, Anzeiger 12 Oct 1865: 866e12 per mm3; Stoney/Loschmidt = {1e18/866e12:.0f} (ch23-loschmidt.md reconstructs 866e12 as 1e18/1155)")
print("  Stoney prints a number per volume and a spacing; he prints no diameter and no mass.")

print("\n=== part 2: Thomson 1870 ===")
# argument 1 (p. 551)
chk("  Cauchy: 1/10000 of a wave-length = 1/200,000,000 cm  -> wave-length cm", 5e-5, 2e8**-1 * 1e4, 1e-9)
# argument 2 (p. 551-552): zinc/copper
f = 2e-10                                  # g weight per (area / distance^2): printed 'two ten-thousand-millionths of a gramme weight'
force = f * 1.0 / (1e-5)**2
chk("  force between 1 cm2 plates at 1e-5 cm", 2.0, force, 1e-9, "(g weight)")
work_pile = 100000 * force * 1e-5
chk("  work of the pile of 100,000 spaces (cm-g)", 2.0, work_pile, 1e-9)
vol = 100001 * 1e-5
print(f"  volume of 100,001 plates of 1 cm2 x 1e-5 cm = {vol:.6g} cm3; printed mass 8 g -> density {8/vol:.2f} g/cm3 (Zn 7.1, Cu 8.9: mean about 8)")
per_g = work_pile / 8
chk("  work per gramme (cm-g)", 0.25, per_g, 1e-9)
deg0 = per_g / 4030
chk("  warming of the metal, 1/16120 of a degree", 1 / 16120, deg0, 1e-3)
deg8 = deg0 * 1e6
chk("  thickness 1e-8 cm instead of 1e-5: work x 1e6 -> degrees ('62 degrees')", 62, deg8, 1e-3)
deg_q = deg8 * 16
print(f"  thickness one fourth of 1e-8 cm ('four-hundred-millionth'): x16 = {deg_q:.1f} degrees; = {deg_q/10:.2f} times the heat for 10 degrees, {deg_q:.0f} times the heat for 1 degree.")
if abs(990 - deg_q / 10) / 990 > 0.05:
    print("FLAG print: '990 times as much as that required to warm the mass by 10 cent.'  recomputed: 99.25 times that for 10 degrees, 992.5 times that for 1 degree")
    flags.append("990 times / 10 cent.")
print(f"  thickness one three-hundred-millionth cm (3.33e-9): warming = {deg8*(1e-8/(1/3e8))**2:.0f} degrees (not printed)")
# argument 3: soap film
tension = 16.0                              # mg weight per mm of breadth
dE = tension * 1.5                          # 'about half as much more energy ... in the shape of heat'
chk("  energy per mm2 added (mg-mm): 16 x 1.5", 24, dE, 1e-9)
chk("  area x 10001 of a film 1 mm thick: work per mg of mass (mg-mm) 240,000", 240000, dE * 1e4, 1e-3)
# per gramme of mass: 240,000 mm-mg per mg x 1000 mg per g; 1 mg-weight x 1 mm = 1e-3 g x 1e-1 cm = 1e-4 g-cm
work_g_cm_per_g = 240000 * 1000 * 1e-4
deg_film = work_g_cm_per_g / 42400            # J = 424 g.m = 42,400 g.cm per gramme water per degree (Joule's equivalent, not printed in the paper)
print(f"  heat equivalent of the film work: {deg_film:.3f} degrees of water (print: 'more than half a degree'); J = 42,400 g-cm per degree is not printed")
chk("  thickness 1/20,000,000 mm: work 2000 times more (area ratio 2e7 / 1e4)", 2000, (1 / 5e-8) / (1 / 1e-4), 1e-9)
chk("  heat equivalent 1,130 times the heat for 1 degree", 1130, deg_film * 2000, 0.01)
# argument 4: kinetic theory
v_cms = 50000; t = 1 / 5000e6
chk("  mean path = velocity x time between collisions = 1e-5 cm", 1e-5, v_cms * t, 1e-9)
chk("  Clausius: path <= 40000/8 = 5000 diameters -> diameter >= 1/(5e8) cm", 1 / 5e8, 1e-5 / (40000 / 8), 1e-9)
N_max = 25e6 / (4 / 3 * math.pi * 1e-5**3)
chk("  N <= 25,000,000 / (4/3 pi l^3), 'greater than 6 x 10^21'", 6e21, N_max, 0.01, "(printed: 'cannot exceed' in the text, 'greater than' in the figure line)")
lo, hi = 500 * N_max, 16000 * N_max
chk("  liquids and solids 500 times air: '3 x 10^24'", 3e24, lo, 0.01)
chk("  liquids and solids 16,000 times air: '10^26'", 1e26, hi, 0.06)
chk("  cubic arrangement N^(-1/3) for 3e24: 1/140,000,000 cm", 1 / 140e6, lo**(-1 / 3), 0.03)
chk("  cubic arrangement N^(-1/3) for 1e26: 1/460,000,000 cm", 1 / 460e6, hi**(-1 / 3), 0.02)
print(f"  Thomson's gas bound 6e21 per cm3 against Maxwell's 19e18: ratio {6e21/19e18:.0f}; Thomson's diameter bound 2e-9 cm = 0.2 tenth-metres against Maxwell's 5.8-9.3 tenth-metres.")
print("  Thomson names Cauchy, Joule, Maxwell, Clausius, Herapath, Bernoulli, Cagniard de la Tour, Faraday, Regnault, Andrews; he names neither Loschmidt nor Stoney (OCR search and page images).")
print("\nFLAGS:", flags)
print("PASS")
