"""Auditor CVB: invalid mutants of the round-6 n=0 cover certificate against both checkers (eps = 3/10^6).

Each mutant is a sub-certificate (whole root rows) with ONE invalidating change. Ground truth for invalidity is
structural (broken coverage / broken witness) and, where not obvious, confirmed here in exact arithmetic with the
auditor's own Python port (src.r6CVB_trace.derive / cellH). A mutant "survives" a checker iff its exit code is 0.
Usage: python3 -m src.r6CVB_mutate SEED REPS MYCHECK CVCHECK_PARTIAL SCRATCHDIR base...
"""
import sys, os, random, subprocess
from fractions import Fraction as Fr
from collections import defaultdict
from src.r6CVB_trace import derive, cellH, cdiv, W

EN, ED = 3, 10 ** 6


def parse(lines):
    recs = {}
    for li, line in enumerate(lines):
        if line.startswith('R'): continue
        head, bar, tail = line.partition('|')
        t = head.split()
        vals = list(map(int, t[3:]))
        m = vals[6]
        recs[li] = dict(li=li, id=int(t[0]), par=int(t[1]), kind=t[2], vals=vals, m=m,
                        box=(vals[0], vals[1], vals[2], vals[3], vals[4], vals[5], m, tuple(vals[7::2][:m]), tuple(vals[8::2][:m])),
                        data=tail.split() if bar else None)
    return recs


def fmt(r):
    s = '%d %d %s %s' % (r['id'], r['par'], r['kind'], ' '.join(map(str, r['vals'])))
    if r['data'] is not None: s += ' | ' + ' '.join(map(str, r['data']))
    return s + '\n'


def union_covers(ivs, cap):
    reach = None
    for l, u in sorted(ivs):
        if reach is None:
            if l > 0: return False
            reach = u
        elif l <= reach: reach = max(reach, u)
        else: break
    return reach is not None and reach >= cap


def x_children_cover(recs, byid, kids, pid, override=None, drop=None):
    """coverage of r_{m+1} in [0, derived cap of parent] by the children of X node pid (after an override/drop)"""
    P = byid[pid]; dv = derive(P['box'])
    if dv is None: return True
    ivs = []
    for c in kids[pid]:
        if drop is not None and c['li'] == drop: continue
        cc = override if (override is not None and c['li'] == override['li']) else c
        if cc['m'] == P['m']: ivs.append((0, cc['vals'][5]))
        else: ivs.append((cc['vals'][7 + 2 * P['m']], cc['vals'][8 + 2 * P['m']]))
    return union_covers(ivs, dv['cap'])


def kfails(box):
    dv = derive(box)
    if dv is None: return False
    c = dv['hi'][0] if box[6] else dv['cap']
    return not (2 * box[1] <= 7 * W and 10000 * c * c <= 1156 * box[0] * W)


