# Audit of Theorem G3 (memos/route_gauss3.md) — auditor M, 2026-12-21

**Verdicts**
- (M) per-vector bound: **CHECKED**. I derived it from E3 + Lemma ZB before I opened the memo. It matches §2 of the memo.
- (T) table form: **CHECKED**. All 23,886 boxes with κ > 0 in logs/gauss3_cells.txt (sha256 41dd5e62…a35d8) were re-certified with my own code. 0 failures.
- (B) band constants 4, 36, 73, 95, 113, 151, 175, 182: **CHECKED**. All eight were re-certified with my own code. The corollary (Q₃ ≥ 1/4, |a₄| ≤ (151/4096)√Q₃) follows because every band from [1/2,5/8] up has κ ≥ 151.
- (N) G3 is void when |a₄| ≥ h: **CHECKED** (two-line proof, below).
- (K) per-vector G_k: **CHECKED**. Rederived; exact test on 250 vectors and 1,919 (vector, k) pairs found 0 violations. The region form of G_k is CONJECTURAL in the memo and NOT AUDITED.
- Examples: **CHECKED, with a correction to wording.** The four "newly covered" vectors are covered by **(M) evaluated on each vector**, not by (T) or (B). Each fails the (T) and (B) hypotheses exactly (table below). The two "still uncovered" vectors are indeed outside (M), (T) and (B).

**Definitions.** These are as in the task statement. W = R₃/s and e = (1+√(2π)/4)L3′/2 = K_S·L3′/8.

**Rederivation of (M)** (written before I read the memo)
1. E3 (C-0025) gives 1−8Pr = Pr(c−h ≤ R₃ ≤ c+h) − Σ_{6 T} Pr(R₃ > T). The window is closed and the tails are strict.
2. R₃ ≤ L₃ surely, so Pr(R₃ > T) = 0 exactly for T ≥ L₃. This includes T = L₃, so 𝒜 = {T < L₃} is the right set.
3. Window. It equals P(W ≤ u) − P(W < l) exactly, with u = (c+h)/s and l = (c−h)/s. This holds whether or not there are atoms at u or l.
   - ZB gives P(W ≤ u) ≥ Φ(u−m′) − e.
   - The left-limit form of ZB gives P(W < l) ≤ Φ(l+m′) + e.
   - So the window is ≥ Φ(u−m′) − Φ(l+m′) − 2e.
   - If l+m′ > u−m′, the bound is negative. It stays valid, just weak.
4. Tails. For T ∈ 𝒜, Pr(R₃ > T) = 1 − P(W ≤ T/s) ≤ Φ̄(T/s − m′) + e.
5. In total there are 2 + |𝒜| applications of ZB, each costing K_S·L3′/8. This proves (M).
6. Negative levels cannot occur. The smallest level is h+2b−c ≥ h+b ≥ 0, since a+b ≤ √2. The argument would not need this anyway.
7. Passage to (T)/(B).
   - The window term is nonincreasing in m′ and each tail is nondecreasing in m′. So Γ₃ₛ(m′) ≥ Γ₃ₛ(κ) for m′ ≤ κ.
   - Keeping all six tails only lowers the bound.
   - L3′ ≤ m′·Σa_i²/s² = m′ and 2+|𝒜| ≤ 8, so the error term is ≤ K_S·m′ ≤ K_S·κ.
   - Hence Γ₃ₛ^{all 6}(κ) ≥ K_S·κ on a box implies the target for every m′ ≤ κ. This is exactly the worker's test.
8. (N). If m′ ≥ h/s, then u−m′ ≤ c/s ≤ l+m′. The window term is then ≤ 0, and the error term is > 0 because L3′ > 0 when s > 0. So the bound is < 0.

**Box passage (memo §3, src/gauss3_cert.py read after the rederivation).**
- s is not independent of (a,b,c). Both the worker and I enclose it in [√(1−a₁²−b₁²−c₁²), √(1−a₀²−b₀²−c₀²)] ∩ band and treat each argument N/s by interval division (the s-endpoint is chosen by the sign of N). That is a valid over-enclosure.
- h and the levels are bounded from the box corners, with the correct signs.
- Vacuous boxes are those with no sorted point or a disjoint s-range. Closed boxes cover the sorted domain.
- The table's binary search records only values that passed their own test.
- K = 0 entries are vacuous, since s > 0 forces |a₄| > 0.
- My checker additionally tightens boxes by a ≥ b ≥ c. That is valid and is a deviation from the worker's code; the probes below show it does not make the constants loose.

