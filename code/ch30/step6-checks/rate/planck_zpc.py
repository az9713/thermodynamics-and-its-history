# Planck, Z. phys. Chem. 1 (1887) 577-582; numbers typed from the page images
k=42800*981*242e-10/2
print("Q0 factor q0*M0/x, x =",1/k)           # printed 1.97
rows=[("Essigsaeure",290.2,44.34,37.5),("Ameisensaeure",281.9,58.44,26.8),("Benzol",278.4,29.09,52.5),
      ("Nitrobenzol",278.7,22.30,68.7),("Wasser",273.4,79.58,18.5)]
for n,th,q,tn in rows:
    v=0.0197*th*th/q
    print(n,"calc %.2f printed %.1f"%(v,tn),"| with R=1.987: %.2f"%(1.987*th*th/(100*q)),"| with 273.15:" if n=="Wasser" else "", "%.2f"%(1.987*273.15**2/(100*79.7)) if n=="Wasser" else "")
print("BaCl2/SrCl2: 50/18.5 = %.2f"%(50/18.5))
print("water range: 33/18.5=%.2f 37/18.5=%.2f 43/18.5=%.2f 17/18.5=%.2f 20/18.5=%.2f"%(33/18.5,2.0,43/18.5,17/18.5,20/18.5))
# Ann. 32 pp. 479, 499: unit of molecular weight and the freezing constant
R=828e5
assert abs(2/R/242e-10-1)<0.003
Q0=80*42800*981*18/R; c=273**2/Q0
print("Q0=%.1f theta0^2/Q0=%.1f 102/5.6=%.1f 102/(100/18)=%.1f"%(Q0,c,102/5.6,102/(100/18)))
assert round(Q0,1)==730.2 and round(c,1)==102.1 and round(102/5.6,1)==18.2 and round(102/(100/18),1)==18.4
print("PASS")
