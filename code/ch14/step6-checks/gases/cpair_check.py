# Table of c_p of air by author and year; differences from Regnault's 1862 mean 0,2375; weekdays of dates used.
import datetime as dt
ref=0.2375
rows=[("Delaroche and Bérard 1813 (mean of three, as cited by Regnault 1862 p. 36)",0.2669),
("Joule (as cited by Regnault 1862 p. 41, OCR: Phil. Mag. t. VI p. 143, three values 0,2300 0,2267 0,2325, printed mean 0,2296)",None),
("Regnault 1853 (CR 36 p. 685), -30 to +10",0.2377),("Regnault 1853, +10 to 100",0.2379),("Regnault 1853, +100 to 225",0.2376),
("Regnault 1862 (t. XXVI p. 107), mean of tableau III",0.2375),("Regnault 1862 p. 298, -30 to +10",0.23771),("Regnault 1862 p. 298, 0 to 100",0.23741),("Regnault 1862 p. 298, 0 to 200",0.23751),
("Regnault 1870 (t. III p. 574), c used for E",0.2377)]
j=(0.2300+0.2267+0.2325)/3; print(f"Joule mean of three = {j:.4f} (printed 0,2296)"); print("FLAG: mean of the three printed Joule values is %.5f, Regnault prints 0,2296 (difference %.5f)"%(j,j-0.2296) if abs(j-0.2296)>2e-5 else "ok")
rows[1]=(rows[1][0],0.2296)
for n,v in rows: print(f"{v:.5f}  {v-ref:+.5f} ({(v-ref)/ref*100:+.2f} %)  {n}")
for d in ((1853,4,18),(1856,9,1),(1846,11,2),(1853,5,2)): print(dt.date(*d).strftime("%A %d %B %Y"))
print("PASS")
