"""cons7 driver: run the C++ sampler, then re-verify every shortlisted vector (max per n, TOP list,
EQHIT examples, any OVER1/8) in pure Python with exact Fractions.

    python3 -m src.cons7_run G SEED NACC LMAX
G: 0 uniform, 1 heads+scaled residual, 2 few-valued residual, 3 steps near h, 4 equality-case
perturbations, 5 (K,K-d,c^m) families, 6 multiscale/repeated blocks, 7 small integers <= 12,
9 v-targeted (h normalised), 8 adversarial annealed hill-climb (NACC = evaluations),
10 adversarial hill-climb restricted to central interval nonempty (Pr(|R|<=h)>0).
Optional 5th arg: hill-climb chain length (default 400).
"""
import bisect
import re
import subprocess
import sys
from fractions import Fraction
from itertools import product

from src import enum as sign_enum
from src.cons7_validate import BIN, build, py_classify, py_central_nonempty


def py_count(w):
    """Independent exact count of signs with S > 0 and S^2 > 2*N2 (pure Python)."""
    w = [abs(int(x)) for x in w]
    if len(w) <= 16:
        return sign_enum.hit_counts(w)[0]
    n2 = 2 * sum(x * x for x in w)
    k = len(w) // 2
    A = sorted(sum(s * x for s, x in zip(sg, w[:k])) for sg in product((1, -1), repeat=k))
    B = sorted(sum(s * x for s, x in zip(sg, w[k:])) for sg in product((1, -1), repeat=len(w) - k))
    # S = a + b > 0 and S^2 > n2  <=>  S >= r+1 with r = isqrt(n2)  (integers)
    import math
    t = math.isqrt(n2) + 1
    cnt = 0
    for a in A:
        cnt += len(B) - bisect.bisect_left(B, t - a)
    return cnt


def main():
    G, seed, nacc, lmax = sys.argv[1:5]
    extra_args = sys.argv[5:6]  # optional hill-climb chain length (G=8,10)
    build()
    p = subprocess.Popen([BIN, "run", G, seed, nacc, lmax] + extra_args, stdout=subprocess.PIPE, text=True)
    short = []
    for line in p.stdout:
        sys.stdout.write(line)
        m = re.search(r"\[([0-9,]+)\]", line)
        if m and (line.startswith(("TOP", "OVER", "EQHIT", "CN")) or line.startswith("n=")):
            short.append((line.split()[0], [int(x) for x in m.group(1).split(",")]))
    sys.stdout.flush()
    if p.wait() != 0:
        sys.exit("binary failed")
    over = 0
    for tag, w in short:
        w = [x for x in w if x]
        c = py_count(w)
        fr = Fraction(c, 2 ** len(w))
        n, hp = py_classify(w) if len(w) >= 3 else (None, None)
        extra = ""
        if fr == Fraction(1, 8) and len(w) <= 18:
            extra = f" central_nonempty={py_central_nonempty(w)}"
        flag = ">1/8 !!!" if fr > Fraction(1, 8) else ("=1/8" if fr == Fraction(1, 8) else "<1/8")
        over += fr > Fraction(1, 8)
        print(f"PYVERIFY {tag} n={n} prob={fr} {flag}{extra} w={w}")
    print(f"PYVERIFY done: {len(short)} shortlisted vectors re-counted in Python; over1/8={over}")


if __name__ == "__main__":
    main()
