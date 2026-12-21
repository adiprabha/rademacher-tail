"""cons7: aggregate logs/cons7_G*_s*.out (i.i.d. generators vs adversarial G=8,10).

    python3 -m src.cons7_agg
"""
import glob
import re
from fractions import Fraction

LM = 22


def parse(path):
    txt = open(path).read()
    m = re.search(r"SUMMARY G=(\d+) seed=(\d+) lmax=(\d+) generated=(\d+) accepted=(\d+) rej_n>=3=(\d+) rej_h<=0=(\d+)", txt)
    if not m:
        return None
    G = int(m.group(1))
    d = {"G": G, "seed": int(m.group(2)), "acc": int(m.group(5)), "n": {}, "eqe": 0, "eqn": 0, "over": 0}
    for n in range(3):
        b = re.search(rf"n={n} count=(\d+) eqhits=(\d+) max=(\d+)/(\d+) (\[[0-9,]*\])?\n  perL:([ 0-9]+)\n  vbins[^:]*:([ 0-9]+)\n(?:  eq1/8 vbins[^\n]*\n)?  dbins[^:]*:([ 0-9]+)", txt)
        cn = re.search(rf"CN n={n} max_with_central_nonempty=(-?\d+)/(\d+)", txt)
        d["n"][n] = dict(count=int(b.group(1)), eq=int(b.group(2)), max=Fraction(int(b.group(3)), int(b.group(4))),
                         arg=b.group(5), perL=list(map(int, b.group(6).split())), vb=list(map(int, b.group(7).split())),
                         db=list(map(int, b.group(8).split())),
                         cn=(Fraction(int(cn.group(1)), int(cn.group(2))) if cn and int(cn.group(1)) >= 0 else None))
    e = re.search(r"eq_central_empty=(\d+) eq_central_nonempty=(\d+) over1/8=(\d+)", txt)
    d["eqe"], d["eqn"], d["over"] = map(int, e.groups())
    d["pyover"] = int(re.search(r"PYVERIFY done: \d+ shortlisted vectors re-counted in Python; over1/8=(\d+)", txt).group(1))
    return d


def main():
    runs = [r for r in (parse(p) for p in sorted(glob.glob("logs/cons7_G*_s*.out"))) if r]
    for part, sel in (("IID (G=0..7,9)", lambda r: r["G"] not in (8, 10)), ("ADVERSARIAL (G=8,10)", lambda r: r["G"] in (8, 10))):
        rs = [r for r in runs if sel(r)]
        print(f"== {part}: {len(rs)} runs, seeds {[ (r['G'], r['seed']) for r in rs]}")
        tot = sum(r["acc"] for r in rs)
        print(f"total evaluated (n<=2): {tot}; over1/8 (C++) = {sum(r['over'] for r in rs)}; over1/8 (Python re-check of shortlist) = {sum(r['pyover'] for r in rs)}")
        print(f"exact-1/8 hits: {sum(r['eqe'] + r['eqn'] for r in rs)}; of which central interval empty: {sum(r['eqe'] for r in rs)}, nonempty: {sum(r['eqn'] for r in rs)}")
        for n in range(3):
            cnt = sum(r["n"][n]["count"] for r in rs)
            eq = sum(r["n"][n]["eq"] for r in rs)
            mx = max(r["n"][n]["max"] for r in rs)
            am = [r["n"][n]["arg"] for r in rs if r["n"][n]["max"] == mx][0]
            cns = [r["n"][n]["cn"] for r in rs if r["n"][n]["cn"] is not None]
            perL = [sum(r["n"][n]["perL"][i] for r in rs) for i in range(LM - 2)]
            vb = [sum(r["n"][n]["vb"][i] for r in rs) for i in range(21)]
            db = [sum(r["n"][n]["db"][i] for r in rs) for i in range(6)]
            print(f" n={n}: count={cnt} eq1/8={eq} max={mx} argmax={am}"
                  + (f" max_with_central_nonempty={max(cns)} (runs with CN stat: {len(cns)})" if cns else ""))
            print(f"   per L=3..22: {perL}")
            print(f"   v-bins [0,.5),...,[9.5,10),[10,inf): {vb}")
            print(f"   d/a1 bins 0,(0,1e-3],(1e-3,1e-2],(1e-2,.1],(.1,.5],>.5: {db}")
        print(" per generator: " + "; ".join(f"G{r['G']}/s{r['seed']}: acc={r['acc']} eq={r['eqe'] + r['eqn']} max={max(r['n'][k]['max'] for k in range(3))}" for r in rs))


if __name__ == "__main__":
    main()
