"""Checks of dates, weekdays, ages and intervals used in ch06-lives.md. Prints PASS on the last line; a difference prints FLAG."""
import datetime as d

flags = []
def chk(label, got, want):
    ok = got == want
    print(("ok   " if ok else "FLAG ") + label + ": " + str(got) + ("" if ok else " (expected " + str(want) + ")"))
    if not ok:
        flags.append(label)

def age(b, e):
    return e.year - b.year - ((e.month, e.day) < (b.month, b.day))
wd = lambda y, m, dd: d.date(y, m, dd).strftime("%A")
# weekdays quoted in the report
for (y, m, dd, w) in [
    (1783, 6, 24, "Tuesday"), (1783, 4, 26, "Saturday"), (1784, 4, 22, "Thursday"),
    (1784, 4, 29, "Thursday"), (1784, 5, 6, "Thursday"), (1785, 10, 21, "Friday"),
    (1820, 3, 26, "Sunday"), (1781, 4, 18, "Wednesday"), (1791, 7, 14, "Thursday"),
    (1785, 8, 6, "Saturday"), (1785, 11, 4, "Friday"), (1783, 11, 12, "Wednesday"),
    (1784, 4, 11, "Sunday"), (1783, 6, 7, "Saturday"), (1783, 6, 28, "Saturday"),
    (1784, 1, 15, "Thursday"), (1783, 1, 16, "Thursday"), (1788, 10, 27, "Monday"),
    (1788, 10, 26, "Sunday"), (1783, 11, 11, "Tuesday"),
]:
    chk(f"weekday {y}-{m:02d}-{dd:02d}", wd(y, m, dd), w)

# Easter 1784 (Gregorian computus, Meeus/Jones/Butcher)
def easter(y):
    a = y % 19; b, c = divmod(y, 100); dd, e = divmod(b, 4); f = (b + 8) // 25
    g = (b - f + 1) // 3; h = (19 * a + b - dd - g + 15) % 30; i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    mo, da = divmod(h + l - 7 * m + 114, 31)
    return d.date(y, mo, da + 1)
chk("Easter 1784", str(easter(1784)), "1784-04-11")

# ages and intervals
chk("Blagden age at death (17 Apr. 1748 to 26 Mar. 1820, whole years)", age(d.date(1748, 4, 17), d.date(1820, 3, 26)), 71)
chk("Blagden baptism 19 Apr. 1748 is after birth day 17 Apr. 1748", d.date(1748, 4, 19) > d.date(1748, 4, 17), True)
chk("Warltire letter to Cavendish note: 18 Apr. 1781 to 24 June 1783, days", (d.date(1783, 6, 24) - d.date(1781, 4, 18)).days, 797)
chk("24 June 1783 to Laplace's letter 28 June 1783, days", (d.date(1783, 6, 28) - d.date(1783, 6, 24)).days, 4)
chk("Watt letter to Priestley 26 Apr. 1783 to reading 22 Apr. 1784, days", (d.date(1784, 4, 22) - d.date(1783, 4, 26)).days, 362)
chk("Cavendish reading 15 Jan. 1784 to Watt reading 29 Apr. 1784, days", (d.date(1784, 4, 29) - d.date(1784, 1, 15)).days, 105)
chk("Blagden Secretary 5 May 1784 is before Watt 2nd reading 6 May 1784 (days)", (d.date(1784, 5, 6) - d.date(1784, 5, 5)).days, 1)
chk("Watt FRS 24 Nov. 1785 minus dinner 21 Oct. 1785, days", (d.date(1785, 11, 24) - d.date(1785, 10, 21)).days, 34)
chk("Lord Charles Cavendish death 28 Apr. 1783 is after Watt letter 26 Apr. 1783 (days)", (d.date(1783, 4, 28) - d.date(1783, 4, 26)).days, 2)
chk("Meusnier age at death (19 June 1754 to 13 June 1793, whole years)", age(d.date(1754, 6, 19), d.date(1793, 6, 13)), 38)
chk("Monge life years (9 May 1746 to 28 July 1818)", age(d.date(1746, 5, 9), d.date(1818, 7, 28)), 72)
chk("Berthollet (9 Dec. 1748 to 6 Nov. 1822) whole years", age(d.date(1748, 12, 9), d.date(1822, 11, 6)), 73)
chk("De Luc (8 Feb. 1727 to 7 Nov. 1817) whole years", age(d.date(1727, 2, 8), d.date(1817, 11, 7)), 90)
chk("Watt reading 29 Apr. 1784 to Fry letter 15 May 1784, days", (d.date(1784, 5, 15) - d.date(1784, 4, 29)).days, 16)
chk("Watt to Fry 15 May 1784 is a Saturday", wd(1784, 5, 15), "Saturday")

print("FLAGS: " + (", ".join(flags) if flags else "none"))
print("PASS" if not flags else "PASS with FLAG (see lines above)")
