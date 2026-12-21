"""Cross-check src/cons8_build/cons8 ('one' mode: DP and MITM) against src.enum brute force.

python3 -m src.cons8_validate <seed> <count>
"""
import random
import re
import subprocess
import sys

from src import enum as sign_enum


def main():
    seed, count = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    bad = 0
    for t in range(count):
        L = rng.randint(3, 14)
        M = rng.choice([2, 5, 20, 1000, 10**6])
        w = sorted((rng.randint(1, M) for _ in range(L)), reverse=True)
        strict, _, _ = sign_enum.hit_counts(w)
        out = subprocess.run(["src/cons8_build/cons8", "one"] + [str(x) for x in w],
                             capture_output=True, text=True).stdout
        dp = re.search(r"^DP tail=(\d+)/2\^(\d+)", out, re.M)
        mm = re.search(r"^MITM\(cen\) L=\d+ tail=(\d+)/2\^(\d+)", out, re.M)
        ok = True
        if dp and int(dp.group(1)) != strict:
            ok = False
        if mm and int(mm.group(1)) != strict:
            ok = False
        if not dp and sum(w) - w[0] - w[1] <= 200000:
            ok = False
        if not ok:
            bad += 1
            print("MISMATCH", w, strict, out)
    print(f"validated {count} vectors, mismatches={bad}")


if __name__ == "__main__":
    main()
