"""Constants and unit conversions for chapter 29. Import from the episode scripts."""
import math

# Modern values
R = 8.314462618            # J/(mol K)
G0 = 9.80665               # N per kilogram-force
ATM = 101325.0             # Pa
MMHG = 133.322387415       # Pa
T0 = 273.15                # K at 0 degrees Celsius
CAL = 4.184                # J per thermochemical calorie
J_MECH = 4184.0 / G0       # kgf m per kilocalorie, modern value

# Printed values of van 't Hoff, kept apart from the modern ones
R_H = 845.05               # kgf m per kg-molecule per degree (S p. 13)
R_H_1887 = 845.05          # also printed in Z p. 491
T0_H = 273.0               # his zero
ALPHA_H = 0.00367          # his expansion coefficient
J_H_1885 = 423.55          # kgf m per calorie unit (S p. 46, A = 1/423.55)
J_H = 423.0                # A = 1/423
RHO_H2_A = 0.08956         # g/L, hydrogen at 0 C and 1 atm, as printed in one place
RHO_H2_B = 0.08958         # g/L, as printed in another


def kelvin(celsius, zero=T0):
    return celsius + zero


def mmhg_to_pa(mm):
    return mm * MMHG


def atm_to_pa(atm):
    return atm * ATM


def his_R_to_si(r_h=R_H):
    """kgf m per (kg-molecule degree) to J/(mol K)."""
    return r_h * G0 / 1000.0


if __name__ == "__main__":
    assert math.isclose(his_R_to_si(), 8.2871, abs_tol=1e-4)
    assert math.isclose(R * 1000 / G0, 847.84, abs_tol=0.01)
    assert math.isclose(J_MECH, 426.65, abs_tol=0.01)
    assert math.isclose(mmhg_to_pa(760), ATM, rel_tol=1e-6)
    assert kelvin(6.8) == 6.8 + 273.15
    print("PASS")
