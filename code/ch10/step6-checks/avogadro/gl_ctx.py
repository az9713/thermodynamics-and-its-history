import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
t = open(OUT + "s6a/bub_gb_Nl87AAAAcAAJ_2_djvu.txt", encoding="utf-8", errors="replace").read()
def show(a, b):
    print("=================", a, b)
    print(t[a:b])
show(292900, 293900)
show(296000, 297000)
show(330300, 331700)
