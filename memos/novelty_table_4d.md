# Novelty table 4d: P++ (P1–P11) vs external T2, T3, T4 (referee, 2026-12-21)

The input is memos/external_round3.md. Everything in it is PROPOSED and under separate audit. I used only these hypothesis statements:
- Thm 2 (l. 1045–1062)
- Thm 3 (l. 2112–2135)
- Thm 4 (l. 2443–2470)
- the gap list (l. 2689–2712)

I did not judge any proof. The checker is `src/referee_4d.py` (sha256 2d08cd5a). It was written from TARGET.md, packet_C-0048 and those statements, and it reuses `src.replay_Pplus.hyps` (P1–P7) and `src.referee_4c` (P8, P9, A-form = P10, LU = P11). Every decision is exact integer arithmetic: h·N = √(2N²) − w1 − w2, compared through squares. Every coverage statement below is **conditional on T2/T3/T4 (and on P8–P11 where cited) surviving audit**.

## Summary (one page)

**Definitions** (normalised, a1 ≥ a2 ≥ …, h = √2 − a1 − a2, Q = 1 − a1² − a2²):
- **T4** ⇔ a1 ≤ 1/4.
- **T3** ⇔ n ≥ 3 or v ≥ 10, where n = #{i ≥ 3 : a_i > h} and v = Σ_{i≥3, a_i≤h} a_i² / h².
- **T2** ⇔ the residual a[3:] takes exactly two nonzero values x > y with x/y an integer ≥ 2. The leaders are ≥ x automatically. One-valued residuals are LU, so they are in P11, as Thm 2 itself says.

**Claims** (all PROPOSED by the referee; proofs in §2):
1. **Dominated (entirely contained):**
   - P8 ⊂ T4. Also C-0006 (a_max form), C-0011 and Barritz Thm 9.1 are ⊂ T4.
   - Caveat for all four: this is for the strict target only. T4 bounds the closed slab, so it gives no inclusive bound, and P8's and Barritz's inclusive statements are not implied.
   - P9 ⊂ P11.
   - **P10 ⊂ T2 ∪ P11.** The A-form residual (K3, 1^k) is two-valued with integer ratio K3 when K3 ≥ 2 and k ≥ 1, and one-valued otherwise. So if T2 holds, (A) is redundant as a coverage statement. It keeps its equality criterion and an independent proof.
2. **All of P1–P7 survive as non-redundant.**
   - **P1 and P2 are disjoint from T3 and from T4.** They meet T2, P10 and P11 only in null commensurable slices. So they survive entirely, up to null sets.
   - **P3, P4 and P5 are disjoint from T4 and partly inside T3.** Exact sub-conditions:
     - P3 ∩ T3 = P3 ∩ {Q ≥ 10h²}. P3 survives on 9h² ≤ Q < 10h².
     - P4 ∩ T3 ⊂ {a2 > h}. So P4 ∩ {a2 ≤ h} survives entirely.
   - **P6 is partly in T3 and partly in T4.** P6 ∩ T3 = P6 ∩ {Q ≥ 10h²} ⊂ {h ≤ 1/√10}. P6 survives on {a1 > 1/4, Q < 10h²}.
   - **P7 is disjoint from T3 and partly in T4.** P7 survives on {a1 > 1/4}.
   - P11 survives against T2/T3/T4/P10.
   - C-0001 (n ≤ 11) survives.
   - Explicit exact witnesses are in Table 1.
3. **The externals add real coverage beyond P++** (NUMERICAL sampler `newcov`, 39,765 random integer vectors with len ≥ 12 outside P1–P11):
   - T3 covers 3,953 of them. Of these, 3,448 are via n ≥ 3 and 669 via v ≥ 10. Example, T3 only: (126,104,40,38,37,31,28,24,20,16,10,7), Pr = 373/4096.
   - T4 covers 520 of them, with a1 ∈ (0.247, 1/4].
   - T2 covers 1.
