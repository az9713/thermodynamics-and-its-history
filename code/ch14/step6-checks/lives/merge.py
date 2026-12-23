import glob, sys
parts = sorted(glob.glob((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch14/lives/parts/part*.md")))
status = sys.argv[1] if len(sys.argv) > 1 else "PARTIAL"
out = "STATUS: " + status + "\n\n"
for p in parts:
    out += open(p, encoding="utf-8").read().rstrip() + "\n\n---\n\n"
open((__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch14/ch14-lives.md"), "w", encoding="utf-8").write(out)
print(len(parts), "parts", len(out), "bytes")
print("PASS")
