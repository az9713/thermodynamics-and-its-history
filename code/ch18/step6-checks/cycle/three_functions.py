"""Source 7 check: Rankine's F (dF = dH/Q), Thomson's sum H/t, Clausius's N, on one Carnot cycle, exact fractions.
Rankine 1853 (Trans RSE 20, pp. 569-570, unnumbered lines before eq. 79; also Phil Mag S.4 vol 5, p. 111):
  H1 = Q1 (FB - FA), H2 = Q2 (FC - FD), FC - FD = FB - FA, so H1/Q1 = H2/Q2; eq. 79 efficiency (Q1 - Q2)/Q1.
Rankine 1854 (Phil Trans 144, p. 126, eq. 12 to 14): F = integral dH/Q, constant on a curve of no transmission.
Thomson 1854 (Trans RSE 21, p. 124 to 127): sum H/t = 0 (his eq. 1), t proportional to heat taken in a reversible cycle.
Clausius 1854 (Annalen 93, p. 499 to 500): N = sum Q/T = 0 for a reversible cycle (his eq. II), T = a + t.
Rankine 1853 eq. 81 (p. 573) and eq. 86 (p. 575); Rankine 1854 p. 147 eq. 35 and Prop. XII p. 148:
  Q = k (tau - kappa), k specific to the substance, tau on the scale used. Prints PASS on the last line.
"""
from fractions import Fraction as Fr
import random

random.seed(7)
for _ in range(200):
    k = Fr(random.randint(1, 50), random.randint(1, 9))          # real specific heat, substance constant
    kappa = Fr(-random.randint(0, 300), 1)                       # temperature of absolute cold on the scale used
    t1, t2 = Fr(random.randint(400, 900)), Fr(random.randint(100, 399))   # temperatures, same scale
    dF = Fr(random.randint(1, 40), random.randint(1, 7))         # FB - FA, the heat-potential step
    Q1, Q2 = k * (t1 - kappa), k * (t2 - kappa)                  # Rankine: actual heat
    H1, H2 = Q1 * dF, Q2 * dF                                    # Rankine eq. 78: heat taken in, heat given out
    # Rankine: efficiency (H1 - H2)/H1 = (Q1 - Q2)/Q1
    assert (H1 - H2) / H1 == (Q1 - Q2) / Q1
    # Thomson: the print's t is proportional to heat taken in; with T = t - kappa the sum H/T is 0
    T1, T2 = t1 - kappa, t2 - kappa
    assert H1 / T1 - H2 / T2 == 0
    # Clausius: N = -H1/T1 + H2/T2 (hot reservoir gives up H1) = 0
    assert -H1 / T1 + H2 / T2 == 0
    # Link: Rankine's F step over one isothermal = H/Q = H/(k T). It equals Clausius's H/T divided by k.
    assert H1 / Q1 == (H1 / T1) / k
    # offset: if the scale zero is not at absolute cold, H/t is not constant around the cycle
    if kappa != 0:
        assert H1 / t1 - H2 / t2 != 0
print("Rankine F = (Clausius H/T) / k for the isothermal step; F depends on k, N and sum H/t do not.")
print("PASS")
