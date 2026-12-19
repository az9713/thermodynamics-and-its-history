"""Calendar checks for the dated acts and life anchors in Chapter 26."""

from datetime import date, time, datetime, timedelta


def main():
    events = [
        (date(1813, 12, 19), 6, "Andrews born"),
        (date(1822, 2, 16), 5, "James Thomson born"),
        (date(1837, 11, 23), 3, "van der Waals born"),
        (date(1853, 9, 21), 2, "Kamerlingh Onnes born"),
        (date(1869, 6, 14), 0, "Andrews received"),
        (date(1869, 6, 17), 3, "Andrews read"),
        (date(1870, 8, 4), 3, "James Thomson in Nature"),
        (date(1871, 6, 2), 4, "Andrews at the Royal Institution"),
        (date(1871, 8, 3), 3, "James Thomson at Edinburgh"),
        (date(1871, 11, 29), 2, "James Thomson at Belfast"),
        (date(1873, 6, 14), 5, "van der Waals defends at Leiden"),
        (date(1874, 2, 5), 3, "Andrews to James Thomson with postscript"),
        (date(1874, 4, 15), 2, "Andrews to James Thomson on acetic acid"),
        (date(1874, 4, 16), 3, "Andrews to James Thomson on the Dutch paper"),
        (date(1874, 8, 19), 2, "British Association opens at Belfast"),
        (date(1874, 8, 26), 2, "British Association closes at Belfast"),
        (date(1874, 9, 24), 3, "Mendeleev to Chemical Society, New Style"),
        (date(1874, 9, 29), 1, "Mendeleev to Physical Society, New Style"),
        (date(1874, 10, 15), 3, "Maxwell's 1874 review"),
        (date(1875, 2, 18), 3, "Maxwell to Chemical Society"),
        (date(1875, 3, 4), 3, "Maxwell lecture in print, first installment"),
        (date(1875, 3, 11), 3, "Maxwell lecture in print, second installment"),
        (date(1885, 11, 26), 3, "Andrews dies"),
        (date(1892, 5, 8), 6, "James Thomson dies"),
        (date(1908, 7, 10), 4, "liquid helium observed"),
        (date(1910, 12, 12), 0, "van der Waals's Nobel lecture"),
        (date(1923, 3, 8), 3, "van der Waals dies"),
        (date(1926, 2, 21), 6, "Kamerlingh Onnes dies"),
    ]
    for day, weekday, event in events:
        assert day.weekday() == weekday, event
        print(f"{day.isoformat()} {day.strftime('%A')} {event}")
    meeting = date(1874, 8, 26) - date(1874, 8, 19)
    assert meeting == timedelta(days=7)
    assert date(1874, 9, 24) - date(1874, 9, 12) == timedelta(days=12)
    assert date(1874, 9, 29) - date(1874, 9, 17) == timedelta(days=12)
    run = date(1908, 7, 10)
    duration = datetime.combine(run, time(19, 30)) - datetime.combine(run, time(5, 45))
    assert duration == timedelta(hours=13, minutes=45)
    print("Belfast bounds 7 days apart; Onnes preparation-to-observation 13 h 45 min")
    print("PASS")


if __name__ == "__main__":
    main()
