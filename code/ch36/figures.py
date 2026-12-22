"""Draw the Chapter 36 figures as dark SVG files.

Usage: python -X utf8 code/ch36/figures.py [output-folder] [--png FOLDER] [--only name,name]

The style and the command line are those of code/ch35/figures.py. The data are taken from the
section scripts beside this file; each take is checked.
"""

from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
_argv = sys.argv
if len(_argv) == 1 or _argv[1].startswith("--"):
    _argv = [_argv[0], str(HERE.parents[2] / "ch36/fig"), *_argv[1:]]
_spec = spec_from_file_location("older", HERE.parents[1] / "ch35" / "figures.py")
older = module_from_spec(_spec)
sys.argv = _argv
_spec.loader.exec_module(older)
ARGS, style, save = older.ARGS, older.style, older.save
style.plt.rcParams["svg.hashsalt"] = "ch36"
plt, np, figure = style.plt, style.np, style.figure
TEXT, ORANGE, TEAL, MUTED, GRID = style.TEXT, style.ORANGE, style.TEAL, style.MUTED, style.GRID


def section(name):
    """The names that a section script defines; its printed output is dropped."""
    space = {"__name__": "older"}
    path = HERE.parent / f"{name}.py"
    with redirect_stdout(StringIO()):
        exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), space)
    return space


def two_laws():
    """36.1: density per frequency at 300 degrees, equal shares (36.1) and Planck's law."""
    d = section("ep361_resonators")
    h, k, c, T = d["h"], d["k"], d["c"], d["T"]
    assert T == 300 and abs(d["cut"] - 2.71) < 0.02
    nu = np.logspace(10, 15, 1500)
    classical = 8 * np.pi * nu**2 * k * T / c**3
    planck = 8 * np.pi * h * nu**3 / c**3 / np.expm1(h * nu / (k * T))
    green = c / 0.5e-4  # 0.5 micrometre
    x = np.linspace(0, green, 20001)
    assert abs(np.sum(8 * np.pi * k * T / c**3 * ((x[1:] + x[:-1]) / 2)**2 * np.diff(x)) - d["cut"]) < 1e-4
    fig, ax = figure(4.6)
    ax.loglog(nu, classical, color=ORANGE, ls="--", lw=2, label="equal shares, (36.1)")
    ax.loglog(nu, planck, color=TEAL, lw=2.2, label="Planck's law")
    ax.axvline(green, color=MUTED, lw=1, ls=":")
    ax.text(green * 0.8, 4e-18, "wavelength\n0.5 µm", ha="right", va="bottom", color=MUTED, fontsize=10)
    onepercent = 0.020 * k * T / h  # h nu/kT = 0.020: the two laws differ by 1 percent
    assert abs(c / onepercent - 0.245) < 3e-3 and abs(np.expm1(0.020) / 0.020 - 1.01) < 1e-3
    ax.axvline(onepercent, ymax=0.76, color=MUTED, lw=1, ls=":")  # ends below the legend
    ax.text(onepercent * 1.25, 1e-17, "wavelength\n0.24 cm", ha="left", va="bottom", color=MUTED, fontsize=10)
    ax.set_xlim(1e10, 1e15)
    ax.set_ylim(1e-23, 1e-12)
    ax.set_xlabel(r"frequency $\nu$ (1/s)")
    ax.set_ylabel(r"$u_\nu$ (erg s/cm$^3$), $T=300$ K")
    ax.legend(loc="upper left")
    save(fig, "two-laws.svg")


