"""Reviewer XA: tests (i) and (iii) of Theorem X.  Exact integer arithmetic.

  python3 -m src.r6XA_test rand <n> <count> <seed>     random integer vectors, length 4..12
  python3 -m src.r6XA_test named                        the three named vectors
  python3 -m src.r6XA_test scan <N> <maxentry>          exhaustive sorted integer vectors
"""
import itertools
import random
import sys

from src.r6XA_lib import analyse, gen


def verdict(A):
    """Theorem X: SigmaT > 0 => c0 > SigmaT.  Returns (applies, ok)."""
    return (A["T"] > 0, A["c0"] > A["T"])


def rand(n, count, seed):
    rng = random.Random(seed)
    done = pos = ties = minc = viol = eq = c0zero = 0
    lens = {}
    tries = 0
    while done < count:
        tries += 1
        if rng.random() < 0.15:
            N = rng.randint(4, 12)
            vec = sorted((rng.randint(1, rng.choice([6, 15, 40])) for _ in range(N)), reverse=True)
        else:
            vec = gen(rng, n, mmax=12 - 2 - n)
        if not (4 <= len(vec) <= 12) or min(vec) <= 0:
            continue
        A = analyse(vec)
        if A is None or A["n"] != n or not A["v_lt10"]:
            continue
        done += 1
        lens[len(vec)] = lens.get(len(vec), 0) + 1
        applies, ok = verdict(A)
        if A["c0"] == 0:
            c0zero += 1
        if A["c0"] == 2:
            minc += 1
        if vec[2] == vec[3]:
            ties += 1
        if A["c0"] > 0 and A["c0"] == A["T"]:
            eq += 1
            print("EQUALITY with c0>0:", vec)
        if A["c0"] < A["T"]:
            viol += 1
            print("VIOLATION c0<SigmaT:", vec)
        if applies:
            pos += 1
            if not ok:
                print("THEOREM X FAILS:", vec, A["c0"], A["T"])
    print("n=%d seed=%d vectors=%d (tries %d) SigmaT>0: %d  ties a3=a4: %d  minimal centre c0=2^(3-N): %d"
          "  c0=0: %d  violations: %d  equalities with c0>0: %d" % (n, seed, done, tries, pos, ties, minc, c0zero, viol, eq))
    print("lengths:", sorted(lens.items()))


def named():
    for vec in ([11, 11, 11, 10, 8, 4], [91, 55, 55, 55, 41, 9], [11988, 11016, 10996, 10984, 6987, 4011]):
        A = analyse(vec)
        print(vec, "n=%d v<10=%s c0=%d/%d SigmaT=%d/%d parts=%s" % (A["n"], A["v_lt10"], A["c0"], A["tot"], A["T"], A["tot"], A["Tparts"]),
              "tie a3=a4" if vec[2] == vec[3] else "", "X applies" if A["T"] > 0 else "X vacuous",
              "c0>SigmaT" if A["c0"] > A["T"] else ("EQUAL" if A["c0"] == A["T"] else "VIOLATION"))


def scan(N, K):
    tot = reg = pos = eq = viol = c0zero = 0
    byn = {1: 0, 2: 0}
    for vec in itertools.combinations_with_replacement(range(K, 0, -1), N):
        tot += 1
        A = analyse(list(vec))
        if A is None or A["n"] not in (1, 2):
            continue
        reg += 1
        byn[A["n"]] += 1
        if A["c0"] == 0:
            c0zero += 1
            if A["T"] != 0:
                viol += 1
                print("VIOLATION (c0=0, T>0):", vec)
        elif A["c0"] == A["T"]:
            eq += 1
            print("EQUALITY with c0>0:", vec)
        elif A["c0"] < A["T"]:
            viol += 1
            print("VIOLATION:", vec)
        if A["T"] > 0:
            pos += 1
    print("scan N=%d entries<=%d: sorted vectors %d, with n in {1,2}: %d (n=1: %d, n=2: %d), SigmaT>0: %d, c0=0: %d,"
          " equalities with c0>0: %d, violations: %d" % (N, K, tot, reg, byn[1], byn[2], pos, c0zero, eq, viol))


if __name__ == "__main__":
    m = sys.argv[1]
    if m == "rand":
        rand(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif m == "named":
        named()
    elif m == "scan":
        scan(int(sys.argv[2]), int(sys.argv[3]))
