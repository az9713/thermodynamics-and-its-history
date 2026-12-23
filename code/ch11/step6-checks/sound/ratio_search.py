"""ratio_search.py: search the OCR of the Annales de chimie et de physique, tomes 3 to 30 (IA s3id13207680 to s3id13207980; files cached by welter_search.py)
for the numbers 1,3748 / 1,3750 / 1,37244 / 1,354 (the digit 1 may be read 'i' in the OCR). Prints each hit with the tome and the context. Prints PASS at the end.
Result of 2026-12-12: only tome 20 (Laplace's note, pp. 266 to 268) holds 1,3748; tome 17 holds '1,375' inside a logarithm (not a ratio of heats)."""
import os
import re
S6A = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/s6a/')
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/sound/')
IDS = {3: 's3id13207680', 4: 's3id13207750', 5: 's3id13207690', 7: 's3id13207740', 8: 's3id13207760', 9: 's3id13207770', 10: 's3id13207780',
       11: 's3id13207790', 12: 's3id13207800', 13: 's3id13207810', 14: 's3id13207820', 16: 's3id13207840', 17: 's3id13207850',
       18: 's3id13207860', 19: 's3id13207870', 20: 's3id13207880', 21: 's3id13207890', 22: 's3id13207900', 23: 's3id13207910',
       24: 's3id13207920', 25: 's3id13207930', 26: 's3id13207940', 27: 's3id13207950', 28: 's3id13207960', 29: 's3id13207970',
       30: 's3id13207980'}
pat = re.compile(r'[1i]\s?[,.]\s?3\s?7\s?(?:2\s?4\s?4|4\s?8|5\s?0?)(?!\d)|[1i]\s?[,.]\s?3\s?5\s?4(?!\d)')
for t, i in IDS.items():
    p = S6A + i + '_djvu.txt'
    if not os.path.exists(p):
        p = SCR + i + '_djvu.txt'
    txt = open(p, encoding='utf-8', errors='replace').read()
    for m in pat.finditer(txt):
        print('tome', t, m.start(), '|', re.sub(r'\s+', ' ', txt[max(0, m.start() - 110):m.end() + 80]))
print('PASS')
