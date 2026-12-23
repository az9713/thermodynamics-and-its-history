"""Check the locally served Chapter 27 HTML and its MathJax rendering."""

from pathlib import Path
import runpy


INSPECT = r"""() => {
  const style = getComputedStyle(document.body);
  const width = document.body.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight);
  const displays = [...MathJax.startup.document.math].filter(item => item.display);
  const wideEquations = [];
  for (const equation of displays) {
    const container = equation.typesetRoot;
    const svg = container?.querySelector("svg");
    if (!svg) continue;
    const size = Math.max(svg.getBoundingClientRect().width, parseFloat(getComputedStyle(svg).minWidth) || 0);
    if (size > width + 1) {
      const tag = (equation.math.match(/\\tag\{([^}]*)\}/) || [])[1];
      wideEquations.push({tag, width: Math.round(size), contained: container.scrollWidth > container.clientWidth});
    }
  }
  const column = document.body.getBoundingClientRect();
  const wideBlocks = [...document.querySelectorAll("figure, img, table")].filter(element => {
    const box = element.getBoundingClientRect();
    return box.left < column.left - 1 || box.right > column.right + 1;
  }).map(element => element.id || element.tagName);
  return {
    column: Math.round(width),
    view: document.documentElement.clientWidth,
    document: document.documentElement.scrollWidth,
    displayCount: displays.length,
    renderedDisplays: displays.filter(item => item.typesetRoot?.querySelector("svg")).length,
    wideEquations,
    wideBlocks,
    mathErrors: [...document.querySelectorAll("mjx-merror,[data-mjx-error]")].map(item => item.getAttribute("data-mjx-error") || item.textContent),
    images: document.images.length,
    brokenImages: [...document.images].filter(img => !img.complete || !img.naturalWidth).map(img => img.src),
    figures: [...document.querySelectorAll('figure[id^="fig27-"]')].map(figure => figure.id)
  };
}"""


def main():
    # Later chapters load INSPECT from this file; the check itself is the Chapter 38 script.
    runpy.run_path(str(Path(__file__).resolve().parents[1] / "ch38" / "render_check.py"), run_name="__main__")


if __name__ == "__main__":
    main()
