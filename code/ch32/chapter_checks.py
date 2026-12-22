"""Chapter 32 checks: the Chapter 28 checks with the chapter number 32."""

from pathlib import Path
import re
import runpy

_main = runpy.run_path(str(Path(__file__).resolve().parents[1] / "ch28" / "chapter_checks.py"))["main"]
# The older pattern knows the ledger ids of Chapters 28 and 29 only.
_main.__globals__["WORKING"] = re.compile(_main.__globals__["WORKING"].pattern + r"|\bL32-[A-Z]?\d+|\bREPORT 36\b")
_main(32)
