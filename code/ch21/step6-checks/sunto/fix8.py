f = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/code/ch21/step6-checks/sunto/make_names.py")
t = open(f, encoding="utf-8").read()
pairs = [
 ('hypothesis credited with Ampère (pp. 1, 2, 3, 4, 5, 24, 33, 42); ', 'hypothesis credited with Ampère; '),
 ('"p. 3 (his atoms in the context of Berzelius and Wollaston)"', '"p. 2 (the atoms, in the history before Berzelius)"'),
 ('"p. 2 or 3 (history of the doctrine; see the page map)"', '"p. 2 (the history of the doctrine; see the page map)"'),
 ('"pp. 2, 4: the law of volumes; \\"from Gay-Lussac to Clausius\\" (p. 4)"', '"pp. 2, 3, 4: the law of volumes (p. 2); \\"from Gay-Lussac to Clausius\\" (p. 4)"'),
 ("Gay-Lussac's law of volumes (pp. 2, 4, 13)", "Gay-Lussac's law of volumes (pp. 2, 3, 4)"),
 ('"Gerhardt*", r"Gerhardt", "pp. 4, 5, 33, 34, 53, 54: ', '"Gerhardt*", r"Gerhardt", "'),
 ('"Berzelius*", r"Berzelius", "pp. 2, 3, 4, 5, 53, 54: ', '"Berzelius*", r"Berzelius", "'),
 ('("De Luca", r"De Luca",', '("De Luca", r"(?i)de luca",'),
]
for a, b in pairs:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(f, "w", encoding="utf-8", newline="\n").write(t)
print("ok")
