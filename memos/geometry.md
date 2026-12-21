# Geometry memo (Phase 1, blind; HINTS_STATUS.md read: released: false; HINTS.md not opened)

## Definitions
Q_n = {±1}^n. Unit a, cap H(a) = {e in Q_n : a.e > √2} (strict). For a vertex set F, d(F) = dist(0, conv F).
WLOG a_1 ≥ … ≥ a_n ≥ 0 (sign flips and permutations preserve the uniform law). **Moves** on Q_n: (i) flip a −1 to +1; (ii) move a +1 from position j to an empty position i < j. **Shifted up-set** = a set closed under moves. N_n = 2^{n−3}+1. **Certificate** for F = λ (a probability vector on F) with |Σ λ_e e|² ≤ 2. Its support is the set of e with λ_e > 0. Its denominator is the lcm of the denominators of λ.

## Claims
**G1 [CONJECTURAL — full proof given, awaiting independent review].** F ⊆ H(a) for some unit a ⇔ d(F) > √2. So TARGET ⇔ every F ⊆ Q_n with |F| > 2^{n−3} has d(F) ≤ √2 ⇔ every shifted up-set with |F| = N_n has d(F)² ≤ 2. The inclusive variant swaps in d(F) ≥ √2, so a family with d(F) = √2 exactly can be an inclusive cap but never a strict one.
*Proof.* (⇒) If a.e > √2 on F, then a.x > √2 on the compact set conv F, so |x| > √2. (⇐) Let x* be the min-norm point and a = x*/|x*|. Then a.y ≥ |x*| > √2 for y in conv F (projection inequality). Reductions: H(a) is closed under moves, because a move changes a.e by 2a_j ≥ 0 or 2(a_i − a_j) ≥ 0. Deleting a minimal element keeps an up-set, so a cap with more than 2^{n−3} points contains a shifted up-set of size exactly N_n. A smaller F has a larger d. ∎
**G2 [EXACT-FINITE, all real a, n ≤ 8].** For n = 3..8 the number of shifted up-sets of size N_n is 1, 1, 2, 5, 31, 635. Every one has d² ≤ 2, so TARGET holds for every real a with n ≤ 8, including zeros, ties and boundaries. The maximum of d² is **exactly 2** for every n, attained 1, 1, 2, 3, 10, 57 times. 25 of 31 (n=7) and 530 of 635 (n=8) have **no pair certificate**. A pair at Hamming distance ≥ n−2 is the only 2-point certificate, since |(e+e')/2|² = n − dist.
**G3 [EXACT-FINITE].** In every tight case (d² = 2), x* is an inclusive extremal direction. For n ≤ 8 they are exactly p = (1,1), (2,1,1,1,1)/2, (3,2,1⁶)/3 and (1⁸)/2. Their inclusive hit fractions are 1/4, 5/32, 17/128 and 37/256, all > 1/8. Their strict fractions are 0, 1/32, 6/128 and 9/256. **The strict comparator has zero slack at the extremum**: the family 1+++×Q_{n−3} ∪ {++−+…+} has d² = 2 exactly, witnessed by the midpoint (1,1,0,…,0). So no open, perturbative or float argument can separate it.
**G4 [(a) CONJECTURAL with proof given + EXACT-FINITE test; (b) CONJECTURAL, proof sketch].** Let W_n = {e : Σe ≥ T_n}, where T_n is the least value with |W_n| > 2^{n−3}, so T_n ~ 1.15√n. W_n is a shifted up-set, and d(W_n)² = T_n²/n < 2 for large n (the min-norm point is (T_n/n)·1 by symmetry).
(a) Any certificate in W_n with denominator D has |p|² ≥ T_n/D for odd D and ≥ 2T_n/D for even D. The column sums c_i are integers, c² ≥ |c|, and Σc_i ≥ D·T_n. So D ≥ T_n/2 → ∞.
(b) For each m, if n is large then W_n has no certificate supported on m points, whatever real λ is used. Sketch: group coordinates by type τ in {±1}^m and let x_τ = λ.τ. Pass to a subsequence with λ → Λ. Types with Λ.τ ≠ 0 have |x_τ| ≥ δ*/2, so they cover only O(1) coordinates. The Λ-weighted average of the row sums over the Λ-null types is 0, so some row sum is ≤ O(1) < T_n. This contradicts membership in W_n. Not effective.
*Consequence:* any exclusion of F is a certificate inside F (by G1 and Carathéodory). So **no finite list of excluded sub-configurations, and no bounded-denominator list, covers all n.** (a) is tested exactly with sharp equality cases (n=6,8 with D ≤ 4; n=10 with D ≤ 3). (b) is untested.
**G5 [CONJECTURAL — elementary identity, proof given; numbers 1.0249, 2.4389 NUMERICAL].** Write a_1 = α. Then P(a.e > √2) = ½P(X > t₋) + ½P(X > t₊), where X is the unit-variance rest, t± = (√2 ± α)/√(1−α²), and every coefficient of X is ≤ α/√(1−α²). t₋ has minimum 1 at α = 1/√2. It is < √2 for α in (0, 2√2/3) and → ∞ as α → 1. So **TARGET ⇔ P(X>t₋(α)) + P(X>t₊(α)) ≤ 1/4 for all such X and all α in (0,1).** Equality holds at α = 1/√3 with X = (1,1)/√2. **The single number φ*(√2) = sup P(S>√2) is not inductive**: at α = 1/√3 the decoupled bound ½φ*(1.0249) + ½φ*(2.4389) ≥ ½·¼ + ½·(1/64) > 1/8 (two equal weights and six equal weights).

## First missing implication
From "every unit-variance Rademacher sum X with coefficients ≤ α/√(1−α²) on n−1 coordinates satisfies the joint two-cap bound P(X>t₋)+P(X>t₊) ≤ 1/4" to the same statement on n coordinates. Geometrically: **two nested parallel caps of Q_{n−1}, at distances t₋ < t₊, together hold ≤ 2^{n−3} vertices.** That would need an inductive hypothesis on pairs of thresholds (t₋, t₊), and none exists yet. By G4 it cannot be replaced by a finite certificate list. By G3 it must be exact at the boundary d² = 2.

## Sources read
arXiv:1307.3451 abstract page only (Bentkus–Dzindzalieta, Bernoulli 21(2) 2015, 1231–1237), fetched 2026-12-21. Main result: P(S ≥ x) ≤ c* P(η ≥ x) with c* = 1/(4P(η ≥ √2)) ≈ 3.178. At x = √2 that gives only 1/4 (inclusive), not 1/8. Kleitman's diameter theorem (1966) is NOT read. It is recalled only for the remark that pair certificates are equivalent to diameter ≤ n−3 and bound |F| by a Hamming ball, roughly 2^{n−1}, which is useless.

## Worst example
Strict: (1,1,1)/√3 with zero suffix gives 1/8 exactly. Geometrically, 1+++×Q_{n−3} plus one vertex has d² = 2 exactly (G3).

## Falsification test
Run G2 at n = 9 and 10. Look for a shifted up-set of size N_n with d² > 2. If one exists, x*/|x*| is an exact counterexample: check it with src.enum. Also test G5 directly: maximise P(X>t₋)+P(X>t₊) over small integer X and α in a grid, using exact arithmetic.

## Next step
Make the n=9 enumeration faster (canonical augmentation instead of storing levels). Formulate the inductive hypothesis as a two-threshold profile Ψ(t₋,t₊) and test whether it closes under adding one coordinate.

Logged runs (logs/runs.jsonl, output sha256 prefixes): src.geom_sanity 9b1e5d6e (all threshold families with n ≤ 7, weights 0..6, are up-sets: 51606 checked, 0 failures); src.geom_upsets 8 7a38363a; src.geom_tight 8 39b41450 and df1a3e4b; src.geom_denom 132f5d02. n=9 timed out at 200 s and is not logged; this is recorded in logs/uncovered.md. Labels: G2, G3 EXACT-FINITE; G1, G4, G5 CONJECTURAL until reviewed; none CHECKED.

Files opened: TARGET.md, CLAUDE.md, HINTS_STATUS.md, claims/README.md, src/enum.py, src/poly.py, src/search.py, src/runlog.py, logs/runs.jsonl (tail and my own records; tail showed one other worker's record), src/geom_upsets.py, src/geom_sanity.py, src/geom_tight.py, src/geom_denom.py (written by me); logs/uncovered.md (appended one line, not read).