4. **The n = 12 census, max weight 3** (EXACT-FINITE, all gcd-1 vectors):
   - Of the 26 vectors uncovered in 4c, **6 are now covered by T2**. These are (3^j, 1^{12−j}) for j = 5, 7, 8, 9, 10, 11, whose residual is (3^{j−2}, 1^{12−j}).
   - **T3 covers none of the 26**: n = 0 for all, because 3 < hN ≈ 4.0–4.3, and v ∈ [1.22, 1.71].
   - **T4 covers none**, since a1 ≥ 0.296.
   - **20 remain.** The first by Pr is (3^5,2^6,1) at 399/4096; the full list is in Table 3.
   - Further counts of vectors that remain: n = 12 with max 4 gives 138 (19 newly covered, all by T2); n = 13 with max 3 gives 20 (5 newly covered by T2).
   - The document's two extra gap conditions (positive central mass, Σ_{i≥3} a_i > Q/h) exclude none of these vectors.
5. **Literature.** None of the opened sources contains an unconditional small-coefficient bound for the √2 tail at 1/8 with a cutoff at or above 1/4. None uses a Chebyshev or trigonometric polynomial minorant of 1[cos ≥ 0].
   - The nearest technique is K1's Prawitz smoothing, which is also characteristic-function based but uses a different kernel. Its cutoffs are 0.31, at threshold 1, and our conditional 0.247 at √2.
   - The tanh/Esscher-tilt structure of T3's (23) appears in Pinelis 1007.2137 p. 9, eq. (2.3)–(2.4), but for a different problem.
   - Details are in §4.

**Worst example.** (10,10,3,3,3) lies in P4 ∩ P5 ∩ P11 ∩ T3 and attains Pr = 1/8 exactly (n = 5, so it is also in C-0001). Equality cases sit inside the T3 region, so T3 has no slack at its boundary.

**Falsification test.** `disj` searched 200,000 random integer vectors (seed 5) for members of the 9 intersections claimed empty in §2: P1∩T3, P1∩T4, P2∩T3, P2∩T4, P3∩T4, P4∩T4, P5∩T4, P7∩T3, and P8 ∖ T4. It found **0 hits**. One caveat: the random generators never hit P7, so P7 ∩ T3 = ∅ rests on the proof alone.

**Next step.**
- Prove or refute the empirical observation that Q > h² holds on the whole remaining slice. The minimum Q/h² found was 1.0004 (`slice`).
- If it holds, the slice is {1/4 < a1 < 2√2/3, h² < Q, n ≤ 2, v < 10, a3 > 5h/32, …}. The target is then the n = 12 vectors (3^a,2^b,1^c) of Table 3, and the obvious test is a new peel or LP certificate on (3^5,2^6,1).

## 1. Redundancy table

DOM means entirely contained in the externals. PART means partly contained. SURV means it survives (any overlap with the externals is a null set). Each witness lies in the named region and in none of T2, T3, T4, P10, P11 (for P11 itself: none of T2, T3, T4, P10), all exact (`wit`, `find`, `p3`).

