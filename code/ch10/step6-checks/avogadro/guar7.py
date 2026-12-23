import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
print(g[:1500])
print("=========== 30800")
print(g[30800:33800])
print("=========== 50000")
print(g[50000:53600])
