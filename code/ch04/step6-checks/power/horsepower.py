# Step 6, chapter 4, agent s6-power: horse power arithmetic for Watt's note, Robison 1822 vol. II p. 145.
# Prints PASS or FAIL for each check. Exact fractions. Inputs are the numbers printed on p. 145 (image) and p. 146.
from fractions import Fraction as F
import math
ok=True
def chk(name,cond,detail=''):
    global ok
    print(('PASS ' if cond else 'FAIL ')+name+(' | '+detail if detail else ''))
    ok = ok and cond
# C1: 2 1/2 miles an hour x 150 lb = 33,000 ft lb a minute, with the statute mile of 5,280 ft (NOT stated in the note)
mile=5280
v=F(5,2)*mile/60            # ft a minute
chk('2.5 mi/h = 220 ft/min', v==220, str(v))
chk('220 x 150 = 33000', v*150==33000, str(v*150))
# C2: the same with a mile as other values (sensitivity; no source for these, only to show the figure needs 5,280)
for m in (5000,5280,5300):
    print('INFO  mile %d ft -> %s ft lb/min'%(m, F(5,2)*m/60*150))
# C3: examples of p.145. area of piston = pi d^2/4; load 7 lb/in^2 (p.145 footnote); stroke length L ft; N strokes/min
def hp(d_in,L_ft,N,p_lb=7,factor=1):
    A=math.pi*d_in**2/4                # square inches
    W_stroke=p_lb*A*L_ft               # ft lb per stroke (one direction)
    W_min=W_stroke*N*factor            # factor 1 = N counts all strokes (up and down); 2 = N counts only the pairs
    return A,W_stroke,W_min,W_min/33000
for name,d,L,N,printed in (('40 horse',31.5,7,17.5,40),('20 horse',23.75,5,21.5,20),('10 horse',17.5,4,25,10)):
    A,Ws,Wm,h=hp(d,L,N)
    print('INFO  %s: d=%s in, area=%.2f in2, load 7 lb/in2 -> %.1f lb, per stroke %.1f ft lb, strokes/min %s -> %.0f ft lb/min = %.2f hp (every stroke working, N counted as printed)'%(name,d,A,7*A,Ws,N,Wm,h))
    A,Ws,Wm2,h2=hp(d,L,N,factor=2)
    print('INFO  %s: if N counts the pairs (each pair = 2 working strokes): %.2f hp'%(name,h2))
    chk(name+': printed %d hp is within 3%% of the pairs reading (N = double strokes, 2 working strokes each)'%printed, abs(h2-printed)/printed<0.03, '%.2f'%h2)
    chk(name+': the every-stroke reading is about half of the printed hp (ratio %.3f)'%(h/printed), abs(h/printed-0.5)<0.03)
# C4: with the 10 lb/in2 "work well to"
A,Ws,Wm,h=hp(31.5,7,17.5,p_lb=10)
print('INFO  40-horse engine at 10 lb/in2: %.1f hp'%h)
# C5: injection water, p.146: (1172-100)/(100-50) = 21.44
chk('p.146 injection (1172-100)/(100-50)=21.44', round((1172-100)/(100-50),2)==21.44, str(F(1172-100,100-50)))
# C6: horses kept for night and day, 3 relays x 40 = 120 (p.145)
chk('3 relays x 40 horses = 120', 3*40==120)
# C7: coal per hp-hour in the 40-horse engine, 4 bushels/h -> bushel per horse-hour
print('INFO  4 bushels/h for 40 hp = %s bushel per hp-hour'%F(4,40))
# C8: duty from the 40-horse engine, if the work were 40 hp x 33,000 ft lb/min for 60 min on 4 bushels (NO source applies this; shown as a cross-check)
dut=F(40*33000*60,4)
print('INFO  40 hp x 33000 x 60 min / 4 bushels = %s ft lb per bushel = %.1f million (compare 24 to 32 million, p.145)'%(dut,float(dut)/1e6))
print('PASS' if ok else 'FAIL')