| region | vs T4 | vs T3 | vs T2 / P10 / P11 | verdict | surviving part (exact) | witness (in region, outside all externals), exact Pr |
|---|---|---|---|---|---|---|
| P1 a1 ≥ 2√2/3 | disjoint | disjoint (§2a) | null slices | **SURV** | all of P1 a.e. | (33,4^5,3^2,1^4), len 12, P1 P2 P5, 69/2048. Also (100,3^2,2^12), Pr 0 |
| P2 | disjoint (§2b) | disjoint (Q ≤ h²) | null | **SURV** | all of P2 a.e. | P2-only (67,13,12,11,8,4^2,3,2^3,1^18), Pr 0.0399233 (denominator 2^27) |
| P3 | disjoint (h ≤ 1/3) | PART | null | **PART** | P3 ∩ {Q < 10h²}, i.e. 9h² ≤ Q < 10h² | P3-only (40,40,3,2^176): v = 9.951, Pr 0.0956943. Also (40,39,3,2^171): v = 9.967. In P3 ∩ T3: (700,700,3,2^5000), v = 98.95 |
| P4 Σa ≤ √2+2a2 | disjoint | PART, P4∩T3 ⊂ {a2 > h} | null | **PART** | ⊇ P4 ∩ {a2 ≤ h}; in general P4 ∩ {n ≤ 2, v < 10} | (10,10,9,2,1^8): n = 1, v = 0.68, Pr 237/2048. In P4 ∩ T3: (10,10,3,3,3), Pr 1/8 |
| P5 (packing) | disjoint (§2c) | PART | null | **PART** | P5 ∩ {n ≤ 2, v < 10} | P5-only (6,5,5,2,1^8), 157/2048. Also P5-only (18,8,7,3,2^5,1^3), 93/1024 |
| P6 a3 ≤ 5h/32 | PART | PART, = P6 ∩ {Q ≥ 10h²} | null | **PART** | P6 ∩ {a1 > 1/4, Q < 10h²} ⊇ P6 ∩ {a1 > 1/4, h > 1/√10} | P6-only (30,15,3,2^341): a1 = 0.600, v = 2.08, Pr 0.0794237. In P6 ∩ T3: (650^2,10^1600). In P6 ∩ T4: (3^3,2^1000) |
| P7 (G3 corollary) | PART | disjoint (§2d) | null | **PART** | P7 ∩ {a1 > 1/4} | P7-only (30^3,3,2^1655): a1 = 0.3106, Pr 0.0799866 |
| P8 a1 ≤ 0.24711 (COND.) | **⊂ T4** | — | — | **DOM** (strict target) | none. T4 does not reproduce P8's inclusive 0.124997 | — |
| P9 (K1,K2,1^k) | partly | partly | ⊂ P11 (and ⊂ P10). Disjoint from T2 (one-valued residual) | **DOM** by P11 | none | — |
| P10 (A) (K1,K2,K3,1^k) | partly | partly | **⊂ T2 ∪ P11** | **DOM** if T2 holds (keeps its equality criterion) | none | P10 ∩ T2 example: (9,9,3,1^3) |
| P11 (B) LU residual | partly | partly, e.g. (10,10,3,3,3) | ⊄ T2 ∪ P10 | **SURV** | P11 ∩ {n ≤ 2, v < 10, a1 > 1/4, residual ≠ 2-valued} | P11-only (3^4,2^6,1^2): a1 = 0.381, v = 1.67, 169/2048. Also (5,5,3,2,1^8), 11/128 |
| C-0006 a_max ≤ 413/5000 (COND.) | ⊂ T4 | | | **DOM** | — | — |
| C-0006 Σ\|a\|³ ≤ 0.0826 (COND.) | PART | | | **PART** | ∩ {a1 > 1/4} | (30,30,3,2^2400): Σa³ ≤ 0.0826 exact, a1 = 0.281, Pr 0.0775131 |
| C-0011 a_max ≤ 283/50000 | ⊂ T4 | | | **DOM** | — | — |
| Barritz 9.1 M ≤ 6/25 (UNVERIFIED) | ⊂ T4 | | | **DOM** (strict only) | — | — |
| C-0001 n ≤ 11 | PART | PART | PART | **SURV** | e.g. no region at all | (11^3,5^4): in no P1–P11, T2–T4, Pr 7/64 |

Notes on the table:
- **P1–P7 are all non-redundant.** P1 and P2 are untouched. P3–P7 keep the explicit sub-regions above, which have nonempty interior.
- The redundant entries are P8, P9 and P10, the last if T2 holds.
- For every witness, "in none of the externals" was decided exactly (`external()`). Every Pr was computed exactly (src.replay_Pplus.prob_fast, which is independent of poly.hit_counts).
- Each witness is ≤ 1/8, as it must be, since each lies in a P_j.
- With the 2s replaced by generic reals, every witness keeps its region inequalities with slack and leaves T2, P10 and P11. So the surviving parts have interior.

## 2. Proofs of the disjointness claims (exact, PROPOSED)

**(a) P1 ∩ T3 = ∅.**
- Case n ≥ 3. Then a2, …, a5 > h, so 1 ≥ a1² + a2² + 3h². Minimising over a2 gives the bound a1² + (3/4)(√2−a1)². This is increasing for a1 ≥ 2√2/3 and equals 19/18 > 1 there. Contradiction.
- Case v ≥ 10. Then Q ≥ 10h². For fixed a1, the function g(a2) = 10(√2−a1−a2)² − (1−a1²−a2²) is decreasing on [0, √(1−a1²)]. The reason is that √(1−a1²) ≤ (10/11)(√2−a1) on [2√2/3, 1]: the difference of squares is increasing and equals 2/9·100/121 − 1/9 > 0 at the left end. So g ≥ g(√(1−a1²)) = 10h² > 0. Contradiction.
- P1 ∩ T4 = ∅ is trivial.

