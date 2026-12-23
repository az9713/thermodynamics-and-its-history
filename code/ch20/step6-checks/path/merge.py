"""Merge the part files of task path into ch20-path.md (LF only, no BOM). Usage: python -X utf8 -I merge.py [COMPLETE|PARTIAL]. Prints PASS last."""
import re, sys
D = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch20/")
status = sys.argv[1] if len(sys.argv) > 1 else "PARTIAL"
assert status in ("COMPLETE", "PARTIAL")
order = ["p00-front.md", "p10-pages-239-246.md", "p20-pages-247-250.md", "p30-pages-251-254.md", "p40-pages-255-258.md",
         "p50-source2-buijs-ballot.md", "p55-tables.md", "p60-sources-3-4-5.md", "p70-chain-ledger-tail.md"]
body = []
for name in order:
    t = open(D + "parts-path/" + name, encoding="utf8", newline="").read().replace("\r\n", "\n").replace("\r", "\n")
    body.append(t.rstrip("\n") + "\n")
out = "STATUS: " + status + "\n\n" + "\n".join(body)
open(D + "ch20-path.md", "wb").write(out.encode("utf8"))
chk = open(D + "ch20-path.md", "rb").read()
assert b"\r" not in chk and not chk.startswith(b"\xef\xbb\xbf")
txt = chk.decode("utf8")
heads = re.findall(r"^## (\d+[ab]?)\.? ", txt, re.M)
print("section heads in order:", heads)
rows = re.findall(r"^### (L-W20-\d+)$", txt, re.M)
assert len(rows) == len(set(rows)) and len(rows) >= 17, rows
for r in rows:
    blk = txt.split("### " + r + "\n")[1].split("\n### ")[0].split("\n## ")[0]
    for f in ("claim", "class", "source", "type", "quote", "translation", "edition opened", "note"):
        assert "\n- " + f + ":" in "\n" + blk, (r, f)
print("ledger rows:", len(rows), "bytes:", len(chk), "lines:", chk.count(b"\n"), "first line:", chk.split(b"\n")[0].decode())
print("PASS")
