# Statement packet for the assembly of C-FINAL (statements only)

Written by the director. A reviewer reads ONLY this packet first and decides whether FINAL follows from K1-K6 exactly as stated,
with every endpoint convention. The component statements are quoted from the claims registry (claims/claims.jsonl) as of 2026-12-21 21:32Z.

## Setting

Signs e_i independent, uniform on {+1,-1}. TARGET(w) for a real vector w != 0 (any finite length):

    Pr(sum_i w_i e_i > sqrt2 * |w|_2) <= 1/8          (strict event, non-strict bound).

For a unit vector with magnitudes sorted a_1 >= a_2 >= a_3 >= ... >= 0:
    h = sqrt2 - a_1 - a_2,   R = sum_{i>=3} a_i e_i,   d_0 = a_1 - a_2,
    n = #{i >= 3 : a_i > h},   v = h^-2 * sum_{i>=3, a_i <= h} a_i^2   (defined when h > 0; a coefficient equal to h is "small").

    (9):  Pr(|R| <= h) >= Pr(|R| > sqrt2 - d_0) + Pr(|R| > sqrt2 + d_0) + Pr(|R| > 2 sqrt2 - h)      (closed centre, strict tails).

## Components (each has been audited separately; here they are hypotheses)

K1 (C-0013, Reduction). For every unit vector as above (any length, incl. empty residual): TARGET holds iff (9) holds. If Var R = 0 then TARGET holds. If Var R > 0 then h > 0.
   (h >= 0 always, by Cauchy-Schwarz.)

K2 (C-0062, Theorem 3). If h > 0 and (n >= 3 or v >= 10), then (9) holds. Its proof uses no statement about any other vector.
   [Stated in the source for real weights in arbitrary common units with H = sqrt(2(a^2+b^2+Var R)), h = H - a - b, "small" = |a_i| <= h.]

K3 (round-4 Sections 2-3; second audit pending). If h > 0, n = 0 and v <= 1/4, then (9) holds. If h > 0, n = 0 and 1/4 <= v <= 10, then (9) holds
   [computer-assisted; uses K6 on some parameter boxes; uses no statement about any other vector].

K4 (C-0065, round-4 Section 4). If h > 0, n = 1 and 0 <= v <= 10, then (9) holds [uses no statement about any other vector].

K5 (C-0066, round-4 Section 5). If h > 0, n = 2 and 0 <= v <= 10, and TARGET holds for every vector with fewer nonzero coefficients than the given one, then (9) holds.
   (Alternative: the same conclusion with the induction hypothesis replaced by Keller-Klein Theorem 1.2, Pr(|X| <= 1) >= 1/2 for unit-variance sign sums.)

K6 (C-0067, round-4 Section 6). With sigma^2 = Var R > 0, s = h/sigma, c_* = a_3/sigma: (9) holds if (c_* <= 3/10 and s >= 3/10) or (3/10 < c_* <= 347/1000 and s >= 7/20).
   [Used only inside K3; uses no statement about any other vector.]

## Claim to assemble

FINAL. TARGET(w) holds for every real vector w != 0 of every finite length.

Things the assembly must settle explicitly:
 1. Reduction of an arbitrary real w to a sorted nonnegative unit vector (signs, order, scaling, zero entries; length 1 and 2).
 2. Exhaustiveness and consistency of the case split {h = 0} ∪ {h > 0: n >= 3 or v >= 10} ∪ {n = 0, v < 10} ∪ {n = 1, v < 10} ∪ {n = 2, v < 10}, including v = 10, v = 1/4, a_i = h, empty residual.
 3. The induction: on what quantity, base case, and that K1-K4, K6 never appeal to TARGET for another vector (so only K5 uses the induction hypothesis, and only for strictly fewer nonzero coefficients).
 4. That the definitions of h, n, v, "small", and of (9) used by K2 (source: memos/external_round3.md, arbitrary units) and by K3-K6 (source: memos/external_round4.md, unit norm, then units of h or sigma) are the same objects.
 5. Sharpness: the bound 1/8 is attained ((1,1,1); (15,15,5,2); (7,7,3,3,3,1); (313,217,104,32,32)), so no component may claim a strict inequality on a range containing these.

## Corrections after the assembly audit (2026-12-21 22:04Z; the audit was run against the text above)
- K3: "uses no statement about any other vector" is literally false: for 1 < d < 2 Section 3 uses (9) for the reflected vector d -> 2-d (same residual, same number of nonzero coefficients), which the same cover treats directly. No appeal to TARGET by induction. "Second audit pending" is stale: C-0068 is CHECKED (auditors G1a, G1b).
- The component statements above are consistent paraphrases of the registry records, not quotations. K1's "Var R = 0 => TARGET" and "Var R > 0 => h > 0" are item E0 of memos/audit_reductionE.md.
- K5's source says "number of coefficients"; the induction is on the number of nonzero coefficients.
