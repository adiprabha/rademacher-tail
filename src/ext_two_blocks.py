"""Exact checks for Rademacher peeling and two integer-valued blocks.

Run this file with Python 3.8 or newer. No third-party dependencies.
All failures raise exceptions even when run with python -O.
"""
from math import comb, isqrt
from itertools import accumulate


def check_one_below():
    """m=1, h<A and h+A<k, for 1<=k<=440. q=floor(h)<A."""
    count = 0
    for k in range(1, 441):
        P = list(accumulate([0]+[comb(k,i) for i in range(k+1)]))
        def T(t):
            return P[max(0, (k-t+1)//2)]
        limit = 1 << k
        for A in range(2, k):
            V = k+A*A
            for q in range(1, min(A,k-A)):
                z = q+1
                u = max(q+A, V//z-A)
                v = max(u, (2*V+z*z)//(2*z)-A)
                w = max(v, 2*V//z-A)
                if (T(q-A)+T(q+A)+T(u)+T(u+2*A)
                    +T(v)+T(v+2*A)+T(w)+T(w+2*A)) >= limit:
                    raise ArithmeticError(("one below", k, A, q))
                count += 1
    return count


def check_direct():
    """1<=h/A<8, m+k/A^2<16, 2<=A<=6."""
    def add_sign(P, step):
        return [x+y for x,y in zip(P+[0]*step, [0]*step+P)]
    count = 0
    for A in range(2, 7):
        base = [1]
        for m in range(1, 16):
            base = add_sign(base,A)
            P = base
            for k in range(A*A*(16-m)):
                V = m*A*A+k
                G = m*A+k
                C = [0]+list(accumulate(P))
                def T(t):
                    return C[max(0, (G-t+1)//2)]
                for q in range(A-1+(A-1+V)%2, 8*A, 2):
                    z = q+2
                    u = max(q+2*A,V//z)
                    v = max(u,(2*V+z*z)//(2*z))
                    w = max(v,2*V//z)
                    if 2*(T(q)+T(u)+T(v)+T(w)) > C[-1]:
                        raise ArithmeticError(("direct", m, A, k, q))
                    count += 1
                P = add_sign(P,1)
    return count


def check_below():
    """Check all h<A, 1<h<k, 1<=k<400 comparisons for m>=2."""
    count = 0
    for k in range(1, 400):
        P = list(accumulate([0] + [comb(k, i) for i in range(k+1)]))

        def T(t):
            return P[max(0, (k-t+1)//2)]

        p = k % 2
        J = T(p-1)
        for q in range(1, k):
            z = q+1
            C = (1 << k) - 2*T(q)
            u = max(q, k//z)
            w = max(u, (2*k+z*z)//(2*z))
            if 343*C < 64*(8*T(u)+7*T(w)):
                raise ArithmeticError(("m=2", k, q))
            if 4*C < 5*T(k//z):
                raise ArithmeticError(("even m>=4", k, q))

            a, b = (2, 3) if 2*z >= k or (k, q) == (6, 1) else (16, 15)
            if b*(J-T(2*q-2+p)) < a*T(k//z-2+p):
                raise ArithmeticError(("odd m>=3", k, q))
            if (k, q) == (6, 1) and 15*(T(1)-T(2)) < 16*T(3):
                raise ArithmeticError(("odd m>=3, A=2", k, q))
            count += 1
    return count


def block_cover(m, min_K, max_K, max_s, v):
    """Cover min_K<=K<=max_K, 1<=s<=max_s, 256/A<=v."""
    D, B = 256, 4096
    mass = 2**m
    atoms = [((2*j-m)*D, comb(m,j)) for j in range(m+1)]

    def certify(k, K, s, S, branch):
        # [k/D,K/D] x [s/D,S/D]. All threshold variables in units of 1/D.
        z = max(s+2*D, D*k//S)
        y = max(z, D*k//S+s//2, isqrt((2*k+4*D)*D))
        if branch == 1:
            z = max(z,4*D)
        if branch == 2:
            if z >= 4*D:
                return True
            d = max(0, s-isqrt((8*S-2*k)*D)-1)
            y = max(y, z+2*d, D*k//S+s//2+d+d*d//(2*S))
        # Two alternative ways to cover a box by two branches.
        # Branches 1/2 split at t2=4. Branches 3/4 split at d=s_true/3.
        if branch == 3:
            z=max(z,D*k//S+2*s//9)
        if branch == 4:
            y=max(y,D*k//S+8*s//9,z+2*s//3)
        y = max(y,z)
        w = max(y+2*D, 2*D*k//S)
        C = 3*(K-m*D)*D + v*v
        slope = 0
        jumps = {}
        for j,p in atoms:
            e = [q-j-v if q<j else max(0,q-j-v) for q in (s,z,y,w)]
            if max(s+w,z+y) >= 2*j or j*j <= (2*k+4*D)*D:
                for i in range(2):
                    if e[i]+e[3-i] < 0:
                        e[i] = e[3-i] = 0
            for h in e:
                if h <= 0:
                    slope += p
                if h < 0:
                    slope += p
                    jumps[-h] = jumps.get(-h,0)-p
                if h > 0:
                    jumps[h] = jumps.get(h,0)+p

        # Bounds on n from 0+ and each breakpoint. Require 1 <= n <= B.
        low, high = 1, B*(mass-slope)//mass
        if high < low:
            return False
        pieces = []
        base = left = 0
        for x in sorted(jumps):
            a = B*C*((slope-mass)*x + base)
            b = mass*x*(x*x-C)
            if b > 0:
                low = max(low, -((-a)//b))
            elif b < 0:
                high = min(high, a//b)
            elif a > 0:
                return False
            if low > high:
                return False
            pieces.append((left,x,(slope-mass)*B*C,base*B*C))
            slope += jumps[x]
            base -= x*jumps[x]
            left = x
        pieces.append((left,None,(slope-mass)*B*C,base*B*C))

        # Check stationary points of cubic on every open interval.
        while low <= high:
            n = (low+high)//2
            N = n*mass
            for x,y,P,F in pieces:
                T = P+N*C
                if T <= 3*N*x*x or (y is not None and T >= 3*N*y*y):
                    continue
                if F > 0 or 4*T**3 > 27*N*F**2:
                    if T <= 3*N*C:
                        high = n-1
                    else:
                        low = n+1
                    break
            else:
                return True
        return False

    pending = [(min_K*D,max_K*D,D,max_s*D)]
    count = 0
    while pending:
        k,K,s,S = pending.pop()
        if certify(k,K,s,S,0) or (certify(k,K,s,S,3) and certify(k,K,s,S,4)) or (
            certify(k,K,s,S,1) and certify(k,K,s,S,2)
        ):
            count += 1
            continue
        if K-k <= 1 and S-s <= 1:
            raise ArithmeticError(("uncovered box",m,k,K,s,S))
        if K-k > 1 and (S-s <= 1 or (K-k)*D > (S-s)*isqrt(k*D)):
            mid = (k+K)//2
            pending.extend([(mid,K,s,S),(k,mid,s,S)])
        else:
            mid = (s+S)//2
            pending.extend([(k,K,mid,S),(k,K,s,mid)])
    return count

def check_upper_large():
    return sum(block_cover(m, max(16,m), 400, 40, 128) for m in range(1,400))


def check_upper_small():
    return sum(block_cover(m, m, 16, 8, 37) for m in range(1,16))

if __name__ == "__main__":
    for test in [check_one_below, check_below, check_direct,
                 check_upper_small, check_upper_large]:
        print(test.__name__, test(), "passed", flush=True)