def mutants(lines, rng, reps):
    recs = parse(lines); byid = {r['id']: r for r in recs.values()}
    kids = defaultdict(list)
    for r in recs.values():
        if r['par'] != -1: kids[r['par']].append(r)
    leaves = [r for r in recs.values() if r['kind'] in 'PKQL']
    Q = [r for r in leaves if r['kind'] == 'Q']; L = [r for r in leaves if r['kind'] == 'L']; K = [r for r in leaves if r['kind'] == 'K']
    Xs = [r for r in recs.values() if r['kind'] == 'X']; Ss = [r for r in recs.values() if r['kind'] == 'S']
    out = []

    def rep(name, r, **ch):
        n = dict(r); n['vals'] = list(r['vals']); n['data'] = list(r['data']) if r['data'] is not None else None
        for k, v in ch.items(): n[k] = v
        new = list(lines); new[r['li']] = fmt(n); out.append((name, r['id'], new)); return n

    def pick(pool, k=reps):
        pool = list(pool); rng.shuffle(pool); return pool[:k]

    for r in pick(Q): rep('Q_t=0', r, data=[r['data'][0], 0, r['data'][2]])
    for r in pick(Q): rep('Q_t*1e7', r, data=[r['data'][0], int(r['data'][1]) * 10 ** 7, r['data'][2]])
    for r in pick(Q): rep('Q_td=0', r, data=[r['data'][0], r['data'][1], 0])
    for r in pick(Q): rep('Q_t<0', r, data=[r['data'][0], -max(1, int(r['data'][1])), r['data'][2]])
    for r in pick(L): rep('L_FN=0', r, data=r['data'][:-1] + [0])
    for r in pick(L):
        F = list(map(int, r['data'][3:])); idx = [i for i in range(len(F) - 1) if F[i] < F[i + 1]]
        i = rng.choice(idx); F[i], F[i + 1] = F[i + 1], F[i]; rep('L_adjacent_swap', r, data=r['data'][:3] + F)
    for r in pick(L):
        F = list(map(int, r['data'][3:])); i = len(F) // 2; rep('L_F_raised_1e15', r, data=r['data'][:3] + F[:i] + [10 ** 15] * (len(F) - i))
    for r in pick(L): rep('L_truncated', r, data=r['data'][:-1])
    for r in pick([x for x in L if kfails(x['box'])]): rep('L->K', r, kind='K', data=None)
    for r in pick(L): rep('L->U', r, kind='U', data=None)
    for r in pick(Q): rep('Q->P', r, kind='P', data=None)
    # leaf v narrowed: child no longer contains the parent's v-interval
    for r in pick([x for x in leaves if x['vals'][0] < x['vals'][1] and x['par'] != -1 and byid[x['par']]['vals'][0] == x['vals'][0]]):
        v = list(r['vals']); v[0] += 1; rep('leaf_v_narrowed', r, vals=v)
    # peel child: lower end of the new step raised -> gap (ground truth: union no longer covers [0,cap])
    cnt = 0
    for r in pick([x for x in leaves if x['par'] != -1 and byid[x['par']]['kind'] == 'X' and x['m'] == byid[x['par']]['m'] + 1], 10 ** 9):
        v = list(r['vals']); k = 7 + 2 * (r['m'] - 1)
        if v[k] + 1 > v[k + 1]: continue
        v[k] += 1; n = dict(r); n['vals'] = v
        if x_children_cover(recs, byid, kids, r['par'], override=n): continue
        rep('last_r_lo_raised', r, vals=v); cnt += 1
        if cnt >= reps: break
    cnt = 0
    for r in pick([x for x in leaves if x['par'] != -1 and byid[x['par']]['kind'] == 'X' and x['m'] == byid[x['par']]['m'] + 1], 10 ** 9):
        dvp = derive(byid[r['par']]['box'])
        if dvp is None: continue
        need = min(r['vals'][8 + 2 * (r['m'] - 1)], dvp['cap'])
        if need < 1: continue
        v = list(r['vals']); v[5] = need - 1; rep('cap_lowered', r, vals=v); cnt += 1
        if cnt >= reps: break
    cnt = 0
    for r in pick([x for x in leaves if x['par'] != -1], 10 ** 9):
        P = byid[r['par']]
        if P['kind'] == 'X' and x_children_cover(recs, byid, kids, r['par'], drop=r['li']): continue
        new = list(lines); new[r['li']] = ''; out.append(('leaf_dropped', r['id'], new)); cnt += 1
        if cnt >= reps: break
    for r in pick([x for x in leaves if x['par'] != -1]): rep('orphan', r, par=7777777777)
    cnt = 0
    for r in pick([x for x in leaves if x['par'] != -1], 10 ** 9):
        P = byid[r['par']]
        if P['kind'] == 'X' and x_children_cover(recs, byid, kids, r['par'], drop=r['li']): continue
        other = [x for x in Xs if x['id'] != r['par']]
        rep('reparent', r, par=rng.choice(other)['id']); cnt += 1
        if cnt >= reps: break
    for s in pick(Ss):
        w, mid = int(s['data'][0]), int(s['data'][1]); a = kids[s['id']][0]
        v = list(a['vals']); k = 1 if w == 100 else 3 if w == 101 else 8 + 2 * w
        if v[k] != mid:
            a = kids[s['id']][1]; v = list(a['vals'])
        if v[k] != mid or v[k] - 1 < v[k - 1]: continue
        v[k] -= 1; rep('split_child_narrowed', a, vals=v)
    cnt = 0
    for x in pick(Xs, 10 ** 9):
        c = kids[x['id']][0]
        if c['kind'] not in 'PKQL' or x_children_cover(recs, byid, kids, x['id'], drop=c['li']): continue
        new = list(lines); new[c['li']] = ''; out.append(('X_first_child_dropped', c['id'], new)); cnt += 1
        if cnt >= reps: break
    for r in pick(leaves):
        new = list(lines); new[r['li']] = lines[r['li']] + lines[r['li']]; out.append(('duplicate_id', r['id'], new))
    # NEW class: Q leaf with a witness that is valid at budget 1 (eps=0) and invalid at 1-eps (exact ground truth here)
    cnt = 0
    for r in pick(Q, 10 ** 9):
        box = r['box']; dv = derive(box); J = int(r['data'][0]); N = 6 * J if box[1] * 2 <= 7 * W else 16 * J
        Hs = cellH(box, dv, J, N); Bq = cdiv(2 * J * J * dv['Ustar'], W * W); C = 1 << box[6]
        ws = [2 * i * i - Bq for i in range(N + 1)]
        ups = [Fr(-Hs[i], -ws[i]) for i in range(N + 1) if ws[i] < 0]
        if not ups or min(ups) <= 0: continue
        t0 = min(ups)                                   # largest t admissible at budget 1
        if not all(Hs[i] <= t0 * ws[i] for i in range(N + 1)): continue       # valid at budget 1
        if all(Hs[i] + Fr(EN, ED) * C <= t0 * ws[i] for i in range(N + 1)): continue  # must be invalid at 1-eps
        rep('Q_valid_at_budget1_only', r, data=[J, ED * t0.numerator, t0.denominator]); cnt += 1
        if cnt >= 2 * reps: break
    # K leaf whose box is enlarged so that the interface hypotheses fail
    cnt = 0
    for r in pick(K, 10 ** 9):
        v = list(r['vals']); v[1] = 897
        rep('K_vhi_above_7/2', r, vals=v); cnt += 1
        if cnt >= reps: break
    cnt = 0
    for r in pick([x for x in K if x['m'] >= 1], 10 ** 9):
        v = list(r['vals']); v[8] = 256; v[5] = max(v[5], 0)
        nb = (v[0], v[1], v[2], v[3], v[4], v[5], r['m'], tuple(v[7::2][:r['m']]), tuple(v[8::2][:r['m']]))
        if not kfails(nb): continue
        rep('K_step_bound_raised', r, vals=v); cnt += 1
        if cnt >= reps: break
    return out


