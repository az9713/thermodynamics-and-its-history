"""Section 7 (names table): count each name in the OCR of the translation (pp. 1-55, spaces and hyphen breaks normalised),
list the pages, and mark which of those pages I read on the image. usage: python -X utf8 -I make_names.py"""
import fitz, re
PDF = (__import__('os').path.expanduser('~') + "/Downloads/../AppData/Local/Temp/claude/s/ch21/sunto/b21687158/b21687158.pdf")
PDF = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/b21687158/b21687158.pdf")
d = fitz.open(PDF)
T = {}
for i in range(8, 63):
    t = d[i].get_text()
    t = re.sub(r"-\s*\n\s*", "", t)
    T[i - 7] = re.sub(r"\s+", " ", t)
IMG = {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,29,31,32,33,34,35,36,37,38,39,42,43,44,46,48,49,53,54,55}
# name: (regex, class and what the print says)
N = [
 ("Avogadro*", r"Avogadro", "hypothesis credited with Ampère; \"first of all enunciated by Avogadro, and shortly afterwards by Ampère\" (p. 2). Judgement in print; no title or year"),
 ("Ampère*", r"Amp[eè]re", "with Avogadro; \"as they did\" distinguish molecules from atoms (p. 2); \"the theory of Avogadro and Ampère being constantly the guiding thread\" (p. 42); Ampère's theory extended by Gerhardt (p. 5, p. 33)"),
 ("Dumas*", r"Dumas", "in the opening triad (p. 1); \"already begun by Dumas\" (p. 5); his \"classical memoir, Sur quelques points de la Théorie atomique (Annales de Chimie et de Physique, tom. 33, 1826)\" (p. 16, the only full citation in the letter); \"First Dumas and afterwards Gaudin\" (p. 24); theory of Avogadro, Ampère, and Dumas (p. 33)"),
 ("Gerhardt*", r"Gerhardt", "followed the theory only partly (p. 5); \"an inconsistency of Gerhardt\" (p. 33); \"arbitrarily, in opposition to its precepts\" (p. 34); his formulae coincide with Cannizzaro's only for monatomic radicals (p. 54). Judgement in print, one direction"),
 ("Berzelius*", r"Berzelius", "the dualism and the hypothesis of equal numbers of atoms (p. 3); the prejudice that simple molecules do not divide (p. 5); points 1° to 3° of p. 54"),
 ("Gaudin*", r"Gaudin", "p. 24: \"First Dumas and afterwards Gaudin\" (the molecule of mercury entered whole); Gaudin's words monatomic and biatomic for Hg and H set aside by Cannizzaro"),
 ("Clausius*", r"Clausius", "p. 4 only: \"from Gay-Lussac to Clausius\" (see the Clausius block below)"),
 ("Wurtz*", r"Wurtz", "p. 5 only: \"biatomic radicals perfectly analogous to those lately discovered by Wurtz in organic chemistry\"; in the list \"Gerhardt, Williamson, Hofmann, Wurtz, Berthelot, Frankland\" (p. 5)"),
 ("Laurent", r"Laurent", "p. 4: \"until Laurent and Gerhardt\" (the two methods of formulae)"),
 ("Williamson", r"Williamson", "p. 5 in the list of the discoveries on organic compounds"),
 ("Hofmann", r"Hofmann", "p. 5 in the same list"),
 ("Berthelot", r"Berthelot", "p. 5 in the same list"),
 ("Frankland", r"Frankland", "p. 5 in the same list"),
 ("Regnault", r"Regnault", "p. 32 (his modification of the atomic weights of the metals and his formulae), p. 54 (points 2° and 3°: \"the modification by Regnault\"); the heats are `ch21-heats.md`"),
 ("Woestyn", r"Woestyn", "p. 22 with Garnier: \"have shown that the state of combination does not notably change the calorific [capacity]\" (heats)"),
 ("Garnier", r"Garnier|Gamier", "p. 22 (the OCR reads \"Gamier\"; the image reads \"Garnier\")"),
 ("Bineau", r"Bineau", "pp. 7 and 16: the determination of the density of sulphur above 1000° \"requires confirmation\""),
 ("Gay-Lussac", r"Gay-Lussac", "pp. 2, 3, 4: the law of volumes (p. 2); \"from Gay-Lussac to Clausius\" (p. 4)"),
 ("Dalton", r"Dalton", "p. 2: Berzelius was \"influenced by the atomic theory of Dalton\""),
 ("Wollaston", r"Wollaston", "p. 3: experiments of Wollaston confirmed a law"),
 ("Richter", r"Richter", "p. 3: the laws of Richter extended by Berzelius"),
 ("Proust", r"Proust", "p. 3"),
 ("Lavoisier", r"Lavoisier", "p. 2: Berzelius \"developed and completed the dualistic theory of Lavoisier\""),
 ("Mitscherlich", r"Mitscherlich", ""),
 ("Dulong", r"Dulong", ""),
 ("Petit", r"Petit", ""),
 ("Neumann", r"Neumann", ""),
 ("Kopp", r"Kopp", ""),
 ("Deville", r"Deville", ""),
 ("Kekulé", r"Kekul", ""),
 ("Couper", r"Couper", ""),
 ("Liebig", r"Liebig", ""),
 ("Wöhler", r"W[öo]hler", ""),
 ("Piria", r"Piria", ""),
 ("Pavesi", r"Pavesi", ""),
 ("Karlsruhe", r"Karlsruhe", ""),
 ("De Luca", r"(?i)de luca", "the head of the letter only (addressee)"),
]
out = []
w = out.append
w("## 7. Inputs and the names table")
w("")
w("### 7a. Inputs of the print (what the print takes from others, with the page; no title or year unless the print gives one)")
w("- Gay-Lussac's law of volumes (pp. 2, 3, 4): stated, no citation.")
w("- the researches of the physicists \"from Gay-Lussac to Clausius\" (p. 4): no title, no year.")
w("- Dumas, Annales de Chimie et de Physique, tom. 33, 1826 (p. 16): the only full citation; used for the formulae made with the symbols of the molecules.")
w("- Bineau on sulphur above 1000° (pp. 7, 16): \"requires confirmation\".")
w("- Woestyn and Garnier (p. 22) and Regnault (pp. 32, 54) on the specific heats: `ch21-heats.md`.")
w("- the vapour densities of the substances in T2 and T9, and the elementary analyses behind the components: not cited (p. 8, p. 9).")
w("- the factor 14.438 for air to hydrogen (p. 6): no source.")
w("")
w("### 7b. Names table (counts: OCR of translation pp. 1 to 55, spaces and hyphen breaks normalised; * = the brief asks for the image of each page with a hit)")
w("| name | OCR count | pages with a hit | pages read on the image | what the print says; class (judgement in print, one direction unless marked) |")
w("|---|---|---|---|---|")
for nm, rx, note in N:
    pages = [p for p, t in T.items() if re.search(rx, t)]
    cnt = sum(len(re.findall(rx, t)) for t in T.values())
    seen = [p for p in pages if p in IMG]
    notseen = [p for p in pages if p not in IMG]
    ps = ", ".join(map(str, pages)) or "-"
    ss = ", ".join(map(str, seen)) or "-"
    if notseen:
        ss += f" (text layer only: {', '.join(map(str, notseen))})"
    if not note:
        note = "0 hits in the translation" if cnt == 0 else "see the page map"
    w(f"| {nm} | {cnt} | {ps} | {ss} | {note} |")
