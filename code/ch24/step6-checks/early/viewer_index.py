# Viewer index (hard rule 9) of each cited leaf: uses viewer_index() of code/check_links_all.py (MD5 of page images).
import importlib.util, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
spec = importlib.util.spec_from_file_location("cla", ROOT/"code"/"check_links_all.py")
cla = importlib.util.module_from_spec(spec); spec.loader.exec_module(cla)
P2 = "sbaww_63_2_0397-0418"; P3 = "sbaww_63_2_0679-0711"; MX = "scientificpapers02maxwuoft"; NT = "paper-doi-10_1038_008437a0"
todo = [(P2, 397, [397, 398, 399, 408, 410, 412, 414, 415, 416, 417, 418]),
        (P3, 679, [679, 680, 683, 686, 687, 689, 690, 691, 693, 694, 698, 699, 704, 705, 707, 708, 710, 711]),
        (MX, -32, [713, 714])]
print("item | printed page | leaf | viewer index")
for item, off, pages in todo:
    for p in pages:
        leaf = p - off
        try:
            v = cla.viewer_index(item, leaf)
        except Exception as e:
            v = f"ERROR {type(e).__name__}: {e}"
        print(f"{item} | {p} | {leaf} | n{v}" if isinstance(v, int) else f"{item} | {p} | {leaf} | {v}", flush=True)
# Nature item: pdf page 2 = printed page 438
for leaf in (0, 1):
    try:
        v = cla.viewer_index(NT, leaf)
    except Exception as e:
        v = f"ERROR {type(e).__name__}: {e}"
    print(f"{NT} | leaf {leaf} | n{v}" if isinstance(v, int) else f"{NT} | leaf {leaf} | {v}", flush=True)
print("PASS")
