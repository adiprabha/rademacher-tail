"""Auditor XV: 50+ mutants of the n = 1 (one.py, 84 rows) and n = 2 (two.py, 16 rows) tables, run through both
reviewers' verifiers (G2a: src.r4G2a_ver1/ver2 verify(); G2b: src.r4G2b_verify n1()/n2() with the table loader
monkeypatched to return the mutated table).

    python3 -m src.r5XV_m12 <seed> <n_n2> <n_n1> <n_cov1>

n = 2: full table every time (fast).  n = 1 data mutants: SINGLE-ROW mode -- G2a: ver1.coverage is patched to report
no gap (so only that row's own tests run); G2b: the table holds only the mutated row and a final 'uncovered box'
assertion (coverage, which runs after all per-row tests) counts as 'per-row tests passed'.  n = 1 coverage mutants
(row deleted / rectangle shrunk): full table, both verifiers unpatched.
Verdict per mutant: accept / reject (+ reason).  Disagreements and accepted mutants are printed for analysis.
"""
import copy
import contextlib
import io
import random
import sys

from src import r4G2a_ver1 as A1
from src import r4G2a_ver2 as A2
from src import r4G2b_verify as BV
from src import r4G2b_lib as BL


def run_A(mod, rows, single=False):
    old = mod.coverage
    if single:
        mod.coverage = (lambda rows, need_square=True: (1, 1, [], [])) if mod is A1 else old
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            mod.verify(rows, quiet=True)
        return "accept", ""
    except Exception as e:
        return "reject", str(e)[:80]
    finally:
        mod.coverage = old


def run_B(which, rows, single=False):
    name = "load_n1_rows" if which == 1 else "load_n2_rows"
    old = getattr(BV, name)
    setattr(BV, name, lambda: copy.deepcopy(rows))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            (BV.n1 if which == 1 else BV.n2)()
        return "accept", ""
    except Exception as e:
        msg = repr(e)[:80]
        if single and "uncovered box" in msg:
            return "accept", "(per-row tests passed; coverage of one row fails as expected)"
        return "reject", msg
    finally:
        setattr(BV, name, old)


def main(seed, n2n, n1n, ncov):
    rng = random.Random(seed)
    r1 = BL.load_n1_rows()
    r2 = BL.load_n2_rows()
    print("tables: n1 rows", len(r1), "n2 rows", len(r2))
    print("baseline n2:", run_A(A2, r2), run_B(2, r2))
    print("baseline n1 single row 0:", run_A(A1, [r1[0]], True), run_B(1, [r1[0]], True))
    res = []
    for _ in range(n2n):
        rows = copy.deepcopy(r2)
        k = rng.randrange(len(rows))
        typ = rng.choice(["G", "G", "G", "B", "chain", "drop"])
        if typ == "G":
            l, u, J, B, G = rows[k]
            i = rng.randrange(len(G))
            d = rng.choice([1, -1, 1000, -1000, 10 ** 6, -10 ** 6])
            G = list(G)
            G[i] += d
            rows[k] = [l, u, J, B, G] if isinstance(rows[k], list) else (l, u, J, B, G)
            desc = ("n2 G", k, i, d)
        elif typ == "B":
            l, u, J, B, G = rows[k]
            d = rng.choice([-1, 1, -100])
            rows[k] = (l, u, J, B + d, G)
            desc = ("n2 B", k, d)
        elif typ == "chain":
            l, u, J, B, G = rows[k]
            rows[k] = (l + 1, u, J, B, G) if l + 1 < u else (l, u - 1, J, B, G)
            desc = ("n2 box shrunk (gap)", k)
        else:
            del rows[k]
            desc = ("n2 row deleted", k)
        res.append((desc, run_A(A2, rows), run_B(2, rows)))
    for _ in range(n1n):
        k = rng.randrange(len(r1))
        head, data = copy.deepcopy(r1[k])
        typ = rng.choice(["data", "data", "data", "E", "R"])
        head = list(head)
        data = list(data)
        if typ == "data":
            i = rng.randrange(len(data))
            d = rng.choice([1, -1, 1000, -1000, 10 ** 6, -10 ** 6])
            data[i] += d
            desc = ("n1 data", k, i, d)
        elif typ == "E":
            head[5] -= 1
            desc = ("n1 E-1", k)
        else:
            head[4] += 1          # R + 1: rectangle claims larger w range
            desc = ("n1 R+1", k)
        row = (tuple(head) if isinstance(r1[k][0], tuple) else head, data)
        res.append((desc, run_A(A1, [row], True), run_B(1, [row], True)))
    for _ in range(ncov):
        rows = copy.deepcopy(r1)
        k = rng.randrange(len(rows))
        if rng.random() < 0.5:
            del rows[k]
            desc = ("n1 row deleted (full table)", k)
        else:
            head, data = rows[k]
            head = list(head)
            head[2] -= 1          # b0 - 1
            rows[k] = (tuple(head), data)
            desc = ("n1 b0-1 (full table)", k)
        res.append((desc, run_A(A1, rows), run_B(1, rows)))
    agree_rej = agree_acc = dis = 0
    for desc, a, b in res:
        if a[0] == b[0] == "reject":
            agree_rej += 1
        elif a[0] == b[0] == "accept":
            agree_acc += 1
            print("BOTH ACCEPT", desc, a, b)
        else:
            dis += 1
            print("DISAGREE", desc, a, b)
    print("mutants", len(res), "both reject", agree_rej, "both accept", agree_acc, "disagree", dis)


if __name__ == "__main__":
    main(*map(int, sys.argv[1:5]))
