# Route F: the family (K1, K2, 1^k) — probability worker, Phase 5 Task 4 (2026-12-21)

## Core (one page)

**Setting.** Integers K1 >= K2 >= 1, k >= 0; weights w = (K1, K2, 1^k); N = K1²+K2²+k, t = √(2N),
s = K1+K2, d = K1−K2, h = t−s >= 0, B = sum of k signs. Pr := Pr(K1ε1 + K2ε2 + B > t) (STRICT).
4·Pr = P(B>h) + P(B>h+2K2) + P(B>h+2K1) + P(B>h+2s) (=: S4). Target ⇔ S4 <= 1/2.

**Theorem F (status PROPOSED; depends on C-0035 = P6 of Theorem P+, CHECKED).** For all integers
K1 >= K2 >= 1 and all k >= 0: Pr(K1ε1+K2ε2+ε3+…+ε_{k+2} > √(2(K1²+K2²+k))) <= 1/8.
Moreover, outside the region h >= 32/5 equality holds **iff k is odd and d² + 2k <= 2s**
(equivalently h < 1). [In the region h >= 32/5 only "<=" is claimed; no equality was found there in the scans.]

**Theorem F0 (elementary part, PROPOSED, no dependency on any claim).** Same conclusion (with the equality
characterisation) for every triple with h < 32/5, i.e. 50N < (5s+32)², plus every triple in P4.

**Regimes and certified crossover.** Exact integer predicates:
- (I) P4-type: (k+d)² <= 2N. Elementary (Lemma 1).
- (II) P6: 50N >= (5s+32)², i.e. a3 = 1 <= (5/32)h. Cited: C-0035 (CHECKED). Only dependency.
- (III) U = neither, with K2 >= 40: Hoeffding + central-atom bound (Lemma 3, 4), uniform in K.
- (IV) U with K2 <= 39: contained in the box K2 <= 39, K1 <= K2+39, k <= 540 (Lemma 5, hand proof),
  which was enumerated exactly: 843,960 triples, 0 violations, 6,440 equalities, all matching the formula.
Crossover certificate: every triple is in I or II, or in U; U ∩ {K2 >= 40} ⊆ III by Lemma 4; U ∩ {K2 <= 39} ⊆ box by Lemma 5.

**What remains.** Nothing inside the family, given C-0035. Unconditional-in-elementary-terms remains only region II
(h >= 32/5 and not P4), which contains the CLT regime (K2 small, K1 ~ 2.4h, k ~ K1²) where the four tails are
genuinely Gaussian; no elementary argument was attempted there. Mattner–Schulz was NOT used and NOT fetched.

**Worst examples.** No violation in any range. Equality set (h<1, k odd) is strictly larger than "C-0008 plus (1,1,1)":
e.g. (2,1,1), (3,1,1), (3,2,1³), (60,50,1^59) are all exactly 1/8 (mechanism: event = {ε1=ε2=+, B>0}).
Closest non-equality values: (K,K,1^{4K}) (1 <= h < 2, k even), Pr = 1/8 − P(B=0)/8 + (tails < 3e^{−x2²/2k}/4) → 1/8
as K → ∞: (60,60,1^240) 0.118569, (400,400,1^1600) 0.122507. So (118,116,1^376) at 0.11986 is not a meaningful
"closest miss": the supremum of non-equality values in the family is 1/8, not attained, slack ~ 1/(8√(4πK)). Max over region II in scans: 0.104777 at (60,60,1^863).

**Falsification test.** Any triple with S > 2^{k−1} in fam_scan; any equality outside the formula; any U-point
with K2 <= 39 outside the box. **Next step.** Remove the C-0035 dependency on region II with a certified Gaussian
bound for the two-atom-plus-normal problem at Q/h² bounded and Mattner–Schulz error (makes it CONDITIONAL on M–S),
or hand it to an auditor for statement-only rederivation of Lemmas 1–5 (this memo) to reach CHECKED.

## Full proof

Write D(h) := 1/2 − P(B>h) = P(B=0)/2 + P(0<B<=h) (B symmetric). Target ⇔ T := P(B>x2)+P(B>x3)+P(B>x4) <= D(h),
x2 = h+2K2 = t−d, x3 = h+2K1 = t+d, x4 = h+2s = t+s, x2 <= x3 <= x4. Note 2N − s² = d² + 2k >= 0, so h >= 0,
and h = 0 only for d = k = 0 (then Pr = 0).

**Lemma 1 (P4-type).** If k <= t−d (⇔ (k+d)² <= 2N) then Pr <= 1/8, with equality iff k odd and h < 1.
Proof. |B| <= k <= x2 <= x3 <= x4, so T = 0 (strict tails). P(B>h) <= P(B>0) <= 1/2, with equality iff
P(B=0) = 0 (k odd) and no lattice point of B in (0,h] (h < 1, since 1 is a value of B for k odd). ∎

**Lemma 2 (h<1 ⇒ Lemma 1 applies).** h < 1 ⇔ 2N < (s+1)² ⇔ d²+2k < 2s+1 ⇔ d²+2k <= 2s (integers). Then
k <= s − d²/2 = 2K2 + d − d²/2 <= 2K2 + 1/2, so k <= 2K2 <= h + 2K2 = t − d. ∎ Hence equality outside II iff
k odd and d²+2k <= 2s (U-points are strict by Lemma 3; II excluded from the iff). In U: h >= 1 and k >= 1
(k = 0 gives d² <= 2(K1²+K2²), i.e. Lemma 1).

