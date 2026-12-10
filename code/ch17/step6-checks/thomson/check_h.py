J=1390
def L_corr(t): return 606.5+0.305*t-(t+0.00002*t**2+0.0000003*t**3)
def L_print(t): return 606.5+0.305*t-(0.00002*t**2+0.0000003*t**3)
paperA={0:1.863,50:1.479,100:1.174,150:0.951,200:0.780}
paperC={0:1.916,50:1.465,100:1.133,150:0.879,200:0.676}
for E in (0.003665,0.00366,1/273):
    print('E=',E)
    for t in paperC:
        hc = L_corr(t)*E/(1+E*t)-0.305
        hp = L_print(t)*E/(1+E*t)-0.305
        print(' t',t,'L_corr',round(L_corr(t),3),'-h Clausius col: paper',paperC[t],'calc(L with -t term)',round(hc,3),'calc(L as printed)',round(hp,3))
print('mu implied by column 2: mu = J(-h+.305)/L')
for t in paperA:
    print(' t',t, round(J*(paperA[t]+0.305)/L_corr(t),4))
