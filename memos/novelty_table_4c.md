# Novelty table 4c: external claims (A), (B), (C) against P++ (referee, 2026-12-21)

Inputs: memos/external_proof_3weights.md and memos/external_proof_K1K2.pdf. Both are PROPOSED and under separate audit. I used only their hypothesis statements and did not judge their proofs. Checker: `src/referee_4c.py`, written from TARGET.md and the C-0037/C-0048 packets; runs are listed at the end.

## Summary (one page)

**Definitions.**
- *Residual* r = w[2:]: the coefficients left after removing the two largest.
- *Lattice-unimodal (LU)* residual: divide r by g = gcd(r), and let c[t] be the number of sub-multisets of total t (t = 0..S, where S = Σ r/g). The signed sum S−2t runs over every point of the centered grid S+2ℤ in [−S, S]. So "masses nonincreasing away from 0, with empty grid points counted as 0" is equivalent to **c[0] ≤ c[1] ≤ … ≤ c[⌊S/2⌋]**. The gcd grid is the only one to test: a finer grid g/j with j ≥ 2 has empty points between atoms. An empty or one-term residual is LU.
- *A-form*: proportional to (K1,K2,K3,1^k) with integers K1 ≥ K2 ≥ K3 ≥ 1.
- *P9-form*: proportional to (K1,K2,1^k).
- (B) covers exactly the vectors whose residual is LU. Its heads a1, a2 are arbitrary reals.

**Claims.** Each carries its status.
1. **P9 ⊂ (A) ∩ (B)**, so C-0008, C-0038, C-0039 and C-0040 are contained in (A) ∩ (B). Proof: (K1,K2,c^k) has the A-form with K3 = c. Its residual c^k reduces to 1^k, which is binomial and therefore LU. On P9, (A)'s equality criterion is *identical* to C-0040: with c = 1 and k' = k−1, s < dist(1,{−k',…,k'}) ⇔ k odd and 2N < (K1+K2+1)² ⇔ k odd and d²+2k ≤ 2(K1+K2). This is exact algebra; the run `ex` found 0 mismatches over K1 < 40, k < 80. PROPOSED.
2. **No region P1–P8 is covered by (A) or (B), even partly in measure.** For n ≥ 4, A ∩ S^{n−1} is countable. It accumulates only at vectors with ≤ 3 nonzero entries. (B) ∩ S^{n−1} is a *finite* union of closed 2-parameter surfaces, because an LU residual of length m ≥ 2 has no zero in c[0..S], hence S ≤ 2^m − 1. Both sets are Lebesgue-null, and P1–P8 have interior. So only the commensurable slices are covered. An explicit witness for each region is in Table 1. PROPOSED.
3. **Closure adds nothing.** The map a ↦ Pr(a·ε > √2) is lower semicontinuous, being a finite sum of indicators of open half-spaces. So the set where the target holds is closed. But A ∪ (B) is already closed in each S^{n−1} (up to vectors with ≤ 3 nonzero entries). Weak limits of LU residual laws are either lattice-unimodal on a limit grid δ > 0, or Khinchin-unimodal (δ → 0). A nonzero finite Rademacher sum is purely atomic with atoms off 0, so it is never symmetric-unimodal in the continuous sense. Hence (B1), the continuous uniform mixtures, never applies to a finite vector with a nonzero residual. It is relevant only to Gaussian or limit objects. PROPOSED (sketch).
4. **Which residuals are LU** (Table 2; enumeration EXACT-FINITE):
   - 14.1% of all multisets with weights ≤ 8 and length ≤ 12 are LU, and 13.5% of those with gcd 1.
   - Necessary condition (PROPOSED, proof one line): for m ≥ 2, the reduced residual contains a 1, since otherwise c[1] = 0 < c[0]. Enumeration agrees: 0 of 48,466 multisets with gcd 1 and no 1 are LU.
   - Product lemma (PROPOSED, classical): if two blocks are LU *on the same grid* (each polynomial palindromic and unimodal without gaps), their union is LU. Proof: each block is a nonnegative sum of centered runs x^k(1+…+x^{d−2k}). A product of two runs is a symmetric trapezoid, and a sum of symmetric unimodal sequences with the same center is unimodal.
   - **(c,1^i) is LU iff i = 0 or i ≥ c²−3**, for 3 ≤ c ≤ 26. EXACT-FINITE, with i up to 3c²+40. c ≤ 2 is always LU. I have no proof for general c.
   - **(2^j,1^i) is LU for all i, j.** Proof (PROPOSED): (1+x)(1+x²)^j has c[2t] = c[2t+1] = C(j,t), which is gap-free and unimodal. Then apply the product lemma with (1+x)^{i−1}.
   - Sufficient condition: residual (c_1..c_r, 1^i) with all c_l ≤ 26 and i ≥ [some c_l = 2] + Σ_{c_l ≥ 3}(c_l²−3). This is PROPOSED and uses the EXACT-FINITE line above. It is far from necessary. For (c^j,1^i), c = 3..6, j = 1..5, the thresholds are 6,3,8,5,8 (c = 3); 13,8,15,10,15 (c = 4); 22,14,24,16,26 (c = 5); 33,20,37,23,37 (c = 6). These are much smaller than j(c²−3), and odd j is harder.
   - "#ones ≥ max−1" is **neither sufficient nor necessary**. Counterexamples: (3,1,1) is not LU; (4,2,1) and (3,2,1) are LU.
   - (3,1) and (3,1,1) are not LU, as (C) states.
