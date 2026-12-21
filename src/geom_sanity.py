"""Sanity: every strict threshold family of sorted nonneg integer weights (0..6, n<=7) is closed under the up-moves of geom_upsets."""
from itertools import combinations_with_replacement, product
from src.geom_upsets import up_moves
bad=0; cnt=0
for n in range(1,8):
    for w in combinations_with_replacement(range(6,-1,-1), n):
        sums={}
        for m in range(1<<n):
            sums[m]=sum(w[i] if (m>>i)&1 else -w[i] for i in range(n))
        for t in set(sums.values()):
            F={m for m in sums if sums[m]>t}
            cnt+=1
            for m in F:
                if any(u not in F for u in up_moves(m,n)): bad+=1; break
print("threshold families checked",cnt,"non-up-sets",bad)
