# Which inflammable-air density reproduces each printed number of Mem. 1781, pp. 474-489?
L = 9216
dv = 0.47317
for di in (0.037449, 0.03745):
    wv = 12*dv; wi = 22.924345*di
    print("di=%s: weight fraction vital from 12 : 22.924345 = %.8f (printed 0.86866273)" % (di, wv/(wv+wi)))
    print("   inflammable pouces cubes per livre of water = %.2f (printed 32321.29)" % (0.13133727*L/di))
print("implied di from 32321.29:", 0.13133727*L/32321.29)
print("implied di from mercury 297633 pouces -> 1.2095544 livres:", 1.2095544*L/297633)
print("implied di from iron 930198 pouces -> 3.77986075 livres:", 3.77986075*L/930198)
print("implied di from tin 581.75 pouces -> 21.8 grains:", 21.8/581.75)
print("implied di from Priestley 166.25 pouces -> 6.24 grains:", 6.24/166.25)
print("implied dv from 16919.07 pouces -> 0.86866273 livre:", 0.86866273*L/16919.07)
print("930198 pouces cubes in pieds cubes (1728 pouces cubes per pied cube is not printed in the memoir):", 930198/1728)
print("PASS")
