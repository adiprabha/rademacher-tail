# regression: reproduce Keller-Klein (49): a1=0.31, x=1, T=10, q=0.4 -> R = 0.09114 +- 1e-5
from fractions import Fraction as Fr
from src import p42_cert as C
from src.p42_iv import ONE
import math
B=C.Bound(Fr(31,100),10,Fr(2,5),x=1)
tot=0
for w,(a,b) in ((1,(0,Fr(2,5))),(2,(Fr(2,5),1)),(3,(0,Fr(2,5)))):
    e,st=C.integrate(B,w,a,b,Fr(1,10**7),stats={}); print(w,e,st.get('cells')); tot=tot+e
ph=0.5*math.erf(1/math.sqrt(2))   # float, display only
print("R = S1+S2+S3+Phi(1)-1/2 in", tot.lo/ONE+ph, tot.hi/ONE+ph)