**Lemma 3 (central atoms).** c_n := C(2n,n)/4^n >= 1/(2√n) for n >= 1 (c_1 = 1/2; 4(n+1)c_{n+1}² / (4n c_n²) =
(2n+1)²/(4n(n+1)) > 1). Hence for k = 2n >= 2: P(B=0) = c_n >= 1/√(2k). For k = 2n+1 >= 3:
P(B=1) = c_n(2n+1)/(2n+2) >= 1/(2√(2k)) ⇔ (2n+1)³ >= 2n(n+1)², true. k = 1: P(B=1) = 1/2. So in U (h >= 1, k >= 1):
D(h) >= 1/(2√(2k)).

**Lemma 4 (U, K2 >= 40).** Hoeffding: for x > 0, P(B >= x) <= e^{−λx}cosh(λ)^k < e^{−λx + kλ²/2}, λ = x/k, so
P(B >= x) < exp(−x²/(2k)). Thus T <= 3P(B >= x2) < 3exp(−x2²/(2k)), and T < D(h) follows from
x2² >= 2k·ln(6√(2k)). In U: not II ⇔ d²+2k < 12.8s + 40.96, so 2k < 25.6K2 + 12.8d − d² + 40.96 <= 25.6K2 + 81.92 =: y;
x2 = h+2K2 >= 2K2+1. Since y ↦ y ln(6√y) is increasing it suffices that (2K+1)² >= y(ln 6 + ½ ln y), K = K2.
For K >= 40, y <= 27.648K, so it suffices φ(K) := 4K − 27.648(ln 6 + ½ ln 27.648) − 13.824 ln K >= 0.
φ(40) >= 1060532/78125 ≈ 13.57 > 0 using ln 6 < 1.7918, ln 27.648 < 3.3196, ln 40 < 3.6889 (each verified exactly:
positive-term Taylor partial sum of exp at the rational exceeds the argument; src/fam_box.py `constants`), and
φ'(K) = 4 − 13.824/K > 0 for K >= 4. ∎ (Strict: these points are never equalities.)

**Lemma 5 (U, K2 <= 39 ⊆ box).** In U, k >= 1, so d² + 2 < 12.8(2K2+d) + 40.96, i.e. (d−6.4)² < 25.6K2 + 79.92
<= 1078.32, d < 39.24, d <= 39; and k < 12.8K2 + 40.96 <= 540.16, k <= 540. ∎ (Corroborated by exact
predicate scan, K2 <= 39, d <= 120, k <= 1500: 0 U-points outside the box; and for 40 <= K2 <= 400, d < 200,
k within 100 of 12.8K2+40.96: U ⇒ k < 12.8K2+40.96 and h >= 1, 0 exceptions.)

**Box.** All 843,960 triples with K2 <= 39, K2 <= K1 <= K2+39, k <= 540 checked by exact integer tail counts
(B > t+c ⇔ B − c >= isqrt(2N)+1). 0 violations; equalities = formula exactly; in U the box max is
(2,1,1^6), Pr = 15/128 = 0.117188.

**Proof of Theorem F.** Lemma 1 (I), C-0035 (II; applies since sorted magnitudes K1 >= K2 >= 1 = a3 and the
condition is scale invariant; k = 0 is in I), Lemma 4 (U, K2 >= 40), box (U, K2 <= 39). ∎

## Runs (logs/runs.jsonl, command `python3 -m src.runlog --range ... -- python3 -m src.<module>`)

| run | range | result |
|---|---|---|
| fam_box | box K2<=39, K1<=K2+39, k<=540; crossover grids; constants; spots | ALL OK; 843,960 triples, 0 viol., 6,440 eq., 0 mismatches |
| fam_scan quad 60 | 1<=K2<=K1<=60, 0<=k<=4K1² (13,397,430 triples) | 0 viol.; 14,346 eq., 0 mismatches; max U 0.118569 (60,60,1^240); max II 0.104777 (60,60,1^863); max I non-eq 0.115914 (60,60,1^120) |
| fam_scan lin 400 | 1<=K2<=K1<=400, 0<=k<=13K1+60 (283,266,400 triples; covers all of U for K1<=400) | 0 viol.; 1,673,236 eq., 0 mismatches; max U 0.122507 (400,400,1^1600); max I non-eq 0.121475 (400,400,1^800); max II 0.116758 (400,380,1^5259) — at the k-cap, so II is truncated there |

Output sha256 (logs/runs.jsonl): fam_box d5a00a4f8eead768…, quad 60 e70ce187fbf0afcf…, lin 400 14dc0e43b0401b9c… (prefixes). Wall 11 s, 102 s, 496 s.

Spot: (118,116,1^376) Pr = 0.119860, in U with K2 >= 40 (Lemma 4 margin: x2²/(2k) ≈ 72.6 vs ln(6√(2k)) ≈ 5.1).
Code: src/fam_core.py, src/fam_box.py, src/fam_scan.py. Hints were released (HINTS_STATUS.md) and HINTS.md was read.
