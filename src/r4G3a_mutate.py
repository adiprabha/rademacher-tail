"""Auditor R4-G3a, Stage 3: mutation test of the scripts' Bernstein test (is it vacuous? does it ever accept a bad polynomial?).

For every certified leaf of both scripts, lower C_0 by a shift (P drops uniformly) and compare
   theirs = module.verify(c, t, C')        (script's own Bernstein test; the bound part can only improve when C_0 drops)
   mine   = exact Sturm test of P' - j > 0 on the same five intervals with the SAME cut points x_i (module.cut).
UNSOUND would be: theirs accepts while mine finds a root / nonpositive endpoint.  Also mutate the bound: raise C_0.

    python3 -m src.r4G3a_mutate
"""
import importlib
from fractions import Fraction as F

from src import r4G3a_verify as own

H = 10 ** 9
SHIFTS = [0, 10 ** 5, 10 ** 6, 3 * 10 ** 6, 10 ** 7, 3 * 10 ** 7, 10 ** 8, 10 ** 9]


def run(modname, path, s0, setup):
    mod = importlib.import_module(modname)
    certs = own.load_certs(path)
    leaves, _ = own.walk(certs, s0, setup)
    agree_acc = agree_rej = conservative = unsound = 0
    bound_rej = bound_checked = 0
    for reg, (c, th), C in leaves:
        xs = [F(mod.cut(t)[0], 10 ** 6) for t in th]
        for sh in SHIFTS:
            C2 = [C[0] - sh] + C[1:]
            theirs = mod.verify(c, th, C2)
            mine = own.check_poly(C2, xs)[0]
            if theirs and mine:
                agree_acc += 1
            elif (not theirs) and (not mine):
                agree_rej += 1
            elif (not theirs) and mine:
                conservative += 1
            else:
                unsound += 1
                print("UNSOUND ACCEPT", modname, reg, sh)
        # bound mutation: raise C_0 by 1e-5 (in units of 1): every leaf bound is > 1 - 1e-2? check rejection when own bound > 1
        for up_ in (10 ** 4, 10 ** 6, 10 ** 7):
            C3 = [C[0] + up_] + C[1:]
            theirs = mod.verify(c, th, C3)
            bound_checked += 1
            if not theirs:
                bound_rej += 1
    print(modname, "leaves", len(leaves), "| accept/accept", agree_acc, "reject/reject", agree_rej,
          "script rejects but Sturm says positive (conservative)", conservative, "script accepts but Sturm finds violation (UNSOUND)", unsound)
    print(modname, "raising C_0 by 1e-5, 1e-3, 1e-2: script rejected %d of %d mutated certificates (bound test is live)" % (bound_rej, bound_checked))
    return unsound


def main():
    u = run("src.ext_round4.conditional", "src/ext_round4/conditional.py", F(3, 10), own.setup61)
    u += run("src.ext_round4.conditional_extension", "src/ext_round4/conditional_extension.py", F(7, 20), own.setup62)
    print("RESULT", "no unsound acceptance" if u == 0 else "UNSOUND ACCEPTANCES: %d" % u)


if __name__ == "__main__":
    main()