def eight_octants():
    """36.2: one triple of positive numbers and its seven mirror images."""
    d = section("ep362_modes")
    assert abs(d["whole"] / d["count"](40)[0] / 8 - 1) < 0.08
    az, el = np.radians(32), np.radians(22)
    right = np.array([-np.cos(az), np.sin(az), 0])
    up = np.array([-np.sin(el) * np.sin(az), -np.sin(el) * np.cos(az), np.cos(el)])
    view = np.cross(right, up)  # toward the reader
    flat = lambda p: (np.asarray(p) @ right, np.asarray(p) @ up)
    fig, ax = figure(4.9)
    ax.set_aspect("equal")
    ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 400)
    for i, j in ((0, 1), (1, 2), (2, 0)):
        ring = np.zeros((400, 3))
        ring[:, i], ring[:, j] = np.cos(t), np.sin(t)
        ax.plot(*flat(ring), color=GRID, lw=1.2)
    s = np.linspace(0, np.pi / 2, 60)
    z = 0 * s
    edge = np.vstack((np.column_stack((np.cos(s), np.sin(s), z)), np.column_stack((z, np.cos(s), np.sin(s))),
                      np.column_stack((np.sin(s), z, np.cos(s)))))
    ax.fill(*flat(edge), fc=ORANGE, alpha=0.28, ec="none")
    ax.plot(*flat(edge), color=ORANGE, lw=1.8)
    for axis, name in enumerate((r"$\xi$", r"$\eta$", r"$\zeta$")):
        tip = np.eye(3)[axis] * 1.4
        ax.plot(*flat([-tip, tip]), color=MUTED, lw=1)
        ax.text(*flat(tip * 1.1), name, ha="center", va="center", fontsize=13)
    point = np.array([0.50, 0.62, 0.60])
    point /= np.linalg.norm(point)
    spots = []
    for signs in np.array([(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)]):
        image = point * signs
        x, y = flat(image)
        spots.append((x, y))
        first = bool((signs > 0).all())
        ax.plot(x, y, "o" if first else "s", ms=10 if first else 8, mew=1.8,
                mfc=ORANGE if first else style.BG, mec=ORANGE if first else TEAL,
                alpha=1 if view @ image > 0 else 0.45, zorder=5 if view @ image > 0 else 0.5)
    gaps = [np.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(spots) for b in spots[i + 1:]]
    assert min(gaps) > 0.12, min(gaps)
    assert view @ point > 0
    ax.plot([], [], "o", ms=10, color=ORANGE, label="all three numbers positive: counts")
    ax.plot([], [], "s", ms=8, mfc=style.BG, mec=TEAL, mew=1.8, label="seven images, the same vibration (faint: far side)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.14))
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.85, 1.5)  # room between the axis, the legend and the mark below
    save(fig, "eight-octants.svg")


def smooth_and_jump():
    """36.3: final energy of the oscillator against omega tau, smooth pulse and pulse with a jump."""
    d = section("ep363_slow")
    assert abs(d["smooth"] / d["kink"] - 2.05e-6) < 1e-8
    x = np.linspace(0, 12, 1200)
    smooth = np.pi**2 * np.exp(-2 * x)
    jump = 1 / (1 + x**2)
    at = lambda y: float(np.interp(10, x, y))
    assert abs(at(smooth) / d["smooth"] - 1) < 2e-3 and abs(at(jump) / d["kink"] - 1) < 2e-3
    fig, ax = figure(4.6)
    ax.semilogy(x, jump, color=ORANGE, ls="--", lw=2, label=r"force with a jump: $1/(1+\omega^2\tau^2)$")
    ax.semilogy(x, smooth, color=TEAL, lw=2.2, label=r"smooth force: $\pi^2e^{-2\omega\tau}$")
    ax.axvline(10, ymax=0.77, color=MUTED, lw=1, ls=":")  # ends below the legend
    ax.plot([10, 10], [d["kink"], d["smooth"]], "o", color=TEXT, ms=6)
    ax.text(9.75, 1.8e-2, "$9.9\\times10^{-3}$", ha="right", va="bottom", fontsize=10)
    ax.text(9.75, d["smooth"], "$2.0\\times10^{-8}$", ha="right", va="top", fontsize=10)
    ax.set_xlim(0, 12)
    ax.set_ylim(1e-10, 1e4)
    ax.set_xlabel(r"$\omega\tau$ (no unit)")
    ax.set_ylabel(r"energy in units of $F_0^2\tau^2/2m$")
    ax.legend(loc="upper right")
    save(fig, "smooth-and-jump.svg")


def volume_slope():
    """36.4: ln(1 + nbar)/nbar against h nu/kT, with the four values of the table."""
    x = np.logspace(np.log10(0.05), np.log10(8), 800)
    ratio = lambda nbar: np.log1p(nbar) / nbar
    table = ((0.01, 4.62, 0.995), (0.1, 2.40, 0.953), (1, 0.693, 0.693), (10, 0.095, 0.240))
    fig, ax = figure(4.4)
    ax.semilogx(x, ratio(1 / np.expm1(x)), color=ORANGE, lw=2.2)
    ax.axhline(1, color=TEAL, lw=1.4, ls="--")
    ax.text(0.055, 1.02, "independent points: 1", color=TEAL, fontsize=10, va="bottom")
    for nbar, at, value in table:
        xi = np.log1p(1 / nbar)
        assert abs(xi - at) < 6e-3 and abs(ratio(nbar) - value) < 6e-4
        ax.plot(xi, ratio(nbar), "o", color=TEXT, ms=7)
        below = nbar >= 1
        offset = (9, -4) if below else (7, -32) if nbar == 0.1 else (2, -13)  # 0.1: clear of the curve
        ax.annotate(rf"$\bar n={nbar:g}$" + f"\n{value:.3f}", (xi, ratio(nbar)), xytext=offset,
                    textcoords="offset points", ha="left" if below or nbar == 0.1 else "center", va="top",
                    fontsize=10)
    ax.set_xlim(0.05, 8)
    ax.set_ylim(0, 1.15)
    ax.set_xticks([0.1, 0.3, 1, 3, 8], ["0.1", "0.3", "1", "3", "8"])
    ax.minorticks_off()
    ax.set_xlabel(r"$h\nu/kT$ (no unit)")
    ax.set_ylabel(r"$\ln(1+\bar n)/\bar n$")
    save(fig, "volume-slope.svg")


