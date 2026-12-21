"""All-real-vector check for fixed n by word branching (fixtures 3 and 5).

Reduction.  Pr(a.e > sqrt2 |a|) is invariant under sign changes and
permutations of the coordinates of a, so it suffices to treat the cone
    K = {a in R^n : a_1 >= a_2 >= ... >= a_n >= 0},  a != 0.
Zero padding embeds every smaller n, so one n covers all n' <= n.

Words.  A word is an integer mask in [0, 2^n); read HIGH BIT FIRST,
bit 0 = plus, bit 1 = minus.  The word w is a HIT for a if a.w > sqrt2 |a|.

Fact 1 (prefix order).  If every prefix sum of w' is >= that of w then
a.w' >= a.w for all a in K (Abel summation: a.(w'-w) = sum_j (a_j - a_{j+1})
* prefix_j(w'-w) with a_{n+1} = 0).  So for fixed a the hit set is an upset
and the non-hit set a downset of the prefix order.

Fact 2 (majorant certificate).  Let c_i >= 0 be integers, k = sum c_i,
V = sum c_i w_i.  Suppose P is a real vector with prefix_j(V) <= prefix_j(P)
for all j and |P|^2 <= 2 k^2.  Then for every a in K some w_i with c_i > 0 is
NOT a hit:  min_i a.w_i <= a.V/k <= a.P/k <= |a||P|/k <= sqrt2 |a|.
(Second step is Fact 1's Abel summation again.)  P is produced by pooling
adjacent blocks and clipping, but soundness only uses the two inequalities
just stated, and both are re-verified in exact integer arithmetic.

Search.  State = (H, D): words asserted hits, and the downset D of words
asserted non-hits.  possible = all words outside D that are not impossible
on their own.  A node closes when
  (count)      8*|possible| <= 2^n         (target holds on this branch), or
  (clique)     8*(|H| + c) <= 2^n, where the undecided words are covered by c
               sets of pairwise pair-incompatible words (at most one hit per
               set, so at most |H| + c hits on this branch), or
  (infeasible) a Fact-2 certificate shows H cannot all be hits.
Otherwise branch on an undecided word w: "w hit" (adds the upset of w to H,
and adds to D the downset of every word having a verified pair certificate
with w) / "w not hit" (adds the downset of w to D).  The two branches cover
every a in K.  A node where H meets D or an impossible word is contradictory.
The branching word maximises (#undecided below w) * (#undecided above w);
this choice affects only the tree size, not soundness.
If the tree closes completely, the target holds for every real vector of
length <= n.  Any node left open would make the run INCONCLUSIVE.

Exactness: integers only.  Block means have denominators <= n; everything
is scaled by LCM(1..n).  No floating point is used anywhere.

Run:  python3 -m src.allreal 11
"""
import hashlib
import sys
import time
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm


@lru_cache(maxsize=None)
def signs(mask, n):
    """High-bit-first sign tuple of a word; bit 0 -> +1, bit 1 -> -1."""
    return tuple(1 - 2 * ((mask >> (n - 1 - i)) & 1) for i in range(n))


def prefix_sums(vec):
    out, s = [], 0
    for x in vec:
        s += x
        out.append(s)
    return out


def dominates(w_hi, w_lo, n):
    """True iff every prefix sum of w_hi is >= that of w_lo."""
    return all(x >= y for x, y in zip(prefix_sums(signs(w_hi, n)),
                                      prefix_sums(signs(w_lo, n))))


def upset(mask, n):
    """All words that prefix-dominate the given word (including itself)."""
    return {w for w in range(2 ** n) if dominates(w, mask, n)}


def pooled_majorant(vec):
    """Blocks [(S, L)] of the nonincreasing, nonnegative pooled fit of vec.

    Adjacent blocks are pooled while a block mean is below the next one;
    blocks with nonpositive sum are replaced by zero.  Returned as integer
    block sums S and lengths L (mean = S/L).
    """
    blocks = []
    for x in vec:
        blocks.append([x, 1])
        while len(blocks) > 1 and blocks[-2][0] * blocks[-1][1] < blocks[-1][0] * blocks[-2][1]:
            s, l = blocks.pop()
            blocks[-1][0] += s
            blocks[-1][1] += l
    return [(s if s > 0 else 0, l) for s, l in blocks]


