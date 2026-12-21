# Audit R: Theorem F on the family (K1, K2, 1^k), Phase 5 Task 4 (2026-12-21)

## Verdicts
- Region I (Lemma 1, with Lemma 2): CHECKED.
- "h >= 1 outside I" (Lemma 2): CHECKED.
- Central-atom bound (Lemma 3), both parities: CHECKED.
- Hoeffding step (Lemma 4, first half): CHECKED. The tails are strict, and x2 <= x3 <= x4 gives P(B > x_i) <= P(B >= x2), so 3 exp(-x2^2/2k) holds for all three tails. The bound is strict.
- From "outside II" to k < 12.8 K2 + 40.96, and the phi inequality (Lemma 4, second half): CHECKED. The bound does not depend on K1, because 12.8d - d^2 <= 40.96. I bounded the logs with my own exact rationals: phi(40) >= 13.5768 > 0.
- Case IV contained in the box (Lemma 5): CHECKED. d <= 39 comes from (d-6.4)^2 < 25.6 K2 + 79.92, and k <= 540 comes from 12.8*39 + 40.96 = 540.16.
- Box enumeration: CHECKED by my own code. 843,960 triples, 0 violations, 6,440 equalities, 0 mismatches with the formula. All three numbers match the worker's.
- Region II: depends on C-0035. The step is applied correctly: a3 = 1/sqrt(N) <= (5/32) h/sqrt(N) iff h >= 32/5, which is 50N >= (5s+32)^2. The limitation is C-0035 itself. It is CHECKED in the ledger, but the fresh statement-only replay of P6 was TESTED-ONLY (C-0037).
- **Theorem F0** (regions I, III, IV): CHECKED. It is elementary, with no claim dependencies.
- **Theorem F** (all triples): CHECKED, conditional on C-0035 as filed.
- **Equality claim**: CHECKED outside II. There, equality holds iff k is odd and d^2 + 2k <= 2s. In region I this is proved by hand; region III is strict; region IV is exact. Inside II∖I the full equality set is NOT proved, because C-0035 gives only "<=". I found no equality there in my scans.
- Remark (a): CONFIRMED. (2,1,1), (3,2,1^3) and (60,50,1^59) all give exactly 1/8. C-0008 only covers d = 0.
- Remark (b): CONFIRMED. The supremum over the family is 1/8 and is not attained off the equality set. (K,K,1^{4K}) has 1 <= h < 2, and Pr = 1/8 - P(B=0)/8 + T/4 -> 1/8 because T < 3e^{-K/2}. Minor error in the memo: the slack is about 1/(8 sqrt(2 pi K)), not 1/(8 sqrt(4 pi K)). At K = 400 I computed exactly 1/8 - Pr = 0.0024930, which matches 1/(8 sqrt(2 pi 400)) = 0.002493.

## Step A, done blind before I opened route_family.md or src/fam_*.py (order followed)
1. Conditioning on e1 and e2 gives 4 Pr = P(B>h) + P(B>h+2K2) + P(B>h+2K1) + P(B>h+2s). All four tails are strict, and B has the parity of k. In integers, B + c > t iff B + c >= isqrt(2N) + 1, for c in {s, d, -d, -s}.
2. Region I: k <= t - d, so the three upper tails are 0. h >= 0 because 2N - s^2 = d^2 + 2k, so P(B>h) <= P(B>0) <= 1/2. Equality holds iff k is odd and h < 1.
3. h < 1 iff d^2 + 2k <= 2s, and this implies I. My proof: k(k+2d-2) <= (s - d^2/2) s, since 2d - 2 - d^2/2 = -(d-2)^2/2. The worker's route via k <= 2K2 + 1/2 is shorter. So outside I we have h >= 1, which includes the case h = 1 exactly, where 2N = (s+1)^2.
4. Gap: P(B>h) <= P(B>=2). For even k the gap is P(B=0)/2, only half the central atom, and P(B=0)/2 >= 1/(2 sqrt(2k)). For odd k the gap is the full P(B=1) >= (3/4)/(2 sqrt n), which is at least 1/(2 sqrt(2k)) with a factor 1.5 to spare. The case k = 0 is always in I.
5. Hoeffding, the "outside II" algebra, phi, and the box were all derived as in the verdicts above. My numbers: phi(40) ≈ 13.58, sqrt(1080.32) gives d < 39.27 (the bound d^2 < ... before using k >= 1), and k <= 540.

## Step B, line-by-line check of memos/route_family.md
- Lemmas 1 to 5 and the Proof of Theorem F: every step rederived; no gap found.
- Line 33 contradicts line 87. Line 33 gives the "max over region II" as 0.104777, but line 87 reports 0.116758 at (400,380,1^5259). My region-II sample maximum is 0.110082 at (132,122,1^1597).
- The asymptotic slack constant is wrong, as noted under remark (b).
- The worker read HINTS.md (line 92). Hints are released, so this is permitted, but it should be recorded in logs/hints_seen.md. I did not open HINTS.md.

## Step C, my own runs (src/audR_fam.py, sha256 5e97fb33…; no import of fam_*; all logged in logs/runs.jsonl)
| run | range | result | out sha256 |
|---|---|---|---|
| box | K2=1..39, K1=K2..K2+39, k=0..540 | 843,960 triples, 0 violations, 6,440 equalities, 0 mismatches; max non-equality 15/128 at (2,1,1^6) | 0fc54757… |
| wide | 1<=K2<=K1<=80, k<=600 (1,947,240 triples) | 0 violations, 29,508 equalities, 0 mismatches with the formula (this includes II); max non-equality 0.119429 at (80,80,1^320) | b5a3901d… |
| cover | K1<=300, all K2, k<=20K1+2000 (271,246,150 triples, numpy int64) | I 10,250,427; II 241,531,136; III 19,236,495; IV-box 228,092; NONE 0 | c5224982… |
| region2 | 20,000 random triples, seed 20261221, K1<=250, k<=1600, half within ±3 of h = 32/5 | 13,424 in II, 6,576 outside; 0 violations; max in II 0.110082 | ca1782fb… |
| phi | rigorous atanh log bounds; full chain (2K+1)^2 >= 2k ln(6 sqrt(2k)) at k = floor(12.8K+40.96), K=40..2000 | 0 failures; the chain already holds from K = 36 | 74af9a26… |
| spot | (K,K,1^4K) for K up to 400; 300 random claimed-equality triples with K1 in 40..400 | all < 1/8 and increasing toward 1/8; 300/300 exactly 1/8 | e848f944… |

An earlier phi run, with output hash 9b4f53a3, reported false chain failures. This was a bug in my own log bound: it had no range reduction. I fixed it and reran. That earlier run is superseded and is not evidence for anything.

## Not checked
- C-0035 itself.
- The worker's scans (quad 60, lin 400): I did not rerun them.
- Equality inside II∖I beyond my samples.
- Whether there are equalities in the family outside K1 <= 80, apart from region III, which is provably strict.
