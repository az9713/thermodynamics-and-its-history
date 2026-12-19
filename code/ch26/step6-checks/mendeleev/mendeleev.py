"""Source arithmetic for Mendeleev's measurements and gas-law normalizations."""

from datetime import date, timedelta
from math import pi
from statistics import mean


def main():
    meniscus = pi * 0.1942**2 * 0.143 / 3
    volume = 1.8493 + 9.97 * 0.01183 + meniscus
    expanded_volume = volume * (1 + 0.0000277 * (130.8 - 15.2))
    corrected_volume = expanded_volume * (1 + 1.74 * 0.00004)
    assert round(meniscus, 5) == 0.00565
    assert round(volume, 4) == 1.9729
    assert round(corrected_volume, 4) == 1.9793
    ether_densities = ((1.6364 - 0.0011) / 2.6873, (1.0813 - 0.0156) / 1.7523)
    assert tuple(round(density, 4) for density in ether_densities) == (0.6085, 0.6082)
    print(f"1861 pp. 5–8: meniscus {meniscus:.8f} cm³; water {volume:.6f} → "
          f"{corrected_volume:.6f} cm³; ether densities "
          f"{ether_densities[0]:.6f}, {ether_densities[1]:.6f} g/cm³")

    # Kopp volume coefficients printed by Mendeleev, with V(0) normalized to 1.
    c1, c2, c3 = 0.0014803, 0.000003503, 0.00000002701
    for t in (133, 190):
        v = 1 + c1*t + c2*t**2 + c3*t**3
        slope = c1 + 2*c2*t + 3*c3*t**2
        print(f"1861 p. 10: relative expansivity at {t}°C = {slope/v:.6f} K⁻¹")
    assert abs(5.35 / 0.0280 - 191) < 0.1
    silicon_chloride_zero = 20.4 + 2.72 / 0.0142
    assert round(silicon_chloride_zero) == 212
    print(f"1870 pp. 620–621: a² zeros water {15.33/0.0282:.2f}, "
          f"ether {5.35/0.0280:.2f}, silicon chloride {silicon_chloride_zero:.2f} °C")

    # Original fragment §20 table: M in mg, P in metres of mercury, V in litres.
    # This pressure/volume/mass assignment checks the transcribed scale.
    gases = [
        ("H2", 2, 89.578, 273.15, 16098),
        ("N2", 28, 1256.2, 272.5, 16085),
        ("O2", 32, 1429.8, 272.5, 16020),
        ("CO", 28, 1251.7, 272.6, 16032),
        ("CO2", 44, 1977.4, 269.5, 15939),
        ("air", 28.836, 1293.2, 272.5, 16079),
    ]
    for gas, molecular_weight, mass, origin, printed in gases:
        calculated = mass * origin / (molecular_weight * 0.76)
        assert abs(calculated - printed) < 3
        print(f"1875 §20 K₀ {gas:<3} calculated {calculated:.2f}, printed {printed}")

    pascals_per_m_hg = 133_322.0
    cubic_metres_per_litre = 0.001
    mg_per_g = 1000
    mol_per_kmol = 1000
    mean_k0 = mean(row[-1] for row in gases)
    table_r = pascals_per_m_hg * cubic_metres_per_litre * mg_per_g / mean_k0
    physical_society_r = 62 * pascals_per_m_hg * cubic_metres_per_litre / mol_per_kmol
    nature_r = 845 * 9.80665 / mol_per_kmol
    assert 8.30 < table_r < 8.32
    assert round(physical_society_r, 3) == 8.266
    assert round(nature_r, 3) == 8.287
    print(f"R, J mol⁻¹ K⁻¹: Physics Society transcript {physical_society_r:.5f}, "
          f"book's six-K₀ mean {table_r:.5f}, Nature 1877 p. 499 {nature_r:.5f}")

    dates = [
        (date(1874, 9, 12) + timedelta(days=12), "Thursday"),
        (date(1874, 9, 17) + timedelta(days=12), "Tuesday"),
        (date(1877, 3, 22), "Thursday"),
        (date(1877, 4, 5), "Thursday"),
    ]
    for event, weekday in dates:
        assert event.strftime("%A") == weekday
        print(f"{event.isoformat()} {weekday}")
    print("PASS")


if __name__ == "__main__":
    main()
