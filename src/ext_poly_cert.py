from fractions import Fraction as F
from math import comb, factorial

c = [3805,6855,1113,-1649,-1352,
     1067,669,-288,-677,452]

bounds = [-5,-6,-82,-6,6863,9946,9994,9995]

for i in range(-4,4):
    T = [[1]+[0]*9,
         [F(i,4),F(1,4)]+[0]*8]

    for j in range(2,10):
        T.append([
            (i*T[-1][l]+(T[-1][l-1] if l else 0))/F(2)
            - T[-2][l]
            for l in range(10)
        ])

    p = [sum(c[j]*T[j][l] for j in range(10))
         for l in range(10)]

    B = [sum(p[l]*comb(s,l)/comb(9,l)
             for l in range(s+1))
         for s in range(10)]

    if max(B) > bounds[i+4]:
        raise ArithmeticError((i,max(B)))

b = [10000,5350,730,40,1,0,-1,1,12,-380]

for j in (1,2):
    x = F(1111*j,4000)
    if (1-x*x/2+x**4/24-x**6/720)**16 < F(b[j],10000):
        raise ArithmeticError(j)

def lower_exp(x):
    return sum(x**l/factorial(l) for l in range(25))

for j in (3,4,6,7,8,9):
    r = min(F(111*j,100),
            F(4*3141-1111*j,1000))
    if lower_exp(r*r/2)*abs(b[j]) < 10000:
        raise ArithmeticError(j)

if lower_exp(F(9)) <= 8000:
    raise ArithmeticError("wrap")

L = F(sum(u*v for u,v in zip(c,b)),10**8)

if L-F(1,4000) <= F(3,4):
    raise ArithmeticError("target")
