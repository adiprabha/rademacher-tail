"""Auditor P, Phase 5 Task 1: certified cutoffs from KK Prop 4.2 at x = sqrt2.

python3 -m src.aud5_main check43              # KK (49): x=1, a1=.31, T=10, q=.4 -> 0.09114 +- 1e-5
python3 -m src.aud5_main bound A T q          # certified [L,U] of 1/2 + S at x = sqrt2 (A,T,q rationals)
python3 -m src.aud5_main bisect T q lo hi     # largest A on the 1e-5 grid with certified 1/2+S < 1/8
python3 -m src.aud5_main search A             # coarse (non-certified) search for good (T,q) at a1=A
"""
import json
import sys
import time
from fractions import Fraction as F

import numpy as np

from src.aud5_iv import IV
from src.aud5_quad import Params, enclose_S, THETA

EIGHTH = F(1, 8)


def bound(A, T, q, target=2e-8, verbose=False):
    P = Params(A, T, q)
    L, U, info = enclose_S(P, target=target, verbose=verbose)
    return F(1, 2) + L, F(1, 2) + U, info


def emit(d):
    print(json.dumps(d, default=str), flush=True)


def main():
    mode = sys.argv[1]
    t0 = time.time()
    if mode == "check43":
        from src.aud5_sanity import Phi_bounds
        P = Params(F(31, 100), F(10), F(2, 5), x=IV(np.float64(1.0)))
        L, U, info = enclose_S(P, target=1e-8)
        plo, phi = Phi_bounds(F(1))
        emit(dict(mode=mode, R_lo=float(L + plo - F(1, 2)), R_hi=float(U + phi - F(1, 2)),
                  paper="0.09114 +- 1e-5", info=info))
    elif mode == "bound":
        A, T, q = (F(s) for s in sys.argv[2:5])
        L, U, info = bound(A, T, q, verbose=True)
        emit(dict(mode=mode, A=str(A), T=str(T), q=str(q), x="sqrt2",
                  bound_lo=float(L), bound_hi=float(U), bound_hi_exact=str(U),
                  certified_lt_1_8=U < EIGHTH, margin=float(EIGHTH - U), info=info,
                  theta=[float(THETA.lo), float(THETA.hi)]))
    elif mode == "bisect":
        T, q = F(sys.argv[2]), F(sys.argv[3])
        lo, hi = int(sys.argv[4]), int(sys.argv[5])      # in units of 1e-5
        # invariant: lo certified (or assumed: checked at end), hi not certified
        while hi - lo > 1:
            mid = (lo + hi) // 2
            L, U, info = bound(F(mid, 100000), T, q)
            ok = U < EIGHTH
            emit(dict(A=mid / 1e5, U=float(U), L=float(L), ok=ok, cells=info["cells"]))
            if ok:
                lo = mid
            else:
                hi = mid
        Llo, Ulo, ilo = bound(F(lo, 100000), T, q, target=1e-8)
        Lhi, Uhi, ihi = bound(F(hi, 100000), T, q, target=1e-8)
        emit(dict(mode=mode, T=str(T), q=str(q), M0=str(F(lo, 100000)),
                  M0_bound_hi=float(Ulo), M0_bound_hi_exact=str(Ulo), M0_bound_lo=float(Llo),
                  certified=Ulo < EIGHTH, info_M0=ilo,
                  next=str(F(hi, 100000)), next_bound_lo=float(Lhi), next_bound_hi=float(Uhi),
                  next_refuted_by_lower_bound=Lhi >= EIGHTH))
    elif mode == "search":
        A = F(sys.argv[2])
        best = None
        Ts = [F(t) for t in sys.argv[3].split(",")]
        qs = [F(s) for s in sys.argv[4].split(",")]
        for T in Ts:
            for q in qs:
                L, U, info = bound(A, T, q, target=1e-6)
                est = float((L + U) / 2)
                emit(dict(A=float(A), T=str(T), q=str(q), est=est))
                if best is None or est < best[0]:
                    best = (est, str(T), str(q))
        emit(dict(mode=mode, best=best))
    emit(dict(wall=round(time.time() - t0, 2)))


if __name__ == "__main__":
    main()
