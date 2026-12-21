"""Auditor T3-F1, Stage 3(b): convention / boundary attacks on external Theorem 3 and on (27).

Part A (exact integers).  The proof never uses b_l > 1 strictly (only b_l >= 1) and
never uses w_i < 1 (only w_i <= 1).  So if the proof is right, (9) must ALSO hold when
weights exactly equal to h are counted as LARGE:  n' = #{c >= h} >= 3  (v' from c < h).
This is a consequence of the proof that the theorem statement does not claim, hence a
genuine falsification test of the proof.  Rational-h constructions with many weights == h.

Part B (exact rationals, units h = 1).  (27) as a stand-alone lemma: for ANY small part Y
(weights <= 1, variance v), any x >= 0 and Delta = max(0, x-1) (the smallest Delta allowed by
x <= Delta+1):     Q_Y(v+Delta) + Q_Y(v+Delta+1/2) <= 2 p_x .
Also the pointwise inequality behind it and the two lower bounds for g.

    python3 -m src.audT3F1_conv SEED COUNT_A COUNT_B
"""
import random
import sys
import time
from fractions import Fraction as Fr
from itertools import product

from src.audT3F1_fals import analyse, from_params
from src.audT3F1_chain import lemma_instance, ramp


def part_a(rng, count):
    tested = adm_new = viol = eq = 0
    minslack = None
    while tested < count:
        hn = rng.choice([1, 2, 3, 4, 5, 6, 8])
        n_eq = rng.randint(1, 6)
        res = [hn] * n_eq
        res += [hn + rng.randint(1, 2 * hn + 1) for _ in range(rng.randint(0, 2))]
        res += [rng.randint(1, hn) for _ in range(rng.randint(0, 10))]
        w = from_params(hn, rng.choice([0, 1, hn, hn + 1, rng.randint(0, 3 * hn)]), res, None)
        if w is None:
            continue
        info = analyse(w)
        tested += 1
        # statement's convention: n = #{> h}; proof-implied convention: n' = n + #{== h}
        if info["n"] >= 3 or info["v_ge10"]:
            continue                      # already covered by the theorem as stated
        if info["n"] + info["eq_h"] < 3:
            continue
        adm_new += 1
        fr = Fr(info["slack"], info["total"])
        if minslack is None or fr < minslack[0]:
            minslack = (fr, info["w"])
        if info["slack"] < 0:
            viol += 1
            print("VIOLATION of proof-implied variant (== h counted large):", info["w"], info["slack"])
        elif info["slack"] == 0:
            eq += 1
    print("part A: tested=%d newly-admissible (n<3, v<10, n+#{==h}>=3)=%d violations=%d equalities=%d min_slack=%s"
          % (tested, adm_new, viol, eq, minslack))
    return viol


def part_b(rng, count):
    fails = 0
    worst = Fr(0)
    worst_inst = None
    pointwise = 0
    for _ in range(count):
        w, x = lemma_instance(rng)
        v = sum(a * a for a in w)
        ys = [sum(s * a for s, a in zip(sg, w)) for sg in product((1, -1), repeat=len(w))]
        N = len(ys)
        px = Fr(sum(1 for y in ys if abs(y - x) <= 1), N)
        for Delta in (max(Fr(0), x - 1), max(Fr(0), x - 1) + Fr(1, 3), x + 2):
            T = v + Delta
            lhs = Fr(sum(1 for y in ys if y > T) + sum(1 for y in ys if y > T + Fr(1, 2)), N)
            if lhs > 2 * px:
                fails += 1
                print("FAIL (27)", w, x, Delta, lhs, px)
            if px > 0 and lhs / (2 * px) > worst:
                worst = lhs / (2 * px)
                worst_inst = (w, x, Delta)
            # pointwise inequality of the 'otherwise' branch and the g lower bounds
            if v < x + 1:
                beta = Fr(2) / (x + 1)
                alpha = 2 - beta * v
                for y in set(ys):
                    if y <= 0:
                        continue
                    g = y * (ramp(y, x) - ramp(-y, x))
                    left = (1 if y > T else 0) + (1 if y > T + Fr(1, 2) else 0)
                    right = (alpha if abs(y - x) <= 1 else 0) + beta * g
                    pointwise += 1
                    if left > right or g < 0:
                        fails += 1
                        print("FAIL pointwise (27)", w, x, Delta, y)
                    for c in (Fr(0), Fr(1, 2)):
                        if y > T + c:
                            lb = (v + c) * min((v + c) / 2, Fr(1))
                            if g < lb or lb < (v - Fr(1, 2) if c == 0 else v):
                                fails += 1
                                print("FAIL g lower bound", w, x, Delta, y, c)
    print("part B: instances=%d (x3 Deltas) pointwise checks=%d fails=%d  largest (Q(T)+Q(T+1/2))/(2p)=%s at %s"
          % (count, pointwise, fails, worst, worst_inst))
    return fails


def main(argv):
    seed, ca, cb = int(argv[1]), int(argv[2]), int(argv[3])
    rng = random.Random(seed)
    t0 = time.time()
    bad = part_a(rng, ca) + part_b(rng, cb)
    print("conv seed=%d wall=%.1fs" % (seed, time.time() - t0))
    print("RESULT failures=%d" % bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv)
