"""Round 6 budget copy: python3 -m src.r6CV_mutate <checker> <EN> <ED> <certA> <certB> <tmpdir>
Worker CV: deliberately broken certificates; the checker r5CV_check must reject every one.

    python3 -m src.r5CV_mutate <checker> <certA> <certB> <tmpdir>

Each mutation is invalid by construction (reason given in the table); the run fails if the checker
accepts any of them, and also runs the unmodified pair once (must accept).
"""
import os, subprocess, sys


def parse(line):
    t = line.split()
    if t[0] == 'R':
        return None
    m = int(t[9])
    return dict(t=t, kind=t[2], m=m, nid=int(t[0]), par=int(t[1]), vhi=int(t[4]), cap=int(t[8]), bar=10 + 2 * m)


def mutate(src, dst, pick, fn, nth=0):
    """apply fn(tokens, lines context) to the nth line satisfying pick; fn returns list of replacement lines"""
    seen = 0; done = False
    with open(src) as f, open(dst, 'w') as g:
        prev = None
        for line in f:
            if not done:
                p = parse(line)
                if p is not None and pick(p):
                    if seen == nth:
                        out = fn(p, line)
                        g.write(''.join(out)); done = True; continue
                    seen += 1
            g.write(line)
    if not done:
        raise RuntimeError('no target for mutation')


def J(t):
    return ' '.join(t) + '\n'


def m_tn0(p, l):
    t = p['t']; t[p['bar'] + 2] = '0'; return [J(t)]


def m_tneg(p, l):
    t = p['t']; t[p['bar'] + 2] = '-1'; return [J(t)]


def m_td_huge(p, l):
    t = p['t']; t[p['bar'] + 3] = str(int(t[p['bar'] + 3]) * 10 ** 6) ; return [J(t)]


def m_F_decrease(p, l):
    t = p['t']; b = p['bar']; N = int(t[b + 3]); F = t[b + 4:b + 4 + N]
    k = N // 2; F[k] = str(int(F[k - 1]) - 1); t[b + 4:b + 4 + N] = F; return [J(t)]


def m_F_last0(p, l):
    t = p['t']; b = p['bar']; N = int(t[b + 3]); t[b + 3 + N] = '0'; return [J(t)]


def m_F_corner(p, l):
    # F'_i = max(F_i, 10^12): monotone, G only grows, but corner (0,1) needs B F_1 <= 2 G_0 <= 2 C D
    t = p['t']; b = p['bar']; N = int(t[b + 3])
    for i in range(N):
        t[b + 4 + i] = str(max(int(t[b + 4 + i]), 10 ** 12))
    return [J(t)]


def m_F_zero(p, l):
    t = p['t']; b = p['bar']; N = int(t[b + 3])
    for i in range(N):
        t[b + 4 + i] = '0'
    return [J(t)]


def m_N_wrong(p, l):
    t = p['t']; b = p['bar']; N = int(t[b + 3]); t[b + 3] = str(N - 1); del t[b + 3 + N]; return [J(t)]


def m_J_wrong(p, l):
    t = p['t']; t[p['bar'] + 1] = '12'; return [J(t)]


def m_kind(newkind):
    def f(p, l):
        t = p['t'][:p['bar']]; t[2] = newkind; return [J(t)]
    return f


def m_drop(p, l):
    return []


def m_widen_v(p, l):
    t = p['t']; t[4] = str(int(t[4]) + 1); return [J(t)]


def m_peel_gap(p, l):
    t = p['t']; m = p['m']; lo_idx = 10 + 2 * (m - 1); t[lo_idx] = str(int(t[lo_idx]) + 1); return [J(t)]


def m_cap_below(p, l):
    t = p['t']; t[8] = str(int(t[8]) - 1); return [J(t)]


def m_split_mid(p, l):
    t = p['t']; t[p['bar'] + 2] = str(int(t[p['bar'] + 2]) + 1); return [J(t)]


def m_split_var(p, l):
    t = p['t']; t[p['bar'] + 1] = '101' if t[p['bar'] + 1] == '100' else '100'; return [J(t)]


def m_xt(p, l):
    t = p['t']; t[p['bar'] + 1] = '-1'; return [J(t)]


def m_orphan(p, l):
    t = p['t']; t[1] = '999999999999'; return [J(t)]


def m_dupid(p, l):
    return [l, l]


def m_root_v(p, l):
    t = p['t']; t[3] = str(int(t[3]) + 1); return [J(t)]


def m_root_cap(p, l):
    t = p['t']; t[8] = '255'; return [J(t)]


