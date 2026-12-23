"""OCR page tool. python -X utf8 -I ocr.py ID find REGEX | show LEAF[-LEAF] | pn
The djvu text is split on form feed; leaf N = N-th page (0-based), as the page/leafN URL.
"""
import sys, re

SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch18/plug/")


def pages(i):
    t = open(SCR + i + "_djvu.txt", encoding="utf-8", errors="replace").read()
    return t.split("\f")


if __name__ == "__main__":
    i, cmd = sys.argv[1], sys.argv[2]
    P = pages(i)
    if cmd == "find":
        rx = re.compile(sys.argv[3], re.I)
        for n, p in enumerate(P):
            m = rx.search(p)
            if m:
                s = max(0, m.start() - 40)
                print(n, repr(p[s:m.end() + 60].replace("\n", " ")))
    elif cmd == "show":
        a = sys.argv[3].split("-")
        lo, hi = int(a[0]), int(a[-1])
        for n in range(lo, hi + 1):
            print("=== LEAF", n, "===")
            print(P[n])
    elif cmd == "pn":
        print(len(P), "pages")