**My checker: src/audM_g3.py** (sha256 c5ea9ad6…; imports nothing from gauss3_* or gauss_phi or gauss_cert)
- π comes from Machin, computed with directed-rounding integers.
- Φ on the grid j/4096, 0 ≤ j ≤ 32768, comes from the alternating Taylor series in 260-bit fixed point with lower and upper sequences. The tail bound is applied once k > x²+2. Outputs are 2⁻¹¹⁰, and enclosure width is ≤ 8·10⁻³⁴.
- Geometry is handled in 2⁻⁶⁰ integers. Every decision is an integer comparison.

| run (logs/runs.jsonl, UTC) | what | result | out sha256 |
|---|---|---|---|
| 08:03:24 | `bands 0..7 probe` (base 1/32, depth 6) | all 8 CERTIFIED; probes K+⌊K/10⌋+1 (5, 40, 81, 105, 125, 167, 193, 201) all fail at depth 4 | d4fbae53… |
| 08:05:23 | `bandK 7 194 6`, `bandK 5 161 6` | both FAIL (consistent with the worker's failures) | ba254fa1… |
| 08:07:36 | `table all` (depth 4, s ∈ [1/16,1]) | 23,886/23,886 re-certified, 0 failures, 1.03·10⁷ sub-boxes | f915a1b3… |
| 08:07:47 | `mtest` | 2,219 vectors (446 with 2Σw² a square, so the levels and window ends are integers and coincide with atoms of R₃; includes c=b=a and small n ≥ 4): 0 violations, 0 undecided. min(exact − RHS) = 0.279 | 751f3264… |
| 08:07:56 | `power` (float, non-deciding) | dropping the error term from (M) is violated on 141 of these vectors, so the families have power | 5b243d7f… |
| 08:08:09 | `ktest` | 1,919 (vector, k) pairs, k ≤ 10: 0 violations. Tight case (8,5,4,1), k = 3: bound = exact = 0 | f87e7512… |
| 08:08:12 | `examples` | table below | 2f18a3da… |
| 08:09:06 | `edge` | 300 random heads with tail 1^q at the first q where (B) applies, and at the first q where (T)-but-not-(B) applies: 600 vectors, 0 with negative exact slack. Min slack 0.289 (B) and 0.273 (T) | a7e0a0d9… |
| 08:09:30 | `phi` (vs erfc, non-deciding) | consistent | 1a9cf72b… |

**Examples** (exact; 4096·m′ = 4096/√k; κ is the table/band value)

| vector | exact slack | (M) RHS | (T) box, κ | (B) band, κ | covered by |
|---|---|---|---|---|---|
| (15³,1⁴³⁴) | 0.3839 | +2.99e-4 | (28,28,28), 193 < 196.6 | [5/8,3/4], 175 | (M) only |
| (20³,1⁴⁵⁶) | 0.3191 | +1.66e-4 | (31,31,31), 186 < 191.8 | [1/2,5/8], 151 | (M) only |
| (40³,1⁶⁹⁶) | 0.2643 | +2.07e-4 | (34,34,34), 135 < 155.3 | [5/16,3/8], 95 | (M) only |
| (60³,1¹⁰⁷²) | 0.2170 | +1.49e-4 | (35,35,35), 68 < 125.1 | [1/4,5/16], 73 | (M) only |
| (60³,1¹¹⁴) | 0.00093 | −0.304 | (36,36,36), 0 | s < 1/8, none | none |
| (40³,1⁷⁶) | 0.0077 | −0.368 | (36,36,36), 0 | s < 1/8, none | none |
| (60³,1¹⁰⁷¹) | 0.2074 | −8.6e-5 | 68 | 73 | none |

- The memo's k₀(K) and "covers k ∈ [k₀, 2K²]" are per-vector (M) checks over the tested k-range only. They are not region statements.
- For these four, the (M) margins are 1.5–3·10⁻⁴. They are positive under my enclosures, which are ~10⁻³⁰ wide.
- The memo's "G3-covered" should say "(M)-covered" for these four.

**Worst example.** (60³,1¹⁰⁷²) has (M) margin 1.5·10⁻⁴. Its neighbour k = 1071 is already uncovered.

**Falsification test.** Done and passed: exact counts at the (T)/(B) coverage boundary. Next test: exact slack on (K,K,K,1^k) in k ∈ (1.9K, k₀) remains the uncovered regime. It is not a test of G3.

**Not checked**
- §5 (Γ₃ ≥ 0 is necessary for TARGET).
- The lattice-band values 4/37/77/98/125.
- The NUMERICAL Γ₃-positivity grid.
- The region form of G_k.
- The family counts (13,631 etc.).
- Whether src/gauss3_test's own enclosures are correct. I replaced them with mine rather than reading them.

Rule slip: three unlogged timing runs (`audM_g3 phi`, `bands 7`, `bands 0`, ~10 s total) before logging started. `phi` was rerun logged. HINTS.md not opened. Total CPU ≈ 4 min, 1 core.
