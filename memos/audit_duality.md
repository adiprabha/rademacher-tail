# Audit of duality claims D1–D4 (Phase 2, Auditor C)

Files opened, in order (UTC 2026-12-21): 05:23 TARGET.md, CLAUDE.md (given), src/poly.py, src/runlog.py, HINTS_STATUS.md (tooling only);
Step 1 below was written before opening memos/duality.md or src/dual_k1.py. Step 2 files are listed in section 2.

## 1. Rederivation from statement alone

**D1.** Fix any coordinate (not necessarily the max), WLOG a = |a_1| (flip ε_1). R = Σ_{i≥2} a_i ε_i is symmetric and independent of ε_1.
Pr(S > √2) = ½Pr(R > √2 − a) + ½Pr(R > √2 + a). Because a ≤ 1 < √2, both thresholds t are > 0. For t ≥ 0 the events {R > t} and {R < −t} are disjoint
and equally likely, so Pr(R > t) = ½Pr(|R| > t). Hence Pr(S > √2) = ¼[Pr(|R| > √2−a) + Pr(|R| > √2+a)], strict inequalities inherited from the strict target.
σ = 0 (n = 1, or all other weights 0): a = 1, R ≡ 0, both tails 0, value 0 — the formula holds. Target ⇔ sum of the two tails ≤ 1/2. Nothing about R beyond symmetry and independence is used.

**D2.** u_1 = √2 − a > 0, u_2 = √2 + a. Pointwise on r ≥ 0: r ≤ u_1 ⇒ g = 0 ≤ λr²; u_1 < r ≤ u_2 ⇒ g = 1 < r²/u_1²; r > u_2 ⇒ g = 2 < 2r²/u_2².
So E g(|R|) ≤ λσ², σ² = 1 − a². First term: (1−a²)/(√2−a)² ≤ ½ ⇔ 2 − 2a² ≤ 2 − 2√2a + a² ⇔ a(3a − 2√2) ≥ 0 ⇔ a ≥ 2√2/3.
Second term: 2(1−a²)/(√2+a)² ≤ ½ ⇔ 5a² + 2√2a − 2 ≥ 0 ⇔ a ≥ (4√3 − 2√2)/10 ≈ 0.4101, implied by a ≥ 2√2/3 ≈ 0.9428. So λσ² ≤ ½ ⇔ a² ≥ 8/9.
Then Pr(S>√2) = ¼E g(|R|) ≤ 1/8. Any n, real weights, atoms, σ = 0 included (only E R² = σ² is used). With a² ≥ 8/9 the coordinate is automatically the max.
Exactness: 8/9 is the exact threshold, not only of this λ but of ANY argument that uses only E R² = σ² (and symmetry): the best bound is the concave majorant of g in s = r²,
which equals (σ²/u_1²) for σ² ≤ u_1²; for a < 2√2/3 we have σ² < u_1² (at a = 2√2/3: σ² = 1/9 < u_1² = 2/9, and continuity), so the symmetric law |R| ∈ {0, u_1+δ}
with Pr(|R| = u_1+δ) = σ²/(u_1+δ)² > ½ for small δ violates the bound.

**D3.** Masses 1/4 + 1/4 + 15/32 + 1/32 = 1. E R² = (49/4 + 15·81/32 + 441/32)/100 = 2048/3200 = 16/25. E R⁴ = (8·2401 + 15·6561 + 194481)/320000
= 312104/320000 = 39013/40000 < 3σ⁴ = 768/625. Pr(|R| > 4/5) = 15/32 + 1/32 = 1/2. √2σ: (9/10)² = 81/100 < 2·16/25 = 128/100 < (21/10)², so Pr(|R| > √2σ) = 1/32.
Symmetrised support −21/10, −9/10, −7/10, 0, 7/10, 9/10, 21/10; gaps 6/5, 1/5, 7/10, 7/10, 1/5, 6/5; max = 6/5 = 2a (equality). Thresholds: 9/10 > √2 − 3/5 ⇔ (3/2)² > 2 yes;
7/10 > √2 − 3/5 ⇔ (13/10)² > 2 no; 21/10 > √2 + 3/5 ⇔ (3/2)² > 2 yes; 9/10 < √2 + 3/5 trivially. Tails 1/2 and 1/32, value ¼·17/32 = 17/128 > 16/128. All CONFIRMED.
It is a genuine symmetric law (atoms 0:1/4, ±7/10:1/8, ±9/10:15/64, ±21/10:1/64). It is NOT the law of any Rademacher sum R = Σ b_iε_i (any number of steps, any sizes):
the maximum M = Σ|b_i| is attained only by the single sign pattern on the m nonzero b_i, so Pr(R = M) = 2^{−m}; here 1/64 ⇒ m = 6, and Cauchy–Schwarz forces
M² ≤ mΣb_i² = 6·16/25 = 3.84, but M² = 4.41. (Second proof: next atom below M is M − 2min|b_i| = 9/10 ⇒ min|b_i| = 3/5 ⇒ Σb² ≥ 6·9/25 = 2.16 > 0.64.)
What it shows: the one-step reduction plus only {symmetry, σ², E R⁴ ≤ 3σ⁴, Pr(|R|>σ) ≤ ½, Pr(|R|>√2σ) ≤ ¼, support gaps ≤ 2a} cannot prove the target at a = 3/5;
any LP/moment-dual route over exactly these constraints is dead there. It does NOT show the target fails, and does not rule out routes that use the support/atom
structure of Rademacher sums (dyadic atom masses, max-atom Cauchy–Schwarz above, recursion on R).