**(b) P2 ∩ T3 = ∅ and P2 ∩ T4 = ∅.**
- T3: Q ≤ h² forces v ≤ 1, and it excludes n ≥ 3, which would need Q > 3h².
- T4: P2 needs (√2+a1−a2)² ≥ 3Q. The difference (√2+a1−a2)² − 3 + 3a1² + 3a2² is convex, and on the triangle 0 ≤ a2 ≤ a1 ≤ 1/4 its vertex values are:
  - −1 at (0,0);
  - 2+√2/2+1/16−3+3/16 < 0 at (1/4,0), which is equivalent to √2 < 3/2;
  - −5/8 at (1/4,1/4).
  So the difference is negative on the triangle and P2 fails there.

**(c) P3, P4, P5 ∩ T4 = ∅.**
- P3: a1 ≤ 1/4 gives 3h ≥ 3(√2−1/2) > 1 ≥ √Q.
- P4: Σa ≥ Σa²/a1 ≥ 4 > √2 + 1/2 ≥ √2 + 2a2.
- P5:
  - L3 ≥ (1−3a1²)/a1 ≥ 13/4. This exceeds every level √2 + d_k ≤ √2 + 3/4, so all six levels are active.
  - Then S = 6L3 − 6√2 − 2(a1+a2) + 12a4, and S ≤ 2h ⇔ 6L3 + 12a4 ≤ 8√2.
  - But 6L3 ≥ 19.5 > 8√2, so P5 fails.

**(d) P7 ∩ T3 = ∅.**
- Case n ≥ 3. Then h < a4 ≤ (151/4096)√Q3 < 0.037, so a1+a2 > 1.377 and Q ≤ 1 − (a1+a2)²/2 < 0.052. This contradicts Q3 ≥ 1/4.
- Case v ≥ 10. Then Q ≥ 10h². Also 1/4 ≤ Q ≤ 1 − (√2−h)²/2, which forces h ≥ √2 − √(3/2) > 0.189. Put f(h) = 1 − (√2−h)²/2 − 10h². It is concave, f(0.189) < 0, and f' < 0 for h > √2/21. So f < 0 and Q < 10h². Contradiction.

**(e) Partial-domination sub-conditions.**
- P3 and P6 both force a3 ≤ h/2, so n = 0 and v = Q/h². P3's √Q ≥ 3h gives v ≥ 9.
- In P4, Σ_{i≥3} a_i ≤ h + 2a2. So n ≥ 3 ⇒ 3h < h + 2a2. And v ≥ 10 ⇒ 10h² ≤ h·(h+2a2), i.e. a2 ≥ 4.5h.
- P6 ∩ T3 needs 10h² ≤ Q < 1.

**(f) P10 ⊂ T2 ∪ P11.** This is shown in Summary claim 1.

## 3. The remaining slice, and the smallest integer vectors

