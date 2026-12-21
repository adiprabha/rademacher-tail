"""Reviewer EA Stage 2: recompute worker's quoted numbers with EA's own code (src.r6EA_check.analyse)."""
from fractions import Fraction as F
from math import comb

from src.r6EA_check import analyse, v_ge

VECS = [(1, 1, 1), (15, 15, 5, 2), (313, 217, 104, 32, 32), (7, 7, 3, 3, 3, 1),
        (160, 158, 18) + (1,) * 15, (5, 5, 3, 1), (10, 10, 3, 1), (46, 27, 26, 5), (2, 2, 1, 1, 1),
        (11, 11, 11, 5, 5, 5, 5), (4, 4, 4) + (1,) * 9, (7, 4, 3, 3, 3, 2), (12, 8, 5, 5, 5, 4, 2, 2, 1),
        (2,) + (1,) * 7, (1,) * 11, (4, 1, 1), (400, 100, 100, 1), (4000, 1000, 1000, 1)]

for v in VECS:
    I = analyse(list(v))
    N = I['N']
    ratio = F(I['T'], I['c0']) if I['c0'] else None
    print(v if len(v) < 12 else (v[:4], '...', len(v)), 'N', N, 'tail', F(I['tailc'], 2 ** N),
          'c0cnt', I['c0'], 'T', (I['T2'], I['T3'], I['T4']), 'n', I['n'],
          'v>=10', v_ge(I, 10), 'v>=1/4', v_ge(I, F(1, 4)), 'T/c0', ratio)
for A in (1, 4, 5, 8, 40):
    m = 2 * A + 1
    c0 = F(2 * comb(m, A), 2 ** m)
    tail = (1 - c0) / 8
    if A <= 8:
        I = analyse([A, A] + [1] * m)
        assert F(I['tailc'], 2 ** I['N']) == tail
        print('A', A, 'v>=10', v_ge(I, 10))
    print('A', A, 'tail', tail if A <= 8 else '', '1/8 - tail =', float(F(1, 8) - tail))
