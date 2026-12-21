"""Driver for the cons5 family scans.

    python3 -m src.cons5_run BIN TAG <args for BIN...>

Runs the C screen (src/c/cons5_fam.c), and
  * every X line (C exact counterexample) and every S line (float shortlist, tail > 120)
    is recounted EXACTLY in Python (src.cons5_exact) and classified X / E / near;
  * every E line (C exact equality) is re-verified exactly in Python for the first
    3000 and then every 50th; all E lines are classified by head signature;
  * the C exact top lists (U = all, W = >=2 head patterns hit) are recounted exactly.
Writes the equality list to logs/cons5_eq_<TAG>.txt.gz. Prints a summary.
"""
import gzip
import subprocess
import sys
from collections import Counter
from fractions import Fraction

from src import cons5_exact as X


def exact(fam, a, b, c, k, j):
    if fam == "A":
        cnt, n, per = X.count_A(a, b, c, k, detail=True)
    else:
        cnt, n, per = X.count_B(a, b, k, j, detail=True)
    return cnt, n, per


def signature(fam, per, n):
    tailn = n - (3 if fam == "A" else 2)
    return tuple((''.join('+' if e > 0 else '-' for e in s), str(Fraction(x, 1 << tailn)))
                 for s, x in per if x)


def known_family(fam, a, b, c, k, j):
    if fam == "A":
        w = [a, b, c] + [1] * k
    else:
        w = [a, b] + [1] * k + [2] * j
    # (1,1,1)-scaled? (x,y,y)? (a,a,1^m) m odd <= 2a
    tags = []
    if fam == "A" and a == b and c == 1 and (k + 1) % 2 == 1 and k + 1 <= 2 * a:
        tags.append("(a,a,1^m)")
    return tags, X.forced(w)


def main():
    binp, tag = sys.argv[1], sys.argv[2]
    args = sys.argv[3:]
    fam = args[0]
    proc = subprocess.Popen([binp] + args, stdout=subprocess.PIPE, text=True)
    eqf = gzip.open(f"logs/cons5_eq_{tag}.txt.gz", "wt")
    nE = nEchk = nS = 0
    counterex = []
    sig = Counter()
    forcedh = Counter()
    knownh = Counter()
    shortnear = []
    other = []
    eq_examples = {}
    for line in proc.stdout:
        p = line.split()
        if not p:
            continue
        if p[0] in ("E", "X", "S"):
            if p[0] == "S":
                a, b, c, k, j = (int(p[2]), int(p[3]), int(p[4]), int(p[5]), 0) if p[1] == "A" else \
                    (int(p[2]), int(p[3]), 0, int(p[4]), int(p[5]))
            else:
                a, b, c, k, j = map(int, p[1:6])
            if p[0] == "E":
                nE += 1
                if not (nE <= 3000 or nE % 50 == 0):
                    eqf.write(f"{fam} {a} {b} {c} {k} {j}\n")
                    continue
            cnt, n, per = exact(fam, a, b, c, k, j)
            ex = 8 * cnt - (1 << n)
            if p[0] == "E":
                nEchk += 1
                if ex != 0:
                    print("MISMATCH E", line.strip(), ex)
            if p[0] == "S":
                nS += 1
            if ex > 0:
                counterex.append((fam, a, b, c, k, j, cnt, n))
                print("COUNTEREXAMPLE", fam, a, b, c, k, j, cnt, n, flush=True)
            elif ex == 0:
                if p[0] != "E":
                    nE += 1
                eqf.write(f"{fam} {a} {b} {c} {k} {j}\n")
                sg = signature(fam, per, n)
                sig[sg] += 1
                eq_examples.setdefault(sg, (a, b, c, k, j))
                tags, f = known_family(fam, a, b, c, k, j)
                forcedh[f] += 1
                knownh[tuple(tags)] += 1
            else:
                shortnear.append((Fraction(cnt, 1 << (n - 3)), fam, a, b, c, k, j, (1 << (n - 3)) - cnt))
        else:
            other.append(line.rstrip())
    proc.wait()
    eqf.close()
    print(f"RUN {tag} args={' '.join(args)} exit={proc.returncode}")
    for l in other:
        if l[0] in "NHR":
            print(l)
    print(f"equality cases: {nE} (exactly re-verified in Python: {nEchk}, plus S-shortlist {nS})")
    print("counterexamples:", counterex if counterex else "NONE")
    print("forced-coordinate histogram over classified equality cases:", dict(sorted(forcedh.items())))
    print("known-family tags (classified eq cases):", dict(knownh))
    print("equality head signatures (head pattern: fraction of tail patterns hit), top 15:")
    for sg, m in sig.most_common(15):
        print(f"  {m:9d}  {sg}  e.g. {eq_examples[sg]}")
    shortnear.sort(reverse=True)
    print(f"float-shortlist non-equality (exact): {len(shortnear)}; top 5:")
    for r in shortnear[:5]:
        print("  8Pr=%s ~ %.15f  %s def=%s" % (r[0] if r[0].denominator < 10**30 else '1-deficit/2^(n-3)', float(r[0]), r[1:7], r[7]))
    # recount top lists exactly
    for kind in ("U", "W", "Z", "T"):
        rows = [l.split() for l in other if l.startswith(kind + " ")]
        print(f"top list {kind} (exact recount):")
        for r in rows[:12]:
            a, b, c, k, j = map(int, r[2:7])
            cnt, n, per = exact(fam, a, b, c, k, j)
            fr = Fraction(cnt, 1 << (n - 3))
            d = (1 << (n - 3)) - cnt
            heads_hit = sum(1 for _, x in per if x)
            print(f"  {kind} 8Pr={(fr.numerator / fr.denominator):.15f} w=({a},{b},{c if fam=='A' else ''},1^{k}{',2^'+str(j) if fam=='B' else ''}) n={n} deficit={d if d < 10**15 else '~2^%d' % d.bit_length()} heads_hit={heads_hit} C-float={r[1]}")


if __name__ == "__main__":
    main()
