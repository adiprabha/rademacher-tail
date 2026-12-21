"""Auditor CVA: for every P (pruned) box, record the auditor's emptiness reason and try 2000 random
exact admissible fillings to find a configuration inside (would refute the prune).
python3 -m src.r5CVA_pruned SEED certfile..."""
import sys, random
from fractions import Fraction as Fr
from collections import Counter
from src.r5CVA_trace import load, contains, W

def reason(box):
    vlo, vhi, dlo, dhi, ray, cap, m, lo, hi = box
    if not ray and 2*W*vhi + (W-dlo)**2 - 2*W*W <= 0: return 'bbar<=0'
    return 'other(lo>hi / U<0 / cap0-variance)'

def main():
    seed = int(sys.argv[1]); nodes, ch, roots = load(sys.argv[2:]); rng = random.Random(seed)
    P = [(n, nd) for n, nd in nodes.items() if nd[0] == 'P']
    rs = Counter(); hits = 0
    for nid, (k, box, _) in P:
        rs[reason(box)] += 1
        vlo, vhi, dlo, dhi, ray, cap, m, lo, hi = box
        for _ in range(2000):
            d = Fr(rng.randint(dlo*64, dhi*64), W*64) if not ray else 2 + Fr(rng.randint(0, 4000), 1000)
            r = sorted([Fr(rng.randint(lo[j]*64, hi[j]*64), W*64) for j in range(m)], reverse=True)
            rest = [Fr(rng.randint(0, max(0,min(cap, hi[-1] if m else W))*64), W*64) for _ in range(rng.randint(0, 12))]
            r = r + sorted(rest, reverse=True)
            v = sum(x*x for x in r); b = (v + (d-1)**2/2 - 1)/2
            if b <= 0 or (r and b < r[0]) or any(x > 1 for x in r): continue
            if contains(box, v, d, r):
                hits += 1; print('POINT IN PRUNED BOX', nid, box, d, [str(x) for x in r]); break
    print('pruned=%d reasons=%s points_found=%d' % (len(P), dict(rs), hits))
main()
