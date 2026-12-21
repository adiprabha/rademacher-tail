# Assembly audit of C-FINAL (auditor ASM)

Role: independent reviewer of the assembly K1..K6 => FINAL and of the coverage of the separate audits.
Started 2026-12-21 21:32Z. Stage 1 (blind: only CLAUDE.md, TARGET.md, memos/packet_final.md read; src/enum.py and
src/runlog.py opened as tools) finished 21:39Z. HINTS.md not opened (HINTS_STATUS.md says released: true; the task says do not read it).

STATUS OF THIS FILE: complete (all eight sections). Sections 2-3 were written in Stage 1 and are unchanged except 2.4, which now
points to section 4. Stage 2 = sections 4; Stage 3 = section 5. Every count below is from a logged run (section 7) or is marked "by hand".

## 1. Verdict

 **FINAL follows from K1-K6 exactly as stated: YES.  first_disputed_step: null.**
 As statements, K1-K5 already suffice; K6 enters only through the proof of K3.

 - Assembly (section 2): reduction of real w (signs, order, scale, zeros, lengths 1 and 2); split {Var R = 0} ∪ A ∪ B0 ∪ B1 ∪ B2 is
   exhaustive, every shared endpoint (v = 10, v = 1/4, a_i = h, h = 0, empty residual) is covered, some twice, none by nobody;
   strong induction on the number of nonzero coordinates, base m <= 2, only K5 uses the hypothesis and only for >= 2 fewer.
 - K1 rederived from scratch (2.0) and tested exactly: identity (*) holds on 340,250 integer vectors and on 59,851 (vector, pair)
   cases with arbitrary leaders; 0 failures.
 - Statements (section 4): packet, registry and the two source documents define h, n, v, "small" and (9) as the same objects.
   Seven discrepancies of wording (D1-D7); none changes a hypothesis the assembly uses.
 - Coverage (section 5): after this audit no step that the proof needs is left unchecked by a non-author. Three steps were covered
   by nobody before it (the assembly itself; explicit self-containment of K3; the sharpness counts of round-4 Section 1).
   Six overstatements in memos/proof_status.md (O1-O6), none hiding a gap.
 - Weakest link: K3 = C-0068 together with its use of K6 (section 6). Recommendation: C-FINAL CHECKED under the repo's labels,
   inductive variant, with the "not done" list kept on the record.

 Sources read (local, no network). TARGET.md, CLAUDE.md, memos/packet_final.md (sha256 eb0aa7dd...) [Stage 1];
 claims/claims.jsonl (0ee2d8e4...) records C-0003, C-0013, C-0048, C-0053, C-0062, C-0064..C-0068, C-FINAL;
 memos/external_round3.md (ab80bb83...) lines 528-547, 560-619, 2100-2438; memos/external_round4.md (d9c7b6da...) lines 1-559
 [Stage 2]; memos/audit_reductionE.md, audit_T3.md, audit_T3_F1.md, audit_T3_F2.md, audit_r4_G1a/G1b/G2a/G2b/G3a/G3b.md,
 memos/proof_status.md (2e20ca28...) [Stage 3]. All on 2026-12-21. No theorem from the literature is used by the inductive variant.
 Worst example for the assembly: (160,158,18,1^{x15}): tail exactly 1/8 with n = 1, v = 13.09, so equality also occurs in K2's
 "v >= 10" branch with n < 3 (section 5 (d)); and (11,9,2^{x10}): v = 10 and a_i = h simultaneously (K2 and K3 both apply).
 Falsification test: any integer vector unassigned by the split, or assigned to a component outside its stated range, or with
 strict tail > 1/8, or violating (*): none in 340,250 (section 3). Next step: section 6, last paragraph.

## 2. The assembly proof (Stage 1, written from the packet alone)

Conventions. Signs e_i iid uniform on {+1,-1}. For real w != 0 of finite length, TARGET(w): Pr(sum w_i e_i > sqrt2 |w|_2) <= 1/8.
m(w) = number of nonzero coordinates of w.

### 2.0 K1 rederived from scratch (separate item requested by the director)

Let a = (a_1 >= a_2 >= ... >= a_L >= 0), L >= 2, sum a_i^2 = 1, X = a_1 e_1 + a_2 e_2 + R, R = sum_{i>=3} a_i e_i (R = 0 if L = 2),
h = sqrt2 - a_1 - a_2, d_0 = a_1 - a_2.

(a) Thresholds. (a_1+a_2)^2 <= 2(a_1^2+a_2^2) <= 2, so h >= 0. 0 <= d_0 <= a_1 <= 1 < sqrt2, so
    0 <= h <= sqrt2 - d_0 <= sqrt2 + d_0 <= 2 sqrt2 - h and sqrt2 - d_0 > 0.
(b) Conditioning on (e_1, e_2), which is independent of R and uniform on four points:
    Pr(X > sqrt2) = (1/4)[ Pr(R > h) + Pr(R > sqrt2 - d_0) + Pr(R > sqrt2 + d_0) + Pr(R > 2 sqrt2 - h) ]
    (the four values of sqrt2 - e_1 a_1 - e_2 a_2 are h, sqrt2 - d_0, sqrt2 + d_0, sqrt2 + a_1 + a_2 = 2 sqrt2 - h).
(c) R and -R have the same law, so for every t >= 0 (t = 0 included): Pr(|R| > t) = Pr(R > t) + Pr(R < -t) = 2 Pr(R > t).
    All four thresholds are >= 0 by (a). Hence the exact identity

    (*)  8 Pr(X > sqrt2) = Pr(|R| > h) + Pr(|R| > sqrt2 - d_0) + Pr(|R| > sqrt2 + d_0) + Pr(|R| > 2 sqrt2 - h).

(d) Pr(|R| > h) = 1 - Pr(|R| <= h). So Pr(X > sqrt2) <= 1/8  <=>  RHS(*) <= 1  <=>
    Pr(|R| <= h) >= Pr(|R| > sqrt2 - d_0) + Pr(|R| > sqrt2 + d_0) + Pr(|R| > 2 sqrt2 - h), which is (9) verbatim:
    closed centre (the complement of the strict tail at h), strict tails, non-strict ">=" (from the non-strict "<= 1/8").