5. **(K,K,K,1^k)** is entirely A-form. It is in (B) iff k ≥ K²−3, which is checked at K = 15 (221/222) and K = 60 (3596/3597).
   - The C-0027/C-0036 gap k ∈ [~1.9K, k0(K)] has k0(K) < K²−3 for K ≥ 20. So it is covered by (A) only; (B) does not reach it. The gap is **no longer open IF (A) holds**.
   - Exact checks: (60³,1¹¹⁴), (40³,1⁷⁶) and (60³,1¹⁰⁷¹) are in no region P1–P9, are A-form and are not (B). Their Pr values are 0.124883, 0.124035 and 0.099077.
6. **Smallest integer vectors covered by nothing** (P1–P9, A, B, C-0001), ordered by n and then by max weight:
   - n = 12 (forced by C-0001), max weight 3: **26 of the 77 gcd-1 vectors**. All 12 gcd-1 vectors with max ≤ 2 are covered, because a residual in {1,2} is LU by item 4.
   - The first is **(3⁵,1⁷)**, with Pr = 265/4096. The others are in Table 3. Every one has a residual (3^a, 2^b, 1^c) with too few ones, and every one has n ≥ 12.
   - P8 changes nothing here, since a1 = 3/√N2 > 0.247.
   - n = 13, max 3: 25 uncovered.
   - These single integer points are exactly < 1/8 (computed here, and inside the logged constructions scans of entries ≤ 24 and length ≤ 13). Their real neighborhoods, minus a null set, are uncovered.
7. **Literature.** No source I opened uses the Khinchin uniform-mixture representation of the residual. Details are in §4. The LU property is the classical question of unimodality of Π(1+x^{w_i}); that literature is UNVERIFIED (not opened).

## Table 1. Regions vs (A), (B)
Each witness lies in the region, is *not* A-form and has a non-LU residual, all checked exactly. "Overlap" means the commensurable slice only (null set).

