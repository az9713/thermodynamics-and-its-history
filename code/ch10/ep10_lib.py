"""Shared helpers of the episode scripts ep101_numbers.py to ep105_numbers.py (chapter 10, episodes 10.1 to 10.5).
Standard library only (the scripts import SymPy themselves where a derivation is checked).
A bound is the worst case over the corners of the box of half-units of EVERY printed input of the quantity, never the half-unit of
the result. An input that is a definition or a count (a factor of a formula, a number of volumes that the author sets as a ratio)
is given as a tuple (value, 0) and the script says so at the call. A printed whole number that is a measured quantity has the
half-unit 0.5 (derived from its digits by hw). Flags of a printed number against a computed number:
  H = inside the half-unit of the printed digits (a rounding of the computed value),
  U = inside one unit but outside the half-unit (a truncation or a near miss),
  D = inside the bound of the inputs.
A comparison with none of the three is a real difference."""
import calendar
import itertools
from datetime import date
from fractions import Fraction as F

N = [0]
NOTES = []


def _eq(a, b, tol):
    """a equals b: numbers within tol, containers item by item, anything else by =="""
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_eq(a[k], b[k], tol) for k in a)
    if isinstance(a, (tuple, list)) and isinstance(b, (tuple, list)):
        return len(a) == len(b) and all(_eq(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, (bool, str)) or isinstance(b, (bool, str)):
        return a == b
    try:
        return abs(F(a) - F(b)) <= F(tol)
    except (TypeError, ValueError):
        return a == b


def chk(label, got, want, tol=0):
    N[0] += 1
    assert _eq(got, want, tol), "FAIL %s: got %r want %r tol %r" % (label, got, want, tol)


def truth(label, cond):
    N[0] += 1
    assert cond, "FAIL " + label


def decimals(s):
    s = str(s).replace(",", ".")
    return len(s.split(".")[1]) if "." in s else 0


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    return F(1, 2) * F(1, 10 ** decimals(s))


def _vals(ins):
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0]))
            halves.append(F(x[1]))
        else:
            vals.append(D(x))
            halves.append(hw(x))
    return vals, halves


def bound(fn, ins):
    """(centre, lo, hi) of fn over the box of half-units of all inputs"""
    vals, halves = _vals(ins)
    free = [i for i, h in enumerate(halves) if h != 0]
    c = fn(*vals)
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def prec_all(label, printed, fn, ins, expect):
    """compare a printed number with fn(inputs); expect is the string of flags that must hold ('' = real difference)"""
    N[0] += 1
    c, lo, hi = bound(fn, ins)
    p = D(printed)
    hp = hw(printed)
    d = c - p
    got = ""
    if abs(d) <= hp:
        got += "H"
    elif abs(d) <= 2 * hp:
        got += "U"
    if lo <= p <= hi:
        got += "D"
    assert got == expect, "FAIL prec_all %s: flags %r expected %r (diff %g, bound %g to %g)" % (label, got, expect, float(d), float(lo), float(hi))
    NOTES.append((label, str(printed), float(c), float(d), float(lo), float(hi), got))
    return c, lo, hi


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (b - a).days


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    mo = 0
    while add_ym(d1, y, mo + 1) <= d2:
        mo += 1
    return y, mo, (d2 - add_ym(d1, y, mo)).days


def pc(x):
    """a Fraction as a float"""
    return float(x)


def finish(name):
    print("%s: %d checks" % (name, N[0]))
    print("PASS")
