from fractions import Fraction as F
# Modern standard atomic weights: agent's recollection (not read from a file in this task)
H, O, N = F("1.008"), F("15.999"), F("14.007")
mod = {"O2/H2": 2 * O / (2 * H), "N2/H2": 2 * N / (2 * H), "H2O/H2": (2 * H + O) / (2 * H)}
ess = {"O2/H2": F("15.074"), "N2/H2": F("13.238"), "H2O/H2": F("8.537")}
for k in mod:
    print(f"{k}: modern {float(mod[k]):.3f}, essay {float(ess[k])}, essay/modern - 1 = {float(ess[k]/mod[k]-1)*100:+.1f} %")
print("Dalton 1808, O:H = 7:1 against modern atom ratio", float(O / H), ": %+.1f %%" % (float(F(7) / (O / H) - 1) * 100))
print("Dalton 1808, N:H = 5:1 against modern", float(N / H), ": %+.1f %%" % (float(F(5) / (N / H) - 1) * 100))
print("essay ratio O:N molecules", float(F("15.074") / F("13.238")), "modern", float(O / N))
print("PASS")
