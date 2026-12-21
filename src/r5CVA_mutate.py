"""Auditor CVA: invalid mutants of CV's certificate, run against BOTH checkers in partial-root mode.

python3 -m src.r5CVA_mutate SEED NPER <cva_check> <cv_check_partial_copy> <tmpdir> base1 [base2 ...]
Each mutant is invalid as a proof object (reason printed). A mutant 'survives' a checker if accepted.
"""
import os, random, subprocess, sys


def parse(line):
    t = line.split()
    if not t or t[0] == 'R': return None
    m = int(t[9])
    return dict(t=t, kind=t[2], m=m, nid=int(t[0]), par=int(t[1]))


def nbar(p): return 10 + 2 * p['m']  # index of '|'


MUTS = []
def mut(name, kind_ok, why):
    def deco(fn): MUTS.append((name, kind_ok, why, fn)); return fn
    return deco

@mut('Q t=0', 'Q', 'exterior cell H_N=3C>0 needs t>0')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); t[b + 2] = '0'; return t
@mut('Q t*1e7', 'Q', 'cell 0: H_0>=-C > -tB when tB>C')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); t[b + 2] = str(int(t[b + 2]) * 10 ** 7); return t
@mut('Q td=0', 'Q', 't undefined')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); t[b + 3] = '0'; return t
@mut('Q t<0', 'Q', 'negative multiplier')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); t[b + 2] = '-' + t[b + 2]; return t
@mut('L F_N=0', 'L', 'G_N = -3CD < 0')
def _(p, rng):
    t = p['t'][:]; t[-1] = '0'; return t
@mut('L swap', 'L', 'F made non-monotone (strict pair swapped)')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); F = list(map(int, t[b + 4:]))
    idx = [i for i in range(len(F) - 1) if F[i] < F[i + 1]]
    if not idx: return None
    i = rng.choice(idx); F[i], F[i + 1] = F[i + 1], F[i]; t[b + 4:] = map(str, F); return t
@mut('L F1 huge', 'L', 'corner (0,1): B F_1 > 2 G_0 = -2DH_0 bound exceeded; monotone kept')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); F = list(map(int, t[b + 4:]))
    F = [max(x, 10 ** 15) for x in F]; t[b + 4:] = map(str, F); return t
@mut('L N short', 'L', 'N inconsistent with box / F list truncated')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); t[b + 3] = str(int(t[b + 3]) - 1); t = t[:-1]; return t
@mut('L->K bad c', 'L', 'black-box test fails on the box (v>7/2 or c too large)')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); t[2] = 'K'; return t[:b]
@mut('Q->P', 'Q', 'pruning a feasible-looking box without proof of emptiness')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); t[2] = 'P'; return t[:b]
@mut('L->U', 'L', 'unresolved leaf')
def _(p, rng):
    t = p['t'][:]; b = nbar(p); t[2] = 'U'; return t[:b]
@mut('leaf v narrowed', 'QLK', 'v interval shrunk by 1 mesh unit at the top: gap')
def _(p, rng):
    t = p['t'][:]; t[4] = str(int(t[4]) - 1); return t
@mut('leaf r lo raised', 'QLK', 'last peeled lower end raised by 1: gap (if not tightened away)')
def _(p, rng):
    if p['m'] == 0: return None
    t = p['t'][:]; k = 10 + 2 * (p['m'] - 1); t[k] = str(int(t[k]) + 1); return t
@mut('leaf cap lowered', 'QLK', 'cap lowered by 1: steps in (cap-1,cap] uncovered')
def _(p, rng):
    t = p['t'][:]; t[8] = str(int(t[8]) - 1); return t
@mut('drop leaf', 'QLK', 'leaf removed: its box uncovered')
def _(p, rng): return []
@mut('orphan', 'QL', 'parent id changed to nonexistent')
def _(p, rng):
    t = p['t'][:]; t[1] = str(10 ** 15 + 7); return t
@mut('reparent', 'QL', 'leaf moved under another parent: its old region uncovered')
def _(p, rng):
    t = p['t'][:]; t[1] = str(int(t[1]) + 1); return t
@mut('split d narrowed', 'S', 'split node keeps 2 children but the next line (first child) d-hi or v-hi reduced')
def _(p, rng): return 'NEXTLINE_NARROW'
@mut('X cap child dropped', 'X', 'first child (cap-t child or first peel interval) removed')
def _(p, rng): return 'DROP_NEXT'
@mut('dup id', 'QL', 'duplicate node id')
def _(p, rng): return 'DUP'


def make(src, dst, kind, fn, rng):
    with open(src) as f: lines = f.readlines()
    cand = [i for i, l in enumerate(lines) if (p := parse(l)) and p['kind'] in kind]
    rng.shuffle(cand)
    for i in cand[:50]:
        p = parse(lines[i]); r = fn(p, rng)
        if r is None: continue
        if r == 'NEXTLINE_NARROW':
            q = parse(lines[i + 1]); t = q['t'][:]
            if t[6] == '0': t[5] = str(int(t[5]) - 1)   # non-ray: lower d-hi
            else: t[4] = str(int(t[4]) - 1)
            lines[i + 1] = ' '.join(t) + '\n'
        elif r == 'DROP_NEXT':
            lines[i + 1] = ''  # child (a whole subtree root): its descendants become orphans if internal
            # if the dropped child was internal, also drop its subtree lines (preorder, contiguous)
        elif r == 'DUP':
            lines.insert(i + 1, lines[i])
        else:
            lines[i] = (' '.join(r) + '\n') if r else ''
        with open(dst, 'w') as g: g.writelines(lines)
        return i
    return None


def run(cmd, env=None):
    e = dict(os.environ); e.update(env or {})
    r = subprocess.run(cmd, capture_output=True, text=True, env=e)
    out = (r.stdout.strip().splitlines() or [''])
    last = [l for l in out if l.startswith('ACCEPT') or l.startswith('REJECT') or l.startswith('FAIL') or 'INCOMPLETE' in l]
    acc = r.returncode == 0 and any(l.startswith('ACCEPT') for l in out)
    return acc, (last[0] if last else out[-1])[:110]


def main():
    seed, nper = int(sys.argv[1]), int(sys.argv[2]); mine, cv, tmp = sys.argv[3:6]; bases = sys.argv[6:]
    rng = random.Random(seed)
    for b in bases:
        a1, _ = run([mine, '-partial', b]); a2, _ = run([cv, b], {'CVA_PARTIAL': '1'})
        print('UNMODIFIED', os.path.basename(b), 'cva', a1, 'cv', a2)
    total = surv_mine = surv_cv = 0
    for name, kind, why, fn in MUTS:
        for rep in range(nper):
            b = rng.choice([x for x in bases if (('S' in kind or 'K' in kind) and 'Asub' in x) or True])
            if kind == 'S' or kind == 'K': b = [x for x in bases if 'Asub' in x][0]
            dst = os.path.join(tmp, 'mut.txt')
            i = make(b, dst, kind, fn, rng)
            if i is None: continue
            total += 1
            a1, o1 = run([mine, '-partial', dst]); a2, o2 = run([cv, dst], {'CVA_PARTIAL': '1'})
            surv_mine += a1; surv_cv += a2
            print('%-20s %-9s line=%-7d cva=%s cv=%s | %s || %s' % (name, os.path.basename(b), i + 1, 'SURVIVES' if a1 else 'rejected', 'SURVIVES' if a2 else 'rejected', o1, o2))
    print('mutants=%d survivors_cva=%d survivors_cv=%d' % (total, surv_mine, surv_cv))


if __name__ == '__main__':
    main()