def certificate_ok(words, counts, n):
    """Exact check of Fact 2 for the integer mixture sum counts[i]*words[i]."""
    scale = lcm(*range(1, n + 1))
    k = sum(counts)
    if k <= 0 or any(c < 0 for c in counts):
        return False
    vec = [sum(c * s[i] for c, s in zip(counts, [signs(w, n) for w in words]))
           for i in range(n)]
    maj = []
    for s, l in pooled_majorant(vec):
        maj.extend([s * (scale // l)] * l)          # scale * block mean
    if any(scale * pv > pm for pv, pm in zip(prefix_sums(vec), prefix_sums(maj))):
        return False
    return sum(x * x for x in maj) <= 2 * k * k * scale * scale


def witness_ok(words, a, n):
    """Exact check that sorted nonnegative integer a makes every word a hit."""
    if any(x < y for x, y in zip(a, a[1:])) or a[-1] < 0:
        return False
    bound = 2 * sum(x * x for x in a)
    for w in words:
        y = sum(x * s for x, s in zip(a, signs(w, n)))
        if not (y > 0 and y * y > bound):
            return False
    return True


PAIR_TOTAL = 10      # pair mixtures c1*w1 + c2*w2 with c1 + c2 <= PAIR_TOTAL
TRIPLE_TOTAL = 8     # triple mixtures with c1 + c2 + c3 <= TRIPLE_TOTAL
_PAIR_WEIGHTS = [(c1, c2) for t in range(2, PAIR_TOTAL + 1) for c1 in range(1, t)
                 for c2 in [t - c1] if gcd(c1, c2) == 1]
_TRIPLE_WEIGHTS = [(c1, c2, t - c1 - c2) for t in range(3, TRIPLE_TOTAL + 1)
                   for c1 in range(1, t - 1) for c2 in range(1, t - c1)
                   if gcd(c1, c2, t - c1 - c2) == 1]
_small_cache = {}


def _subset_certificate(sub, n):
    """Cached: small positive integer mixture certificate for a pair/triple."""
    key = (n, sub)
    if key not in _small_cache:
        found = None
        for cs in (_PAIR_WEIGHTS if len(sub) == 2 else _TRIPLE_WEIGHTS):
            if certificate_ok(sub, cs, n):
                found = cs
                break
        _small_cache[key] = found
    return _small_cache[key]


def small_mixture_certificate(words, n):
    """Fact-2 certificate supported on a pair or triple of the words, or None.

    Returns a full count vector aligned with `words` (zeros elsewhere).
    Exact-boundary cases (|P|^2 = 2 exactly) are typically only reachable
    this way, since the iteration in joint_status approaches them only in
    the limit.
    """
    words = list(words)
    for size in (2, 3):
        for idx in combinations(range(len(words)), size):
            cs = _subset_certificate(tuple(words[i] for i in idx), n)
            if cs is not None:
                counts = [0] * len(words)
                for i, c in zip(idx, cs):
                    counts[i] = c
                return counts
    return None


def joint_status(words, n, max_iter=60):
    """Decide whether the words can all be hits for one a in K.

    Returns ("infeasible", counts) with a verified Fact-2 certificate,
    ("feasible", a) with a verified integer witness a in K, or
    ("unknown", None).  Conditional-gradient iteration on integer mixtures.
    """
    words = list(words)
    small = small_mixture_certificate(words, n)
    if small is not None:
        return "infeasible", small
    sg = [signs(w, n) for w in words]
    scale = lcm(*range(1, n + 1))
    counts = [1] * len(words)
    for _ in range(max_iter):
        k = sum(counts)
        vec = [sum(c * s[i] for c, s in zip(counts, sg)) for i in range(n)]
        maj = []
        for s, l in pooled_majorant(vec):
            maj.extend([s * (scale // l)] * l)
        normsq = sum(x * x for x in maj)
        if normsq <= 2 * k * k * scale * scale:
            if certificate_ok(words, counts, n):
                return "infeasible", list(counts)
            return "unknown", None
        dots = [sum(x * y for x, y in zip(maj, s)) for s in sg]
        m = min(dots)
        if m > 0 and m * m > 2 * normsq and witness_ok(words, maj, n):
            return "feasible", maj
        counts[dots.index(m)] += 1
    return "unknown", None


class Tables:
    def __init__(self, n):
        self.n = n
        self.size = 2 ** n
        pre = [prefix_sums(signs(w, n)) for w in range(self.size)]
        self.up = [0] * self.size
        self.down = [0] * self.size
        for w in range(self.size):
            pw = pre[w]
            for v in range(self.size):
                pv = pre[v]
                if all(x >= y for x, y in zip(pv, pw)):   # v dominates w
                    self.up[w] |= 1 << v
                    self.down[v] |= 1 << w
        self.single_possible = 0
        for w in range(self.size):
            if joint_status([w], n)[0] != "infeasible":
                self.single_possible |= 1 << w
        # pair propagation: kills[w] = downset of every word u that has a
        # verified pair certificate with w.  If w is a hit, no word in
        # kills[w] is a hit (u is not, hence nothing below u by Fact 1).
        self.kills = [0] * self.size
        self.incompatible_pairs = 0
        poss = [w for w in range(self.size) if self.single_possible >> w & 1]
        for i, w in enumerate(poss):
            for u in poss[i + 1:]:
                if _subset_certificate((w, u), n) is not None:
                    self.incompatible_pairs += 1
                    self.kills[w] |= self.down[u]
                    self.kills[u] |= self.down[w]


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x ^= low


def minimal_elements(hits, tab):
    """Minimal words of the upset `hits` (those not above another hit)."""
    return [w for w in bits(hits) if tab.down[w] & hits == 1 << w]


def clique_cover_size(words, kills):
    """Number of cliques in a greedy cover of `words` by sets of pairwise
    certified-incompatible words.  At most one word per clique can be a hit,
    so this is an upper bound on the number of hits among `words`.
    (kills[w] bit u  <=>  w and u cannot both be hits; the relation is
    symmetric because a pair certificate survives replacing a word by a
    prefix-smaller one.)
    """
    count = 0
    rest = words
    while rest:                      # greedy, lowest mask (highest word) first
        low = rest & -rest
        v = low.bit_length() - 1
        rest ^= low
        cand = kills[v] & rest
        while cand:
            low = cand & -cand
            u = low.bit_length() - 1
            rest ^= low
            cand &= kills[u] & rest
        count += 1
    return count


def _step(tab, node, denom, stats, leaf_log):
    """Process one node.  Returns [] if it closes, else its two children."""
    hits, dead, depth = node
    n = tab.n
    stats["nodes"] += 1
    stats["max_depth"] = max(stats["max_depth"], depth)
    possible = tab.single_possible & ~dead
    if denom * possible.bit_count() <= tab.size:
        stats["count_leaves"] += 1
        leaf_log.append("C%d;" % possible.bit_count())
        return []
    if hits & ~possible:                     # a hit that cannot be a hit
        stats["infeasible_leaves"] += 1
        leaf_log.append("X;")
        return []
    mins = minimal_elements(hits, tab)
    if mins:
        status, cert = joint_status(mins, n, max_iter=30)
        if status == "infeasible":
            stats["infeasible_leaves"] += 1
            leaf_log.append("I%s;" % ",".join("%d*%d" % (c, w) for c, w in zip(cert, mins) if c))
            return []
    undecided = possible & ~hits
    if denom * (hits.bit_count() + clique_cover_size(undecided, tab.kills)) <= tab.size:
        stats["count_leaves"] += 1
        leaf_log.append("K;")
        return []
    if not undecided:
        stats["open_nodes"] += 1
        leaf_log.append("OPEN;")
        return []
    best, best_score = None, -1
    for w in bits(undecided):
        score = ((tab.down[w] & undecided).bit_count()
                 * (tab.up[w] & undecided).bit_count())
        if score > best_score:
            best, best_score = w, score
    return [(hits | tab.up[best], dead | tab.kills[best], depth + 1),     # w a hit
            (hits, dead | tab.down[best], depth + 1)]                      # w not a hit


def _new_stats():
    return {"nodes": 0, "count_leaves": 0, "infeasible_leaves": 0, "max_depth": 0,
            "open_nodes": 0}


def _subtree(tab, root, denom, max_nodes=None):
    """Depth-first closure of one subtree; returns (stats, sha256 of leaves)."""
    stats = _new_stats()
    h = hashlib.sha256()
    stack = [root]
    while stack:
        node = stack.pop()
        if max_nodes is not None and stats["nodes"] >= max_nodes:
            stats["open_nodes"] += 1 + len(stack)
            h.update(b"OPEN(node limit);")
            break
        log = []
        children = _step(tab, node, denom, stats, log)
        for item in log:
            h.update(item.encode())
        stack.extend(reversed(children))
    return stats, h.hexdigest()


_TAB = None
_DENOM = 8


def _worker(root):
    return _subtree(_TAB, root, _DENOM)


def run(n, max_nodes=None, denom=8, workers=1, frontier=400, progress=False):
    """Run the branching proof for length n.

    denom=8 is the target (hit fraction <= 1/8).  Other values exist only
    for negative controls (e.g. denom=9 must NOT close for n >= 3, because
    three equal weights give exactly 1/8).

    workers > 1: the top of the tree is expanded breadth-first to about
    `frontier` nodes and the subtrees are closed in forked processes.  The
    set of nodes visited is the same as for workers=1; only the order (and
    hence the digest) differs.

    Returns a dict with: closed (bool), nodes, count_leaves, infeasible_leaves,
    max_depth, open_nodes, digest.
    """
    global _TAB, _DENOM
    tab = Tables(n)
    info = {"n": n, "possible_words": tab.single_possible.bit_count(),
            "incompatible_pairs": tab.incompatible_pairs}
    if workers <= 1:
        stats, digest = _subtree(tab, (0, 0, 0), denom, max_nodes)
    else:
        import multiprocessing as mp
        stats = _new_stats()
        h = hashlib.sha256()
        level = [(0, 0, 0)]
        while level and len(level) < frontier:
            nxt = []
            for node in level:
                log = []
                nxt.extend(_step(tab, node, denom, stats, log))
                for item in log:
                    h.update(item.encode())
            level = nxt
        _TAB, _DENOM = tab, denom
        with mp.get_context("fork").Pool(workers) as pool:
            for i, (sub, dig) in enumerate(pool.imap(_worker, level, chunksize=1)):
                for key in ("nodes", "count_leaves", "infeasible_leaves", "open_nodes"):
                    stats[key] += sub[key]
                stats["max_depth"] = max(stats["max_depth"], sub["max_depth"])
                h.update(dig.encode())
                if progress and (i + 1) % 20 == 0:
                    print("  subtree %d/%d nodes=%d open=%d" % (i + 1, len(level), stats["nodes"],
                                                              stats["open_nodes"]), flush=True)
        digest = h.hexdigest()
    stats.update(info)
    stats["closed"] = stats["open_nodes"] == 0
    stats["digest"] = digest
    return stats


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("top", type=int, nargs="?", default=11)
    ap.add_argument("start", type=int, nargs="?", default=1)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--frontier", type=int, default=400)
    args = ap.parse_args()
    ok = True
    for n in range(args.start, args.top + 1):
        t0 = time.time()
        st = run(n, workers=args.workers, frontier=args.frontier, progress=True)
        ok = ok and st["closed"]
        print("n=%d possible_words=%d incompatible_pairs=%d closed=%s nodes=%d count_leaves=%d "
              "infeasible_leaves=%d max_depth=%d open=%d digest=%s time=%.1fs"
              % (n, st["possible_words"], st["incompatible_pairs"], st["closed"], st["nodes"],
                 st["count_leaves"], st["infeasible_leaves"], st["max_depth"], st["open_nodes"],
                 st["digest"][:16], time.time() - t0), flush=True)
    print("RESULT:", "every real vector of length <= %d satisfies the target" % args.top if ok
          else "INCONCLUSIVE (open nodes)")
    sys.exit(0 if ok else 1)
