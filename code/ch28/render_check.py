"""Render Chapter 28 at 1400, 768 and 390 px with its own temporary local server."""

from argparse import ArgumentParser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import runpy
from threading import Thread

from playwright.sync_api import sync_playwright

from add_figures import CHAPTER, DRAWN, NUMBER, manifest

INSPECT = runpy.run_path(str(Path(__file__).resolve().parents[1] / "ch27" / "render_check.py"))["INSPECT"]
INSPECT = INSPECT.replace("fig27-", f"fig{NUMBER}-")


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("html", nargs="?", type=Path, default=CHAPTER / f"chapter{NUMBER}.html")
    parser.add_argument("--shots", type=Path, help="folder for one screenshot per figure at 390 px")
    args = parser.parse_args()
    html = args.html.resolve()
    total = len(manifest(html.parent)) + len(DRAWN)
    # Port 0 asks the system for a free port; the server ends with this process.
    ThreadingHTTPServer.request_queue_size = 128  # the default 5 refuses connections: images then look broken
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(html.parents[1])))
    Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/{html.parent.name}/{html.name}"
    failures = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome")
        for label, width in (("desktop", 1400), ("tablet", 768), ("mobile", 390)):
            page = browser.new_page(viewport={"width": width, "height": 900})
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            response = page.goto(url, wait_until="load")
            assert response and response.ok
            page.wait_for_function("window.MathJax?.startup?.promise && window.MathJax.startup.document?.math",
                                   timeout=45000)
            page.evaluate("() => MathJax.startup.promise")
            report = page.evaluate(INSPECT)
            if args.shots and label == "mobile":
                args.shots.mkdir(exist_ok=True)
                for element in page.query_selector_all("figure.drawn"):
                    element.screenshot(path=str(args.shots / f"{element.get_attribute('id')}.png"))
            page.close()
            equations = report.pop("wideEquations")
            report["equationScrollRegions"] = len(equations)
            uncontained = [e for e in equations if not e["contained"]]
            figures = report.pop("figures")
            report["figureCount"] = len(figures)
            if label == "desktop" and equations:
                report["desktopOverflow"] = equations
            if uncontained:
                report["uncontained"] = uncontained
            if errors:
                report["pageErrors"] = errors
            print(label, json.dumps(report, ensure_ascii=False))
            ok = (not report["mathErrors"] and not errors
                  and report["renderedDisplays"] == report["displayCount"] > 0
                  and not report["wideBlocks"] and not report["brokenImages"] and not uncontained
                  and (label != "desktop" or not equations)
                  and report["images"] == total and figures == [f"fig{NUMBER}-{i}" for i in range(1, total + 1)]
                  and report["document"] <= report["view"] + 1)
            if not ok:
                failures.append(label)
        browser.close()
    server.shutdown()
    if failures:
        raise SystemExit(f"FAIL: {', '.join(failures)}")
    print("1400, 768 and 390 px MathJax and image rendering: PASS")


if __name__ == "__main__":
    main()
