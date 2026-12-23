import re
f = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-sunto/05-pagemap-b.md")
t = open(f, encoding="utf-8").read()
a = t.index(' Italian (SEC): "Confrontate, dico loro')
b = t.index("- table H1 (IMG)")
new = ' Italian (SEC, Liber Liber text): "Comparate, dico loro, le varie quantità dello stesso elemento, contenute sia nella molecola del corpo libero, sia in quelle di tutti i diversi suoi composti, e non vi potrà sfuggire la seguente legge: le varie quantità dello stesso elemento contenute in diverse molecole son tutte multiple intere di una medesima quantità, la quale, entrando sempre intera, deve a ragione chiamarsi atomo. Difatto:" (the Italian says "dello stesso elemento" and "in diverse molecole": the English "in different molecules" is the same).\n'
t = t[:a] + new + t[b:]
a = t.index("- Italian (SEC) of the volume form:")
b = t.index("### p. 13")
new = '- Italian (SEC) of the volume form: "Se ad alcuno paresse troppo ipotetico il metodo di trovare i pesi delle molecole, compari allora la composizione di volumi eguali dei corpi nello stato aeriforme in eguali condizioni; non gli potrà sfuggire la seguente legge: le varie quantità dello stesso elemento contenute in volumi eguali sia del corpo libero sia dei suoi composti son tutte multiple intere di una medesima quantità; cioè ciascun elemento ha un valore numerico speciale per mezzo del quale e di coefficienti interi si può esprimere la composizione in peso di volumi eguali dei varii corpi ove esso è contenuto." The Italian "in volumi eguali sia del corpo libero sia dei suoi composti" = the English "in equal volumes either of the free element or of its compounds".\n\n'
t = t[:a] + new + t[b:]
open(f, "w", encoding="utf-8", newline="\n").write(t)
print("ok")
