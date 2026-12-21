# Obstruction table: fake laws against constraint families (Phase 5 T2, duality, 2026-12-21)

Logs: logs/lp3_fakes.out (sha 04bb1b09…), logs/lp3_fakes_point.out (eaa83ed1…), logs/lp3_fakes_pointent.out (e045a80a…), logs/lp3_fakes_ent.out. Code: src/lp3_fakes.py. All entries are exact rationals unless marked NUM (float). Y = X/σ is the unit-variance rescaling. Every threshold test compares squares (y² against d²σ²).
**Columns.**
- (i)2 is Bentkus–Dzindzalieta (2.3) with s = 2, sup over all level sets. For every law this sup equals E Y² = 1 (levels at atoms).
- (i)4/gen is (2.3) at s = 2k together with E Y^{2k} ≤ (2k−1)!!. That moment bound holds for every Rademacher sum (proof in route_coupled.md).
- (i)Σ is Σ_k P(Y ≥ √k) ≤ ½. (ii) is Keller–Klein (17)/(18) with the ⟨·,·⟩ half-atom convention.
- ENT is E[Y² log Y²] ≤ 2 − γ − log 2. It is the p → 2⁺ limit of E|Y|^p ≤ E|G|^p, which is CONDITIONAL on Haagerup 1981 (not read; blocked).
- R′ in the Lemma R′ column means Lemma R′ with the step bound the route uses.

| Fake law (route blocked) | V | 4th moment (F+ / F−) | Hoeffding | Tomaszewski | Lemma R′ | (i)2 | (i)4/gen | (i)Σ | (ii) | ENT |
|---|---|---|---|---|---|---|---|---|---|---|
| **C-0015.** \|R\| ∈ {0, 7/10, 9/10, 21/10} w.p. 1/4, 1/4, 15/32, 1/32, a = 3/5, σ² = 16/25. Blocks the one-step LP (value 17/128). | SAT | SAT: E Y⁴ = 39013/16384 ≈ 2.381 ≤ 3; F− not used | SAT: min ratio 1.8185 at v = 7/10 | SAT with equality: P(\|R\| ≤ σ) = 1/2 | SAT, m = 3/5: max far − near = 0 (equality) | SAT: sup = 1 (tight) | SAT: E Y⁶ = 11.29 ≤ 15, E Y⁸ = 71.7 ≤ 105, …, E Y¹² ≤ 10395. NUM: max_p E\|Y\|^p/E\|G\|^p = 1 at p = 2 on [2, 40] | SAT: 21/64 | SAT: J = R1 = 79/512 = inf LHS; R2 = 649/8192 | SAT: 0.5043 |
| **C-0022.** R = ½ε + R′, \|R′\| ∈ {11/20, 31/20} w.p. 461/840, 379/840, at (x, μ) = (3/2, 1/2), q = 5/4. Blocks the LP-1 cell. | SAT | F+ SAT: E Y⁴ = 1.699. **F− VIOLATES**: E R′⁴ = 424719/160000 < 65/16 | SAT: 1.6956 (R′), 1.9087 (R) | SAT: T1 = 1301/1680, T2 = 461/840 | **VIOLATES**: R′ gives 461/1680 at (u, L, ℓ) = (11/20, 0, 1); R gives 379/3360 | SAT | SAT (NUM ratio max 1 at p = 2) | SAT: 379/1680 | SAT: J = R1 = 174719/840000 | SAT: 0.378 (R′), 0.535 (R) |
| **C-0028.** \|R₃\| ∈ {0, 2} w.p. 77/100, 23/100, Q₃ = 23/25, (a, b, c, h) = (1, 1, 1, 4/5). Blocks the variance-only three-step route. | SAT | **VIOLATES**: E Y⁴ = 100/23 > 3 | **VIOLATES**: ratio 0.98897 at v = 2 | SAT: 77/100 | SAT, m = 1: 0 | SAT | **VIOLATES**: p = 4 gives 100/23 > 3, p = 6 gives 10000/529 > 15. NUM ratio 1.457 at p = 4.31 | SAT: 23/50 | SAT: J = R1 = 77/200 = LHS | **VIOLATES**: 1.4697 |
| **C-0033.** \|R′\| ∈ {251/1000, 1751/1000, 13/4}, last w.p. 3517/996799, at (2, 3/4), q = 23/16. Blocks the one-peel lp2 LP. | SAT | SAT: E Y⁴ = 2.218; F−: 4.58249 ≥ 4.58203 | SAT: 1.5337 (R′), 1.8532 (R) | SAT: T2 ≈ 0.551, T1 ≈ 0.774 | SAT, m = 3/4: 0 for R′ and for R | SAT | SAT: E Y⁶ = 5.72, …, E Y¹² = 597. NUM ratio max 1 at p = 2 | SAT: 0.4577 | SAT: R1 = J | SAT: 0.6957 |
| **NEW PT.** \|R′\| ∈ {377/2000, 3627/2000} w.p. 3897877/6506500, 2608623/6506500, at (2, 13/16) in FAIL cell [2,9/4]×[25/32,27/32]. E g = 1319369/13013000 ≈ 0.1014. | SAT | SAT: 3.6165 ≤ 4.3372 ≤ 5.3855 | SAT: 1.462 | SAT: T1 ≈ 0.7995, T2 ≈ 0.5991 | SAT, m = 13/16: 0 | SAT | SAT for every even p. **NUM VIOLATES** for p ∈ (2, ≈2.65): ratio 1.0073 at p = 2.3 | SAT: 0.4009 | SAT: R1 = J | **VIOLATES** on R′: 0.82603 > 0.72964. SAT on R: 0.587 |
| **NEW PT-ENT.** \|R′\| ∈ {377/2000, 627/2000, 47/125, 3627/2000} w.p. (24279/9444424644655000, 226343/500185, 145559/906875, 3654759042878689/9444424644655000), same point. E g = 1519852483981067/18888849289310000 ≈ 0.0805. | SAT | SAT | SAT: 1.515 (R′), 1.844 (R) | SAT: 0.8065, 0.6130 | SAT: 0 (R′ and R) | SAT | SAT: M6, M8, M10 exact; NUM ratio ≤ 1 on [2, 40] | SAT: 0.387 | SAT | SAT: 1.36758 < 1.36958 |

**Which obstructions adding (i)/(ii) lifts.**
- **No obstruction is lifted by (i) at s = 2, by (i)Σ, or by (ii).** All three are consequences of symmetry and E Y² ≤ 1 alone (route_coupled.md, Lemma A). So any fake law that matches the variance satisfies them, the infimum slack is 0, and in the mesh LPs they are implied row by row (Lemma B).
- **(i) at s = 4 adds nothing beyond F+.**
- **(i) at s ≥ 6, with the Gaussian-dominated even moments, lifts none of C-0015, C-0022, C-0033, PT.** It lifts only C-0028, and F already lifts that one.
- **C-0022 was lifted earlier by Lemma R′ and F−.** Neither was in LP-1.
- **The only new lever is ENT (CONDITIONAL).** It kills PT but not PT-ENT, which survives every family in this table at a point of a failing cell.

**Status:** EXACT-FINITE for every exact entry; NUM entries are NUMERICAL. The fakes are not Rademacher laws. PT and PT-ENT are two-atom-like perturbations near the lattice {1 ± μ} (cf. C-0033), and route_lp2's missing implication still applies.
