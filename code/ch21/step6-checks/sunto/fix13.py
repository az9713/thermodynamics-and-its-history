R = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/")
t = open(R + "03-inventory-symbols.md", encoding="utf-8", newline="").read()
i = t.index("## 3. Symbol table")
inv, sym = t[:i], t[i:]
assert inv.startswith("## 1a.")
open(R + "00b-inventory.md", "w", encoding="utf-8", newline="\n").write(inv.rstrip("\n") + "\n\n")
open(R + "03-symbols.md", "w", encoding="utf-8", newline="\n").write(sym)
import os
os.remove(R + "03-inventory-symbols.md")
print(len(inv), len(sym))
