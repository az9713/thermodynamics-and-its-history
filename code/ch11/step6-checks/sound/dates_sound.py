"""dates_sound.py: weekdays of the dates that the sound task meets (Gregorian; Python)."""
import datetime
D = {
 'Laplace note read 25 Nov 1816 (Annales 3 p. 162, IMG)': (1816, 11, 25),
 'Laplace theorem read 23 Dec 1816 (Annales 3 p. 238, IMG)': (1816, 12, 23),
 'Mecanique celeste livre XII sheet head AVRIL 1823 (first of month)': (1823, 4, 1),
 'Bureau des longitudes experiments 21 June 1822 (recollection)': (1822, 6, 21),
 'Bureau des longitudes experiments 22 June 1822 (recollection)': (1822, 6, 22),
 'Competition of the Institut, Sept 1812 (day not printed): 14 Sept 1812 example only': (1812, 9, 14),
}
for k, (y, m, d) in D.items():
    print(datetime.date(y, m, d).strftime('%A'), y, m, d, '|', k)
print('PASS')
