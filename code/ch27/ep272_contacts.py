"""Check the two contact states and local stability in Chapter 27.2."""

from pathlib import Path
import runpy

import sympy as sp


def main():
    source = Path(__file__).resolve().parent / "step6-checks" / "surfaces" / "surfaces.py"
    runpy.run_path(str(source), run_name="__main__")
    entropy, volume = sp.symbols("s v")
    plane = 20 * entropy - 10 * volume + 7
    energy = plane + (entropy - (2 + volume / 2))**2 + (volume - 1)**2 * (volume - 3)**2
    contacts = ((sp.Rational(5, 2), 1), (sp.Rational(7, 2), 3))
    for s, v in contacts:
        state = {entropy: s, volume: v}
        assert energy.subs(state) == plane.subs(state)
        assert sp.diff(energy, entropy).subs(state) == 20
        assert -sp.diff(energy, volume).subs(state) == 10
    midpoint = {entropy: 3, volume: 2}
    assert energy.subs(midpoint) == 48 and plane.subs(midpoint) == 47
    assert 20 * (contacts[1][0] - contacts[0][0]) == 20
    hessian = sp.hessian(energy, (entropy, volume))
    assert [hessian.det().subs(volume, v) for v in (1, 2, 3)] == [16, -8, 16]
    print("Chapter 27.2 intercept, entropy difference and quadratic stability: PASS")


if __name__ == "__main__":
    main()