def two_metals():
    """36.5: stopping potential against frequency for two metals. A prediction, no measured points."""
    d = section("ep365_electron")
    volts, slope = d["volts"], d["slope"]
    assert abs(slope / 4.21e-15 - 1) < 2e-3
    fig, ax = figure(4.8)
    ax.axhline(0, color=MUTED, lw=1)
    for name, work, color, ls in (("metal 1: $P/e=1$ V", 1.0, ORANGE, "-"), ("metal 2: $P/e=2$ V", 2.0, TEAL, "-.")):
        nu0 = work / slope
        assert abs(volts(nu0, work)) < 1e-9
        above = np.array([nu0, 1.4e15])
        below = np.array([0, nu0])
        ax.plot(above / 1e14, [volts(v, work) for v in above], color=color, ls=ls, lw=2.2, label=name)
        ax.plot(below / 1e14, [volts(v, work) for v in below], color=color, ls=":", lw=1.4)
        ax.plot(nu0 / 1e14, 0, "o", color=color, ms=7)
    ax.text(2.2, 0.15, r"$\nu_1$", ha="right", va="bottom", color=ORANGE)
    ax.text(4.9, -0.15, r"$\nu_2$", ha="left", va="top", color=TEAL)
    ax.text(13.8, -1.75, "prediction of 1905;\nnot measured in the paper", ha="right", va="bottom",
            fontsize=10, color=MUTED)
    ax.set_xlim(0, 14)
    ax.set_ylim(-2.2, 5.2)
    ax.set_xlabel(r"frequency $\nu$ ($10^{14}$ per second)")
    ax.set_ylabel("stopping potential (volts)")
    ax.legend(loc="upper left")
    save(fig, "two-metals.svg")


def whole_multiples():
    """36.6: weights of one resonator at whole multiples, h nu = kT and 5 kT, beside the classical curve."""
    d = section("ep366_multiples")
    fig, axes = style.plt.subplots(2, 1, figsize=(style.WIDTH, 5.6), layout="constrained", sharex=True)
    e = np.linspace(0, 10.6, 600)
    for ax, x, printed in zip(axes, (1.0, 5.0), (0.582, 0.0339)):
        mean = x / d["expm1"](x)  # U/kT; the script checks the same value
        assert abs(mean - printed) < 5e-4
        ax.plot(e, np.exp(-e), color=TEAL, ls="--", lw=1.8, label="every energy (classical)")
        at = np.arange(0, 10.6, x)
        ax.vlines(at, 0, np.exp(-at), color=ORANGE, lw=3)
        ax.plot(at, np.exp(-at), "o", color=ORANGE, ms=7, label=r"only $0,\ \varepsilon,\ 2\varepsilon,\ldots$")
        ax.axvline(mean, color=ORANGE, lw=1.2, ls=":")
        ax.axvline(1, color=TEAL, lw=1.2, ls="-.")
        u = f"{mean:.2f}" if mean > 0.1 else f"{mean:.3f}"
        ax.set_title(rf"$h\nu={x:g}\,kT$: mean ${u}\,kT$, classical $1\,kT$", fontsize=10.5)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_ylim(0, 1.12)
        ax.set_xlim(-0.2, 10.6)
        ax.set_yticks([0, 0.5, 1])
    axes[0].legend(loc="upper right")
    axes[1].set_xlabel(r"energy of one resonator, $E/kT$")
    fig.supylabel(r"weight times $e^{-E/kT}$", fontsize=11)
    save(fig, "whole-multiples.svg")


