"""Chapter 38: the Chapter 28 script, which takes the chapter data from the add_figures.py beside this file.

One test is added: the check fails if the page has a MathJax error element or red formula code.
An unknown command in a formula is not an error element; MathJax sets its source in red.
"""

from pathlib import Path
import runpy

PATH = Path(__file__).resolve().parents[1] / "ch28" / "render_check.py"
RED = ("""mathErrors: [...document.querySelectorAll('mjx-merror, [data-mjx-error], [data-mml-node="merror"], """
       """mjx-container [fill="red"], mjx-container [stroke="red"], mjx-container [mathcolor="red"]')]"""
       """.map(item => item.getAttribute("data-mjx-error") || "red formula code in: " """
       """+ (item.closest("p, li, td, figcaption")?.innerText || "a display").slice(0, 120)),""")

source = PATH.read_text(encoding="utf-8")
old = 'INSPECT = INSPECT.replace("fig27-", f"fig{NUMBER}-")'
assert source.count(old) == 1
source = source.replace(old, old + "\nINSPECT, changed = re.subn(r\"mathErrors: \\[.*\\),\", lambda m: RED, INSPECT)"
                        "\nassert changed == 1")
exec(compile(source, str(PATH), "exec"), {"__file__": str(PATH), "__name__": __name__, "__doc__": __doc__,
                                          "re": __import__("re"), "RED": RED})
