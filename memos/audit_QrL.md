# Audit B: Q >= rL and the p = 0 branch of S (Phase 2)

Auditor B, independent reviewer. Started 2026-12-21 05:23 UTC.
Files opened BEFORE the rederivation below was written: CLAUDE.md, TARGET.md, HINTS_STATUS.md (status only), src/runlog.py (logging mechanics). No memo, claim, or HINTS.md opened.

## Rederivation from statement alone

**Definitions.** R = Σ_{i=1}^k w_i ε_i. Zero weights change none of r, L, Q, m, so take w_i > 0 (k = 0 allowed: R ≡ 0).
A *signing* is s ∈ {±1}^k with value σ(s) = Σ s_i w_i. r := min_s |σ(s)| (minimum of the finite support of |R|); L := Σ w_i = max_s |σ(s)| = max supp|R|; Q := Σ w_i² = E R²; m := max w_i.
Fix a minimizing signing, flipped globally if needed so σ = r ≥ 0. P := {i : s_i = +1}, N := {i : s_i = −1}, so Σ_P w − Σ_N w = r.
N' := {j ∈ N : w_j < r} ("small negatives"), **T := Σ_{j∈N'} w_j** (T = 0 if N' = ∅).

**Lemma 1 (flip bound).** If r > 0 then P ≠ ∅ and every i ∈ P has w_i ≥ r + T.
*Proof.* Σ_P w = r + Σ_N w > 0, so P ≠ ∅. For i ∈ P and S ⊆ N', flipping {i} ∪ S yields value r − 2(w_i − σ_S) with σ_S = Σ_S w; minimality gives |r − 2v| ≥ r for v = w_i − σ_S, i.e. v ∉ (0, r).
S = ∅: v = w_i > 0, hence w_i ≥ r. Add the elements of N' one at a time: if the current v ≥ r and the next is v' = v − w_j with w_j < r, then v' > v − r ≥ 0, so v' ∉ (0, r) forces v' ≥ r. By induction v ≥ r at S = N', i.e. w_i − T ≥ r. ∎

**L1. Q ≥ rL.** If r = 0: Q ≥ 0 = rL. If r > 0, split
Q − rL = Σ_P w(w − r) + Σ_{N∖N'} w(w − r) + Σ_{N'} w(w − r).
Term 1 ≥ T·Σ_P w (Lemma 1) = T(r + Σ_N w) ≥ T(r + T). Term 2 ≥ 0 (w ≥ r there). Term 3 = Σ_{N'} w² − rT.
So **Q − rL ≥ T² + Σ_{N'} w² + Σ_{N∖N'} w(w − r) + Σ_P w(w − r − T) ≥ 0.** ∎

**Equality cases.** r = 0: equality iff Q = 0 iff k = 0 (all weights zero). r > 0: equality forces Σ_{N'} w² = 0, so N' = ∅, T = 0; then every remaining term is w(w − r) ≥ 0 with w > 0, so every w_i = r. Conversely, k equal weights c have r = c if k odd, r = 0 if k even. **Equality holds iff the nonzero weights are all equal and odd in number (including k = 1), or all weights are zero.** All-equal with k even: r = 0, Q = kc² > 0, strict.
Checks: single weight w: r = L = w, Q = w², equality. Example (3,2,2): r = 1? signings give 7,3,3,1 → r = 1, Q = 17 > L = 7, strict.

**L2 (p = 0 branch).** |R| takes values in the finite set supp|R| ⊂ [r, L], with r and L attained with positive probability. Hence for h > 0: p = Pr(|R| ≤ h) = 0 iff h < r; and H(x) = Pr(|R| > x) = 0 iff x ≥ L (non-strict; H(x) > 0 for x < L).
If h < r then r > 0, L > 0 and Q ≥ rL > hL, so Q/h > L. Then A ≥ Q/h, B ≥ Q/h + h/2, C ≥ 2Q/h are all > L, so H(A) = H(B) = H(C) = 0 and S reads 0 ≥ 0: holds. Only Q/h ≥ L is actually needed, so the strictness is a margin, not a requirement.
Boundary h = r (> 0): p ≥ Pr(R = ±r) > 0, and still Q/h = Q/r ≥ L, so RHS = 0 and S holds strictly. **So S holds with zero right-hand side for every 0 < h ≤ r.** If r = 0, the p = 0 branch is empty for h > 0. Note: the branch is consistent only because S uses ≥; it gives no information about Pr(R > √2·√Q) beyond the trivial.

**L3 (cheap generalisations).** (i) The constant is sharp (odd equal families). (ii) Refinement proved above: Q − rL ≥ T² + Σ_{N'} w². (iii) Replacing r by the second-smallest attainable |R| value r' is FALSE: (1,1,1) has r' = 3, r'L = 9 > Q = 3. (iv) Corollary: r ≤ Q/L ≤ m.

## Exact cross-check (written after the rederivation, before HINTS.md)

Code: src/audit_QrL.py (exact ints/Fractions; distribution by DP over all 2^k signings).
Command: `python3 -m src.runlog --range "weights nonincreasing positive int 1..8, length 1..9; h=r*j/64 j=1..64" -- python3 -m src.audit_QrL 8 9`
Log record: logs/runs.jsonl, utc 2026-12-21T05:25:04, src_sha256 f33bf0ea…7157, output_sha256 bed97592c82fd04b6ae1634808dff585d0ece85fed668152aa5ef191accb8afb, wall 32.7 s, exit 0.
Result: 24309 lists, 866496 (list, h) pairs with r > 0. 0 failures. L1 equality cases: exactly 40 = {(c)^k : c ∈ 1..8, k ∈ {1,3,5,7,9}}, matching the prediction both ways (script flags unpredicted equalities and missing predicted ones). For every h = r·j/64, j < 64: p = 0, Q/h > L, H(A) = H(B) = H(C) = 0. At h = r: p > 0, RHS = 0.

## Comparison with HINTS.md sketch (HINTS.md opened 05:25:06 UTC, after all of the above)

Sketch: "Orient a minimizing signing; weights below r are negative there with total T; any positive weight w ≥ r+T, else flipping improves r; sum w(w−r). If p = 0 then Q/h > L and S holds."
- "weights below r are negative": correct (single flip of a positive w < r gives |r − 2w| < r). My T is the same T (strict "below").
- "any positive weight w ≥ r+T": the claim is correct (my Lemma 1). **First under-justified step: "else flipping improves r".** Flipping w alone only gives w ≥ r; flipping w together with all small negatives gives r − 2(w − T), which does not improve r when w − T ≤ 0, so neither one-shot flip proves it. The step needs the incremental argument: remove small negatives one at a time; each step is < r, so w − σ_S cannot jump from ≥ r over (0, r); hence some intermediate flip would improve r if w < r + T. Gap, not an error.
- "sum w(w−r)": correct but terse; the needed bookkeeping is Σ_P w(w−r) ≥ T·Σ_P w ≥ T(r+T) ≥ rT ≥ −Σ_{N'} w(w−r). Also needs P ≠ ∅ (true when r > 0) and the trivial r = 0 case.
- p = 0 ⇒ Q/h > L ⇒ S: correct as written.
- The sketch states no equality cases; they are as above.

## Verdict

- **L1 (Q ≥ rL):** fully rederived; sketch correct modulo the flip-step gap above. Recommend **CHECKED**. Equality iff nonzero weights all equal and odd in number (incl. k = 1), or all zero.
- **L2 (p = 0 ⇒ S):** fully rederived; recommend **CHECKED**, stated as: for every 0 < h ≤ r, H(A) = H(B) = H(C) = 0 and S holds (strictly at h = r).
- **L3:** constant sharp; refinement Q − rL ≥ T² + Σ_{N'} w² CHECKED-by-self only (proposed); r' (second-smallest value) version REFUTED by (1,1,1).
- first_disputed_step: none (one justification gap, "else flipping improves r", repaired above).

Files opened after derivation: HINTS.md lines 11–16 only (grep of "Working lemmas"). Created: src/audit_QrL.py, this memo.
