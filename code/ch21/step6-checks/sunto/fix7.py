R = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/")
def edit(fn, pairs):
    t = open(R + fn, encoding="utf-8", newline="").read()
    for old, new in pairs:
        assert t.count(old) == 1, (fn, old)
        t = t.replace(old, new)
    open(R + fn, "w", encoding="utf-8", newline="\n").write(t)
edit("07-pagemap-d.md", [
    ("the only open cases the print states are the gaps named on pp. 7, 14, 29, 31, 39 (and 4 more in section 6).",
     "the only open cases the print states are the gaps named on pp. 7, 14, 29, 31, 38, 39 (the list is in section 6)."),
    ("(\"C²H⁵{\" in the right-hand product as the print gives it on the image: the print has a misprint here)",
     "(in the third right-hand reaction the product reads \"C²H⁵{C²H³O²\" on my reading of the image, where the reaction needs C²H⁴: a printer's error or a mistake of my reading, not settled)"),
])
edit("06-pagemap-c.md", [
    ("the atom of zinc and Gerhardt's contemporaries;", "the atom of zinc, made 33 by \"chemists\" who took its chloride for the type of hydrochloric acid;"),
])
print("ok")
