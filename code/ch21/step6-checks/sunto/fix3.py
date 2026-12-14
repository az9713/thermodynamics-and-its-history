R = "~/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/"
def sub(fn, old, new):
    t = open(R + fn, encoding="utf-8", newline="").read()
    assert t.count(old) == 1, (fn, old, t.count(old))
    open(R + fn, "w", encoding="utf-8", newline="\n").write(t.replace(old, new))
sub("01-sources-heads.md", "the table pages 20, 22 (?), 44, 46, 48 are set sideways (page map)", "the table pages 20, 44, 46, 48 are set sideways (page map; seen on the images: idx 27, 51, 53, 55)")
sub("01-sources-heads.md", "English pp. 18 (idx 25, \"[PP. 3:55-0\" = [PP. 335-6), 20 (idx 27, \"[P, 337\") and 44, 46, 48 (idx 51, 53, 55: \"[p. 357\", \"[p. 359\", \"[P. 361\") are the pages with tables set sideways.", "English p. 18 (idx 25, head \"[PP. 335-6\" read by the OCR as \"[PP. 3:55-0\") is a normal page; English p. 20 (idx 27, \"[P, 337\") and pp. 44, 46, 48 (idx 51, 53, 55: \"[p. 357\", \"[p. 359\", \"[P. 361\") are the pages with tables set sideways (all four seen on the images).")
sub("01-sources-heads.md", "(paywalled; \"Published: 1858-12-01\" is a digitiser's date: see 2d)", "(paywalled; \"Published: 1858-12-01\" is a digitiser's date: see 2d)")
sub("04-pagemap-a.md", "for 38 substances (section 5, table T2)", "for 34 substances (34 rows, counted on the image; section 5, table T2)")
print("fixed")
