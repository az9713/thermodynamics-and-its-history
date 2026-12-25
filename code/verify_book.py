"""Run the book's chapter-level scientific and manuscript checks from a clean checkout.

Python 3.12 with Markdown, NumPy, SciPy, SymPy and mpmath. Run from repository root.
Checks are scripts, not individual assertions. Imports and helper scripts can overlap.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys


def scripts(number):
    folder = Path(f"code/ch{number:02}")
    names = {"units", "solutions", "problems", "tag_check", "fix_checks", "xref_check17b"}
    if number < 25:
        names.update({"symbol_scan", "xref_check"})
    else:
        names.add("chapter_checks")
    for script in sorted(folder.glob("*.py")):
        if script.stem in names or script.stem.startswith("ep"):
            yield script


def check(script):
    try:
        result = subprocess.run(
            [sys.executable, "-B", str(script)], capture_output=True,
            text=True, timeout=180, encoding="utf-8", errors="replace"
        )
    except subprocess.TimeoutExpired:
        return "Timed out after 180 seconds"
    if result.returncode:
        return (result.stdout + result.stderr)[-2000:] or f"Exit {result.returncode}"
    return ""


if __name__ == "__main__":
    if not Path("ch39/chapter39.md").is_file():
        sys.exit("Run from the book root")
    failed = total = 0
    with ThreadPoolExecutor(max_workers=4) as pool:
        for n in range(1, 40):
            jobs = list(scripts(n))
            if not any(p.stem in {"problems", "solutions"} for p in jobs):
                sys.exit(f"Missing solution checks in chapter {n}")
            errors = 0
            for job, message in zip(jobs, pool.map(check, jobs)):
                if message:
                    print(job, message, file=sys.stderr)
                    errors += 1
            print(f"Chapter {n:02}: {len(jobs)-errors}/{len(jobs)} scripts exited successfully", flush=True)
            failed += errors
            total += len(jobs)
    print(f"Total: {total-failed}/{total}")
    sys.exit(bool(failed))
