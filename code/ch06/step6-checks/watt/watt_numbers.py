"""Number checks for Watt PT 74 (1784) pp. 329-353 and Priestley PT 73 (1783) pp. 398-434.
Inputs are copied from the page images. Run: python -X utf8 -I watt_numbers.py
A printed-versus-computed difference prints FLAG (not a failure). Last line: PASS."""
from fractions import Fraction as F

flags = []


def chk(name, printed, computed, tol=F(1, 10**6)):
    printed, computed = F(printed), F(computed)
    ok = abs(printed - computed) <= tol
    print(f"{'ok  ' if ok else 'FLAG'} {name}: printed {float(printed):.6g}, computed {float(computed):.6g}")
    if not ok:
        flags.append(name)


# --- Watt p.347-348 (Lavoisier-Laplace calorimeter numbers as Watt quotes them)
chk("W p.348 68.634 oz ice x 135 = 9265.590 (printed 9265,590)", F("9265.590"), F("68.634") * 135)
chk("W p.348 29.547 oz ice x 135 = 3988.845 (printed 3988,845)", F("3988.845"), F("29.547") * 135)
chk("W p.348 nitre+sulphur: half of 68.634 = 34.317 (printed 34,317)", F("34.317"), F("68.634") / 2)
# --- Watt p.349-350
chk("W p.350 576 grains / 4.8 = 120 grains of inflammable air (printed 120)", 120, F(576) / F("4.8"))
chk("W p.350 29.547/2 = 14.7735 oz ice (printed 14,773)", F("14.773"), F("29.547") / 2, tol=F(1, 1000))
# --- Watt pp.350-351 (charcoal)
fixed, deph = F("3.6715"), F("3.3167")
gain = fixed - deph
chk("W p.351 fixed minus dephlogisticated = 0.3548 oz (inferred; printed values 3,6715 and 3,3167)", F("0.3548"), gain)
chk("W p.351 phlogiston 0.3548/3.3167 x 576 grains (printed 61,5)", F("61.5"), gain / deph * 576, tol=F(1, 20))
print(f"     W p.351 phlogiston computed {float(gain/deph*576):.4f} grains; 61.5 differs by {float(gain/deph*576-F('61.5')):.4f}")
# --- Watt nitrous-acid experiment (section 10, p.340-341 as read from image)
chk("W s.10 proportion 352 : 120 :: 1395 : x gives x = 475.57 (printed 475)", 475, F(120) * 1395 / 352, tol=F(1, 1))
# --- Watt s.12: acid of 10 grains of spirit of nitre (105 grains hold the acid of 60 grains nitre)
chk("W s.12 10 x 60/105 = 5.714 grains of nitre (printed 5,7)", F("5.7"), F(10) * 60 / 105, tol=F(1, 20))
# --- Watt, letter of 1 Dec 1783 (Muirhead 1846 p.37): 50 ounce measures at specific gravity 1/700 of water; one ounce measure of water = 480 grains (troy ounce, Priestley/Watt unit)
chk("M p.37 50 om x 480/700 = 34.29 grains (printed 34 grains)", 34, F(50) * 480 / 700, tol=F(1, 2))
# --- Watt 2 oz = 960 grains; 1 oz = 480 grains; 2 drams = 120 grains (troy)
chk("W 2 oz troy = 960 grains", 960, 2 * 480)
chk("W 2 drams = 120 grains (60 grains per dram)", 120, 2 * 60)
# --- Priestley p.399-402 trials on reducing minium in inflammable air
print(f"     P p.402 101 ounce measures reduced to 2: absorbed {101-2} = {float(F(99,101))*100:.2f} percent (Watt p.330: 99 absorbed, 2 left)")
chk("P p.402 absorbed 101 - 2 = 99", 99, 101 - 2)
# --- Priestley pp.421-427 weights. 1 ounce weight of air = 800 ounce measures (p.421); 480/800 = 0.6 grain
grain_per_om = F(480, 800)
chk("P p.421 one ounce measure of air = 480/800 grain = 0.6 grain", F("0.6"), grain_per_om)
# first process p.424
water1 = 480 + 4 * 24 + 12  # 1 oz 4 dwt 12 gr
air1 = 741 * grain_per_om
printed_air1 = 18 * 24 + 12
chk("P p.424 741 om x 0.6 grain = 18 dwt 12 gr (printed 18 dwts 12 grs = 444 grains)", printed_air1, air1, tol=F(1))
print(f"     P p.424 as printed 'six grains to one ounce measure' gives 741 x 6 = {741*6} grains = 9 oz 5 dwt 6 gr, not 18 dwt 12 gr; 0.6 grain per om (6 grains per 10 om) gives {float(air1):.1f}")
chk("P p.424 air/water = 444/588 about three-fourths (printed 'three-fourths')", F(3, 4), F(printed_air1, water1), tol=F(1, 50))
# second process
water2 = 15 * 24 + 18
air2 = 556 * grain_per_om
printed_air2 = 13 * 24 + 21
chk("P p.424 556 om x 0.6 = 13 dwt 21 gr (printed 333 grains)", printed_air2, air2, tol=F(1))
chk("P p.424 ratio air:water printed 111 to 116, computed 333:378 = 111:126", F(111, 116), F(printed_air2, water2), tol=F(1, 1000))
print(f"     P p.424 333:378 reduces to {F(printed_air2, water2)} = 111:126; printed second term 116; 'nearly nine to ten' = {float(F(9,10)):.3f}, computed {float(F(printed_air2, water2)):.3f}")
# p.425 last process
wloss = 12 * 24 + 4
airm = 173 * grain_per_om
printed_air3 = 4 * 24 + 3
water_out = 8 * 24 + 3
total_printed = 12 * 24 + 14
chk("P p.425 173 om x 0.6 = 4 dwt 3 gr (printed 99 grains)", printed_air3, airm, tol=F(1))
chk("P p.425 air 4 dwt 3 gr + water 8 dwt 3 gr = 12 dwt 14 gr (printed 302 grains)", total_printed, printed_air3 + water_out, tol=F(1))
chk("P p.425 total 12 dwt 14 gr minus original 12 dwt 4 gr = 10 grains (printed 'ten grains')", 10, total_printed - wloss)
# p.421: retort weight changes
print("     P p.421 'nearly an ounce weight of air, or 800 ounce measures': 800 x 0.6 = 480 grains = 1 ounce troy")
# p.423 water to air ratio
print("     P p.423 'between 500 and 600 ounce measures from one of water' : 500-600 om x 0.6 = 300-360 grains; one ounce measure of water = 480 grains; ratio %.3f to %.3f ('about three-fourths')" % (300/480, 360/480))
print("     P p.423 'very little less than nine-tenths of the weight of the water in air'")

print("flags:", len(flags))
for f in flags:
    print("  FLAG item:", f)
print("PASS")