def run(cmd, env=None):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
    txt = p.stdout.decode(errors='replace').strip().splitlines()
    return p.returncode, (' / '.join(x[:80] for x in txt if not x.startswith('budget eps'))[:170] if txt else '') if p.returncode else 'ACCEPT'


def main():
    seed, reps = int(sys.argv[1]), int(sys.argv[2]); mine, cv, scratch = sys.argv[3:6]; bases = sys.argv[6:]
    rng = random.Random(seed); env = dict(os.environ, CVB_PARTIAL='1')
    tot = 0; surv_m = 0; surv_c = 0; per = defaultdict(lambda: [0, 0, 0])
    for bf in bases:
        lines = open(bf).read().splitlines(keepends=True)
        r1 = run([mine, '-partial', '-eps', str(EN), str(ED), bf]); r2 = run([cv, str(EN), str(ED), bf], env)
        print('BASE %s mine rc=%d cv rc=%d' % (os.path.basename(bf), r1[0], r2[0]), flush=True)
        if r1[0] or r2[0]: raise SystemExit('base not accepted')
        for name, nid, new in mutants(lines, rng, reps):
            fn = os.path.join(scratch, 'mut.txt')
            with open(fn, 'w') as f: f.writelines(new)
            a = run([mine, '-partial', '-eps', str(EN), str(ED), fn]); b = run([cv, str(EN), str(ED), fn], env)
            tot += 1; per[name][0] += 1
            if a[0] == 0: surv_m += 1; per[name][1] += 1
            if b[0] == 0: surv_c += 1; per[name][2] += 1
            print('%-26s %-4s id=%-8d mine rc=%d [%s] | cv rc=%d [%s]' % (name, os.path.basename(bf)[:4], nid, a[0], a[1], b[0], b[1]), flush=True)
    print('classes: ' + ', '.join('%s %d/%d/%d' % (k, v[0], v[1], v[2]) for k, v in per.items()))
    print('TOTAL mutants=%d classes=%d survivors_mine=%d survivors_cv=%d' % (tot, len(per), surv_m, surv_c))


if __name__ == '__main__':
    main()
