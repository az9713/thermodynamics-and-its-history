"""Temperatures from the adopted formula (4) of Arago and Dulong 1830, p. 106-109: e = (1 + 0.7153 t)^5,
t above 100 C in units of 100 C. The printed table of p. 110 (pressures 1 to 50 atm) is NOT in the IA scan,
so this is the agent's computation, not the print. Pressures as the text of p. 109 says:
every half atmosphere from 1 to 8, every atmosphere from 8 to 24, every 5 atmospheres from 25 to 50."""
def adopted(a):
    return 100 + 100 * (a ** 0.2 - 1) / 0.7153

ps = [1 + 0.5 * i for i in range(15)] + list(range(9, 25)) + [25, 30, 35, 40, 45, 50]
print(len(ps), "pressures")
for p in ps:
    print("%5.1f atm  %7.2f C" % (p, adopted(p)))
print("check 24 atm: %.2f (printed observed 224.15 at 23.934 atm; adopted printed 224.02)" % adopted(23.934))
print("check 1 atm: %.2f (formula gives 100 only if (1+0.7153*0)^5 = 1)" % adopted(1))
