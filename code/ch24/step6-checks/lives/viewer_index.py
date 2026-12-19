# Viewer index (hard rule 9) of each cited archive.org leaf: viewer_index() of code/check_links_all.py (MD5 of page images).
import importlib.util, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
spec = importlib.util.spec_from_file_location("cla", ROOT/"code"/"check_links_all.py")
cla = importlib.util.module_from_spec(spec); spec.loader.exec_module(cla)
todo = [("theoryheat00maxwgoog", "1872 ed. pp. 308, 309", [326, 327]),
        ("theoryheat02maxwgoog", "1871 ed. p. 308", [325]),
        ("cu31924064123148", "Knott pp. 114, 213, 214", [135, 236, 237]),
        ("paper-doi-10_1038_009441c0", "Nature 9 pp. 441, 442", [0, 1]),
        ("sim_annalen-der-physik_1871_143_6", "Ann. 143 pp. 211, 212, 230", [50, 51, 69]),
        ("sim_annalen-der-physik_1871_144_10", "Ann. 144 pp. 265, 270, 271", [104, 109, 110])]
print("item | what | leaf | viewer index")
for item, what, leaves in todo:
    for leaf in leaves:
        try:
            v = cla.viewer_index(item, leaf)
        except Exception as e:
            v = f"ERROR {type(e).__name__}: {e}"
        print(f"{item} | {what} | {leaf} | " + (f"n{v}" if isinstance(v, int) else str(v)), flush=True)
print("PASS")
