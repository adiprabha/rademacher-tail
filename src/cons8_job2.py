"""JOB 2 driver: nonempty-centre climbs at L = 23..30, each seeded from the previous L's best.

python3 -m src.cons8_job2 <seed> <chains> <steps> [Lstart scale w1 w2 ...]
Exact counts come from src/cons8_build/cons8 (MITM); the final best of every L is
re-counted here independently in Python (MITM with exact integers, no shared code).
"""
import re
import subprocess
import sys
from bisect import bisect_left, bisect_right
from math import isqrt

BIN = "src/cons8_build/cons8"
SEED22 = [3543344163, 3497076218, 2053034139, 693806063, 274387924, 185325441, 85717123,
          29458244, 29029554, 23143158, 15892724, 12281685, 9815733, 7836397, 6945083,
          5673019, 5094635, 4995489, 4779095, 4202484, 2862033, 2564698]


def sums(ws):
    s = [0]
    for x in ws:
        s = [y + x for y in s] + [y - x for y in s]
    return sorted(s)


def py_check(w):
    """Independent exact recount: (tail count, centre count) with MITM in Python."""
    w = sorted(w, reverse=True)
    N = sum(x * x for x in w)
    T = isqrt(2 * N)
    A, B = sums(w[: len(w) // 2]), sums(w[len(w) // 2:])
    cnt = sum(len(B) - bisect_left(B, T + 1 - a) for a in A)
    r = w[2:]
    c0 = T - w[0] - w[1]
    cen = 0
    if c0 >= 0:
        A, B = sums(r[: len(r) // 2]), sums(r[len(r) // 2:])
        cen = sum(bisect_right(B, c0 - a) - bisect_left(B, -c0 - a) for a in A)
    return cnt, cen


def main():
    seed, chains, steps = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    cur, L0 = SEED22, 23
    if len(sys.argv) > 4:
        L0, sc = int(sys.argv[4]), int(sys.argv[5])
        cur = [int(x) * sc for x in sys.argv[6:]]
    for L in range(L0, 31):
        out = subprocess.run([BIN, "cen", str(seed + L), str(L), str(chains), str(steps)] + [str(x) for x in cur],
                             capture_output=True, text=True).stdout
        for line in out.splitlines():
            if line.startswith(("L=", "BEST", "ABOVE", "EQCEN")):
                print(line)
        m = re.search(r"BEST .*vec=\(([0-9,]+)\)", out)
        best = [int(x) for x in m.group(1).split(",")]
        cnt, cen = py_check(best)
        print(f"PYCHECK L={L} tail={cnt}/2^{L} deficit={2**(L-3)-cnt} centre_count={cen}", flush=True)
        cur = best


if __name__ == "__main__":
    main()
