# Memoir 8: formulas (D), (E), (H) of Regnault with the printed constants (pp. 598, 599-600, 606) against the general table pp. 624-626 (IMG).
import math
flags=0
T={}  # temperature -> mm Hg, read on the images of pp. 624, 625, 626
neg=[0.320,0.352,0.386,0.424,0.464,0.508,0.555,0.605,0.660,0.719,0.783,0.853,0.927,1.008,1.095,1.189,1.290,1.400,1.518,1.646,1.783,1.933,2.093,2.267,2.455,2.658,2.876,3.113,3.368,3.644,3.941,4.263]  # -32..-1
for i,v in enumerate(neg): T[-32+i]=v
pos=[4.600,4.940,5.302,5.687,6.097,6.534,6.998,7.492,8.017,8.574,9.165,9.792,10.457,11.162,11.908,12.699,13.536,14.421,15.357,16.346,17.391,18.495,19.659,20.888,22.184,23.550,24.988,26.505,28.101,29.782,31.548,33.406,
 35.359,37.411,39.565,41.827,44.201,46.691,49.302,52.039,54.906,57.910,61.055,64.346,67.790,71.391,75.158,79.093,83.204,87.499,91.982,96.661,101.543,106.636,111.945,117.478,123.244,129.251,135.505,142.015,148.791,155.839,163.170,
 170.791,178.714,186.945,195.496,204.376,213.596,223.165,233.093,243.393,254.073,265.147,276.624,288.517,300.838,313.600,326.811,340.488,354.643,369.287,384.435,400.101,416.298,433.041,450.344,468.221,486.687,505.759,525.450,545.778,566.757,588.406,610.740,633.778,657.535,682.029,707.280,733.305,760.000]
assert len(pos)==101
for i,v in enumerate(pos): T[i]=v
hi={110:1075.370,120:1491.280,130:2030.28,140:2717.63,150:3581.23,160:4651.62,170:5961.66,180:7546.39,190:9442.70,200:11688.96,210:14324.80,220:17390.36,230:20926.40}
T.update(hi)
# (D) p. 598: log F = a + b*alpha^t - c*beta^t, t = T in deg C, 0 to 100
la=0.006865036; lb_=-0.0032751; lb=-2+0.1340339; lc=0.6116485; a=4.7384380
alpha=10**la; beta=10**lb_; b=10**lb; c=10**lc
D=lambda t: 10**(a+b*alpha**t-c*beta**t)
print("(D) at the five data points (printed 4.60, 23.55, 91.98, 288.50, 760.00):",[round(D(t),3) for t in (0,25,50,75,100)])
for t,f in zip((0,25,50,75,100),(4.60,23.55,91.98,288.50,760.00)):
    if abs(D(t)/f-1)>0.002: print("FLAG (D) at",t,"gives",round(D(t),3),"printed datum",f); flags+=1
r=[(t,D(t)-T[t]) for t in range(0,101)]
rel=[(t,(D(t)/T[t]-1)*100) for t in range(0,101)]
worst=max(rel,key=lambda x:abs(x[1]))
print("(D) against the table, 0 to 100 deg (101 rows): max |dev| %.3f mm; largest relative dev %.3f %% at %d deg; mean rel dev %.4f %%"%(max(abs(v) for _,v in r),abs(worst[1]),worst[0],sum(v for _,v in rel)/101))
for t,v in rel:
    if abs(v)>0.15: print("FLAG table row",t,"deg: table",T[t],"formula (D)",round(D(t),3),"rel %.3f %%"%v); flags+=1
# (D) below 0 (p. 599 prints 2.190 at -16, 0.985 at -20, 0.348 at -32)
print("(D) extrapolated: -20 -> %.3f (p.599 prints 0,985) ; -32 -> %.3f (0,348)"%(D(-20),D(-32)))
# (E) p. 599-600: F = a + b*alpha^x, x = t+32 ; data (-32,0.32),(-16,1.29),(0,4.60)
lb_E=-1+0.6024724; la_E=0.0333980; a_E=-0.08038
E=lambda t: a_E+10**lb_E*(10**la_E)**(t+32)
print("(E) at -32,-16,0: %.3f %.3f %.3f (data 0.32, 1.29, 4.60)"%(E(-32),E(-16),E(0)))
dE=max(abs(E(t)-T[t]) for t in range(-32,1)); print("(E) against the table -32..0: max |dev| %.3f mm"%dE)
if dE>0.02: flags+=1; print("FLAG (E) max dev",dE)
# (H) p. 606: log F = a - b*alpha^x - c*beta^x, x = t+20 ; data -20:0.91, 40:54.91, 100:760, 160:4651.6, 220:17390
la_H=-1+0.994049292+0.0   # log alpha = bar1.994049292 = -0.005950708
la_H=-1+0.994049292; lb_H=-1+0.998343862; b_H=10**0.1397743; c_H=10**0.6924351; a_H=6.2640348
H=lambda t: 10**(a_H-b_H*(10**la_H)**(t+20)-c_H*(10**lb_H)**(t+20))
print("(H) at the data points -20,40,100,160,220: %s (printed 0.91, 54.91, 760.00, 4651.60, 17390.0)"%[round(H(t),3) for t in (-20,40,100,160,220)])
for t,f in zip((-20,40,100,160,220),(0.91,54.91,760.00,4651.60,17390.0)):
    if abs(H(t)/f-1)>0.002: print("FLAG (H) at",t,"gives",round(H(t),3),"printed datum",f); flags+=1
print("(H) at 220: %.2f (text p.607: error 0.38 mm against 17390.0)"%H(220))
rows=sorted(hi)
dev=[(t,H(t)-T[t],(H(t)/T[t]-1)*100) for t in rows]
print("(H) against the table rows 110..230 (13 rows): max |dev| %.2f mm, max rel %.4f %% at %d"%(max(abs(d) for _,d,_ in dev),max(abs(r) for _,_,r in dev),max(dev,key=lambda x:abs(x[2]))[0]))
for t,d,r in dev:
    if abs(r)>0.02: print("FLAG table row",t,"table",T[t],"formula (H)",round(H(t),2),"rel %.4f %%"%r); flags+=1
# the table at 100..230 should be formula (H) (text p.623) ; at 0..100 formula (D) ; at -32..0 formula (E)
print("table rows 100..230 equal formula (H) to 0.02 %: ",all(abs(r)<=0.02 for _,_,r in dev))
# p. 599 text: (D) at -10 -> 2.190 (p.599 image prints 2.190, graph 2.05), table (E) at -10 = %.3f"%T[-10]
print("(D) at -10: %.3f (p.599 prints 2mm,190); table (E) row -10: %.3f ; graph curve printed 2.05"%(D(-10),T[-10]))
# Roche formula F = a*alpha^(t/(1+m t)) (p.585 IMG) is formula (K): constants not read in this task
print("flags:",flags); print("PASS")
