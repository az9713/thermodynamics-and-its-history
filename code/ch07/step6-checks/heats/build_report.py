"""Join the scratch parts into the report file (UTF-8). Usage: python -X utf8 -I build_report.py part1.md part2.md ...
Applies small text fixes listed in FIXES, then writes the report."""
import sys
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/heats/")
OUT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch07/ch07-heats.md")
FIXES = [
    ("STATUS: PARTIAL (source 1, pp. 378 to 392 done; pp. 393 to 408, sources 2 to 5 follow)\n", ""),
    ("= 42 806.4 gr = 4 l. 10 on. 2 g. 38.4 gr?? my script prints 37.0 gr (4 l. 10 on. 2 g. 37.03 gr); printed 36 gr. Difference 1.0 gr.",
     "= 42 805.0 gr = 4 l. 10 on. 2 g. 37.0 gr; printed 36 gr. Difference 1.0 gr."),
    ("5. The memoir does not print \"chaleur latente\", \"chaleur spécifique\" appears (p. 381, 384; first part uses it), \"calorique\" and \"calorimètre\" do not appear in pp. 378 to 392.",
     "5. Words in pp. 378 to 392 (IMG): \"chaleur spécifique\" is printed (pp. 381, 384 to 390); \"chaleur libre\" (pp. 381 to 384, 386); \"quantités absolues de chaleur\" (p. 381); \"chaleur absolue\" (p. 386); \"matière du feu\" is not printed in these pages. \"Chaleur latente\", \"calorique\" and \"calorimètre\" are not printed in pp. 378 to 392."),
]
text = ""
for p in sys.argv[1:]:
    text += open(SCR + p, encoding="utf-8").read().rstrip("\n") + "\n\n"
for a, b in FIXES:
    text = text.replace(a, b)
open(OUT, "w", encoding="utf-8").write(text)
print(len(text), "characters written to", OUT)