| region / claim | by (A) | by (B) | witness in region, not in A ∪ B (exact) |
|---|---|---|---|
| P1 a1 ≥ 2√2/3 | overlap only | overlap only | (100,3,3,2¹²): P1,P2,P4,P5,P6 |
| P2 | overlap only | overlap only | (100,3,3,2¹²) |
| P3 | overlap only | overlap only | (700,700,3,2⁵⁰⁰⁰): P3 only, Pr 0.115147 |
| P4 Σa ≤ √2+2a2 | overlap only | overlap only | (20,20,3,2⁹): P4,P5, Pr 0.094238 |
| P5 = C-0027 | overlap only | overlap only | (20,20,3,2⁹) |
| P6 = C-0035 | overlap only | overlap only | (3,3,3,2¹⁰⁰⁰): P6,P7,P8, Pr 0.078068 |
| P7 ⊂ C-0036 (corollary) | overlap only. C-0036's (K,K,K,1^k) per-vector part ⊂ A | overlap only | (3,3,3,2¹⁰⁰⁰) |
| P8 a1 ≤ 0.24711 (COND.) | overlap only | overlap only | (3,3,3,2¹⁰⁰⁰). Random search also found (9⁵,8,…), n = 27 |
| P9 = C-0039 | **covered** (K3 = c) | **covered** (residual c^k) | none exists |
| C-0038 (F0 region of P9) | covered | covered | — |
| C-0040, C-0008 (equality families ⊂ P9) | covered, **same equality set** (item 1) | covered (no equality info) | — |