**The sharpest description I can justify.** It is conditional on every audit: P1–P11, T2–T4, C-0001, and the document's gap claims. A unit vector is uncovered iff:
- n_vec ≥ 12;
- 1/4 < a1 < 2√2/3;
- not P2;
- the P3 condition fails, i.e. a3 > h/2 or Q < 9h²;
- Σ_{i≥3} a_i > h + 2a2 (¬P4), and the packing sum exceeds 2h (¬P5);
- **a3 > (5/32)h** (¬P6);
- Q3 < 1/4 or a4 > (151/4096)√Q3 (¬P7);
- **n ≤ 2 and Σ_{small} a_i² < 10h²** (¬T3);
- the residual is not lattice-unimodal (¬P11). For example, every reduced integer residual with ≥ 2 parts and no 1 is non-LU (4c claim 4);
- the residual is not two-valued with integer ratio (¬T2, which also implies ¬P10);
- Pr(|R| ≤ h) > 0 and Σ_{i≥3} a_i > Q/h (the document's l. 2706–2709).

**Observed ranges.** These are NUMERICAL: 48,201 slice members from the `slice` sampler (heads ≤ 60, residual length ≤ 30). They are not claims.

| quantity | range |
|---|---|
| a1 | [0.254, 0.941] |
| h | [0.081, 0.913] |
| a3/h | [0.250, 1.71] |
| Q/h² | [1.0004, 12.2] |
| v | [0.59, 9.88] |
| n | {0, 1, 2} |

**Table 3. The 26 uncovered vectors of 4c (n = 12, max 3), re-examined.** Pr is the exact numerator over 4096. For every one, the T3 data are n = 0 and v ∈ [1.22, 1.71]. T4 never applies, since a1 ≥ 0.296.
- **Now covered by T2** (residual (3^{j−2}, 1^{12−j})):
  - 3⁵1⁷: 265
  - 3⁷1⁵: 375
  - 3⁸1⁴: 284
  - 3⁹1³: 332
  - 3¹⁰1²: 344
  - 3¹¹1: 299
- **Remain (20):**
  - 3⁷2²1³: 277
  - 3⁸2·1³: 368
  - 3⁸2²1²: 304
  - 3⁹2·1²: 260
  - 3³2⁸1: 330
  - 3⁵2⁶1: **399**, the maximum
  - 3⁶2⁵1: 354
  - 3⁷2⁴1: 311
  - 3⁸2³1: 268
  - 3⁹2²1: 380
  - 3¹⁰2·1: 344
  - 3³2⁹: 271
  - 3⁴2⁸: 365
  - 3⁵2⁷: 324
  - 3⁶2⁶: 294
  - 3⁷2⁵: 374
  - 3⁸2⁴: 332
  - 3⁹2³: 308
  - 3¹⁰2²: 299
  - 3¹¹2: 299

  All 20 have positive central mass and Σres > V/h.
- **Smallest in the slice, by (n, max):** n = 12, max weight 3, and exactly these 20. Every gcd-1 vector with n = 12 and max ≤ 2 is covered.
- **Census of the next layers:**
  - n = 12, max 4: 157 → 138 remain.
  - n = 13, max 3: 25 → 20 remain, starting with (3⁸,2,1⁴) at 77/1024 and (3⁹,2,1³) at 169/2048.
- The pattern is that **every remaining small integer vector has a residual with both 3s and 2s**: three-valued, or the pair {3,2} with non-integer ratio. The T2 mechanism (binomial structure of two blocks with ratio A ∈ ℤ) is exactly what is missing for the ratio 3/2.

## 4. Literature

Sources are listed with URL, PDF page, item, and access time (2026-12-21 19:55Z, fresh downloads, sha256 prefix). Each was searched with pdftotext and the relevant pages were read.
- **Keller–Klein, arXiv 2006.16834v4** (https://arxiv.org/pdf/2006.16834v4, bf7b852f, matches the logged hash):
  - p. 14 says Berry–Esseen gives Tomaszewski for max a_i ≤ 0.162 (Bentkus–Dzindzalieta). It also has Prop 4.2, the Prawitz smoothing inequality with kernel k(u,x,T) built from the characteristic function Π cos(a_i t).
  - p. 15 has Prop 4.3: max a_i ≤ 0.31 ⇒ Pr[X<1] ≥ 0.7501, at **threshold 1**, and "0.31 cannot be relaxed significantly". It also has Prop 4.4 (0.22).
  - p. 28 has Problem 9.1 (F(x) = 1/4 on [1,√2)) and Conj 9.3 (|Pr[X≤x] − Φ(x)| ≤ Pr[Z∈(0,a1)]). Even if Conj 9.3 were true, at x = √2 it would only give the target for a1 ≲ 0.12.
  - Relation to T4: **same family as T4** (characteristic-function smoothing) but a different device. It is a Prawitz kernel integral, not a finite Chebyshev minorant at the frequencies jπ/(2√2). It gives **no** √2 result. Our P8 (0.24711, CONDITIONAL) is our own evaluation of Prop 4.2.
- **Dvořák–Klein, arXiv 2104.10005v4** (https://arxiv.org/pdf/2104.10005v4, 9d4aa78e): pp. 6 and 11, §3.3.1. Prawitz smoothing gives a **lower** bound D(a,x) on Pr[X ≥ x]. This is the opposite direction, and there is no Chebyshev minorant.
- **Bentkus–Dzindzalieta, arXiv 1307.3451v2** (a31a2896): p. 4, (2.7)–(2.9). Berry–Esseen with c_L = 0.56 gives τ ≤ 0.16 for x ≤ √3. The bound is c*·I(x), which is 1/4 at √2 (p. 1–2 constant). It is not a 1/8 result.
- **Pinelis, arXiv 1007.2137** (23e1f659, the logged copy, hash re-checked): p. 9, (2.3)–(2.4). The Esscher–Cramér tilt, with tilted means m_x = x⁻¹ Σ u_i th u_i. **This is the same tanh tilt structure as T3's (23)**, applied to Gaussian-type tail upper bounds for large x, not to a four-tail comparison at h.
- **Pinelis 1204.1761v1** (a1fb3200) and **Mattner–Schulz 1404.7657v1** (5c29dd39): no hits for characteristic-function, Chebyshev, minorant or trigonometric terms. Neither file was re-read beyond the keyword search.
- **Barritz, Zenodo 23287043** (1cb65af8, logged copy): p. 12. Thm 9.1 (M ≤ 6/25) evaluates **K1 Prop 4.2** envelopes at a = 6/25, using a monotonicity proof in a. That is the P8 technique, not T4's. It is UNVERIFIED.
- **Edelman, arXiv 2508.13226**:
  - v1 (https://arxiv.org/pdf/2508.13226v1, 4a1ad54e): p. 3, Thm 1, claims sup_w P(S(w) ≥ t) = max_k over k-sparse equal weights; Lemma 1 (6) is "equalisation". p. 4, Cor 1, gives the strict version. If true, it would make the strict √2 problem a finite equal-weight check.
  - v2 (6287938a): p. 1 and p. 3. It is rewritten as a **mid-quantile** extremum, which is a different objective.
  - **Pinelis, arXiv 2509.02410v3** (341124f9), p. 1, says the v1 main result is incorrect (it contradicts [2, Prop 1]) and the v2 proof is incorrect. Concrete point: inequality (12) of v1 fails at α=0, u=3/8, v=5/8, t=1/8.
  - Status: **REFUTED (third party, not re-derived here)**. It is irrelevant as a source.
- **UNVERIFIED (not opened):**
  - Beurling–Selberg and Vaaler extremal trigonometric minorants (the natural ancestry of T4's device).
  - Bobkov, "Proximity of probability distributions in terms of Fourier–Stieltjes transforms" (K1 ref [7]).
  - Hollom–Portier RSA 10.1002/rsa.70024.
  - The document's 83-row registry (lines 3691–).

## Run log

All runs are in logs/runs.jsonl via `python3 -m src.runlog`, with outputs in logs/r4d/. Entries are command, UTC time, wall time and output sha256 prefix.
- `xcheck` 19:57:45Z, 0.6 s, 714bc6bd. Exact T3/T4 vs float on 19,672 vectors away from ties: 0 mismatches. T2 sanity passed.
- `disj 5 200000` 19:58:23Z, 34 s, 520386b9.
- `wit` 20:04:35Z, 31 s, c1650c0f. The first run at 20:00:11Z (9438b694) used wrong hand witnesses (P3/P4/P6/C6 vectors that were externally covered or outside their region) and is superseded.
- `find 9 300000` 20:04:04Z, 151 s, 1b2618b3.
- `p3` 20:04:04Z, 0.4 s, ba660985.
- `uncov 12 4` 20:06:00Z, 4562f5e0. This is identical to the earlier run.
- `uncov 13 3` 20:06:01Z, 85a1c4d8.
- `slice 3` 20:07:02Z, 55 s, 1a7ca752.
- `newcov 13` 20:12:23Z, 303 s, 5fee56da.

Code: src/referee_4d.py grew between runs by appended modes only. T2, T3 and T4 are unchanged since `xcheck`, and the final file reproduces all modes. Total CPU is about 11 min.
