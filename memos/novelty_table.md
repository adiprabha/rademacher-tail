# Novelty table: Theorem P+ (C-0037) vs the Barritz manuscript (referee, 2026-12-21)

**Source of the Barritz regions.** I read the manuscript itself, not only the external summary: Zenodo record 23287043 (https://zenodo.org/api/records/23287043), PDF sha256 1cb65af8…f7ac11, md5 equal to the Zenodo checksum, accessed 17:32Z.
- Barritz is UNCONFIRMED and AI-written (p. 22). Thms 2.1, 2.2 and §10 are conditional by the author's own statement; Thm 9.1 is computer-assisted. An overlap does **not** change the status of any of our claims.
- Notation: t = √2, p, q, c, b = a1..a4, S = p+q+c, u = S−b−t, L = L3 = Σ_{i≥4}a_i, h = t−a1−a2, and the six P5 levels T.
- Regions as read:
  - 2.1: a3 ≥ 41/100.
  - 2.2: a3 ≥ 2/5 and u ≥ 0.
  - 4.1: at most 6 nonzero coefficients and u < 0.
  - 5.1: a3 > 0 and h+a3 ≤ L < h+2a2−a3. In Barritz's notation this is δ_c ≤ L < δ_q; I checked the substitution.
  - 5.2: T6 = Σ_{i≤6}a_i and R = Σ_{i≥7}a_i with T6−2a1+R < t, T6−2(a5+a6)+R < t, T6−2a3−R > t.
  - 8.1: a8² ≥ 43/400.
  - 9.1: M ≤ 6/25 (inclusive event).
  - §10: a8 ≥ 3/10.
- Status labels:
  - C: Barritz covers P_j.
  - O: overlap, Barritz region does not cover P_j.
  - D: disjoint.
- Witness and non-coverage vectors are integer lists, checked by `python3 -m src.referee_novelty` (Decimal at 90 digits, ties rejected; every witness also has exact Pr ≤ 1/8 where n ≤ 1100). Run output sha256 230a8d16…3e74, logged.

## Witness vectors

| tag | integer vector | in |
|---|---|---|
| W1 | e1 = (1) | P1, P2, P4, P5, P6, Bz4.1 |
| W2 | (950,200,100,97⁵) | P1, P2, P4, P5, Bz5.1 |
| W3 | (83125,53295,2468⁴¹) | P3, P4, P5, Bz5.1 |
| W4 | (1,1,1) | P4, P5, Bz2.1, Bz2.2 |
| W5 | (6787,4500,3800,3000,2500,2000) | P4, P5, Bz4.1, Bz5.1, Bz5.2 |
| W6 | (9900,1000,500,176²⁴) | P1, P2, P4, P5, P6, Bz5.1 |
| W7 | e(100) | P6, Bz9.1 |
| W8 | (30,30,30,1¹⁰⁰⁰) | P7, Bz2.1, Bz2.2 |
| W9 | e(1000) | P6, P7, Bz9.1 |

## P1–P7 against the Barritz regions

| ours | 2.1 a3≥.41 | 2.2 a3≥.4,u≥0 | 4.1 ≤6 nz, u<0 | 5.1 | 5.2 | 8.1 / §10 | 9.1 M≤6/25 |
|---|---|---|---|---|---|---|---|
| P1 | D (a3≤1/3) | D | O W1 | O W2 | D (1) | D (a1²+7·0.09>1) | D (a1>.24) |
| P2 | D (2) | D (2) | O W1 | O W2 | D (3) | D (2′) | D (4) |
| P3 | D (h≥2a3≥.8 ⇒ a1+a2≤.62) | D | D (5) | O W3 | D (e+f>h≥2a3) | D (a3≤√Q/6≤1/6) | D (h≤1/3 ⇒ a1>.54) |
| P4 | O W4 | O W4 | O W1 | **O, Bz5.1 ⊊ P4 (6)** | O W5 | D (L3≥1.5 > √2−a3) | D (Σa≥25/6) |
| P5 | O W4 | O W4 | O W1 | **O, Bz5.1 ⊊ P5 (6)** | O W5 | D (7) | D (8) |
| P6 | D (a3≤5√2/32<.4) | D | O W1 | O W6 | D (e+f≤5h/16<h) | D (a3<.3) | O W7 |
| P7 | O W8 | O W8 | D (Q3≤3a4²) | D (L3≥13.5>√2) | D (9) | D (a4<.037) | O W9 |

**No Barritz region covers any P_j.** Non-coverage witnesses: e1 for every cell except Bz4.1; W2/W6 (> 6 nonzero) for the Bz4.1 cells; (700,700,1²⁰⁰⁰⁰) ∈ P3∖Bz5.1; e(1000) ∈ P7∖Bz2.x; W8 ∈ P7∖Bz9.1.

**Each P_j has a vector in no Barritz region at all:**
- P1, P2: (95,1¹⁰⁰⁰), Pr 0.0343.
- P3, P6: (700,700,1²⁰⁰⁰⁰).
- P4, P5: (6,6,3,1⁴), Pr 11/128.
- P7: (10,10,10,1¹⁰⁰⁰), Pr 0.0789. This is a (K,K,K,1^k) member.

## Proof notes for D cells and containments (exact, PROPOSED by referee)

1. Since b ≤ c, T6−2c ≤ p+q+e+f. From c, b ≥ e, f ≤ e and Cauchy–Schwarz, q+e+f ≤ √2·√(1−p²). Then p+√2√(1−p²) ≤ √2 for p ≥ 2√2/3, with equality at 2√2/3. So T6−2c−R > t is impossible.
2. Q−h² is concave in (a1,a2). Its minimum on {a1 ≥ a2 ≥ m, a1²+a2² ≤ 1−m²} (m = 2/5) is attained at extreme points.
   - At (m,m): 0.68 > 0.377.
   - On the arc Q = m²: h² ≤ (√2−√.68−.4)² = 0.036 < 0.16.
   - So Q > h², and P2's first term fails.
   - (2′) The same argument with Q ≥ 6m² and m = 0.3: 0.82 > 0.663 at the vertex; arc 0.54 > 0.256.
3. T6−2c−R > t gives b+e+f−c > h, hence e+f > h. Then Q ≥ c²+b²+e²+f² ≥ 3e²+f² > h², which contradicts Q ≤ h².
4. f = (√2+a1−a2)²/3+a1²+a2² is convex. On the triangle 0 ≤ a2 ≤ a1 ≤ 6/25 its vertex values are 0.667, 0.970 and 0.782, all < 1. So Q > (h+2a1)²/3.
5. With ≤ 6 nonzero, Q ≤ 4a3² ≤ h² < 9h² (h > 0 since Q > 0).
6. **P4 ⇔ L3 ≤ h+2a2−a3 = δ_q** (algebra). So Bz5.1 ⊂ P4. P4 ⊆ P5 because every level is ≥ δ_q, so the P5 sum is empty. **As a set, Barritz Prop 5.1 adds nothing to our P4.**
7. A fact used below: the P5 sum S(L) is nondecreasing in L.
   - For a8 ≥ m, L3 ≥ max(Q3/a4, a4+4m).
   - An exact-rational branch and bound on (a1..a4) proves S > 2h on §10 ∩ P5: `python3 -m src.referee_bb10`, 37 nodes, minimum margin 0.033, output sha256 9819b7aa…, logged.
   - 8.1 ⊂ §10.
8. For M ≤ 6/25:
   - L3 ≥ (1−3M²)/M ≥ 3.45 exceeds every level (max √2+3M = 2.13);
   - so S ≥ 6L3 − ΣT = 6L3 − 6h − 8(a1+a2);
   - S > 2h ⇔ 6L3 > 8(h+a1+a2) = 8√2 ≈ 11.31, which holds since 6L3 ≥ 20.6.
9. e+f ≤ 2a4 ≤ 0.074√Q3 together with Q3 ≤ Q ≤ √2h forces Q3 < 0.011 < 1/4.

## Other claims vs Barritz Thm 9.1 (M ≤ 6/25, inclusive, computer-assisted)

| claim | relation | witness / reason |
|---|---|---|
| C-0006, a_max ≤ 413/5000 | **C** (Bz9.1 ⊃ it) | 0.0826 < 0.24. Ours is CONDITIONAL on Tyurin; theirs rests on KK Prop 4.2 and an uncertified quadrature |
| C-0006, Σ\|a\|³ ≤ 0.0826 | O | (30,1⁹¹⁰⁰): ρ = 0.0361, a1 = 0.3 > 0.24 |
| C-0011, a_max ≤ 283/50000 | **C** | 0.00566 < 0.24. Ours is CHECKED, with no cited constant |

Both claims are disjoint from every other Barritz region (a_max ≤ 0.0826 forces L3 > 11 and six-head sums < h).

**Summary.**
- No Barritz region covers any P_j.
- Barritz's elementary Prop 5.1 is strictly inside our P4.
- Barritz Thm 9.1, if correct, would cover our whole small-coefficient line (C-0006 a_max, C-0011).
- P1, P2, P3 and the long-fine-tail parts of P6/P7 (for example (10,10,10,1¹⁰⁰⁰)) meet no Barritz region.

## Pointer: Phase 5 Task 4c (external (A), (B), (C), referee 2026-12-21)
See memos/novelty_table_4c.md for the full table and run log. Both (A) and (B) are external and PROPOSED.
- P9 ⊂ (A) ∩ (B), so C-0008 and C-0038..C-0040 are inside it. The equality criterion of (A) at K3 = 1 equals C-0040.
- (A) and (B) cover no region P1..P8 beyond a Lebesgue-null commensurable slice. Witnesses with residual (3,2^m) are given.
- (A) closes the (K,K,K,1^k) gap of C-0027/C-0036, if (A) holds.
- The smallest vectors covered by nothing (P1..P9, A, B, C-0001) are at n = 12 with max weight 3: 26 of them, the first being (3^5,1^7).

## Pointer: Phase 5 Task 4d (external round 3: T2, T3, T4; referee 2026-12-21)
See memos/novelty_table_4d.md. All of it is conditional on the T2, T3 and T4 audits.
- P8, C-0006 (a_max form), C-0011 and Barritz 9.1 are contained in T4, for the strict target only. P9 is contained in P11, and P10 is contained in T2 ∪ P11.
- **All of P1–P7 survive as non-redundant.**
  - P1 and P2 are disjoint from T3 and T4.
  - P3 survives on 9h² ≤ Q < 10h², and P4 survives at least where a2 ≤ h. P5 survives in part.
  - P6 survives on {a1 > 1/4, Q < 10h²}, and P7 survives on {a1 > 1/4}.
- Of the 26 uncovered n = 12 vectors from 4c, T2 covers 6, namely (3^j, 1^{12−j}). T3 and T4 cover none, and 20 remain. Every remaining residual mixes 3s and 2s.
