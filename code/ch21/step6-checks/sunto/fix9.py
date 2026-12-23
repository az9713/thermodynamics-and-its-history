import re
R = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/")
def edit(fn, pairs):
    t = open(R + fn, encoding="utf-8", newline="").read()
    for old, new in pairs:
        assert t.count(old) == 1, (fn, old)
        t = t.replace(old, new)
    open(R + fn, "w", encoding="utf-8", newline="\n").write(t)
edit("02-dates-printings.md", [("(sums of the components equal the molecular weight: 92 rows over T2, T3 to T7, T9)", "(sums of the components equal the molecular weight: 68 rows over T2, T6, T7, T9; the 24 rows of T3, T4, T5 are checked as whole multiples of their unit; 92 rows in all)")])
edit("03-inventory-symbols.md", [("sums of 92 table rows", "sums of 68 table rows and whole multiples in 24 more")])
edit("08-tables.md", [("`law_of_atoms.py`: 92 rows over T2, T3 to T7, T9;", "`law_of_atoms.py`: 92 rows over T2, T3 to T7, T9 (68 sums, 24 multiples);")])
edit("09-chain.md", [("The agent's check: 92 rows over T2, T3 to T7, T9 add up;", "The agent's check: 68 rows (T2, T6, T7, T9) add up and 24 rows (T3, T4, T5) are whole multiples of their unit;")])
edit("11-ledger.md", [("Every row of the tables T2, T3 to T7 and T9 (92 rows) adds up to its printed weight;", "68 rows of the tables T2, T6, T7 and T9 add up to their printed weight and the 24 rows of T3, T4, T5 are whole multiples of their unit (92 rows in all);")])
print("ok")
