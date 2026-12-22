"""Place the source images and drawn figures in Chapter 29, with the Chapter 28 placement code."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_spec = spec_from_file_location("figure_engine", _path)
engine = module_from_spec(_spec)
_spec.loader.exec_module(engine)

engine.CHAPTER = _path.parents[2] / "ch29"
engine.NUMBER = 29

# Reader captions for manifest images. An image that is absent here takes the manifest text.
engine.CAPTIONS = {}

# Where each source image goes, inside the section that the manifest names.
# "### Heading": after that heading line. "<### Heading": before it. "@29.86": after that display equation.
# Every image needs an entry: the run fails without one.
engine.ANCHORS = {}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "timeline.svg": (0, "<### Starting quantities",
        "Vertical timeline from Pfeffer’s book of 1877 to Arrhenius’s paper of 1889.",
        "Modern reconstruction. The dated works and acts of this chapter. Entries known only to the year stand beside the middle of that year. Positions are to scale in time; the labels are spread to stay legible."),
    "two-rates.svg": (2, "<### Consequence",
        "Two pairs of rate curves against temperature, one pair for each choice of a common factor h(T). The logarithm of their ratio is the same curve for both choices.",
        "Modern reconstruction with illustrative functions, not data. Two different common factors h(T) give different forward and backward rate constants and the same ratio K(T), here the N₂O₄ curve with q = 12,900 calories."),
    "n2o4.svg": (3, "<### Consequence",
        "ln K against 1000/T for dinitrogen tetroxide: two points from vapour densities, the line through them, and a slightly flatter line from calorimetry.",
        "Modern reconstruction. ln K (mol/L) from Deville and Troost’s densities 2.65 at 26.7 °C and 1.65 at 111.3 °C, with the slope −q/R and R = 2 cal/(mol K) as in the print. The line through both points gives q near 12,900 calories; Berthelot and Ogier’s heats give near 12,500. No uncertainties are known for either."),
    "hydrate-work.svg": (5, "<### Consequence",
        "Work of the hydrate exchange against temperature, crossing zero at 50.4 degrees Celsius, from vapour tensions and from the straight-line formula.",
        "Modern reconstruction of van ’t Hoff’s numbers. Work 2T ln(S″/S′) from the tensions at 40.2, 50.4 and 60 °C, and the line q(1 − T/P) with q = 2860 and P = 323.4 K. The two agree in sign; at 60 °C they differ by about 39 calories."),
    "two-cylinders.svg": (6, "<### Consequence",
        "Scheme of the reversible cycle with two cylinders, and a pressure–volume plot in which the gas work and the solution work are two equal areas.",
        "Modern reconstruction of the two-cylinder cycle. Gas and solution at two concentrations in Henry’s ratio. Releasing and redissolving at fixed concentration cancel; the gas expansion and the removal of water must then give equal work, so pressure times volume is the same for the gas and for the dissolved gas, and both lie on one curve. Illustrative values: expansion factor 2, solution volume 2.5 times the gas volume."),
    "pfeffer-sugar.svg": (7, "<### Consequence",
        "Pfeffer’s seven osmotic pressures of 1 per cent cane sugar solution against temperature, beside the gas-law line.",
        "Modern reconstruction. Pfeffer’s seven readings (cm of mercury divided by 76) and the gas-law line for the same number of molecules, computed from 1 g sugar in 100.6 cm³ and hydrogen at 0.08956 g per litre. No uncertainties are known."),
    "seven-comparisons.svg": (8, "<### Consequence",
        "Coefficients computed from the i values beside the coefficients found, for six of the seven comparisons, and the near-constant quantities of Ostwald’s zinc sulphide runs.",
        "Modern reconstruction of the seven comparisons of 1887 (pp. 505–508). Above: coefficient computed from the i values beside the one found. For cases 1 and 3 the comparison value is the simple coefficient of Guldberg and Waage’s formula. Below: case 4, where the test is that a quantity stays constant on dilution."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