w("")
w("The names with 0 hits (Mitscherlich, Dulong, Petit, Neumann, Kopp, Deville, Kekulé, Couper, Liebig, Wöhler, Piria, Pavesi, Karlsruhe) are not in the letter; Dulong and Petit's law is not named although the specific-heat law is used (pp. 22 to 31). **The letter names no congress and no Karlsruhe; De Luca is the addressee only.** The Italian text (SEC) gives 0 hits for Deville, Kopp, Dulong, Petit, Kekulé, Couper and Karlsruhe in the same way.")
w("")
w("### 7c. The Clausius block (the brief's item for the name Clausius*)")
w("| item | answer |")
w("|---|---|")
w("| page | translation p. 4 (idx 11, head \"[P. 323\"; the Italian p. 323 by the head and by the marker [323] of the Liber Liber text); IMG; the only hit in the print |")
w("| lecture | the third (\"In the third lecture I pass in review the various researches of physicists on gaseous bodies\") |")
w("| sentence (IMG) | \"...and show that all the new researches from Gay-Lussac to Clausius confirm the hypothesis of Avogadro and of Ampère that the distances between the molecules, so long as they remain in the gaseous state, do not depend on their nature, nor on their mass, nor on the number of atoms they contain, but only on their temperature and on the pressure to which they are subjected.\" |")
w("| which paper of Clausius | **not named**: the print gives no title, no year, no journal. Candidates from the dates (agent's inference, not print): the paper dated Mon. 5 Jan. 1857 (431 days before the letter; chapter 20) is the only Clausius paper on this subject dated before 12 Mar. 1858 that the brief names; the second paper (14 Aug. 1858) is 155 days after the letter and so cannot be meant |")
w("| date relation | 5 Jan. 1857 (Monday) to 12 Mar. 1858 (Friday) = 431 days; 12 Mar. 1858 to 14 Aug. 1858 (Saturday) = 155 days (`dates.py`) |")
w("| class | judgement in print by Cannizzaro about the work of the physicists (one direction); an answer of Clausius: none found (see `ch20-motion.md`, STATUS COMPLETE: no Cannizzaro in it) |")
w("| the Italian print has the name? | the Italian text of 1991 (SEC) has \"da Gay-Lussac a Clausius\"; the 1858 page image was not seen, so for the first printing: not checked |")
w("| a later statement (type R) | Faraday Lecture 1872 p. 946 (IMG): \"the theory of Avogadro, Ampère, Kroenig, and Clausius\" (Krönig is added in 1872; he is not in the letter of 1858) |")
open((__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/10-names.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("written")
