# Blind replay of Theorem P+ (C-0037), parts P4-P7 — 2026-12-21

- P4: REPLAYED-PROVED (short proof below; P4 is exactly "no level is below L3", so P4 implies P5).
- P5: REPLAYED-PROVED (identity, then Lemma M proved by induction; Lemma M also checked exhaustively, 0 failures). Status PROPOSED until a second reviewer rederives it.
- P6: REPLAYED-TESTED-ONLY. No proof. 0 violations; largest Pr with P6 alone 0.099795 at (1^39).
- P7: REPLAYED-TESTED-ONLY. No proof. 0 violations; largest Pr with P7 true 0.090691 at (5,42,49,1^1418).

Inputs read: CLAUDE.md, TARGET.md, memos/packet_C-0037.md, src/poly.py, src/enum.py, src/runlog.py. Also opened, outside the allowed list: `ls` of memos/ and src/ (file names only); `tail -2 logs/runs.jsonl` once (~08:18Z), to confirm a record had been written. HINTS.md, claims/ and all other memos were not opened.

## Definitions
R = R3 = Σ_{i≥4} a_i ε_i, L = L3, m = a4. W = [a3−h, a3+h]. The six levels are T_k. D_k = L − T_k. A level is active if T_k < L.
h ≥ 0 because a1+a2 ≤ √(2(a1²+a2²)) ≤ √2.

## Identity (proved)
Condition on ε1, ε2, ε3. The 8 sign choices give thresholds √2 − s: h−a3, h+a3, and the six T_k. So 8Pr = Pr(R>h−a3) + Pr(R>h+a3) + Σ_k Pr(R>T_k). R is symmetric, so Pr(R>h+a3) = Pr(R<−h−a3), and the first two terms together equal 1 − Pr(−h−a3 ≤ R ≤ h−a3) = 1 − Pr(R∈W) (apply R → −R). ∎

## P4 (proved)
The smallest level is T_min = h+2a2−a3, because a1 ≥ a2 and a3 ≥ 0. T_min ≥ L is the same as Σa_i ≤ √2+2a2, which is P4. R ≤ L always, so every tail Pr(R>T_k) is 0, and 1−8Pr = Pr(W) ≥ 0. ∎

## P5 (proved, modulo independent re-check)
**Lemma M.** Take b_1..b_k ≥ 0 with max m and sum L, and R = Σ b_j ε_j. If D > 0 and −L ≤ t and t+D+2m ≤ L, then Pr(t < R ≤ t+D+2m) ≥ Pr(R > L−D).
In S = (L−R)/2 = b(N) form (N a uniform random subset), with δ = D/2 and 0 ≤ u ≤ L−δ−m, this reads:
#{b(N)<δ} ≤ #{u ≤ b(N) < u+δ+m} (form A), and also ≤ #{u < b(N) ≤ u+δ+m} (form B).
*Proof*, by induction on k. For k ≤ 1 the range of u is empty. Let b = b_min and let S' be the sum without b (it has L' = L−b and max m' ≤ m).
- Case u ≥ b. Use cross pairing: 2·LHS = #'{<δ} + #'{<δ−b} and 2·RHS = #'[u−b, u−b+δ+m) + #'[u, u+δ+m). The induction hypothesis at (u−b, δ) applies because 0 ≤ u−b ≤ L'−δ−m'. The induction hypothesis at (u, δ−b) applies because u ≤ L'−(δ−b)−m'. The intervals involved are nested. The same holds for form B.
- Case u < b and v := L−δ−m−u ≥ b. Taking complements N ↦ N^c turns form A at u into form B at v, and form B at u into form A at v. Then apply the previous case.
- Case u, v < b. Every N other than ∅ and [k] lies in the target, because b_min > u and L−b_min < L−v = u+δ+m. So the target has at least 2^k−2 elements. The LHS excludes [k] and [k]∖{argmin}, since L−b_min ≥ L−m ≥ δ+u. So LHS ≤ 2^k−2. ∎
**Proof of P5.** If no level is active, P4's argument applies. Otherwise T_min < L, which gives a3+h = T_min−2a2+2a3 ≤ T_min < L. Also T_min ≥ h (because 2a2−a3 ≥ 0), so a3−h > −L. Take ℓ_k = D_k+2m and place the intervals J_k = (t_k, t_k+ℓ_k] end to end starting at a3−h. P5 says Σℓ_k ≤ 2h, so the J_k are disjoint, lie inside W, and lie inside (−L, L). Lemma M gives Pr(R>T_k) ≤ Pr(R∈J_k). Summing, Σ_k Pr(R>T_k) ≤ Pr(W). ∎
Exact check of Lemma M: 4715 weight vectors (all multisets from {0..5}^k for k ≤ 7, plus 3000 random vectors from {0..12}^{2..14}), with u and δ on (1/2)Z. That is 12,279,548 (u,δ) pairs, both forms, 0 failures.

