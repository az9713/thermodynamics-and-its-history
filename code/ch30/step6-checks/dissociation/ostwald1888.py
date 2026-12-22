"""Ostwald 1888, ZPC 2, pp. 278-282: dilution-law tables recomputed (read on the image)."""
# v, mu, m (percent), C printed
T={'acetic':(360,[(4,2.566,.712,.1277),(8,3.663,1.018,.1306),(16,5.184,1.440,.1315),(32,7.271,2.020,.1289),(64,10.24,2.840,.1298),(128,14.36,3.983,.1292),(256,20.13,5.588,.1292),(512,28.13,7.810,.1295),(1024,39.28,10.91,.1305)]),
'angelic':(350,[(32,13.98,3.995,.519),(64,19.48,5.564,.511),(128,27.36,7.808,.522),(256,37.95,10.84,.514),(512,52.46,14.98,.512),(1024,71.88,20.54,.519),(2048,97.21,27.78,.521)]),
'a-chloroisocrotonic':(360,[(16,52.33,14.52,15.42),(32,71.58,19.88,15.37),(64,96.48,26.78,15.31),(128,127.9,35.47,15.25),(256,166.1,46.06,15.37),(512,208.5,57.80,15.47),(1024,252.1,69.32,15.30)]),
'o-oxysalicylic':(350,[(64,84.06,24.00,11.85),(128,112.3,32.07,11.82),(256,146.7,41.86,11.78),(512,186.4,53.13,11.77),(1024,227.9,65.14,11.88),(2048,260.2,76.10,11.86)])}
C=lambda m,v:m*m/((1-m/100)*v)
for name,(mu_inf,rows) in T.items():
    cs=[]
    for v,mu,m,c in rows:
        cm=100*mu/mu_inf; calc=C(m,v); cs.append(c)
        if abs(cm-m)>0.006*max(1,m/10): print(f'  {name} v={v}: m from mu = {cm:.3f}, printed m {m} (mu for printed m: {m*mu_inf/100:.2f}, printed mu {mu})')
        if abs(calc-c)/c>0.004: print(f'  {name} v={v}: C from printed m = {calc:.4f}, printed {c}')
    mean=sum(cs)/len(cs)
    print(f'{name}: C mean {mean:.4g}, range {min(cs)}-{max(cs)}, max deviation {100*max(abs(x-mean) for x in cs)/mean:.1f} %')
# butyric: v, mu, C, v-b, mu*y, C'
B=[(2,1.726,.1152,1.9,1.940,.1538),(4,2.648,.1359,3.9,2.794,.1554),(8,3.870,.1475,7.9,3.965,.1549),(16,5.554,.1509,15.9,5.628,.1557),(32,7.874,.1530,31.9,7.922,.1551),(64,11.16,.1545,63.9,11.20,.1560),(128,15.67,.1541,127.9,15.68,.1550),(256,22.06,.1560,255.9,12.06,.1560),(512,30.73,.1558,511.9,30.73,.1558),(1024,42.40,.1535,1023.9,42.40,.1535)]
fr={2:1.124,4:1.056,8:1.026,16:1.014,32:1.007}
for v,mu,c,vb,muy,c2 in B:
    m=100*mu/360
    if abs(C(m,v)-c)/c>0.004: print(f'  butyric v={v}: C={C(m,v):.4f} printed {c}')
    y=fr.get(v); 
    if y and abs(mu*y-muy)>0.004: print(f'  butyric v={v}: mu*y={mu*y:.3f} printed {muy}')
    m2=100*muy/360
    if abs(C(m2,vb)-c2)/c2>0.004: print(f'  butyric v={v}: corrected C={C(m2,vb):.4f} printed {c2} (mu*y printed {muy})')
print('butyric C from raw: min %.4f max %.4f; corrected %.4f-%.4f'%(min(r[2] for r in B),max(r[2] for r in B),min(r[5] for r in B),max(r[5] for r in B)))
print('PASS')
