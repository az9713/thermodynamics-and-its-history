import re, difflib, sys
R = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/scientificpapers02maxwuoft/leaf%03d.txt")
F = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/philosophicaltra1571roya/leaf%03d.txt")
def head(path):
    try:
        return open(path, encoding="utf-8").read().split("\n")[0][:60]
    except Exception as e:
        return str(e)
for n in (78, 79, 80):
    print("FP file", n, head(F % n))
for n in (53, 54, 55):
    print("RP file", n, head(R % n))
print("PASS")
