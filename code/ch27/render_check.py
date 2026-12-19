"""Check the locally served Chapter 27 HTML and its MathJax rendering."""

import argparse
import json

from playwright.sync_api import sync_playwright

from add_figures import PLACEMENTS, manifest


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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", nargs="?", type=int, default=8827)
    opts = parser.parse_args()
    expected_figures = [f"fig27-{index}" for index in range(1, len(PLACEMENTS) + 1)]
    expected_images = sum(len(names) for _, _, names in PLACEMENTS)
    assert expected_images > len(manifest())
    failures = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome")
        for label, width in (("desktop", 1400), ("tablet", 768), ("mobile", 390)):
            page = browser.new_page(viewport={"width": width, "height": 900})
            page_errors = []
            page.on("pageerror", lambda error: page_errors.append(str(error)))
            response = page.goto(f"http://127.0.0.1:{opts.port}/ch27/chapter27.html", wait_until="load")
            assert response and response.ok
            page.wait_for_function(
                "window.MathJax?.startup?.promise && window.MathJax.startup.document?.math", timeout=45000
            )
            page.evaluate("() => MathJax.startup.promise")
            report = page.evaluate(INSPECT)
            page.close()

            equations = report.pop("wideEquations")
            report["equationScrollRegions"] = len(equations)
            if label == "desktop" and equations:
                report["desktopOverflow"] = equations
            uncontained = [item for item in equations if not item["contained"]]
            if uncontained:
                report["uncontainedEquations"] = uncontained
            if page_errors:
                report["pageErrors"] = page_errors
            print(label, json.dumps(report, ensure_ascii=False))
            ok = (
                not report["mathErrors"] and not page_errors and report["renderedDisplays"] == report["displayCount"] > 0
                and not report["wideBlocks"] and not report["brokenImages"]
                and not uncontained and (label != "desktop" or not equations)
                and report["images"] == expected_images and report["figures"] == expected_figures
                and report["document"] <= report["view"] + 1
            )
            if not ok:
                failures.append(label)
        browser.close()
    if failures:
        raise SystemExit(f"FAIL: {', '.join(failures)}")
    print("Desktop, tablet, and mobile MathJax and image rendering: PASS")


if __name__ == "__main__":
    main()