**D4.** Patterns of x ε_1 + yε_2 + yε_3 (x, y > 0): ±(x+2y), ±x (twice each), ±(x−2y). Only x+2y can exceed √2: x ≤ 1, |x − 2y| < max(x,2y), 2y ≤ √2 since 2y² ≤ 1.
(x+2y)² − 2(x²+2y²) = x(4y − x), so Pr = 1/8 iff x < 4y, else 0. Under x² + 2y² = 1, x < 4y ⇔ 9x² < 8 ⇔ x < 2√2/3. Integer (unnormalised) level identical:
strict hit iff (x+2y)² > 2(x²+2y²) ⇔ x(4y−x) > 0 ⇔ 1 ≤ x < 4y. Boundary: x = 0 gives 0 (y,y hits √2 only inclusively); x = 4y gives 0 (inclusive 1/8). CONFIRMED with range x ≥ 1 (x > 0 normalised).

Exact cross-check (mine, independent of dual_k1.py; uses src/poly.py only): src/audit_dual.py. Logged:
`python3 -m src.runlog --range "D1: n<=5,w<=6; D2: w1<=40,<=7 others, 9w1^2>=8sum; D3: fractions; D4: 0<=x<=60,1<=y<=60" -- python3 -m src.audit_dual`,
output sha256 740f27c1a3a96a0cb09dd5020f6ee79b818b2dabcf95e56d1b11038bb55ae108, 1.7 s, git c16ddbf (dirty). Results: D1 identity on 786 lists (zeros allowed),
split at the max AND at a non-max coordinate; D2 bound on 59252 lists (max strict prob found 1/16); D3 all numbers + non-Rademacher inequality 441/100 > 96/25;
D4 strict prob = 1/8 iff 1 ≤ x < 4y, else 0, on 0 ≤ x ≤ 60, 1 ≤ y ≤ 60 (x = 0 included).

## 2. Comparison with the duality worker (opened 05:24 UTC, after section 1: memos/duality.md, src/dual_k1.py)
- D1/(a): matches mine; their extra cases (u < 0 inclusive, t₁ ≥ 1 via (√2a−1)²) reproduced. No disputed step.
- D2/(b): same certificate and same two inequalities; reproduced. Their range check covered only 17 lists in the region; mine covers 59252. No disputed step.
- D3: all numbers reproduced. Their "for every a ∈ (0, 2√2/3) there is a feasible fake law" is a sketch, NOT covered by C-0004/D3 and NOT checked:
  first unreproducible step = "½ at ≤ t₁" together with gaps ≤ 2a/σ: when t₁ − 1 > 2a/σ (small a) bridging atoms must sit in (1, t₁], making P(|T₀|>1) > ½.
  Repairable (take p₁ = ½ − p₂ − q with bridge mass q < p₂, value p₁ + 2p₂ > ½), but as written it is a gap. Keep that general claim CONJECTURAL.
  Their own note that P(R = max) = 2^{−m} kills the fake law agrees with my non-Rademacher proof.
- D4: matches (their criterion 3x² < 2√2x ⇔ 9x² < 8 for x > 0). Their integer check excludes x = 0, where "iff x < 4y" would fail (prob 0); state range x ≥ 1.
- Minor: (c) says t₁ ∈ [1, √2) "when ρ ∈ [1/√2, 2√2)"; in fact it holds for all ρ ∈ (0, 2√2) (ρ = a/σ). Harmless.
- dual_k1.py: tests are exact and correct (strict tests by squaring; `v > w0` guard present); uses src.enum (independent of my src.poly route).

## Verdicts
- D1 (C-0003): CONFIRMED, rederived fully. Verdict: CHECKED. Holds for any split coordinate, σ = 0 included.
- D2 (C-0004): CONFIRMED, rederived fully; 8/9 is the exact threshold of this argument and of any argument using only E R² = σ². Verdict: CHECKED.
- D3 (17/128 obstruction at a = 3/5): CONFIRMED (all numbers exact; genuine symmetric law; provably not a Rademacher sum). Verdict: CHECKED as an obstruction to
  LP routes using only {symmetry, σ², E R⁴ ≤ 3σ⁴, P(|R|>σ) ≤ ½, P(|R|>√2σ) ≤ ¼, gaps ≤ 2a} at a = 3/5. The "every a < 2√2/3" extension: CONJECTURAL (gap above).
- D4: CONFIRMED. Verdict: CHECKED for x > 0 (normalised: 0 < x < 2√2/3 ⇒ exactly 1/8; x ≥ 2√2/3 ⇒ 0); integer: exactly 1/8 iff 1 ≤ x < 4y.
