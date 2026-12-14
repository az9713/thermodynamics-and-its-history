"""Weekdays and intervals for the dates used in ch20-forerunners.md. Prints PASS last."""
import datetime as d

D = {
    "Herapath: memoir letter, Knowle Hill (p. 416, OCR)": (1820, 5, 23),
    "Herapath: letter to Phillips, Cranford (p. 273, IMG)": (1821, 3, 21),
    "Trimmer note, Heston (p. 417, OCR)": (1821, 5, 21),
    "Joule: read at Manchester (p. 107, IMG)": (1848, 10, 3),
    "Krönig: Berlin, Juli 1856 (day not printed): 1 July as lower bound": (1856, 7, 1),
    "Clausius: Annalen, 5 Jan. 1857 (step 5)": (1857, 1, 5),
    "Joule: letter to the Phil. Mag. editors (OCR)": (1857, 8, 22),
    "Waterston: author introduction dated Sept. 1, 1845 (p. 5, IMG)": (1845, 9, 1),
    "Waterston: received by the Royal Society (p. 1, IMG)": (1845, 12, 11),
    "Waterston: read, abstract Proc. Roy. Soc. 5 p. 604 (p. 78, OCR)": (1846, 3, 5),
    "Waterston: sheet footer 23.3.92 (p. 1, IMG)": (1892, 3, 23),
}
for k, v in D.items():
    print(d.date(*v).strftime("%A"), v, k)

# fixed assertions: the weekdays that the chapter uses
assert d.date(1848, 10, 3).strftime("%A") == "Tuesday"
assert d.date(1857, 1, 5).strftime("%A") == "Monday"
assert d.date(1857, 8, 22).strftime("%A") == "Saturday"
assert d.date(1821, 3, 21).strftime("%A") == "Wednesday"
assert d.date(1820, 5, 23).strftime("%A") == "Tuesday"
assert d.date(1821, 5, 21).strftime("%A") == "Monday"

def days(a, b):
    return (d.date(*b) - d.date(*a)).days

print("Herapath: 23 May 1820 -> 21 Mar 1821:", days((1820, 5, 23), (1821, 3, 21)), "days (print: 'about 10 months', 'upwards of nine months of opposition')")
print("Joule read 3 Oct 1848 -> Clausius 5 Jan 1857:", days((1848, 10, 3), (1857, 1, 5)), "days")
print("Joule read 3 Oct 1848 -> Joule letter 22 Aug 1857:", days((1848, 10, 3), (1857, 8, 22)), "days")
print("Clausius 5 Jan 1857 -> Joule letter 22 Aug 1857:", days((1857, 1, 5), (1857, 8, 22)), "days")
print("Krönig (1 July 1856 lower bound) -> Clausius 5 Jan 1857:", days((1856, 7, 1), (1857, 1, 5)), "days (at most; Krönig's day is not printed in the paper)")
assert d.date(1845, 12, 11).strftime("%A") == "Thursday"
assert d.date(1846, 3, 5).strftime("%A") == "Thursday"
print("Waterston 1 Sep 1845 -> received 11 Dec 1845:", days((1845, 9, 1), (1845, 12, 11)), "days")
print("Waterston received 11 Dec 1845 -> read 5 Mar 1846:", days((1845, 12, 11), (1846, 3, 5)), "days")
print("Waterston received 11 Dec 1845 -> Joule read 3 Oct 1848:", days((1845, 12, 11), (1848, 10, 3)), "days")
print("Waterston received 11 Dec 1845 -> Kronig lower bound 1 Jul 1856:", days((1845, 12, 11), (1856, 7, 1)), "days")
print("Waterston read 5 Mar 1846 -> sheet footer 23 Mar 1892:", days((1846, 3, 5), (1892, 3, 23)), "days =", round(days((1846, 3, 5), (1892, 3, 23))/365.2425, 2), "years")
print("PASS")
