import sys
p = sys.argv[1]
t = open(p, encoding='utf8').read()

def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:80])
    t = t.replace(old, new)

rep("scripts `crop.py`, `bern_check.py`).", "scripts `crop.py`, `bern_check.py`, `cav_check.py`, `hales_check.py`; 1783 renders in `hut/`; Hales images in `himg/`).")
rep("## A1. Summary (Bernoulli)", "## A1. Argument and flags (Bernoulli)")
rep("## B1. Summary (Cavendish)", "## B1. Results and flags (Cavendish)")

# Thorpe quote, B1 item 2
old_b1 = t[t.index("2. Thorpe on Black (p. 326, IMG"):t.index("3. The mixing rule is confirmed")]
new_b1 = ("2. Thorpe on Black (p. 326; the right margin of leaf 367 is cut, so the wording is from the OCR, lines 23895 to 23905, checked against the visible part of the image): "
"\"The evidence contained in these papers leaves no room for doubt that Cavendish embarked upon his investigations at about the same period as Black, or possibly somewhat later, and that he worked independently, and to a large extent in ignorance of Black's observations and theories.\" "
"\"Black's earliest observations on heat were made in 1758, but nothing was published concerning them, or his subsequent work, except through his University Lectures at Glasgow and Edinburgh, until much later; and it is certain that Cavendish could have had no knowledge of Black's work through any printed source.\" "
"p. 327 (OCR, IMG leaf 368): \"Everything, therefore, goes to show that his work on heat was original and independent, and that he discovered for himself the facts concerning latent and specific heat, thermal expansion, melting points, heat of chemical combination, etc., contained in his manuscript remains.\" Thorpe quotes Wilson: \"Perhaps,\" he adds, \"a reluctance to enter into even the appearance of rivalry with Black, prevented him from publishing researches which might be thought to trespass upon ground which the latter had marked off for himself, and pre-occupied.\" Thorpe ends: had Cavendish published, \"he would have anticipated much of the credit which belongs to Irvine, Crawford and especially Wilcke.\" Type H (L-N3-26).\n")
t = t.replace(old_b1, new_b1)

rep("1. Date. Thorpe's head note (p. 326): \"it is reasonably certain, from dates scattered among the notes,",
    "1. Date. Thorpe's head note (p. 326): \"it is reasonably certain, from the few dates scattered among the notes,")
rep("The phrase \"about 1765\" is not in the head note.",
    "The phrase \"about 1765\" is not in the head note. A grep of the whole vol. II OCR for 1764, 1765 and 176[0-9] finds 1765 only for other matters (Phil. Trans. 1765 citations, p. 640 of vol. 52/55 in the introduction; Rathbone-Place water \"1765, after a very dry summer\"; the 1765 Phil. Trans. on Spa water), and \"in or about 1764\" only for the arsenic papers (OCR line 22294). In the MS range (OCR lines 24300 to 26300) the only years are 1764, 1758 (head note), 1783 (head note) and 1771 (Mairan footnote).")

# L-N3-9
rep("- quote: \"When they were begun is impossible to determine, but it is reasonably certain, from dates scattered among the notes, that much of the experimental work was done in or before 1764.\"",
    "- quote: \"When they were actually begun is impossible to determine, but it is reasonably certain, from the few dates scattered among the notes, that much of the experimental work was done in or before 1764.\"")
rep("IMG (right margin cut; \"When they wer[e]\", \"fro[m]\", \"experimental [work was]\" restored by the agent from the OCR).",
    "IMG for the page; the right margin is cut, so the wording is from the OCR (lines 23898 to 23901), OCR.")

# L-N3-10
rep("- quote: \"The following experiments were made with an intent to see whether the excess of the heats of the hot water and the mixture above the cold water really bore that proportion to each other or not.\"",
    "- quote: \"It seems reasonable to suppose that on mixing hot and cold water the quantity of heat in the liquors taken together should be the same after the mixing as before; or that the hot water should communicate as much heat to the cold water as it lost itself; so that if the expansion of the mercury in the thermometer is proportional to the increase of heat the difference of the heat of the mixture and of the cold water as measured by the thermometer multiplied by the weight of the cold water should be equal to the difference of heats of the hot water and mixture multiplied by the weight of the hot water, or the excess of the heat of the mixture above that of the cold water should be to the difference of heats of the hot and cold water as the weight of the hot water [is] to that of the mixture. The following experiments were made with an intent to see whether the excess of the heats of the hot water and the mixture above the cold water really bore that proportion to each other or not.\"")
