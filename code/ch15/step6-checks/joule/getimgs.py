"""usage: getimgs.py ID LEAF [LEAF...]  -> downloads page/leafN_w1300 jpg (or w1800) into scratch img/"""
import sys
sys.path.insert(0, (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/code/ch15/step6-checks/joule"))
import fetch
ID = sys.argv[1]
w = "1800"
args = sys.argv[2:]
if args and args[0].startswith("w"):
    w = args[0][1:]; args = args[1:]
for leaf in args:
    out = f"{fetch.SCR}/img/{ID}_{leaf}.jpg"
    try:
        d = fetch.get(f"https://archive.org/download/{ID}/page/leaf{leaf}_w{w}.jpg", out)
        print(leaf, len(d), out)
    except Exception as e:
        print(leaf, "ERR", e)
