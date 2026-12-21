"""cons7: validate src/cons7_eval.cpp (count, n-class, h>0, central interval) against
src/enum.py (sign enumeration) and src/poly.py, plus independent pure-Python classification.

    python3 -m src.cons7_validate SEED NVEC
"""
import os
import random
import subprocess
import sys
from itertools import product

from src import enum as sign_enum
from src import poly

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "cons7_build", "cons7_eval")


def build():
    src = os.path.join(HERE, "cons7_eval.cpp")
    if not os.path.exists(BIN) or os.path.getmtime(BIN) < os.path.getmtime(src):
        os.makedirs(os.path.dirname(BIN), exist_ok=True)
        subprocess.check_call(["c++", "-O3", "-march=native", "-std=c++17", "-o", BIN, src])


def py_classify(w):
    a = sorted((abs(int(x)) for x in w), reverse=True)
    n2 = sum(x * x for x in a)
    A = a[0] + a[1]
    hpos = A * A < 2 * n2
    if not hpos:
        return -1, False
    n = sum(1 for x in a[2:] if (A + x) ** 2 > 2 * n2)
    return n, True


def py_central_nonempty(w):
    a = sorted((abs(int(x)) for x in w), reverse=True)
    n2 = sum(x * x for x in a)
    A = a[0] + a[1]
    r = a[2:]
    best = min(abs(sum(s * x for s, x in zip(sg, r))) for sg in product((1, -1), repeat=len(r)))
    return 1 if (A + best) ** 2 <= 2 * n2 else 0


def run_check(vecs):
    inp = "".join(f"{len(v)} " + " ".join(map(str, v)) + "\n" for v in vecs)
    out = subprocess.run([BIN, "check"], input=inp, capture_output=True, text=True, check=True).stdout
    return [tuple(map(int, line.split())) for line in out.strip().splitlines()]


def main():
    seed = int(sys.argv[1]); nvec = int(sys.argv[2])
    build()
    rng = random.Random(seed)
    eq = [[1, 1, 1], [15, 15, 5, 2], [5, 5, 3, 1], [10, 10, 3, 1], [7, 7, 3, 3, 3, 1]]
    eq += [[K, K] + [1] * (4 * K) for K in range(1, 6)]
    vecs = []
    for v in eq:
        vecs.append(v)
        vecs.append([7 * x for x in v] + [0])
    while len(vecs) < nvec:
        L = rng.randint(3, 14)
        M = rng.choice([1, 2, 3, 5, 10, 100, 10**4, 10**6])
        mode = rng.random()
        if mode < 0.5:
            v = [rng.randint(0, M) for _ in range(L)]
        elif mode < 0.8:  # heads + few values
            a1 = rng.randint(1, M); a2 = rng.choice([a1, rng.randint(0, a1)])
            vals = [rng.randint(0, a1) for _ in range(rng.randint(1, 3))]
            v = [a1, a2] + [rng.choice(vals) for _ in range(L - 2)]
        else:  # perturbed equality case
            b = rng.choice(eq[:9]); K = rng.randint(1, 1000)
            v = [max(0, x * K + rng.randint(-2, 2)) for x in b]
        if sum(v) == 0:
            continue
        rng.shuffle(v)
        vecs.append([x * rng.choice([1, -1]) for x in v])
    res = run_check(vecs)
    bad = 0; eqcount = 0; ncount = {}; npoly = [0]
    for v, r in zip(vecs, res):
        cnt, L, nc, hp, ce = r
        s1, _, tot = sign_enum.hit_counts(v)
        s2 = poly.hit_counts([abs(x) for x in v])[0] if sum(abs(x) for x in v) <= 20000 else s1  # poly is O(L*sum w)
        npoly[0] += sum(abs(x) for x in v) <= 20000
        pn, ph = py_classify(v)
        ok = (cnt == s1 == s2) and L == len(v) and (pn == nc) and (ph == bool(hp))
        if ph:
            pc = py_central_nonempty(v)
            ok = ok and pc == ce
        if 8 * cnt == tot:
            eqcount += 1
        ncount[pn] = ncount.get(pn, 0) + 1
        if not ok:
            bad += 1
            print("MISMATCH", v, r, (s1, s2, pn, ph))
    for v, r in zip(vecs[:len(eq) * 2], res):
        print("EQCASE", v, f"{r[0]}/{2**r[1]}", "is1/8" if 8 * r[0] == 2 ** r[1] else "NOT1/8", "n=", r[2], "central_nonempty=", r[4])
    print(f"validated {len(vecs)} vectors seed={seed}: mismatches={bad}, exact-1/8 hits={eqcount}, n-class histogram={sorted(ncount.items())}, also checked by poly={npoly[0]}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