rep("- note: Exps. 1 to 4 recomputed in cav_check.py.",
    "- note: Exps. 1 to 4 recomputed in cav_check.py. \"[is]\" is the editor's insertion. The rule is stated as conservation of a quantity of heat, with the thermometer assumed proportional.")

# C-F1, C-F2
old_cf2 = t[t.index("- C-F2: p. 334:"):t.index("- C-F3:")]
new_cf2 = ("- C-F2: p. 334 (IMG) prints the hot-water equivalent as \"6.14.4\" twice. With 6.14.4 the rule gives 106·07 (cold 5.11.17) or 106·16 (cold 5.11.7), not the printed 106°·8, and 6.14.4 − 5.12.2 = 1.2.2, not the printed 1.6.2. With 6.18.4 the rule gives 106·79 (cold 5.11.17), and 6.18.4 − 5.12.2 = 1.6.2 exactly. So the printed arithmetic is consistent with 6.18.4 and 17 gr.; the printed digits \"6.14.4\" and \"7 gr.\" do not fit it. The digits are kept as printed. (Exp. 6 on p. 334 uses 6.18.5 = 5.12.3 + 1.6.2 in the same way.) The later allowance for Exp. 5 on p. 340 is 1·269 oz., not 1.6.2 = 1·304 oz.\n")
t = t.replace(old_cf2, new_cf2)
rep("- The cause of the mean \"30·1\", of the Exp. 5 figures 106°·8 and 1.6.2, and of \"112°·71\": not found.",
    "- The cause of the mean \"30·1\" and of \"112°·71\": not found. (The Exp. 5 figures are explained by 6.18.4; see C-F2.)")
rep("reproduce within 1·2% (0·2% to 1·2%)", "reproduce within 1·2% (0·04% to 1·2%)")

# L-N3-22
old22 = t[t.index("- source: Phil. Trans. 73 (1783), early pages (1783 page not identified)"):t.index("Also p. 313 (IMG)")]
new22 = ("- source: Phil. Trans. 73 (1783), pp. 309 to 310; first printing. Reprint 1921, vol. II, p. 149.\n"
"- type: D\n"
"- quote: \"It appears, however, from the letter inſerted by Mr. HUTCHINS, that Dr. BLACK, without being acquainted with what I had done, recommended nearly the ſame method of determining the degree of cold at which mercury freezes.\"\n"
"- edition opened: 106496.pdf pages 8 and 9 of 27 (pp. 309, 310), IMG.\n"
"- note: the knowledge comes from Hutchins's printed letter, not from contact. The same paragraph (p. 309) says the instruments \"were prevented from being sent till 1781\" (made, per the reprint OCR, in 1776).\n\n")
t = t.replace(old22, new22)
rep("- 1783 paper: the Black–Hutchins sentence not read on the 1783 image (reprint OCR only).\n", "")

# Hales leaf rule and fixed air
rep("leaf = page + 45 for pp. 164 to 179 (leaves 209, 210, 221, 223, 224).",
    "leaf = page + 45 for pp. 164 to 179 (leaves 209, 210, 221, 223, 224); leaf = page + 47 for pp. 221 to 223 (leaves 268 to 270).")
rep("The phrase \"fixed air\" was not found in the passages examined.",
    "The phrase \"fixed air\" (and \"fix'd air\", \"fixt air\") was not found by a regex search of the whole OCR with line breaks joined (pattern `fix\\S{0,4} [aA]ir`: no match). OCR errors could hide a case.")
rep("- Hales: page where ch. VI begins not opened; the phrase \"fixed air\" not found;",
    "- Hales: page where ch. VI begins not opened; the phrase \"fixed air\" not found by OCR regex search;")

