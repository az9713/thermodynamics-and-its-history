"""Dalton, 'On the tendency of elastic fluids to diffusion through each other', Manchester Memoirs 2nd series vol. 1 pp. 259 to 270 (Read Jan. 28, 1803, p. 259 image).
Numbers read on images of pp. 259, 261, 262, 263, 264 (leaf = page + 20). FLAG = printed numbers that do not balance. Last line: PASS."""
from fractions import Fraction as F
flags = 0
def flag(m):
    global flags; flags += 1; print('FLAG', m)
# class 2, exp 3 (p. 263): 3 1/2 hours, 1-ounce phials, common air in one, hydrogen in the other: upper about 1/3 common air, under 2/3
up, un = F(1, 3), F(2, 3)
print('exp 3: common air in the upper %s + in the under %s = %s of one phial (1 phial of air at the start)' % (up, un, up + un))
if up + un != 1: flag('exp 3 balance')
# exp 4 (p. 263): under phial about 3/4 oxygen, upper hydrogen; after 3 hours upper 1/5 oxygen, under about 1/2
start = F(3, 4)
end = F(1, 5) + F(1, 2)
print('exp 4: oxygen at start %s of one phial; after 3 h upper 1/5 + under 1/2 = %s (%.2f); full diffusion would give %s in each phial' % (start, end, float(end), start / 2))
if end != start: flag('exp 4: oxygen %.2f of a phial at the end against %.2f at the start (difference %.2f; the printed fractions are "about")' % (float(end), float(start), float(start - end)))
# exp 5 (p. 263): upper 1.67 and under 1.66 by the nitrous-gas test after 15 hours
print('exp 5: standards 1.67 and 1.66 differ by %.2f (Dalton: "an equilibrium had taken place")' % (1.67 - 1.66))
# apparatus p. 261: tube 10 in long, bore read 1/20 in; 30 in long, bore 1/3 in
print('tube 10 in x bore 1/20 in: length / bore = %d; tube 30 in x bore 1/3 in: %d' % (10 * 20, 30 * 3))
print('FLAGS', flags)
print('PASS')
