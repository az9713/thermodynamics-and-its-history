"""Build ROOT/.ignore/step6/ch20/ch20-lives.md from parts-lives/*.md in sorted order.
Usage: python -X utf8 -I merge.py PARTIAL|COMPLETE
Line 1 of the report is 'STATUS: <arg>'. Output: UTF-8, no BOM, LF only. Prints size and checks; the last line is PASS."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PARTS = ROOT / ".ignore" / "step6" / "ch20" / "parts-lives"
OUT = ROOT / ".ignore" / "step6" / "ch20" / "ch20-lives.md"
status = sys.argv[1] if len(sys.argv) > 1 else "PARTIAL"
assert status in ("PARTIAL", "COMPLETE"), status
files = sorted(PARTS.glob("p*.md"))
assert files, "no parts"
chunks = []
for f in files:
    b = f.read_bytes()
    assert not b.startswith(b"\xef\xbb\xbf"), f"BOM in {f.name}"
    assert b"\r" not in b, f"CR in {f.name}"
    t = b.decode("utf-8").strip("\n")
    chunks.append(t)
    print(f.name, len(b), "bytes")
text = f"STATUS: {status}\n\n" + "\n\n".join(chunks) + "\n"
OUT.write_bytes(text.encode("utf-8"))
d = OUT.read_bytes()
assert d.startswith(b"STATUS: " + status.encode()), "line 1"
assert b"\r" not in d and not d.startswith(b"\xef\xbb\xbf")
print(OUT, len(d), "bytes", d.count(b"\n"), "lines")
print("PASS")
