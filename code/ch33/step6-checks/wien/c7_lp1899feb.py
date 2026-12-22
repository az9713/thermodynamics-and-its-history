"""Lummer & Pringsheim, Verh. DPG 1 (1899), session 3 Feb: Tabellen I, II, III."""
import math
def check(rows, n, meanA, meanB):
    A=[l*T for T,l,E,B in rows]; Bc=[E*1e7/T**n*1e9 for T,l,E,B in rows]
    for (T,l,E,B),b in zip(rows,Bc):
        print(T,"lmT",round(l*T),"Em T^-%s"%n,round(b),"printed",B)
    print("mean A %.0f (print %d), mean B %.0f (print %d)"%(sum(A)/len(A),meanA,sum(r[3] for r in rows)/len(rows),meanB))
    assert abs(sum(A)/len(A)-meanA)<=3 and abs(sum(r[3] for r in rows)/len(rows)-meanB)<=1
    assert all(abs(b/r[3]-1)<0.01 for r,b in zip(rows,Bc))
check([(836.5,3.5,220.5,5383),(1087,2.61,795,5227),(1377,2.10,2662,5377),(1416,2.02,3070,5393)],5,2879,5345)
check([(813.5,3.67,178,1308),(947,3.10,387,1290),(1089,2.54,828,1334),(1234,2.29,1560,1313),(1426,2.01,3350,1329)],5.2,2876,1315)
assert 5*2879==14395 and abs(5.2*2876-14955)<=1
c={1.21:13510,1.96:13810,2.20:14240,3.63:14800,4.96:16510}
print("c rises by %.0f %% from 1.21 to 4.96 um"%(100*(c[4.96]/c[1.21]-1)))
print("PASS")