(e) Var R = 0: R = 0 a.s.; every term of RHS(*) is Pr(0 > t) with t >= 0, hence 0 (also when h = 0). So Pr(X > sqrt2) = 0. TARGET holds.
(f) Var R > 0: a_1^2 + a_2^2 = 1 - Var R < 1, so a_1 + a_2 <= sqrt(2(a_1^2+a_2^2)) < sqrt2, i.e. h > 0.
    Contrapositive: h = 0 => Var R = 0 (and then a_1 = a_2 = 1/sqrt2).

So K1 holds exactly as stated in the packet: TARGET <=> (9); Var R = 0 => TARGET; Var R > 0 => h > 0; h >= 0 always.
Remarks. (i) (*) does not use that a_1, a_2 are the two LARGEST coordinates; it holds for any split into two coordinates and a
symmetric independent remainder. Sortedness enters only through d_0 >= 0. (ii) Nothing in (a)-(f) uses another vector.
Exact test of (*): section 3, 340,250 integer vectors, 0 failures (the left side counted on the full cube without forming R).
Status of K1 from this audit: rederived blind and tested independently.

### 2.1 Point 1 - reduction of an arbitrary real w != 0 to a sorted nonnegative unit vector

Let w in R^L \ {0}, m = m(w). Define a = a(w): the m nonzero numbers |w_i| / |w|_2 in non-increasing order, followed by
max(0, 2 - m) zeros (so a has length max(m, 2); a_2 = 0 when m = 1). Then sum a_j^2 = 1 and
    sum_i w_i e_i  has the same law as  |w|_2 * sum_j a_j e'_j        (e' iid signs),
because (1) signs: (sgn(w_i) e_i)_i is again iid uniform; (2) order: an iid family is exchangeable; (3) zeros: a zero coordinate adds
0 to the sum and 0 to |w|_2^2, and the extra independent signs of padded zeros do not enter the sum; (4) scaling: |w|_2 > 0, and
{Y > sqrt2 |w|_2} = {Y/|w|_2 > sqrt2}, strictness preserved. Hence Pr(sum w_i e_i > sqrt2 |w|_2) = Pr(sum a_j e_j > sqrt2):
TARGET(w) <=> TARGET(a(w)), and m(a(w)) = m(w). Length 1 and 2 are the cases with empty residual R (R = 0, Var R = 0):
(1,0): h = sqrt2 - 1 > 0; (a_1,a_2) with a_2 > 0: h >= 0 with h = 0 iff a_1 = a_2.
Convention that must be explicit: the packet's "any length" for K1 presupposes a_2 = 0 for length 1 (zero padding). Proved above, so no gap.

### 2.2 Point 2 - the case split is exhaustive and consistent

Let a be sorted, nonnegative, unit, length >= 2.
 Case Z: Var R = 0 (this contains ALL vectors with m <= 2, all vectors with h = 0 by 2.0(f), and nothing else). TARGET by K1, second sentence.
 Otherwise Var R > 0, so m >= 3, a_3 > 0 and h > 0 (K1, third sentence). Then n = #{i >= 3: a_i > h} is a nonnegative integer and
 v = h^-2 sum_{i>=3, a_i <= h} a_i^2 is a real number in [0, infinity) (a coefficient equal to h is counted in v, not in n; zero
 coefficients are "small" and add 0 to v). Exactly one of the following holds, since n is in {0},{1},{2} or {3,4,...} and v is in [0,10) or [10,inf):
 Case A : n >= 3 or v >= 10.                     (9) by K2 (hypothesis h > 0 and (n >= 3 or v >= 10): verbatim).
 Case B0: n = 0 and v < 10.  If v <= 1/4: (9) by K3, first sentence. If 1/4 < v < 10: (9) by K3, second sentence (range [1/4, 10]).
 Case B1: n = 1 and v < 10.                      (9) by K4 (range 0 <= v <= 10).
 Case B2: n = 2 and v < 10.                      (9) by K5 (range 0 <= v <= 10), GIVEN TARGET for all vectors with fewer nonzero coefficients.
 In every case (9) holds, hence TARGET(a) by K1, first sentence.
 Endpoints: v = 10 is assigned to Case A (K2 is stated for v >= 10 inclusive); K3b/K4/K5 are also stated up to v = 10 inclusive, so the
 overlap is double cover, not a hole. v = 1/4 (n = 0) is covered by both sentences of K3. a_i = h is "small" in the packet's definition of
 n and v, used identically by all of K2-K5 as stated (whether the SOURCES use the same convention is Stage 2, section 4).
 Empty residual / Var R = 0 with h > 0 would fall in "n = 0, v = 0" of the packet's split and K3's first sentence as stated covers it;
 I route it through K1 instead, so nothing depends on whether the K3 source treats sigma = 0.
 The packet's own list of cases starts with {h = 0}; the component that settles it is K1's "Var R = 0" sentence via 2.0(f).