MUT = [
    # (name, file index 0=A 1=B, predicate, fn, nth, why invalid)
    ('Q t=0', 1, lambda p: p['kind'] == 'Q', m_tn0, 0, 'H_N=3C>0 needs t>0'),
    ('Q t<0', 0, lambda p: p['kind'] == 'Q', m_tneg, 5, 't must be >= 0'),
    ('Q t/1e6', 0, lambda p: p['kind'] == 'Q', m_td_huge, 1000, 't too small for exterior cell (3C <= t(2N^2-B) fails)'),
    ('L F not monotone', 1, lambda p: p['kind'] == 'L', m_F_decrease, 3, 'F must be nondecreasing'),
    ('L F_N=0', 0, lambda p: p['kind'] == 'L', m_F_last0, 10, 'G_N = -3CD < 0'),
    ('L F huge (corner)', 0, lambda p: p['kind'] == 'L', m_F_corner, 50, 'corner (0,1): B F_1 > 2 G_0'),
    ('L F huge (corner) B', 1, lambda p: p['kind'] == 'L', m_F_corner, 7, 'corner (0,1)'),
    ('L F zero', 0, lambda p: p['kind'] == 'L', m_F_zero, 99, 'G_N<0'),
    ('L N wrong', 1, lambda p: p['kind'] == 'L', m_N_wrong, 2, 'N fixed by box'),
    ('L J wrong', 0, lambda p: p['kind'] == 'L', m_J_wrong, 3, 'J not in {8,16,32}'),
    ('Q->P feasible', 0, lambda p: p['kind'] == 'Q', m_kind('P'), 300, 'box has feasible points'),
    ('Q->K v>7/2', 1, lambda p: p['kind'] == 'Q' and p['vhi'] > 896, m_kind('K'), 0, 'black-box needs v<=7/2'),
    ('L->K v>7/2', 1, lambda p: p['kind'] == 'L' and p['vhi'] > 896, m_kind('K'), 4, 'black-box needs v<=7/2'),
    ('L->U', 0, lambda p: p['kind'] == 'L', m_kind('U'), 11, 'unresolved leaf => cover incomplete'),
    ('drop Q leaf', 0, lambda p: p['kind'] == 'Q' and p['par'] >= 0, m_drop, 77, 'coverage gap'),
    ('drop L leaf', 1, lambda p: p['kind'] == 'L' and p['par'] >= 0, m_drop, 5, 'coverage gap'),
    ('drop root', 1, lambda p: p['par'] < 0, m_drop, 3, 'root missing'),
    ('widen leaf v', 0, lambda p: p['kind'] == 'Q' and p['par'] >= 0, m_widen_v, 40, 'child box != derived split/peel'),
    ('peel gap', 0, lambda p: p['par'] >= 0 and p['m'] >= 1 and p['kind'] in 'QL', m_peel_gap, 1234, 'interval gap'),
    ('peel cap < step', 1, lambda p: p['m'] >= 1 and p['kind'] in 'QL', m_cap_below, 10, 'remaining steps not covered'),
    ('split mid', 0, lambda p: p['kind'] == 'S', m_split_mid, 20, 'children no longer match'),
    ('split var', 0, lambda p: p['kind'] == 'S' and p['t'][p['bar'] + 1] in ('100', '101'), m_split_var, 5, 'children mismatch'),
    ('X drop cap child flag', 0, lambda p: p['kind'] == 'X' and p['t'][p['bar'] + 1] != '-1', m_xt, 3, 'cap child unexplained, intervals start above 0'),
    ('orphan', 1, lambda p: p['par'] >= 0, m_orphan, 100, 'parent does not exist'),
    ('duplicate node', 1, lambda p: p['kind'] == 'Q' and p['par'] >= 0, m_dupid, 9, 'duplicate id'),
    ('root v shifted', 0, lambda p: p['par'] < 0, m_root_v, 100, 'root grid broken'),
    ('root cap 255', 1, lambda p: p['par'] < 0, m_root_cap, 0, 'roots must allow steps up to h'),
]


def run(checker, files):
    r = subprocess.run([checker, EN, ED] + files, capture_output=True, text=True)
    return r.returncode, (r.stdout.strip().splitlines() or [''])[-1]


def run_eps(checker, en, ed, files):
    r = subprocess.run([checker, en, ed] + files, capture_output=True, text=True)
    return r.returncode, (r.stdout.strip().splitlines() or [''])[-1]


def main():
    global EN, ED
    checker, EN, ED, A, B, tmp = sys.argv[1:7]
    rc, out = run(checker, [A, B])
    print('UNMODIFIED', rc, out, flush=True)
    bad = 0 if rc == 0 else 1
    for name, fi, pick, fn, nth, why in MUT:
        src = [A, B][fi]; dst = os.path.join(tmp, 'mut.txt')
        mutate(src, dst, pick, fn, nth)
        files = [dst, B] if fi == 0 else [A, dst]
        rc, out = run(checker, files)
        ok = rc != 0
        bad += (not ok)
        print('%-24s rc=%d %s | %s | %s' % (name, rc, 'REJECTED' if ok else 'ACCEPTED(!)', out, why), flush=True)
        os.remove(dst)
    # budget mismatch: same certificate claimed at eps = 1/10^5 (> black-box margin) must be rejected
    for en, ed in (('1', '100000'), ('1', '1000')):
        rc, out = run_eps(checker, en, ed, [A, B])
        ok = rc != 0; bad += (not ok)
        print('%-24s rc=%d %s | %s' % ('claim eps=%s/%s' % (en, ed), rc, 'REJECTED' if ok else 'ACCEPTED(!)', out), flush=True)
    print('mutations', len(MUT) + 2, 'not rejected', bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
