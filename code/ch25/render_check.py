"""Render Chapter 25 at desktop and mobile widths and check the result."""
import json
import sys

from playwright.sync_api import sync_playwright

from add_figures import manifest


PORT = sys.argv[1] if len(sys.argv) > 1 else "8825"
INSPECT = r"""() => {
 const body = document.body;
 const style = getComputedStyle(body);
 const width = body.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight);
 const overflow = [];
 for (const equation of MathJax.startup.document.math) {
   if (!equation.display) continue;
   const svg = equation.typesetRoot.querySelector('svg');
   if (!svg) continue;
   const size = Math.max(svg.getBoundingClientRect().width, parseFloat(getComputedStyle(svg).minWidth) || 0);
   if (size > width + 1) {
     const tag = (equation.math.match(/\\tag\{([^}]*)\}/) || [])[1];
     const box = equation.typesetRoot;
     overflow.push({tag, width: Math.round(size), localScroll: box.scrollWidth > box.clientWidth});
   }
 }
 const bounds = body.getBoundingClientRect();
 return {
   column: Math.round(width),
   document: document.documentElement.scrollWidth,
   viewport: document.documentElement.clientWidth,
   overflow,
   mathErrors: document.querySelectorAll('mjx-merror').length,
   brokenImages: [...document.images].filter(image => !image.complete || !image.naturalWidth).map(image => image.src),
   wideBlocks: [...document.querySelectorAll('img, figure, table')].filter(
     element => element.getBoundingClientRect().right > bounds.right + 1
   ).length,
   images: document.images.length,
 };
}"""


def main():
    expected_images = len(manifest()) + 1
    passed = True
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome")
        for label, width in (("desktop", 1400), ("mobile", 390)):
            page = browser.new_page(viewport={"width": width, "height": 900})
            page.goto(f"http://127.0.0.1:{PORT}/ch25/chapter25.html")
            page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise",
                                   timeout=45000)
            page.evaluate("() => MathJax.startup.promise")
            result = page.evaluate(INSPECT)
            page.close()
            report = dict(result)
            if label == "mobile":
                report["localEquationScrollers"] = sum(item["localScroll"] for item in result["overflow"])
                report.pop("overflow")
            print(label, json.dumps(report, ensure_ascii=False))
            # Mobile equations may scroll inside their MathJax containers.
            passed &= (
                (label == "mobile" or not result["overflow"])
                and result["mathErrors"] == 0
                and not result["brokenImages"]
                and result["wideBlocks"] == 0
                and result["document"] <= result["viewport"] + 1
                and result["images"] == expected_images
            )
        browser.close()
    print("PASS" if passed else "FAIL")
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