# new rows after L-N3-25 block: insert before "Step 5 H rows on Bernoulli and Hales"
new_rows = ("### L-N3-26\n"
"- claim: Thorpe judges Cavendish's heat work original and independent of Black and quotes Wilson's guess that a wish to avoid rivalry with Black kept it unpublished.\n"
"- class: editor's statement (secondary), with a quote of Wilson 1851\n"
"- source: Sci. Papers vol. II (1921), ed. Thorpe, pp. 326 to 327.\n"
"- type: H\n"
"- quote: \"Perhaps,\" he adds, \"a reluctance to enter into even the appearance of rivalry with Black, prevented him from publishing researches which might be thought to trespass upon ground which the latter had marked off for himself, and pre-occupied.\"\n"
"- edition opened: leaf 368 (p. 327), IMG for the page; wording from the OCR (lines 24345 to 24350), OCR.\n"
"- note: Wilson's own book was not opened; the quote is Thorpe's.\n\n"
"### L-N3-27\n"
"- claim: Hales finds that chalk with oil of vitriol generates air, while lime made of the same chalk absorbs air.\n"
"- class: content of a book\n"
"- source: Hales, Vegetable Staticks (London 1727), Exp. C, p. 223; first edition.\n"
"- type: D\n"
"- quote: \"A ſolid cubick inch of unpowdered Chalk, with an equal quantity of oil of Vitriol, fermented much at firſt, and in ſome degree for 3 days; they generated 31 cubick inches of air. The Chalk was only a little diſſolved on its ſurface. Yet Lime made of the ſame Chalk abſorbed much air; when oil of Vitriol was poured on it, and the ferment ſo violent that it breaking the glaſs veſſels, I was obliged to put the ingredients in an Iron veſſel. Two cubick inches of freſh Lime, and four of common white wine Vinegar ab[ſorbed] ...\"\n"
"- edition opened: https://archive.org/download/bim_eighteenth-century_vegetable-staticks-or-_hales-stephen_1727/page/leaf270_w1000.jpg (p. 223), IMG; the end of the last sentence from the OCR: \"abſorbed in 15 das 22 cabick inches of air\" (OCR, digits not checked on the image).\n"
"- note: this is the passage closest to Black 1756 (chalk and quicklime). Hales measures volumes of air generated or absorbed; he gives no weights here.\n\n")
rep("Step 5 H rows on Bernoulli and Hales:", new_rows + "Step 5 H rows on Bernoulli and Hales:")

# top summary
rep("The report has 25 ledger rows, L-N3-1 to L-N3-25.", "The report has 27 ledger rows, L-N3-1 to L-N3-27.")
rep("- C-F1 to C-F6: inconsistencies inside the Cavendish MS print (Exp. 5 weights 17 gr. against 7 gr.; 106°·8 and 1.6.2 do not reproduce;",
    "- C-F1 to C-F6: inconsistencies inside the Cavendish MS print (Exp. 5: 17 gr. against 7 gr., and the printed \"6.14.4\" where 106°·8 and 1.6.2 need 6.18.4;")
rep("- Not read: Cavendish p. 350 (unreadable scan); the 1783 image for the Black–Hutchins sentence; Bernoulli Fig. 57.",
    "- Not read: Cavendish p. 350 (unreadable scan; archive.org search finds no second scan of vol. II); Bernoulli Fig. 57; Wilson 1851; Black 1756.")
rep("4. Hales (first edition 1727) uses \"fix'd state\" and \"fixt state\" for air, not the name \"fixed air\".",
    "4. Hales (first edition 1727) uses \"fix'd state\" and \"fixt state\" for air; the name \"fixed air\" was not found by OCR search. Chalk with oil of vitriol generates air; lime made of the same chalk absorbs air (p. 223).")
rep("- p. 350: not read (scan unreadable).", "- p. 350: not read (scan unreadable; archive.org advanced search returns only this scan of vol. II).")

open(p, 'w', encoding='utf8').write(t)
print('ok', len(t))
