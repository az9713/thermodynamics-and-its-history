from fractions import Fraction as F
rows=[('Exp LXVII Newcastle coal p.176',F(1,2),158,180,51,'nearly 1/3 (digit blotted)'),
      ('Exp LXXIII Rhenish tartar p.178',F(1),443,504,144,'1/3'),
      ('Exp LXXIV Sal Tartar + calx of bones p.178-179',F(1,2),304,112,32,'nearly 1/9')]
for n,v,g,air,w,pr in rows:
    print(n,'| times bulk',air/v,'| air/weight',F(w,g),round(w/g,4),'printed',pr,'| grains per in3',F(w,air),round(w/air,4))
print('Sal Tartar : nitre per bulk = 224 : 180 =',F(224,180))