### 2.3 Point 3 - the induction

 P(m): TARGET(w) for every real w with exactly m nonzero coordinates (any length). Strong induction on m >= 1.
 Base: m = 1, 2: Case Z, no hypothesis used. Step: m >= 3, assume P(m') for 1 <= m' < m. By 2.1 pass to a = a(w), m(a) = m, Var R > 0.
 Cases A, B0, B1 use K2, K3, K4, which (as stated) use no statement about any other vector. Case B2 uses K5, whose extra hypothesis
 "TARGET for every vector with fewer nonzero coefficients than the given one" is exactly P(1),...,P(m-1). (In Case B2 m >= 4.)
 K6 is not used by the assembly at all: it is an ingredient of the PROOF of K3. So FINAL follows from K1-K5 as statements.
 Two conventions that the statements leave implicit (both harmless, both to be checked against the source in Stage 2):
 (i) TARGET is defined for w != 0 only; "every vector with fewer nonzero coefficients" must be read as every NONZERO such vector
     (or TARGET(0) read as Pr(0 > 0) = 0 <= 1/8). If the K5 proof applies the hypothesis to an auxiliary vector that can vanish,
     that sub-case needs its own line.
 (ii) The packet says K6 "uses no statement about any other vector" and K3 "uses K6". It does not say that K6's proof does not use K3
     (for the same vector). That is a statement about proofs, not needed for the implication K1-K5 => FINAL, but it is needed for
     the claim that the six proofs together are non-circular. Checked in Stage 2/3.

### 2.4 Point 4 - same objects in round 3 and round 4

 Could not be settled from the packet alone (the packet only asserts it). Settled in Stage 2 from the sources: section 4.1. Result: same objects.

### 2.5 Point 5 - sharpness

 Exact recount (own counter; integer units, M = 2 sum w^2, strict hit <=> y > 0 and y^2 > M):
 (1,1,1): M = 6, hits {3}: 1/8. Case B1 (n = 1, v = 0) -> K4.
 (15,15,5,2): M = 958 (30^2 = 900 < 958 < 961 = 31^2), sums 37, 33 hit, 27, 23 do not: 2/16 = 1/8. Case B2 (n = 2, v = 0) -> K5.
 (7,7,3,3,3,1): M = 252, need 14 + R >= 16, R = +-3+-3+-3+-1 >= 2 in 8 of 16 patterns: 8/64 = 1/8. Case A (n = 3; the 1 is small) -> K2.
 (313,217,104,32,32): M = 315844 = 562^2, h = 32 exactly, a_4 = a_5 = h are small, v = 2, n = 1; hits need 530 + R > 562,
   R in {168, 104, 104, 40}: 4/32 = 1/8. Case B1 -> K4.
 So equality occurs inside the ranges of K2, K4 and K5. All of K2-K6 are stated with the non-strict (9); none claims a strict inequality. Consistent.
 (No equality case was found in Case B0 = K3: max tail seen 15/128; this is an observation, not a claim.)

## 3. Case-split test (Stage 1, own exact code)

 Code src/audASM_split.py (sha256 2b4af666...), output logs/audASM_split.out (sha256 7390934e...), logged in logs/runs.jsonl at 21:38:26Z, seed 20261221, 36 s.
 All decisions exact integers: M = 2 sum w^2, S = a_1 + a_2; h = 0 <=> S^2 = M; a_i > h <=> (a_i + S)^2 > M;
 v >= p/q <=> sqrt(4 p^2 S^2 M) >= A with A = p(M + S^2) - qV (if A < 0 true, else compare 4 p^2 S^2 M with A^2);
 |R| <= h <=> (|R| + S)^2 <= M; the three tails of (9) likewise. The strict tail is counted on the full cube with my own counter and
 cross-checked against src/enum.py hit_counts on 7,625 vectors.

 340,250 integer vectors: A 150,000 random (length 1..12, entries up to 2..10^4, zeros, signs); B 120,000 two dominant weights + mixed
 residual; C 3,242 boundary (all vectors of length 1,2,3 with entries in [-6,6], sorted length-4 with entries <= 9, all-equal of
 length 1..16 with and without zero padding, h = 0 pairs with zeros and signs, the sharp examples scaled and padded);
 D 7,008 exact constructions with sqrt(2N2) an integer and residual built around the true h (copies of h, V = 10 h^2, V = h^2/4,
 0-4 big coefficients), from d^2 + 2 sum_{i>=3} a_i^2 - h^2 = 2 S h; E 30,000 random with sqrt(2N2) an integer; F 30,000
 neighbourhoods of the sharp examples (scale K up to 10^6, every coordinate perturbed).

 | primary case | vectors | max exact tail | tail = 1/8 | (9) with equality |
 |---|---|---|---|---|
 | Z (K1, Var R = 0; 2,687 of them with h = 0) | 31,796 | 0 | 0 | 0 |
 | A (K2) | 60,370 | 1/8 | 13,681 | 13,681 |
 | B0, v <= 1/4 (K3 first) | 48,068 | 1/128 | 0 | 0 |
 | B0, 1/4 < v < 10 (K3 second) | 72,100 | 15/128 | 0 | 0 |
 | B1 (K4) | 70,200 | 1/8 | 33,632 | 33,632 |
 | B2 (K5) | 57,716 | 1/8 | 13,281 | 13,281 |

 Results. Unassigned vectors: 0. Vectors whose primary component is used outside its stated range: 0. Tail > 1/8: 0. (9) false: 0.
 K1 identity (*) false: 0 of 340,250. K1 "iff" false: 0. "Var R = 0 but tail > 0": 0. "Var R > 0 but h = 0": 0 (assert).
 Boundaries actually hit: h = 0: 2,687; some a_i = h exactly: 13,681 (5,742 in A, 3,456 in B0, 2,477 in B1, 2,006 in B2);
 v = 10 exactly: 1,002 (all assigned to A; the stated ranges of K3b / K4 / K5 also held for 210 / 168 / 282 of them: double cover);
 v = 1/4 exactly: 1,385, of which 162 with n = 0 (both K3 sentences apply); v = 0 with Var R > 0: 55,930; sqrt(2N2) integer: 43,383;
 inclusive count differs from strict count: 21,063, of which 3,118 have INCLUSIVE tail > 1/8 (so the strict/inclusive convention is
 exercised and matters; the strict tail never exceeds 1/8). Examples: v = 10: (11,9,2^{x10}); v = 1/4: (29,5,4); a_i = h: (313,217,104,32,32).
 K6 as stated was also evaluated (exact tests of s >= 3/10, s >= 7/20, c_* <= 3/10, c_* <= 347/1000): its hypothesis held for only
 79 test vectors ((9) true in all); my families barely reach the K6 regime, so this is not a test of K6.
 Limits: integer vectors of length <= 16; this is a test of the split and of the conventions, not evidence for the components.

 Follow-up runs (section 7). logs/audASM_eq.out: (A) the sharp examples recounted (section 4.6); (B) all 60,594 equality cases of
 the 340,250 vectors have EMPTY centre and zero tails ((9) reads 0 >= 0); none has a nonempty centre; (C) 6,000 targeted n = 0
 vectors inside K6's domain (2,558 in the first clause, 3,442 in the second; 3,194 with an atom exactly on a threshold): K6 as
 stated in the packet (strict tails) and in the closed-tail form audited by G3a both hold, 0 failures; largest closed four-tail sum
 499/512 at (12,12,6^{x10}), the same extremum G3a reports for (2,2,1^{x10}). logs/audASM_misc.out: boundary examples by name;
 (*) for arbitrary leader pairs, 59,851 cases, 0 failures; G1a's tightness example for cap 42 (count 42 at y = 0, Var X = 0).

## 4. Statement matching: packet vs registry vs source (Stage 2)

### 4.1 Point 4: K2 (round 3) and K3-K6 (round 4) speak about the same objects

 Round 3: (9) is supplied at line 540 in unit norm ("a1 >= a2 >= every |coefficient| of R", closed centre, strict tails). Section 1
 (lines 560-619) passes to arbitrary common units: H = sqrt(2(a^2+b^2+V)), h = H-a-b; line 587: h = 0 => residual vanishes, strict
 tail 0. Theorem 3 (lines 2112-2127): v = h^-2 sum_{i>=3, |a_i| <= h} a_i^2, n = #{i>=3: |a_i| > h}; "(9) holds whenever v >= 10 or n >= 3".
 Round 4: lines 7-15: unit norm, h = sqrt2-a_1-a_2, R, n = #{i>=3: a_i > h}, v = h^-2 sum_{i>=3, a_i<=h} a_i^2 "when h > 0. In
 particular, a coefficient equal to h belongs to the small part"; line 49: h >= 0, h = 0 handled; lines 51-55: (9) character for
 character as in the packet; lines 57-65: Sections 3-5 divide by h, thresholds 1, 1+2b, 1+2a, 2U+d^2.
 Same objects: under w -> lambda w (lambda > 0) H, h and all a_i scale by lambda, so n, v and every event of (9) are unchanged; at
 unit norm H = sqrt2. "Small" is "<= h" and n counts "> h" in both. v >= 10 is inclusive in the boxed statement. Theorem 3's
 statement takes a >= b the two largest; its proof uses only d >= 0 (F1, F2); the assembly supplies the two largest anyway.
 Theorem 3 needs h > 0; the assembly supplies it from K1 (Var R > 0 => h > 0).

### 4.2 Table

 | | packet_final.md | registry (claims.jsonl, sha 0ee2d8e4...) | source | same? |
 |---|---|---|---|---|
 | K1 | l.20-21: TARGET <=> (9); Var R = 0 => TARGET; Var R > 0 => h > 0; h >= 0 | C-0013 CHECKED: "Reduction E (items E0-E7 as stated in memos/audit_reductionE.md)", arbitrary norm t = sqrt2*norm, a >= b >= m; text gives E1 "target <=> (E)" only; deps C-0003 | audit_reductionE.md E0 (l.13: both Var R sentences), E1 (l.53: p inclusive, H strict, h = 0 included); round 3 l.540 | yes, after scaling; D2 |
 | K2 | l.23-24: h > 0 and (n >= 3 or v >= 10) => (9) | C-0062 CHECKED: real weights, a >= b two largest, H, h = H-a-b > 0, n strict, small "<= h", "n >= 3 or v >= 10" | round 3 l.2112-2127 and proof to l.2438 | yes |
 | K3 | l.26-27: n = 0: v <= 1/4; 1/4 <= v <= 10 [uses K6; "no statement about any other vector"; "second audit pending"] | C-0068 CHECKED: v = Var R/h^2, v <= 1/4 and 1/4 <= v <= 10, cover [1/4,10] x ([0,1] ∪ [2,inf)), d in (1,2) by d -> 2-d; deps C-0013, C-0067 | round 4 l.47-203, zero.cpp (fd4f3f05...) | yes; D1, D3 |
 | K4 | l.29: n = 1, 0 <= v <= 10 | C-0065 CHECKED: exactly one residual coefficient exceeding h, v in [0,10] | round 4 Section 4, one.py (ec02d1e0...) | yes |
 | K5 | l.31-32: n = 2, 0 <= v <= 10, given TARGET for fewer nonzero coefficients; or Keller-Klein 1.2 | C-0066 CHECKED: same; extra input used only in 0 < v+x^2 <= 1 | round 4 Section 5 (induction l.319-333), two.py (d77f7b46...) | yes; D7 |
 | K6 | l.34-35: sigma^2 = Var R > 0, s = h/sigma, c_* = a_3/sigma; two clauses | C-0067 CHECKED: same two clauses; "both domains force n = 0"; deps none | round 4 Section 6, conditional*.py (94131abf..., 3703c8f0...) | yes; D4 |
 | FINAL | l.39 | C-FINAL PROPOSED, reviewer none; deps C-0013, C-0062, C-0065..C-0068 | TARGET.md; round 4 Section 1 Theorem | yes |

 Transitive dependency closure of C-FINAL in the registry: C-0003, C-0013, C-0062, C-0065, C-0066, C-0067, C-0068, all CHECKED.
 No cycle: C-0067 has no dependency; C-0068 depends on C-0013 and C-0067; nothing depends on C-FINAL.

### 4.3 Sections 3-5 of round 4 use the same v as Theorem 3, on the complementary range

 Section 3 (n = 0): its "v" is U, the variance of the whole residual in units of h; with n = 0 every residual coefficient is small,
 so U = K2's v. Section 4 (n = 1): v = Var Y of the remaining coefficients, each <= 1 in units of h = K2's v. Section 5 (n = 2):
 the same. Ranges: Section 3 boxes cover v in [1/4,10] closed and d in [0,1] ∪ [2,inf), with (1,2) by reflection; v <= 1/4 by
 Chebyshev (rechecked by hand: t_2, t_3, t_4 >= 1 in units of h, so each tail is <= Pr(|R| > 1) <= v and the centre is >= 1 - v;
 1 - v >= 3v iff v <= 1/4; Var R = 0 included). Section 4 rectangles
 cover [0,10] x [0,1] closed. Section 5 rows cover w = max(1,v) in [1,10] closed. So each of K3, K4, K5 meets K2 at v = 10 with a
 closed endpoint on both sides: double cover.

### 4.4 Section 5's internal split is exhaustive

 v = 0; 0 < v + x^2 <= 1; v + x^2 >= 1. If v + x^2 = 0 then v = 0; otherwise one of the last two. Only the middle branch uses the
 induction hypothesis (or Keller-Klein); the registry record says the same.

### 4.5 Round-4 Theorem and Task table

 Section 1 Theorem = FINAL, given Reduction (9) and Theorem 3. Task rows 1-3 = K3, K4, K5. Task "4, conditional" is
 (c_* <= 347/1000, s >= 7/20), contained in the union of K6's two clauses. Line 413 ("Sections 3-5 cover the three residual counts below three ... Section 6 without invoking
 the target ... Combining these cases with the given Theorem 3 and Reduction (9) proves the result") is exactly the assembly of
 section 2. ONE CLAIM GOES BEYOND FINAL: Task "4, global" / Section 7 (strict improvement when a_max^2 <= 14161/80000,
 global_bound.py). It is audited by nobody and used by nothing in C-FINAL; it must not be cited as checked.

### 4.6 Sharpness examples recounted (logs/audASM_eq.out part A, own counter)

 (1,1,1): 1/8, n = 1, v = 0 (K4). (15,15,5,2): 2/16, n = 2, v = 0 (K5). (7,7,3,3,3,1): 8/64, n = 3 (K2); wins iff the
 negative-weight sum is <= 4, counts {0:1, 1:1, 3:3, 4:3}. (313,217,104,32,32): 4/32, 2N2 = 562^2, h = 32 = a_4 = a_5, n = 1, v = 2
 (K4). (2,2,1,1,1) and (10,10,3,3,3): 1/8, n = 3 (K2). (1,1): strict 0, inclusive 1/4. All correct as claimed.
 Extra: (160,158,18,1^{x15}) (from C-0064): strict 32768/262144 = 1/8 exactly, n = 1, v = 15/h^2 = 13.09: an equality case in K2's
 range through the "v >= 10" clause alone. In every equality case the centre is empty and the three tails vanish.

### 4.7 Section 5's induction against packet K5

 Lines 319-333. Auxiliary sum W + s e' with W = Y + x e, s = sqrt(v + x^2) > 0: coefficients = the small coefficients, x, s; norm
 sqrt2 * s; threshold 2s = sqrt2 * norm. Original: a_1, a_2, two large, k small (k+4 nonzero); auxiliary: at most k+2 nonzero
 (k+1 if x = 0). It is nonzero. (1/2) Pr(W > s) <= Pr(W + s e' > 2s) <= 1/8, so Pr(|W| <= s) >= 1/2, so P_x >= 1/2 since s <= 1.
 The hypothesis used is TARGET for one nonzero vector with at least two fewer nonzero coefficients: inside packet K5's hypothesis.
 The source says "number of coefficients" and "the empty sum has zero strict tail"; the packet says "nonzero coefficients"; these
 agree because zero coefficients can be deleted (2.1) and the auxiliary vector is never zero. Convention (i) of 2.3 is settled.

### 4.8 Discrepancies (none changes a hypothesis the assembly uses)

 D1. Packet K3: "uses no statement about any other vector". Literally false: for 1 < d < 2 Section 3 uses (9) for the reflected
     vector (same residual, same b, d' = 2-d; 4b = 2v + (d-1)^2 - 2 is symmetric, t_3 decreases). That vector has the same number of
     nonzero coefficients, n = 0 and d' in (0,1), where the cover applies directly. Not an appeal to TARGET by induction; no cycle.
 D2. Registry C-0013: the statement text has "target <=> (E)" but not "Var R = 0 => target" and "Var R > 0 => h > 0"; those are
     item E0 of the memo it points to. Its dependency C-0003 is needed only for E6, which C-FINAL does not use.
 D3. Packet: "statements are quoted from the registry". They are paraphrases (consistent ones). "K3 ... second audit pending" is
     stale: C-0068 is CHECKED with G1a and G1b. Registry C-FINAL writes "for every n >= 1" with n = length, colliding with n = number
     of large coefficients elsewhere; harmless.
 D4. K6 was audited by G3a with CLOSED tails (stronger than the packet's strict tails) and by G3b with strict tails. Both imply K6.
 D5. The packet's case list starts with {h = 0}; K1's sentence is about Var R = 0. Equivalent coverage by 2.0(f). Round 4 itself
     (l.49) treats h = 0 directly and leaves Var R = 0, h > 0 to "n = 0, v = 0" of Section 3.
 D6. memos/packet_round4.md changed after the G-auditors read it (bdbca7fa -> 03e98619 at 21:13Z -> b0fa7707 at 21:35Z). Diff: the
     G3.1 wording ("no other restriction on the two leaders" -> "no restriction ... beyond the ordering a_1 >= a_2 >= a_3") and a
     timestamp. No statement that an auditor relied on is weakened.
 D7. K5 source: "number of coefficients"; packet and registry: "nonzero coefficients" (4.7).
 Hashes of the audited documents and scripts are unchanged from what the auditors recorded (external_round3.md, external_round4.md,
 zero.cpp, one.py, two.py, conditional.py, conditional_extension.py).

## 5. Coverage (Stage 3)

 How-codes: PB proved blind from the statement; VR verified after reading the argument; OC own independent code; AC author's code
 or author-generated data replayed; S sampled only; NC not checked. Auditors: A (audit_reductionE.md, earlier model), B3
 (audit_T3.md, earlier model), F1, F2 (audit_T3_F1/F2.md), G1a, G1b, G2a, G2b, G3a, G3b (audit_r4_*.md), ASM (this memo).

### K1 (C-0013)

 | step | A | others | ASM |
 |---|---|---|---|
 | E0: Var R = 0 => target; Var R > 0 => h > 0 | rederived from the statement | F1, G1b | PB (2.0 e, f) |
 | E1: identity, equivalence, p inclusive / H strict, h = 0 | rederived; OC 471 vectors; mutation test (strict centre fires on (4,1,1)) | rederived in passing by B3, F1, G1a, G1b, G2a, G2b, G3a | PB (2.0 a-d); OC 340,250 + 59,851 |
 | reduction of arbitrary real w (signs, zeros, length 1) | not an E-item | assumed by all | PB (2.1) |
 | E2-E7 | rederived | - | NC (not used by C-FINAL) |

### K2 (C-0062, round 3 l.2112-2438)

 | step | B3 | F1 | F2 |
 |---|---|---|---|
 | normalisation (10), threshold shift (26) | VR | (10) PB; (26) VR + OC on 2,614 vectors | shift PB |
 | derivative identity (l.2162-2172), remainder bound, differential inequality (23) | PB, from formulas quoted in its prompt | PB (its lemmas L1, L2) | PB; found that (23) needs t >= 0 |
 | (24), elimination of F(0) | PB, same caveat | VR (not among its blind lemmas) | VR |
 | (25) | PB, same caveat; rigorous numerics | PB of a (25)-type bound; rigorous numerics | VR; FLOAT ONLY |
 | (27) | VR | VR | VR |
 | balanced signing, large-weight bookkeeping (n >= 3) | bound x <= Delta+eta PB, same caveat; rest VR | VR | VR |
 | n = 0, v >= 10 | VR | PB in full, own route and constants | v = 0 region PB; rest VR |
 | constants (C_eta, I_eta, brackets, G_n < B_n) | OC, 55 checks | OC, 91 checks | OC, full tables |
 | endpoints: v = 10, a_i = h small | VR | VR (l.241) | VR (l.36) |
 | no appeal to another vector | not stated | stated | stated |
 | falsifier | OC ~0.9M | OC 1.9M | OC 570,552,047 |
 Blind by nobody: (27) and the large-weight part. Checked by all three after reading, with constants recomputed three times.

### K3 (C-0068, round 4 l.47-203, zero.cpp)

 | step | G1a | G1b |
 |---|---|---|
 | G1.1-G1.9, G1.12: (F), (S), grid sufficiency, caps 5/9/42/112, d -> 2-d, tau_i | PB | PB |
 | G1.10 exhaustiveness of the cover; code facts | VR: induction + all 175,834 nodes machine-checked (OC on a dump from its own instrumented copy of the author's program) | VR: same method, own copy, own checker |
 | certificates: 78,939 quadratic + 82,203 piecewise-linear | OC, all 161,142 | OC, all 161,142 |
 | corner count 816,860,953 | OC recomputed | NC (own enumeration organised differently) |
 | G1.11 interface to Section 6 | arithmetic PB; "c bounds the largest step of the whole residual", a.v = full variance: VR | same |
 | Section 6 on the 3,087 boxes | NC (verdict CONDITIONAL on it) | NC (verdict CONDITIONAL on it) |
 | never-executed code paths (rule-2 t = 0 branch, width <= 4 abort) | read only | read only |
 | no appeal to TARGET for another vector | not stated explicitly | not stated explicitly |
 The last row is closed by ASM (D1: only the reflection). The Section-6 row is closed by G3a/G3b (K6 table).

### K4 (C-0065, round 4 Section 4, one.py)

 | step | G2a | G2b |
 |---|---|---|
 | G2.1-G2.5: dominations A, B, C; two-window argument | PB | PB |
 | certificates: 84 rows / 1,034,734 inequalities | OC, verifier written from the text, same counts | OC, same |
 | between-grid-point inequalities | affine/corner argument PB + S | same |
 | no appeal to another vector | stated | stated |

### K5 (C-0066, round 4 Section 5, two.py)

 | step | G2a | G2b |
 |---|---|---|
 | G2.6, G2.8, G2.9: absorption, tuple S(w), bound A_i | PB | PB |
 | G2.7, Keller-Klein route | PB | PB |
 | G2.7, induction route of the document (l.319-333) | PB of a DIFFERENT route (vector (1,x,Y)); document's route VR | VR |
 | G2.10 | VR (its blind proof dropped a needed condition) | PB |
 | certificates: 16 rows / 28,800 | OC | OC |
 | well-foundedness of the induction | stated with the proviso that K2, Section 3, Section 6 never use TARGET for non-shorter vectors | same proviso |
 The proviso is discharged by: K2 (F1, F2 statements), K6 (G3a, G3b), K3 (ASM, D1), and by section 2.3 here.

### K6 (C-0067, round 4 Section 6, conditional.py, conditional_extension.py)

 | step | G3a | G3b |
 |---|---|---|
 | (a)-(g): enclosures, parity bookkeeping, alias terms | PB | PB |
 | (h) of 6.2: identity, step interval, Taylor enclosure | PB | PB |
 | (h): row list and fallbacks | VR | - |
 | (h): U bound for q < k, sharpened low-frequency bound | - | VR |
 | all 233 regions | OC (Sturm), exact tiling | OC (own Bernstein, own row table) |
 | tails | closed (stronger) | strict |
 | no circularity (Section 6 does not use Section 3 or TARGET) | stated | stated |
 | interface K3 -> K6: c_* <= 17/50 < 347/1000, s = 1/sqrt v >= sqrt(2/7) > 7/20, sigma > 0 | proved, conditional on G1's box semantics | proved, same condition; statistics on the 3,087 boxes from an instrumented COPY of zero.cpp (max c^2/(W v_l) = 15625/135168 <= 1156/10000) |
 | auditors' interval / Sturm / Bernstein code | unaudited | unaudited |

### Assembly

 | step | before ASM | ASM |
 |---|---|---|
 | reduction of real w; case split; endpoints; induction | nobody (director's packet only) | PB (section 2); OC 340,250 vectors |
 | identity of definitions round 3 / round 4 / packet / registry | nobody | VR against the sources (section 4) |
 | K3 -> K6 composition (two conditional verdicts each closing the other's condition) | director | re-read: G1a/G1b verify the code's c and a.v; G3a/G3b prove the arithmetic; zero.cpp l.190 read by me; no cycle |

### (a) Steps checked by nobody

 Before this audit, now closed here: the assembly itself; explicit self-containment of K3 with respect to TARGET for other vectors
 (G1a and G1b say "nothing else is used" only implicitly); the sharpness counts of round-4 Section 1.
 Still checked by nobody, and NOT needed by the inductive variant of C-FINAL: Section 7 / global_bound.py; the proof of
 Keller-Klein Theorem 1.2; the author's `candidate` search; K1's E2-E7 beyond auditor A.
 Still checked by nobody, and the proof DOES rest on them: the auditors' own verification code (interval, Sturm, Bernstein,
 certificate checkers), each run by its author only; compiler, interpreter and CPU; the never-executed paths of zero.cpp (read,
 not exercised).

### (b) Steps resting only on replaying the author's code or data

 None that is load-bearing rests ONLY on running the author's code. Two rest on author-generated DATA validated independently:
 the n = 0 recursion tree (175,834 nodes produced by the author's program inside the auditors' instrumented copies; tiling,
 pruning and every certificate then checked by own code; no independently generated cover exists); the Section 6 certificate
 tables and visiting order, and the one.py / two.py tables (re-verified by own code, not regenerated).

### (c) "Not checked" items of one auditor

 | item | whose | covered by |
 |---|---|---|
 | (25) checked in floating point only | F2 | B3, F1 (rigorous) |
 | corner count not recomputed | G1b | G1a |
 | Section 6 on the 3,087 boxes | G1a, G1b | G3a, G3b |
 | box semantics of zero.cpp | G3a, G3b | G1a, G1b |
 | circularity outside Sections 4-5 | G2a, G2b | K2: F1, F2; K6: G3a, G3b; K3: ASM |
 | "does not certify the downstream application of Theorem 3" | F2 | ASM (section 4.1); partly F1, G2b |
 | truth test cannot detect a restricted k-range | G3b | proof and code reading by G3a and G3b |
 | own interval / verification libraries | all | NOBODY |

### (d) Statements on which two auditors differ

 No substantive disagreement on any statement the proof uses. Differences:
 1. Theorem 3 repair lists. F1: lines 2176, 2290, 2316, 2320. F2: (23) needs t >= 0 (l.2181), 2176, 2290, 2316, 2266. Union: six.
 2. G2.10: G2a treats "10 g(10) >= 12" as a needed side condition; G2b derives it from the corner tests. Both accept the statement.
 3. K6 tails: G3a closed, G3b strict (D4).
 4. Cap 42: G1a exhibits attainment (a = 139/144, b = 91/144, r = (7/12)^{x6}; recomputed here: 42), G1b's search reached 31.
    No conflict: an upper bound and a search.
 5. Observation that does not generalise: B3 ("28909 equality cases, all n >= 3, none with v >= 10", audit_T3.md l.32) and F2
    ("equality ... all with n >= 3", audit_T3_F2.md l.26) describe their own samples. (160,158,18,1^{x15}) has n = 1, v >= 10 and
    tail exactly 1/8 (4.6). Neither memo states it as a theorem and Theorem 3's proof covers it (p = 0 => tails = 0), so nothing
    breaks; but "equality under Theorem 3 only for n >= 3" must not be quoted as a fact.

### (e) Audited statement narrower than the assembly needs

 No range is narrower: every component was audited on its full stated range with closed shared endpoints. What is narrower is
 the scope of individual verdicts:
 1. G1a and G1b: CONDITIONAL on Section 6; G3a and G3b: interface conditional on G1's box semantics. Closed only in combination.
 2. G2a and G2b: induction well-founded given self-containment of K2, Section 3, Section 6. Section 3's was explicit nowhere (now D1).
 3. F2: Theorem 3 as stated, not its downstream use (now 4.1).
 4. K1: one dedicated audit, earlier model, 471 vectors (now 2.0 and section 3).
 5. Packet K3 wording (D1).

### proof_status.md checked line by line: overstatements

 O1 (l.5) "Every component below is CHECKED". For K3 no single auditor gave an unconditional verdict; CHECKED is the director's
    composition of two CONDITIONAL verdicts with K6. The composition is valid (table above), but the sentence hides that.
 O2 (l.7) "CHECKED means: ... rederived it from a statement-only packet and reproduced the finite computations with code of
    their own". Too strong as a definition: verified only after reading are K2's (27) and large-weight part (all three), K3's
    G1.10, K5's document route for the induction and G2a's G2.10, K6's (h) items. The rows disclose most of this; the row for K6
    (l.28) omits G3a's "row list and fallbacks", the row for K3 (l.29) does not say that exhaustiveness was verified after reading.
 O3 (l.27 and l.59) "five one-line expository repairs". Six distinct ones (F2's line 2266 is missing), and (23) is false for
    t < 0 as written, which is a missing hypothesis, not exposition. No constant changes.
 O4 (l.38) "G1a and G1b: ... corner count". G1b did not recompute the corner count (audit_r4_G1b.md l.332).
 O5 (l.28) "G3a, G3b (independent)". G3b discloses having seen, at 21:24Z, a commit subject with G3a's verdict, after its
    Stage 1-3 checks (audit_r4_G3b.md l.243). Independence of the checks stands; the row should carry the disclosure as l.27 does for F1.
 O6 (l.32) piecewise list: K4's self-containment was stated by G2b as well as G2a (understatement); K3's was stated by nobody,
    although l.31 relies on it for "induction well-founded".
 Accurate or understated: l.26 (K1 was also rederived in passing by F1, G1a, G2a, G2b, G3a); l.29-30; l.43; l.47; l.52-54
 (C-0064's "all equality hits have an empty central interval" agrees with my 60,594 equality cases).
 After this audit l.5, l.32 and l.64 are out of date (the assembly now has one independent rederivation).

## 6. Recommendation for C-FINAL

 **CHECKED** under the repo's labels, in the inductive variant (no external theorem), on the same standard the registry already
 applied to its six dependencies: each dependency is CHECKED by reviewers who did not write it, and the assembly has now been
 rederived from the statement packet alone by a reviewer who did not write it, with no gap. The decision is the director's.

 **Weakest link: K3 = C-0068 with its chain K3 -> K6.** (i) No single auditor certified it unconditionally. (ii) The cover of the
 (v, d) region is the tree generated by the author's program; it was validated node by node but never regenerated independently.
 (iii) 3,087 boxes rest on Section 6, whose regions were verified by two auditors with their own, mutually unaudited, interval code.
 Runner-up: K2 = C-0062. Nobody rederived its whole proof blind; (27) and the large-weight part were verified after reading by
 all three; the n = 3 margin is thin (bracket 5.963 against 6).
 The assembly itself is not the weakest link: it is elementary, written out in section 2, and tested exactly.

 What the label does not mean, and should stay on the record: computer-assisted; every reviewer is a model run inside one
 session on one day; no human has read any part; nothing is formalised; the auditors' verification code is unaudited; the assembly
 has exactly one independent rederivation (this one, blind stage 7 minutes). If the director reads CLAUDE.md's "rederived from the
 statement alone" literally for every step, the verified-after-reading items of O2 do not meet it, and then K2 and K3 themselves,
 not only C-FINAL, would have to be relabelled; I do not recommend that, but it is a policy choice, not mine.
 Next step that would actually raise confidence: an independently generated n = 0 cover; a human reading of Theorem 3's (27) and
 large-weight part; formalising the glue of section 2 together with the finite certificates.

## 7. Runs (all exact integer arithmetic; all logged in logs/runs.jsonl by src.runlog; nice 10)

 | UTC | command | seed | wall | exit | output (sha256) | result |
 |---|---|---|---|---|---|---|
 | 21:38:26 | `python3 -m src.audASM_split 20261221 1.0` | 20261221 | 36.3 s | 0 | logs/audASM_split.out (7390934e23f10521) | section 3: 340,250 vectors, 0 failures of any kind |
 | 21:48:37 | `python3 -m src.audASM_eq 20261221` | 20261221 | 37.6 s | 0 | logs/audASM_eq.out (37b98fdd8349fbfc) | sharp examples; 60,594 equalities all with empty centre; K6 on 6,000 vectors, 0 failures |
 | 21:50:41 | `python3 -m pytest tests -q -p no:cacheprovider` | - | 5.5 s | 0 | f975942267c92e63 (file later overwritten) | 40 passed, 2 skipped |
 | 21:53:30 | `python3 -m src.audASM_misc 20261221` | 20261221 | 3.3 s | **1** | b3de8b1f455a0902 (file later overwritten) | FAILED ON MY OWN EXPECTATION: I had labelled (1^5) and (1^16) as K2; they are n = 0 (h = sqrt10 - 2 > 1; h = sqrt32 - 2 > 1), case K3. The classifier was right; (9) and the tail bound held. Parts 2 and 3 passed |
 | 21:55:51 | same, after correcting the two expected labels | 20261221 | 3.7 s | 0 | logs/audASM_misc.out (4969e4ffb9bb968a) | 13 boundary examples as expected; (*) for arbitrary leader pairs 59,851 cases, 0 failures; cap-42 example: 42 |
 | 21:58:03 | `python3 -m pytest tests -q -p no:cacheprovider` | - | 4.4 s | 0 | logs/audASM_pytest.out (8828cce66c509f13) | 40 passed, 2 skipped, with all my files present |

 Code: src/audASM_split.py (2b4af666a55d77dd), src/audASM_eq.py (723dcb2abd3b31ad), src/audASM_misc.py (13fbc7f41d414578).
 Not logged, not evidence: one smoke run `python3 -m src.audASM_split 1 0.02` before the first logged run (0 failures).
 By hand, no run: Chebyshev case v <= 1/4; the count for (15,15,5,2) (first attempt had an arithmetic slip, 30-5+2 = 27 not 32,
 corrected before anything was written); the reflection symmetry 4b = 2v + (d-1)^2 - 2.
 No process of mine is left running.

## 8. What I did not check

 - The components themselves. I did not re-audit the proofs of K2-K6; I rederived only K1, the Chebyshev case of K3, the Section 5
   induction step, and the K3 -> K6 interface arithmetic. Coverage tables are built from what the audit memos SAY; I re-executed
   none of the auditors' code and did not open their logs beyond the memos.
 - No code of the author was executed by me (zero.cpp line 190 was read; one.py, two.py, conditional*.py, global_bound.py not run).
 - My tests: integer vectors of length <= 18, entries up to about 3*10^8 (int64 sums guarded); exact, but a test of the split and
   the conventions only. K6's domain was reached by 6,079 vectors; K6's proof was not examined.
 - Cells of the coverage tables are as fine as the audit memos allow; where a memo does not say how a step was done I wrote VR,
   the weaker reading. The K2 table in particular is my reading of three long memos, not a recount of their work.
 - Section 7 of round 4 and global_bound.py; the proof of Keller-Klein Theorem 1.2; T2, T4, Theorem P++ (not used by C-FINAL).
 - HINTS.md: not opened.
 - Uncovered regions are recorded here and not in logs/uncovered.md (not my file): none for the assembly; for the tests, real
   (non-integer) vectors and lengths above 18.

 Protocol deviations. (1) In Stage 1, besides the three permitted files, I opened src/enum.py and src/runlog.py as tools, listed
 src/ and memos/ (saw other auditors' file names), and printed the last two records of logs/runs.jsonl to learn the format; they
 showed two run descriptions of auditor G3b. No verdict or argument about the assembly was seen before Stage 1 ended.
 (2) One unlogged smoke run. (3) One logged run exited 1 on a wrong expectation of mine (section 7). (4) logs/runs.jsonl, which I
 did not create, gained six records through src.runlog; no other existing file was modified; nothing was committed.
 (5) The registry record C-FINAL (with the director's "weakest link = the assembly") was read in Stage 2; proof_status.md in Stage 3.
 (6) No network, no git add/commit/push (read-only git log/diff/show/status only).
