"""Float exploration (NOT evidence) of the peeled LP R = m eps + R'; args = constraint sets, e.g. VT VFT VFTL VFTLG."""
# float exploration: LP over law of |R'| where R = m*eps + R'
import math, sys, numpy as np
from scipy.optimize import linprog
def val(x, mu, cons, show=False, mode='S', dl=None):
    if mode=='S':
        A=max(1+2*mu,x); B=max(1+2*mu,x+.5); C=max(1+4*mu,2*x)
    else:
        A=x+(dl-1)**2/2; B=x+(dl+1)**2/2; C=2*x+dl*dl
    q=x-mu*mu
    if q<0: return None
    rmax=max(C,math.sqrt(x))*1.5+3
    pts=set(np.round(np.arange(0,rmax,0.02),9))
    for c in [1,A,B,C,math.sqrt(x)]:
        for s in (c-mu,c+mu,c):
            for e in (0,1e-7,-1e-7):
                if s+e>=0: pts.add(s+e)
    if q>0: pts.add(math.sqrt(q))
    s=np.array(sorted(pts))
    def ind(fn):  # E over R of fn(|R|) as a row in s-variables
        return 0.5*(fn(s+mu)+fn(np.abs(s-mu)))
    g=ind(lambda r:(r>A+1e-12)*1.+(r>B+1e-12)+(r>C+1e-12)-(r<=1+1e-12))
    Aeq=[np.ones_like(s), s**2]; beq=[1,q]; Aub=[];bub=[]
    if 'T' in cons:
        Aub.append(-ind(lambda r:1.0*(r<=math.sqrt(x)+1e-12))); bub.append(-.5)
        Aub.append(-1.0*(s<=math.sqrt(q)+1e-12)); bub.append(-.5)
    if 'F' in cons:
        Aub.append(s**4); bub.append(3*q*q)
    if 'G' in cons and q>0:
        for v in np.arange(0.25, rmax, 0.25):
            Aub.append(1.0*(s>=v-1e-12)); bub.append(min(1.0,2*math.exp(-v*v/(2*q))))
    if 'L' in cons:
        Aub.append(-s**4); bub.append(-(3*q*q-2*mu*mu*q))
    if 'W' in cons and mu<1:   # reflection for R' (steps<=mu): windows of R' vs central of R'
        pass
    r=linprog(-g,A_ub=np.array(Aub) if Aub else None,b_ub=bub if Aub else None,A_eq=np.array(Aeq),b_eq=beq,bounds=(0,None),method='highs')
    if r.status!=0: return None
    if show:
        for a_,b_ in zip(s,r.x):
            if b_>1e-9: print(f"   |R'|={a_:.6f} mass {b_:.6f}")
    return -r.fun
if __name__=='__main__':
    xs=[0.5,0.75,1,1.5,2,3,4,6]; mus=[0.1,0.2,0.3,0.4,0.5,0.6,0.75,0.9,1,1.25,1.5,2]
    for cons in sys.argv[1:]:
        print(cons)
        for mu in mus: print(f"{mu:5}", " ".join((lambda v: "   ----" if v is None else f"{v:7.3f}")(val(x,mu,cons)) for x in xs))