Why the residual (3,2^m) fails: it has gcd 1, at least 2 parts and no 1, so it is not LU. Rest-after-top-3 is 2^{m'}, and 2 ∤ 3, so it is not A-form. Replacing the 2s by incommensurable reals keeps every witness inside its region (all region inequalities hold with slack) and outside A ∪ B.

**Converse: in A or (B), in no region P1–P9, n ≥ 12 (outside C-0001).** All exact.

| vector | A | B | Pr |
|---|---|---|---|
| (4,4,4,1⁹) | yes | no | 412/4096 |
| (60³,1¹¹⁴), (40³,1⁷⁶), (60³,1¹⁰⁷¹) | yes | no | 0.12488, 0.12404, 0.09908 |
| (2,2,2,1⁹), (15³,1⁴³⁴), (60³,1³⁵⁹⁷) | yes | yes | 397/4096, 0.07701, 0.08329 |
| (2,2,2,2,1⁸), (3,3,2,2,1⁸), (5,5,2,2,1⁸), (4,4,2,2,1⁸) | no | yes | 317, 256, 416, 432 /4096 |
| real heads (x,y,1^k) for any real x ≥ y ≥ 1 | no (unless integer) | **yes** | — strictly extends P9 to real heads |

Counts:
- 13,217 vectors (K1,K2,K3,1^k) with K1 ≤ 12 and 9 ≤ k ≤ 60 are in no region P1–P9.
- 51,983 B-only vectors are in no region, from the scan with heads ≤ 30 over the residual shapes listed in the code.

## Table 2. Lattice-unimodality census (weights 1..8, length L ≤ 12, EXACT-FINITE)

| L | 2 | 3 | 4 | 6 | 8 | 10 | 12 | total |
|---|---|---|---|---|---|---|---|---|
| multisets / LU | 36/12 | 120/20 | 330/34 | 1716/132 | 6435/562 | 19448/2305 | 50388/8679 | 125969/17815 |
| gcd 1 / LU | 22/2 | 95/5 | 289/13 | 1624/87 | 6260/473 | 19150/2139 | 49919/8396 | 124048/16725 |

Among gcd-1 multisets with ones ≥ max−1 (3,796 of them), 1,636 are LU.

## Table 3. Uncovered, n = 12, max weight 3 (all 26; Pr numerator over 4096)
3⁵1⁷ 265 · 3⁷1⁵ 375 · 3⁸1⁴ 284 · 3⁷2²1³ 277 · 3⁸2·1³ 368 · 3⁹1³ 332 · 3⁸2²1² 304 · 3⁹2·1² 260 · 3¹⁰1² 344 · 3³2⁸1 330 · 3⁵2⁶1 399 · 3⁶2⁵1 354 · 3⁷2⁴1 311 · 3⁸2³1 268 · 3⁹2²1 380 · 3¹⁰2·1 344 · 3¹¹1 299 · 3³2⁹ 271 · 3⁴2⁸ 365 · 3⁵2⁷ 324 · 3⁶2⁶ 294 · 3⁷2⁵ 374 · 3⁸2⁴ 332 · 3⁹2³ 308 · 3¹⁰2² 299 · 3¹¹2 299.
The maximum is 3⁵2⁶1 at 399/4096 = 0.0974. The numerators are the exact counts printed in the uncov run output.

## 3. Proposed replacement text for logs/uncovered.md (not applied)
> **After P++ ∪ (A) ∪ (B) (IF (A), (B) hold; both PROPOSED, external).**
> - (A) covers the whole family (K1,K2,K3,1^k). That includes the former G3 gap (K,K,K,1^k), k ∈ [~1.9K, k0(K)], so the gap is no longer open if (A) holds.
> - (B) covers every real vector whose residual after the two largest coefficients is commensurable and lattice-unimodal (definition in memos/novelty_table_4c.md).
> - A ∪ (B) is Lebesgue-null in S^{n−1} for n ≥ 4. Generic real vectors gain nothing over P1–P8.
> - Uncovered by everything: every vector with n ≥ 12, outside P1–P8, not A-form, with a non-LU residual. Smallest integer representatives: n = 12, max weight 3, 26 vectors, e.g. (3⁵,1⁷) and (3³,2⁹). Then n = 13, max 3, 25 vectors.
> - Non-LU residuals include every residual with ≥ 2 reduced parts and no 1, and every (c,1^i) with 1 ≤ i < c²−3.

## 4. Literature (one paragraph)
I searched pdftotext copies of the six sources already logged in memos/literature_todo.md, after checking their sha256 prefixes against the recorded hashes. The searches were for unimodal|Khinchin|Khintchine|uniform|mixture. Sources:
- Keller–Klein arXiv 2006.16834v4 (bf7b852f)
- Bentkus–Dzindzalieta arXiv 1307.3451v2 (a31a2896)
- Pinelis arXiv 1204.1761v1 (a1fb3200) and 1007.2137v3 (23e1f659)
- Mattner–Schulz arXiv 1404.7657v1 (5c29dd39)
- Barritz Zenodo 23287043 (1cb65af8)

None uses a uniform-mixture (Khinchin) representation of a residual with a single second-moment constraint. The hits are:
- Khintchine *inequality* references only;
- Pinelis 1007.2137 PDF p. 5, Cor. 1.4: self-normalized sums are mixtures of Rademacher-sum laws. That is a different mixture.
- Mattner–Schulz PDF p. 15: unimodality of φ inside a Gaussian estimate.
- Bentkus–Dzindzalieta p. 3, Lemma 2.1 (2.3)–(2.4): the nearest one-moment tool, a Chebyshev-type inequality, not a mixture method.
- Barritz: no hits.

This was a keyword search, not a full reading, and absence is not evidence of novelty. In the repo the mixture approach already exists (src/mix_*.py, logs/mix_*.out). The external (1) should be compared against it by the Task 4c analysis worker. The LU property is unimodality of the coefficients of Π(1+x^{w_i}) (alternative terminology: "partition polynomials", reciprocal-polynomial products). Odlyzko–Richmond, Stanley and Andrews are relevant but UNVERIFIED, not opened.

## Run log (logs/runs.jsonl, src/referee_4c.py; output sha256 prefixes)
- xcheck 18:33:19Z, 5bf72d6b. LU test vs brute grid law, subset counts vs src.poly, and src.replay_Pplus.hyps vs src.referee_novelty on 1,482 vectors: 0 mismatches. An earlier run, 9ed064dc, had 1 mismatch: my wrong expectation for (6,2), which is not LU because it reduces to (3,1).
- ex 3a6ba27b; uni 34106ed4; uncov n=12 cb65a7ab / c6d7b70c (full); uncov n=13 c3bfcff7; converse 62fc9150; witness (seed 7) 5bc58183; extra dd974adc (the first attempt, e2811947, exited 1 on an import error); wit2 68a67a58; wit2b a211f2a5; famj 5331cfa8.
- fam ((c,1^i), c ≤ 30): first run 6f416f3f had a buggy threshold definition and is superseded. I stopped the rerun (record 18:51:03Z, exit −15, 1040 s, 64a171a4) after c = 26, and only c ≤ 26 counts. Its (c^j,1^i) part was replaced by famj, and its (c,d,1^i) part was not rerun.
- Total CPU is about 22 min.
