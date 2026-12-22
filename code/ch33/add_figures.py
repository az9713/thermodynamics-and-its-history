"""Place the source images and drawn figures in Chapter 33, with the Chapter 28 placement code."""

from pathlib import Path
from types import ModuleType

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_source = _path.read_text(encoding="utf-8")
for _old, _new in (('/ "ch28"', '/ "ch33"'), ("NUMBER = 28 ", "NUMBER = 33 "), ("([1-8])", "([1-9])"),
                   (r"[1-8]\b", r"[1-9]\b"), ("range(1, 9)", "range(1, 10)")):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
engine = ModuleType("figure_engine")
engine.__file__ = str(_path)
exec(compile(_source, str(_path), "exec"), engine.__dict__)

# Reader captions for manifest images.
engine.CAPTIONS = {
}

# Where each source image goes, inside the section that the manifest names.
engine.ANCHORS = {
}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "two-cavities.svg": (1, "#### 4. A modern proof",
        "Two closed cavities of different walls and shapes at one temperature, joined by a small window with a filter. An arrow for the intensity of each runs into the window.",
        "Modern reconstruction, a schematic of (33.13). The filter passes one frequency, one cone of directions and one polarization, and reflects the rest."),
    "two-cooling-laws.svg": (2, "#### 3. Why the table could not decide",
        "Emission against absolute temperature from 300 to 1500, on a logarithmic scale. The curves of the fourth power and of Dulong and Petit lie close together from 353 to 513 and part above; at 1500 they stand at 262 and 5680 times the value at 373.",
        "Modern reconstruction. Total emission of one surface by the fourth power (solid) and by Dulong and Petit’s $a^t$ with a = 1·0077 (dashed), both set to 1 at 373 degrees absolute. These are the two laws, not measurements. The hatched band is the range of Stefan’s first table."),
    "cylinder-pistons.svg": (3, "#### 4. The second paper: the fourth power",
        "A cylinder between a base B and a face G, drawn twice. First the piston S moves from B to the distance a. Then a second piston T shuts B off, and S moves on by x.",
        "Modern reconstruction of the cylinder of 1884, a schematic of (33.129). S is pushed by the pressure of the radiation behind it."),
    "receding-mirror.svg": (4, "#### 4. The modern proof: one reflection",
        "A ray strikes a mirror at the angle theta to the normal and leaves at the angle theta prime, while the mirror recedes with the speed v.",
        "Modern reconstruction, the geometry of (33.189). The ray from a receding mirror has a lower frequency. The angles are not to scale."),
    "scaled-curve.svg": (4, "#### 10. The temperature, and the law",
        "One curve of arbitrary shape, scaled to the temperatures T0, 1.2 T0 and 1.4 T0. The peaks move to shorter wavelengths and rise, along one dash-dot line.",
        "Modern reconstruction of (33.201), per unit wavelength. The shape is arbitrary and is not a law of radiation: the theorem fixes only how one curve follows from another. Wavelength times T is constant at the peak, and the height goes as the fifth power of T."),
    "two-maxima.svg": (5, "#### 6. Two maxima, the total, and the shape",
        "Two curves of the same radiation against wavelength at 1500 degrees absolute. The density per wavelength peaks at 1.93 micrometers, the density per frequency at 3.21.",
        "Modern reconstruction of (33.241) at 1500 degrees absolute with 14455 micrometer degrees, Paschen’s value of April 1899. Above, per unit wavelength; below, per unit frequency. Each curve is shown as a share of its own peak."),
    "reversed-wave.svg": (7, "#### 6. The oversight, 3 March 1898",
        "A resonator at the center of a mirror sphere, drawn twice. Forward, a wave leaves it and its moment dies down. Reversed, a wave closes in on it and its moment grows.",
        "Modern reconstruction, a schematic of (33.369). The moment of the reversed motion is that of the forward motion read backward in time. Rings and traces are not computed fields."),
    "entropy-slope.svg": (8, "#### 7. The equilibrium, and Wien's law",
        "Above, the entropy of one resonator against its energy, with a top at the energy b nu. Below, the slope of that curve, which falls through zero there.",
        "Modern reconstruction of (33.430) and its slope, in units of b and a. The slope is the inverse temperature; it vanishes at U = bν, the limit of infinite temperature."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
