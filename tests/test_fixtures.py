"""Phase 0 fixtures.  Run from the repo root:  python3 -m pytest tests -q
Slow part of fixture 5 (n = 10, 11):           RUN_SLOW=1 python3 -m pytest tests -q
All comparisons are exact (ints / Fractions); no floats.
"""
import os
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement

import pytest

from src import allreal, poly, search
from src import enum as sign_enum

BOTH = [sign_enum, poly]
IDS = ["enum", "poly"]


# ---- fixture 1: equal weights -------------------------------------------
@pytest.mark.parametrize("mod", BOTH, ids=IDS)
@pytest.mark.parametrize("n,strict,inclusive", [
    (2, F(0), F(1, 4)),
    (3, F(1, 8), F(1, 8)),
    (8, F(9, 256), F(37, 256)),
])
def test_f1_equal_weights(mod, n, strict, inclusive):
    assert mod.fractions([1] * n) == (strict, inclusive)


# ---- fixture 2: (4,4,1,1,1,1,1,1,1) -------------------------------------
@pytest.mark.parametrize("mod", BOTH, ids=IDS)
def test_f2_two_big_seven_small(mod):
    assert mod.fractions([4, 4, 1, 1, 1, 1, 1, 1, 1])[0] == F(1, 8)


# ---- fixture 3: n=8 masks 28, 48, 64 ------------------------------------
MASKS = (28, 48, 64)


def test_f3_mask_convention():
    # high bit first, 0 = plus
    assert allreal.signs(28, 8) == (1, 1, 1, -1, -1, -1, 1, 1)
    assert allreal.signs(48, 8) == (1, 1, -1, -1, 1, 1, 1, 1)
    assert allreal.signs(64, 8) == (1, -1, 1, 1, 1, 1, 1, 1)


def test_f3_union_of_prefix_upsets_is_33():
    union = set()
    for m in MASKS:
        union |= allreal.upset(m, 8)
    assert len(union) == 33
    assert 8 * len(union) > 2 ** 8          # 33 > 32: all three hit => disproof


def test_f3_each_pair_jointly_possible():
    # explicit sorted nonnegative integer witnesses, checked by direct dot products
    witnesses = {
        (28, 48): (25, 25, 5, 3, 3, 3, 3, 3),
        (28, 64): (35, 22, 22, 8, 8, 8, 8, 8),
        (48, 64): (7, 4, 4, 4, 4, 4, 4, 4),
    }
    for pair in combinations(MASKS, 2):
        a = witnesses[pair]
        assert list(a) == sorted(a, reverse=True) and min(a) >= 0
        bound = 2 * sum(x * x for x in a)
        for m in pair:
            y = sum(x * s for x, s in zip(a, allreal.signs(m, 8)))
            assert y > 0 and y * y > bound
        assert allreal.witness_ok(pair, list(a), 8)
        assert allreal.joint_status(pair, 8)[0] == "feasible"


def test_f3_pair_witnesses_are_not_counterexamples():
    for a in [(25, 25, 5, 3, 3, 3, 3, 3), (35, 22, 22, 8, 8, 8, 8, 8), (7, 4, 4, 4, 4, 4, 4, 4)]:
        assert sign_enum.fractions(a)[0] <= F(1, 8)
        assert poly.fractions(a)[0] <= F(1, 8)


# ---- fixture 4: enum and poly agree -------------------------------------
RECORDED = {
    (5, 5, 2, 1, 1, 1, 1, 1): F(1, 8),
    (5, 3, 3, 1, 1, 1, 1, 1): F(7, 64),
    (5, 2, 1, 1, 1, 1, 1, 1): F(23, 256),
}


@pytest.mark.parametrize("w", list(RECORDED))
def test_f4_enum_poly_agree(w):
    assert sign_enum.hit_counts(w) == poly.hit_counts(w)
    assert sign_enum.fractions(w)[0] == RECORDED[w]


def test_f4_enum_poly_agree_on_all_small_lists():
    # every sorted list with entries 0..4 and length <= 7 (zeros and repeats included)
    for n in range(1, 8):
        for w in combinations_with_replacement(range(4, -1, -1), n):
            if any(w):
                assert sign_enum.hit_counts(w) == poly.hit_counts(w), w


def test_f4_signed_and_permuted_weights():
    assert sign_enum.fractions((-5, 1, 3, -1, 1, 3, 1, -1)) == poly.fractions((5, 3, 3, 1, 1, 1, 1, 1))


