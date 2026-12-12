"""Weekdays and Republican-date conversion for chapter 11 lives task. Prints PASS.
Formula (BRIEF-common decision 7): 1 vendemiaire an X = 23 Sept 1801; 12 months of 30 days; years XI.. start 23 Sept
(an VIII starts 23 Sept 1799). Tested on 17 thermidor an X = 5 Aug 1802 and 21 brumaire an VIII = 12 Nov 1799."""
import datetime as D
W = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = ["vendemiaire", "brumaire", "frimaire", "nivose", "pluviose", "ventose", "germinal", "floreal", "prairial", "messidor", "thermidor", "fructidor"]
START = {4: D.date(1795, 9, 23), 7: D.date(1798, 9, 22), 8: D.date(1799, 9, 23), 10: D.date(1801, 9, 23), 11: D.date(1802, 9, 23), 12: D.date(1803, 9, 24)}
def rep(day, month, year):
    return START[year] + D.timedelta(days=MONTHS.index(month) * 30 + day - 1)
assert rep(17, "thermidor", 10) == D.date(1802, 8, 5)
assert rep(21, "brumaire", 8) == D.date(1799, 11, 12)
assert rep(4, "nivose", 8) == D.date(1799, 12, 25)
print("3 nivose VIII =", rep(3, "nivose", 8), W[rep(3, "nivose", 8).weekday()])
print("brumaire VIII runs", rep(1, "brumaire", 8), "to", rep(30, "brumaire", 8))
print("18 brumaire VIII =", rep(18, "brumaire", 8), W[rep(18, "brumaire", 8).weekday()])
assert D.date(1794, 9, 22) + D.timedelta(days=9 * 30 + 6) == D.date(1795, 6, 25)  # 7 messidor an III (an III starts 22 Sept 1794)
dates = [(1749, 3, 23, "Laplace birth FOU/R&C"), (1749, 3, 28, "Laplace birth Arago"), (1773, 4, 4, "Laplace adjoint"), (1795, 6, 25, "Bureau des longitudes decree (usual)"),
         (1795, 11, 20, "Laplace Institut (usual)"), (1799, 11, 12, "ministry"), (1799, 12, 25, "Lucien"), (1799, 12, 24, "Senate 3 nivose"),
         (1808, 4, 24, "comte lettres patentes"), (1814, 4, 3, "Senate deposition (usual)"), (1814, 6, 4, "peer"), (1816, 3, 21, "ordonnance Acad. fr."),
         (1816, 4, 11, "Acad. fr. election"), (1817, 8, 31, "marquis ordonnance"), (1817, 12, 20, "lettres patentes"), (1827, 3, 5, "death"), (1827, 3, 7, "funeral (Biot)"),
         (1827, 4, 2, "Pastoret eloge"), (1827, 4, 19, "son admitted peer"), (1827, 11, 13, "Royer-Collard seance"), (1829, 6, 15, "Fourier eloge"),
         (1781, 6, 21, "Poisson birth"), (1808, 8, 24, "Poisson Bureau"), (1812, 2, 18, "Poisson examiner"), (1812, 3, 23, "Poisson Institut"), (1820, 7, 26, "Poisson Conseil"),
         (1840, 4, 25, "Poisson death"), (1850, 12, 16, "Arago reads Poisson"), (1850, 2, 5, "Biot reads anecdote"), (1763, 5, 3, "Welter birth"), (1852, 7, 6, "Welter death"),
         (1781, 12, 9, "Delaroche birth"), (1789, 10, 12, "Berard birth"), (1869, 6, 10, "Berard death"), (1813, 12, 23, "Delaroche death"),
         (1841, 11, 21, "Clement death"), (1862, 8, 30, "Desormes death"), (1777, 6, 3, "Desormes birth"), (1774, 4, 21, "Biot birth"),
         (1862, 2, 3, "Biot death"), (1800, 5, 25, "Biot associate"), (1803, 4, 11, "Biot member"), (1813, 4, 3, "Reunion order"),
         (1813, 1, 1, "(1813 year only)"), (1788, 3, 20, "Lavoisier repetition"), (1822, 11, 6, "Berthollet death"), (1842, 3, 23, "Arago report (usual?)")]
for y, m, d, n in dates:
    print("%04d-%02d-%02d %s  %s" % (y, m, d, W[D.date(y, m, d).weekday()], n))
assert rep(29, "brumaire", 4) == D.date(1795, 11, 20)  # Laplace named to the Institut (BDL record)
print("5 prairial VII =", rep(5, "prairial", 7), "; 5 prairial VIII =", rep(5, "prairial", 8), "(BDL prints '5 prairial an VII (25 mai 1800)': FLAG)")
print("21 germinal XI =", rep(21, "germinal", 11))
print("PASS")
