"""Merge the part files of the plug report into ch18-plug.md (LF only).
python -X utf8 -I merge.py PARTIAL|COMPLETE"""
import sys, glob, os
D = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch18/")
status = sys.argv[1]
head = open(D + "ch18-plug-head.md", encoding="utf-8").read() if os.path.exists(D + "ch18-plug-head.md") else ""
parts = sorted(glob.glob(D + "ch18-plug-part*.md"))
out = "STATUS: %s\n\n" % status + head.replace("\r", "") + "\n"
for p in parts:
    out += open(p, encoding="utf-8").read().replace("\r", "") + "\n"
with open(D + "ch18-plug.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print(len(out), "chars", len(parts), "parts; CR count", out.count("\r"))
