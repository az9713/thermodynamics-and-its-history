"""merge.py [final]: join the part files into ch22-transport.md (LF only, no BOM). Line 1 is STATUS: PARTIAL until 'final'."""
import sys, glob, os
ROOT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch22/")
parts = sorted(glob.glob(ROOT + "parts-transport/p*.md"))
body = []
for p in parts:
    with open(p, encoding="utf-8", newline="") as f:
        t = f.read().replace("\r\n", "\n").replace("\r", "\n")
    body.append(t.rstrip("\n") + "\n")
status = "STATUS: COMPLETE" if (len(sys.argv) > 1 and sys.argv[1] == "final") else "STATUS: PARTIAL"
missing = ("MISSING (not read on the image; OCR only): see section 10. Run merge.py final only when every required page is read.\n" if status.endswith("PARTIAL") else
           "REQUIRED PAGES ALL READ ON THE IMAGE: Maxwell 1867 first printing pp. 49 to 88 (sections 1.1 to 1.18); Clausius 1862 pp. 1 to 56 (sections 2.1 to 2.15). NOT REACHED (survey pages, not marked required by the task; reason in section 10): Maxwell reprint pp. 26, 43 to 46 and 83 to 88; Jochmann (Annalen 108 p. 153); Peclet (Traite de la chaleur I p. 391); Rankine's table (Manual of the Steam Engine p. 259). Sources 3 to 5 are done; items not found are in section 10. Not recomputed: the second-order constants r and r' of Clausius p. 45 note 2. Open finding: the table of p. 75 of Maxwell is not reproduced by series (90) (section 16).\n")
out = status + "\n" + missing + "\n" + "\n".join(body)
with open(ROOT + "ch22-transport.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
b = open(ROOT + "ch22-transport.md", "rb").read()
print(status, len(parts), "parts", len(b), "bytes", "CR:", b.count(b"\r"), "BOM:", b[:3] == b"\xef\xbb\xbf")
print("PASS" if b.count(b"\r") == 0 and b[:3] != b"\xef\xbb\xbf" else "FLAG")
