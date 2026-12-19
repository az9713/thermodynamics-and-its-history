"""Verify dated correspondence and print sequence without assigning days to month-only dates."""

from datetime import date


def main():
    events = {
        "Gibbs born": (date(1839, 2, 11), "Monday"),
        "Maxwell at the Chemical Society": (date(1875, 2, 18), "Thursday"),
        "Maxwell in Nature, first installment": (date(1875, 3, 4), "Thursday"),
        "Maxwell in Nature, second installment": (date(1875, 3, 11), "Thursday"),
        "Maxwell to James Thomson": (date(1875, 7, 8), "Thursday"),
        "Maxwell to Thomas Andrews": (date(1875, 7, 15), "Thursday"),
        "Maxwell at South Kensington": (date(1876, 5, 24), "Wednesday"),
        "Maxwell dies": (date(1879, 11, 5), "Wednesday"),
        "Ostwald to Gibbs from Riga": (date(1887, 4, 26), "Tuesday"),
        "Ostwald to Gibbs about rights": (date(1888, 11, 14), "Wednesday"),
        "Gibbs checks translated proofs": (date(1891, 8, 16), "Sunday"),
        "Gibbs gives publication dates": (date(1891, 12, 11), "Friday"),
        "Nature notices German translation": (date(1892, 7, 14), "Thursday"),
        "Boynton letter in Nature": (date(1900, 3, 1), "Thursday"),
    }
    for event, (day, weekday) in events.items():
        assert day.strftime("%A") == weekday, event

    def interval(first, second):
        return (events[second][0] - events[first][0]).days

    assert interval("Maxwell at the Chemical Society", "Maxwell in Nature, first installment") == 14
    assert interval("Maxwell in Nature, first installment", "Maxwell in Nature, second installment") == 7
    assert interval("Maxwell to James Thomson", "Maxwell to Thomas Andrews") == 7
    assert interval("Gibbs gives publication dates", "Nature notices German translation") == 216
    assert (1878 - 1876) * 12 + 7 - 6 == 25
    print("Fourteen weekdays, correspondence and publication intervals: PASS")


if __name__ == "__main__":
    main()