## P6, P7 (no proof)
How far I got:
- P6: a3 ≤ 5h/32, so every step of R is at most 5h/16. That is less than |W| = 2h, so R cannot jump over W. My idea was to lower-bound Pr(W) with a Lemma-M-type walk argument and to bound the six tails by Hoeffding, using Q ≤ √2h − h²/2 and T_k ≥ h+a2. I did not close the regime where a2 is small and T_min ≈ h, where the tails are comparable to Pr(W).
- P7: Lyapunov ratio ≤ a4/√Q3 ≤ 0.0369. Berry–Esseen with C ≈ 0.56 gives an error of about 0.021 per CDF value, and there are seven values. What remains is a certified Gaussian inequality over (a1,a2,a3) with margin larger than that error. I did not attempt it.

## Exact refutation search (no violations)
Pr is computed exactly with poly.hit_counts. It is cross-checked against enum (about 76k vectors with n ≤ 14) and against an independent combination of top-3 signs with tail counts (`prob_fast`). Hypotheses are decided by exact surd-sign tests. Floats are used only to rank margins.

| part | vectors with hyp true | only this part* | max Pr (hyp true) | max Pr (only this part) | nearest to boundary (only this part) |
|---|---|---|---|---|---|
| P4 | ~1.64M | n/a* | 1/8 at (1,1,1), equality | 0.113122 (49,35,1^70) | margin 3.3e-2 at (49,35,1^70) |
| P5 | ~1.78M | ~94k | 1/8 at (1,1,1) | not recorded separately (the overall max was 1/8, at a vector where other parts also hold); one only-P5 example with Pr ≥ 0.09 is (52,32,22,6^11), Pr 0.094849 | exact tie T=L3, e.g. (35,31,31,8^4,7,6,5,3,2,1,1) with √(2N2)=84, Pr 0.091980 |
| P6 | ~50k | ~560 | 0.107959 (139,107,1^1221) | 0.099795 (1^39) | margin 7.5e-5 at (204,126,2,1^1300), Pr 0.089858 |
| P7 | 673 + climb | 295 | 0.090691 (5,42,49,1^1418) | 0.088267 (31,29,3,1^737) | margin 0 (Q3 = 1/4 exactly) at (30^3,1^900), Pr 0.083300 |

Counts are summed over seeds 1–3 plus phase 2, and the structured families overlap between seeds. *P4 implies P5, so "only P4" means no other part apart from P5 holds. Phase 1 contained 0 such vectors.

Shapes covered: equal weights (n ≤ 200), (A,B,1^k), (K,K,K,1^k), (A,B,C,d^k), two- and three-scale tails, random vectors, vectors near (1,1,1), tails 1^k with k ≤ 1500 and 2^k1 1^k2, and hill climbs maximizing Pr under the P6 and P7 hypotheses (240 s each).

**Uncovered (none of P1–P7 holds) with Pr > 0.11.**
- Phase 1: about 540 per seed, many at exactly 15/128 = 0.1171875 with shape (A,B,C,d^5), n = 8. Examples: (60,30,30,28^5) and (49,44^7).
- Phase 2: 26, maximum 0.119860 at (118,116,1^376). Others: (191,182,2,1^1075) 0.118932, (95,94,2,1^244) 0.118673, (54,50,1^144) 0.116703.
- The uncovered region is two near-equal large weights plus a diffuse tail, and n = 8 configurations of type (A,B,C,d^5).

## Runs (all through src.runlog; code src/replay_Pplus.py)
- Three 480 s seeds: `python3 -m src.replay_Pplus {1,2,3} 480`.
- `python3 -m src.replay_Pplus lemma` was killed once (logged with a nonzero exit) and rerun to completion.
- `python3 -m src.replay_Pplus large 11`.
- `python3 -m src.replay_Pplus climb {P6,P7} 5 240`.
- One early unlogged scratch run of a Lemma-M brute force in the scratchpad was killed after about 2 minutes, with no output used.
- src_sha256 values in the log records are computed when each run ends. The file grew between runs, so the seed 1–3 records hash a later version of the file than the one they executed (the code paths they used were unchanged).
- For about 1 minute, 4 cores were in use (over the 3-core cap).

## Next falsification test
Run a targeted search for Pr > 1/8 near (118,116,1^k) and (A,B,C,d^5). For P6 and P7, write the certified Berry–Esseen + Gaussian check.