# ---- fixture 5: all real vectors, word branching -------------------------
def test_f5_majorant_certificates_agree_with_enumeration():
    """Cross-check Fact 2 against brute force: for every sorted integer a
    (entries 0..4, n = 6) no word declared impossible is a hit, and no
    certified-incompatible pair is hit together."""
    n = 6
    tab = allreal.Tables(n)
    bad_pairs = [(w, u) for w in range(2 ** n) for u in range(w + 1, 2 ** n)
                 if tab.single_possible >> w & 1 and tab.single_possible >> u & 1
                 and allreal._subset_certificate((w, u), n) is not None]
    assert bad_pairs
    for a in combinations_with_replacement(range(4, -1, -1), n):
        if not any(a):
            continue
        bound = 2 * sum(x * x for x in a)
        hit = set()
        for w in range(2 ** n):
            y = sum(x * s for x, s in zip(a, allreal.signs(w, n)))
            if y > 0 and y * y > bound:
                hit.add(w)
        assert all(tab.single_possible >> w & 1 for w in hit), a
        assert not any(w in hit and u in hit for w, u in bad_pairs), a
        # hit sets are upsets of the prefix order
        assert all(tab.up[w] & ~sum(1 << x for x in hit) == 0 for w in hit), a


def test_f5_trap_triple_certificate():
    # the 33-word union above cannot all be hits: exact mixture certificate
    status, counts = allreal.joint_status(MASKS, 8)
    assert status == "infeasible"
    assert allreal.certificate_ok(MASKS, counts, 8)


@pytest.mark.parametrize("n", range(1, 10))
def test_f5_all_real_vectors_small(n):
    st = allreal.run(n)
    assert st["closed"] and st["open_nodes"] == 0


@pytest.mark.parametrize("n", [3, 4, 5, 6, 7])
def test_f5_negative_control_one_ninth_does_not_close(n):
    # three equal weights give 1/8 > 1/9, so a sound prover must leave nodes open
    assert not allreal.run(n, denom=9)["closed"]


@pytest.mark.skipif(not os.environ.get("RUN_SLOW"), reason="set RUN_SLOW=1 (n=10,11 take minutes)")
@pytest.mark.parametrize("n", [10, 11])
def test_f5_all_real_vectors_baseline(n):
    st = allreal.run(n, workers=os.cpu_count() or 1)
    assert st["closed"] and st["open_nodes"] == 0


# ---- fixture 6: disproof search harness ----------------------------------
def test_f6_kth_largest_enum_poly_agree():
    for w in [(1, 1, 1), (4, 4, 1, 1, 1, 1, 1, 1, 1), (5, 3, 3, 1, 1, 1, 1, 1), (3, 2, 2, 1)]:
        for k in range(1, 2 ** len(w) + 1, max(1, 2 ** len(w) // 17)):
            assert sign_enum.kth_largest_sum(w, k) == poly.kth_largest_sum(w, k)


def test_f6_margin_matches_strict_count():
    # disproof flag <=> strict hit count > 2^n/8, on every list in a small range
    for w in search.sorted_lists(3, 7):
        strict, _, total = sign_enum.hit_counts(w)
        assert search.margin(w)[2] == (8 * strict > total), w


def test_f6_control_rank_offset_matters():
    # (1,1,1): the floor(8/8) = 1st largest sum is 3 > sqrt 6, the 2nd is 1.
    assert poly.kth_largest_sum((1, 1, 1), 1) ** 2 > 2 * 3
    y, bound, bad = search.margin((1, 1, 1))
    assert (y, bound, bad) == (1, 6, False)


def test_f6_small_range_has_no_disproof():
    count, hits, best, best_w, _ = search.scan(max_step=4, max_len=9)
    assert count == sum(1 for _ in search.sorted_lists(4, 9)) and count > 0
    assert hits == []
    assert best <= 2


# ---- computation (3): S test machinery ------------------------------------
def test_s_exact_evaluation_matches_direct_enumeration():
    from src import s_test
    for w in [(1,), (1, 1), (3, 2, 2, 1), (5, 3, 3, 1, 1), (4, 4, 1, 1, 1), (2, 2, 2, 2, 2, 2)]:
        res = s_test.Residual(w)
        sums = [abs(y) for y in sign_enum.signed_sums(w)]
        Q, m = sum(x * x for x in w), max(w)
        for num in range(1, 4 * sum(w) + 3):
            h = F(num, 4)
            cuts = [max(h + 2 * m, Q / h), max(h + 2 * m, Q / h + h / 2), max(h + 4 * m, 2 * Q / h)]
            direct = sum(1 for y in sums if y <= h) - sum(sum(1 for y in sums if y > c) for c in cuts)
            assert res.s_slack_at(h) == direct, (w, h)


def test_s_cell_bound_is_conservative():
    from src import s_test
    for w in s_test.sorted_lists(4, 6):
        res = s_test.Residual(w)
        for l, r in res.cells():
            bound = res.cell_slack(l, r)
            for k in range(1 if l == 0 else 0, 8):
                h = l + (r - l) * F(k, 8)
                assert res.s_slack_at(h) >= bound, (w, l, r, h)


def test_s_small_range_passes():
    from src import s_test
    t = s_test.scan(4, 8)
    assert t["fails"] == [] and t["unresolved"] == [] and t["cells"] > 0
