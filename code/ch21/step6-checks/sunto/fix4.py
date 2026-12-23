R = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/")
f = R + "02-dates-printings.md"
t = open(f, encoding="utf-8", newline="").read()
a = "\"Ma di tutto ciò ti darò un sunto in un'altra lettera\""
assert t.count(a) == 1
t = t.replace(a, "\"Ma di tutto ciò ti darò un sunto in un\u2019altra lettera.\"")
b = "the three Italian differences above are the only rows where the Italian text as I have it does not add up or differs."
assert t.count(b) == 1
t = t.replace(b, "the Italian rows were read against the translation by eye, row by row (not by script): the differences above are all I found; the three FLAG rows are the only Italian rows that I found not to add up. A script comparison of every Italian cell was not done.")
open(f, "w", encoding="utf-8", newline="\n").write(t)
g = R + "04-pagemap-a.md"
u = open(g, encoding="utf-8", newline="").read()
print(u.count("(section 9)"), u.count("see section 6 for the dates"))
u = u.replace("computed in `dates.py` (section 9)", "computed in `dates.py` (section 2d)").replace("see section 6 for the dates", "see section 2d for the dates")
open(g, "w", encoding="utf-8", newline="\n").write(u)
print(u.count("section 9"), u.count("section 6"))
