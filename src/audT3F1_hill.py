"""Auditor T3-F1 (Stage 1, blind): adversarial hill-climb against external Theorem 3.

Minimise the exact ratio  centre / (t2+t3+t4)  over admissible integer vectors
(n >= 3 or v >= 10, both decided exactly by src.audT3F1_fals.analyse) that have
a NONZERO tail sum.  A ratio < 1 is a counterexample to Theorem 3.
Decisions are exact integer comparisons; the ratio is a Fraction.

    python3 -m src.audT3F1_hill SEED RESTARTS STEPS
"""
import random
import sys
import time
from fractions import Fraction

from src.audT3F1_fals import admissible, analyse, approx


def score(w):
    if len(w) < 3 or min(w) < 1:
        return None
    info = analyse(w)
    if not admissible(info):
        return None
    tails = info["t2"] + info["t3"] + info["t4"]
    if tails == 0:
        return None
    return Fraction(info["centre"], tails), info


def mutate(rng, w, maxw):
    w = list(w)
    r = rng.random()
    if r < 0.5:
        i = rng.randrange(len(w))
        w[i] = max(1, min(maxw, w[i] + rng.choice([-3, -2, -1, 1, 2, 3])))
    elif r < 0.65 and len(w) < 34:
        w.append(rng.randint(1, max(1, min(maxw, max(w)))))
    elif r < 0.8 and len(w) > 5:
        w.pop(rng.randrange(len(w)))
    elif r < 0.9:
        k = rng.choice([2, 3])
        w = [min(maxw, x * k) for x in w] if max(w) * k <= maxw else w
    else:
        i = rng.randrange(len(w))
        j = rng.randrange(len(w))
        w[i] = w[j]
    return w


def seed_vector(rng):
    style = rng.randint(0, 3)
    if style == 0:      # 3 large just above h + several small
        base = rng.randint(6, 40)
        return [2 * base + rng.randint(0, base), base + rng.randint(1, base), base, base, base] + \
               [rng.randint(1, base) for _ in range(rng.randint(1, 12))]
    if style == 1:      # two big, many small (v>=10)
        return [rng.randint(20, 90), rng.randint(20, 90)] + [rng.randint(1, 8) for _ in range(rng.randint(12, 30))]
    if style == 2:
        m = rng.randint(6, 20)
        return [rng.randint(1, 50) for _ in range(m)]
    base = rng.randint(3, 20)
    return [base * rng.randint(2, 5), base * rng.randint(1, 3)] + [base + rng.randint(0, 2) for _ in range(rng.randint(3, 6))] + \
           [rng.randint(1, base) for _ in range(rng.randint(0, 16))]


def main(argv):
    seed, restarts, steps = int(argv[1]), int(argv[2]), int(argv[3])
    rng = random.Random(seed)
    t0 = time.time()
    best = None
    viol = 0
    evaluated = 0
    for _ in range(restarts):
        cur = None
        for _try in range(200):
            w = seed_vector(rng)
            sc = score(w)
            evaluated += 1
            if sc is not None:
                cur = (sc[0], w, sc[1])
                break
        if cur is None:
            continue
        for _step in range(steps):
            w2 = mutate(rng, cur[1], 400)
            sc = score(w2)
            evaluated += 1
            if sc is None:
                continue
            if sc[0] < 1:
                viol += 1
                print("VIOLATION", sorted(w2, reverse=True), sc[0])
            if sc[0] <= cur[0]:
                cur = (sc[0], w2, sc[1])
        if best is None or cur[0] < best[0]:
            best = cur
            info = cur[2]
            print("best ratio centre/tails = %s (~%.4f)  w=%s  n=%d v>=10:%s centre=%d tails=(%d,%d,%d)/%d %s"
                  % (cur[0], float(cur[0]), sorted(cur[1], reverse=True), info["n"], info["v_ge10"],
                     info["centre"], info["t2"], info["t3"], info["t4"], info["total"], approx(info)))
            sys.stdout.flush()
    print("hill seed=%d restarts=%d steps=%d evaluated=%d violations=%d wall=%.1fs"
          % (seed, restarts, steps, evaluated, viol, time.time() - t0))
    print("RESULT violations=%d" % viol)
    sys.exit(1 if viol else 0)


if __name__ == "__main__":
    main(sys.argv)
