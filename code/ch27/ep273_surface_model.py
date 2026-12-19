"""Check the drawn orientation and three-contact example in section 27.3."""

from itertools import product

from sympy import Matrix, Rational, Symbol, diff, expand, prod, simplify


def main():
    entropy, volume = Symbol("s"), Symbol("v")
    plane = 20 * entropy - 10 * volume + 7
    contacts = [(Rational(5, 2), 1), (Rational(7, 2), 3), (Rational(9, 2), 1)]
    residual = prod((entropy - s)**2 + (volume - v)**2 for s, v in contacts)
    energy = plane + residual

    contact_energies = []
    for s, v in contacts:
        state = {entropy: s, volume: v}
        assert energy.subs(state) == plane.subs(state)
        assert diff(energy, entropy).subs(state) == 20
        assert diff(energy, volume).subs(state) == -10
        contact_energies.append(energy.subs(state))
    assert contact_energies == [47, 47, 87]

    coordinates = Matrix([[1, 1, 1], [s for s, _ in contacts], [v for _, v in contacts]])
    fractions = Matrix([Rational(1, 6), Rational(1, 3), Rational(1, 2)])
    mixture = coordinates * fractions
    assert coordinates.det() == -4
    assert mixture == Matrix([1, Rational(23, 6), Rational(5, 3)])
    mixed_energy = Matrix(contact_energies).dot(fractions)
    assert mixed_energy == 67 == plane.subs({entropy: mixture[1], volume: mixture[2]})
    assert -mixed_energy == -67
    for s, v in product(range(1, 6), repeat=2):
        origin = {entropy: s, volume: v}
        assert energy.subs(origin) >= plane.subs(origin)
        assert -energy.subs(origin) <= -plane.subs(origin)

    shadow_plane = -plane
    assert diff(shadow_plane, volume) == 10
    assert diff(shadow_plane, entropy) == -20
    assert Matrix([-diff(plane, volume), diff(plane, entropy)]).jacobian([entropy, volume]).rank() == 0

    separation = Symbol("d")
    gas = plane.subs({entropy: contacts[0][0] + separation, volume: 1 + 2 * separation})
    liquid = contact_energies[0]
    assert simplify(gas - liquid) == 0
    gas = plane.subs({entropy: contacts[0][0] + separation, volume: 1 + separation})
    assert expand(gas - liquid) == 10 * separation
    assert gas.subs(separation, 0) == liquid

    print("PASS: three contacts, phase fractions, reflected support and coalescing endpoints")


if __name__ == "__main__":
    main()
