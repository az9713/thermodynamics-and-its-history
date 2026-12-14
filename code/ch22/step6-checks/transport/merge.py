"""merge.py [final]: join the part files into ch22-transport.md (LF only, no BOM). Line 1 is STATUS: PARTIAL until 'final'."""
import sys, glob, os
ROOT = "~/Downloads/my_history_book/.ignore/step6/ch22/"
parts = sorted(glob.glob(ROOT + "parts-transport/p*.md"))
body = []
for p in parts:
    with open(p, encoding="utf-8", newline="") as f:
        t = f.read().replace("\r\n", "\n").replace("\r", "\n")
    body.append(t.rstrip("\n") + "\n")
status = "STATUS: COMPLETE" if (len(sys.argv) > 1 and sys.argv[1] == "final") else "STATUS: PARTIAL"
missing = "MISSING (not read on the image; OCR only): Maxwell 1867 first printing pp. 56 to 59, 65 to 70, 72, 78 to 81; Clausius 1862 pp. 6 to 30 and 35 to 40 (sections 8 to 15 and 17 to 20); reprint pp. 43 to 46 and 83 to 88; Jochmann, Peclet and Rankine not opened. Sources 3 to 5 done; items not found are in section 10.\n" if status.endswith("PARTIAL") else ""
out = status + "\n" + missing + "\n" + "\n".join(body)
with open(ROOT + "ch22-transport.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
b = open(ROOT + "ch22-transport.md", "rb").read()
print(status, len(parts), "parts", len(b), "bytes", "CR:", b.count(b"\r"), "BOM:", b[:3] == b"\xef\xbb\xbf")
print("PASS" if b.count(b"\r") == 0 and b[:3] != b"\xef\xbb\xbf" else "FLAG")