def two_terms():
    """36.8: the two terms of (36.421) for one mode, in units of (h nu) squared."""
    d = section("ep368_energy")
    h, c, A, planck, B, h_k = d["h"], d["c"], d["A"], d["planck"], d["B"], d["h_k"]
    nu = 6e14
    for x in (0.2, np.log(2), 4.0):  # the plotted sum is the bracket of (36.421) per mode
        n = 1 / np.expm1(x)
        whole = B(nu, planck(nu, h_k * nu / x)) * c**3 / (8 * np.pi * nu**2 * (h * nu)**2)
        assert abs(whole / (n + n * n) - 1) < 1e-9
    x = np.linspace(0.05, 6, 900)
    n = 1 / np.expm1(x)
    fig, ax = figure(4.6)
    ax.semilogy(x, n, color=ORANGE, lw=2.2, label=r"first term: $\bar n$")
    ax.semilogy(x, n * n, color=TEAL, ls="--", lw=2.2, label=r"second term: $\bar n^2$")
    ax.axvline(np.log(2), color=MUTED, lw=1, ls=":")
    ax.plot(np.log(2), 1, "o", color=TEXT, ms=7)
    ax.text(np.log(2) + 0.15, 1.3, r"equal at $h\nu/kT=\ln 2$", fontsize=10, va="bottom")
    ax.set_xlim(0, 6)
    ax.set_ylim(5e-6, 6e2)
    ax.set_xlabel(r"$h\nu/kT$ (no unit)")
    ax.set_ylabel(r"term for one mode, in units of $(h\nu)^2$")
    ax.legend(loc="upper right")
    save(fig, "two-terms.svg")


def two_temperatures():
    """36.7: density per wavelength at 300 and 1700 degrees, equal shares and Planck's law."""
    d = section("ep367_lorentz")
    h, k, c = d["hP"], d["kB"], d["cl"]
    lam = np.logspace(np.log10(0.2), np.log10(200), 1500)  # micrometres
    cm = lam * 1e-4
    equal = lambda T, at=cm: 8 * np.pi * k * T / at**4
    planck = lambda T, at=cm: 8 * np.pi * h * c / at**5 / np.expm1(h * c / (at * k * T))
    half = 5e-5  # 0.5 micrometre
    assert abs(planck(300, half) / planck(1700, half) / d["pl"] - 1) < 1e-9
    assert abs(equal(300, half) / equal(1700, half) - 300 / 1700) < 1e-12
    fig, ax = figure(5.0)
    ax.axvspan(0.4, 0.7, color=GRID, alpha=0.7, zorder=0)
    ax.text(0.53, 3e-9, "visible", rotation=90, ha="center", va="bottom", fontsize=10)
    for T, color in ((1700, ORANGE), (300, TEAL)):
        ax.loglog(lam, equal(T), color=color, ls="--", lw=1.6, label=f"{T} K, equal shares")
        ax.loglog(lam, planck(T), color=color, lw=2.4, label=f"{T} K, Planck")
    ax.set_xlim(0.2, 200)
    ax.set_ylim(1e-9, 1e9)
    ax.set_xticks([0.5, 2, 10, 50, 200], ["0.5", "2", "10", "50", "200"])
    ax.set_xlabel("wavelength (µm)")
    ax.set_ylabel(r"$u_\lambda$ (erg/cm$^4$)")
    ax.legend(loc="upper right")
    save(fig, "two-temperatures.svg")


def mirror_faces():
    """36.9: the moving plate and the radiation on its two faces. A schematic, not to scale."""
    d = section("ep369_mirror")
    nu = d["c"] / 5e-5
    u = lambda v: d["planck"](v, 1700)
    assert d["gamma_formula"](u, nu) > 0  # the force is against the motion
    fig, ax = figure(4.2)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8.4)
    ax.axis("off")
    ax.add_patch(style.plt.Rectangle((4.75, 1.6), 0.5, 4.6, fc=MUTED, ec=TEXT, lw=1.2))

    def arrow(tail, head, color, lw):
        ax.annotate("", head, tail, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=16,
                                                   shrinkA=0, shrinkB=0))

    for y in (2.2, 3.5, 4.8):
        arrow((1.6, y), (4.7, y), TEAL, 1.6)
        arrow((8.4, y + 0.35), (5.3, y + 0.35), ORANGE, 4.5)
    arrow((4.0, 7.0), (6.3, 7.0), TEXT, 2)
    ax.text(5.15, 7.25, r"motion of the plate, $w$", ha="center", va="bottom", fontsize=11)
    ax.text(2.6, 5.75, "back face:\nless momentum\nper second", ha="center", va="bottom", fontsize=10.5,
            color=TEAL)
    ax.text(7.5, 5.75, "front face:\nmore momentum\nper second", ha="center", va="bottom", fontsize=10.5,
            color=ORANGE)
    arrow((5.9, 0.9), (3.9, 0.9), TEXT, 3)
    ax.text(5, 0.15, r"net force $\Gamma w$, against the motion", ha="center", va="bottom", fontsize=11)
    save(fig, "mirror-faces.svg")


FIGURES = (two_laws, eight_octants, smooth_and_jump, volume_slope, two_metals, whole_multiples,
           two_temperatures, two_terms, mirror_faces)

if __name__ == "__main__":
    ARGS.output.mkdir(parents=True, exist_ok=True)
    wanted = ARGS.only.split(",") if ARGS.only else None
    for draw in FIGURES:
        if not wanted or draw.__name__ in wanted:
            draw()
            print(draw.__name__, "PASS")
