import sys, os, re
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
REP = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch10/ch10-avogadro.md")
status = sys.argv[1]  # PARTIAL or COMPLETE
parts = sys.argv[2:]
body = ""
for p in parts:
    body += open(SCR + p, encoding="utf-8").read().rstrip("\n") + "\n\n"
open(REP, "w", encoding="utf-8", newline="\n").write("STATUS: %s\n\n" % status + body)
print(REP, os.path.getsize(REP), "bytes; first line:", open(REP, encoding="utf-8").readline().strip())
print("PASS")
