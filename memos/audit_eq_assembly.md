# Audit: assembly of Theorem E (reviewer EASM, 2026-12-21/22)

Status labels as in CLAUDE.md. Read in Stage 1: CLAUDE.md, TARGET.md, memos/packet_round6.md only (local files, read 2026-12-21 23:56Z–23:59Z; no network; HINTS.md not opened).

## Stage 1 (blind)

**Definitions.** For real a ≠ 0 let â = (|aᵢ|, zeros dropped, sorted decreasingly, divided by ‖a‖), N = number of nonzero coordinates ≥ 1 (a₂ := 0 if N = 1). h = √2 − a₁ − a₂, d = a₁ − a₂, R = Σ_{i≥3} aᵢεᵢ (R ≡ 0 if N ≤ 2), s = Σ_{i≥3} aᵢ, c₀ = Pr(|R| ≤ h), T₂, T₃, T₄ = Pr(|R| > √2 − d), Pr(|R| > √2 + d), Pr(|R| > √2 + a₁ + a₂), ΣT their sum; n = #{i ≥ 3 : aᵢ > h} (strict; aᵢ = h is small), W = Σ of squares of the small residual entries, v = W/h² (defined iff h > 0).

**Claim.** tail(a) := Pr(a·ε > √2‖a‖) = 1/8 ⇔ c₀(â) = 0.

**Reduction.** ε ↦ (sgn(aᵢ)εᵢ) and coordinate permutations are bijections of the cube; a zero coordinate changes neither a·ε nor ‖a‖ (its sign is marginalised); λ > 0 scales both sides of a·ε > √2‖a‖. Hence tail(a) = tail(â), and the boundary set {a·ε = √2‖a‖} corresponds likewise. The criterion is a function of â by definition; ties in the sort do not matter (c₀ depends on the multiset {a₁,a₂} and the residual multiset only).

**If.** c₀ = 0 ⇒ N ≥ 3 (A4: N ≤ 2 gives c₀ = 1) ⇒ h > 0 (A4: h = 0 only for N = 2) ⇒ A3: s < Q/h ≤ √2 − d, ΣT = 0, tail = 1/8. No use of C-FINAL.

**Only if** (contrapositive: c₀ > 0 ⇒ tail < 1/8). Split of all sorted positive unit vectors; each row lists the component, why its hypotheses hold, and the source of strictness. For N ≥ 4, h > 0 by A4, so n, v are defined.

| case | region | component and hypothesis check | strictness |
|---|---|---|---|
| C0 | N ≤ 2 (contains h = 0) | A4 | tail = 0, c₀ = 1 |
| C1 | N = 3 | A4 | tail ∈ {0,1/8}, = 1/8 iff c₀ = 0 |
| C2a | N ≥ 4, n = 0, v ≤ 1/4 | A8 (n = 0, N ≥ 3, v ≤ 1/4) | A8 states tail < 1/8 |
| C2b | N ≥ 4, n = 0, 1/4 < v < 10 | (M) (n = 0, 1/4 ≤ v ≤ 10) + C-0013 | 8·tail = Pr(\|R\|>h) + ΣT ≤ 1 − 3·10⁻⁶ |
| C2c | N ≥ 4, n = 0, v ≥ 10 | A6 (h > 0, v ≥ 10) + A7 (c₀ > 0) + C-0013 | 8·tail ≤ 1 − (1−κ)c₀ < 1 |
| C3a | N ≥ 4, n ∈ {1,2}, v ≥ 10 | A6 (h > 0, v ≥ 10) + C-0013 | c₀ > 0 ⇒ ΣT ≤ κc₀ < c₀ |
| C3b | N ≥ 4, n ∈ {1,2}, v < 10 | Thm X (h > 0, n ∈ {1,2}, v < 10) + C-0013 | ΣT > 0: X gives c₀ > ΣT; ΣT = 0: 8·tail = 1 − c₀ < 1 |
| C4 | N ≥ 5, n ≥ 3, any v | A6 (h > 0, n ≥ 3) + C-0013 | c₀ > 0 ⇒ ΣT ≤ κc₀ < c₀ |

Exhaustive and disjoint: N ≤ 2 / N = 3 / N ≥ 4; then n = 0 / n ∈ {1,2} / n ≥ 3; then v by the stated cuts. Boundaries: N ≤ 3 → C0, C1 (A4 alone; n, v never used, so h = 0 and the undefined v never arise). a₃ = h exactly → n = 0 by the convention shared by A6, A7, A8, (M), X → C2. v = 1/4 (n = 0) → C2a (A8; (M) also applies, same conclusion). v = 10: n = 0 → C2c (A6+A7; (M) also applies, same conclusion); n ∈ {1,2} → C3a (A6; X excludes v = 10). n ≥ 3 with small v, or v = 0 → C4 (A6 needs only n ≥ 3). v = 0 with n = 2 → N = 4, C3b (X has no lower bound on v). v = 0 with n = 1 and N ≥ 4 is impossible (the fourth entry is small and positive); with N = 3 it is C1. v = 0 with n = 0 forces an empty residual, N ≤ 2. c₀ = 0 with n = 0 is impossible: A7 for N ≥ 3, A4 for N ≤ 2; so C0, C2a–c contain no equality vector. ΣT = 0 with c₀ > 0: strict directly from C-0013 in every case. C-FINAL is not used by the assembly itself (only inside components).

**Equivalent forms.**
- (E-ii) ⇔ c₀ = 0 by definition (finite uniform cube; for N ≤ 2 the empty sum 0 ∈ [−h, h] since h ≥ 0).
- "In that case" (c₀ = 0, so N ≥ 3, h > 0): (α) s < √2 − d is A3. (β) For (ε₁,ε₂) ≠ (+,+): a·ε ≤ d + s < √2, so the tail set lies in {ε₁ = ε₂ = +} — this is (E-i), from A3 alone (C2 gives it as well, given tail = 1/8); on {+,+}, a·ε > √2 ⇔ R > h ⇔ R > 0 because no pattern has |R| ≤ h. (γ) No boundary pattern: off {+,+} strict by (α); on {+,+}, a·ε = √2 ⇔ R = h, excluded by c₀ = 0. (O1 gives (γ) too; it is not needed.)
- **(E-i): true as a consequence, not as a criterion.** "Every tail pattern has + on the two largest coordinates" ⇔ ΣT = 0. Reading R2 (tail = 1/8 ⇒ (E-i); and among equality vectors (E-i) ⇔ c₀ = 0, which is C2): PROVED above. Reading R1 ((E-i) is a criterion equivalent to tail = 1/8, like c₀ = 0 and (E-ii)): FALSE in the converse — (E-i) holds for (1) and (1,1) (empty tail), (1,1,1,1) (tail 1/16, c₀ = 1/2), and A9's (A,A,1^(2A+1)). The packet's wording "equivalent forms" invites R1; it must be worded as R2, or as "(E-i′): the tail set equals {ε₁ = ε₂ = +, R > 0} and Pr(R = 0) = 0" (then tail = (1 − Pr(R = 0))/8 = 1/8). "Tail set = {ε₁ = ε₂ = +, R > 0}" alone is not sufficient either ((A,A,1,1), tail 1/16).

**Hypothesis mismatches / what the assembly needs beyond the list.** (1) (E-i) above. (2) n ≥ 1: X (v < 10) and A6 (v ≥ 10 or n ≥ 3) are complementary, no gap, no overlap. (3) n = 0: A8 / (M) / A6 overlap at v = 1/4 and v = 10 with compatible conclusions; nothing left out. (4) A6 alone does not give strictness for n = 0, v > 10: A7 is required there (listed). (5) X covers only ΣT > 0; the case ΣT = 0 < c₀ needs C-0013 (listed). (6) N = 1 needs the convention a₂ = 0 (A4 says "N ≤ 2"). (7) O1, C2, C-FINAL are redundant for the assembly. (8) The theorem is exactly as strong as the components: it inherits every condition they carry (to be read off the registry in Stage 2).

**Verdict (Stage 1): PROVED-BLIND** for the main equivalence, (E-ii), (E-i) in reading R2 and the three consequences, conditional on A3, A4, A6, A7, A8, (M), X, C-0013 as stated in the packet (the assembly adds no condition and removes none). **(E-i) in reading R1 is FALSE** (converse fails). first_disputed_step: the word "equivalent" applied to (E-i); null for the main equivalence. Consistency remark: A9 (no uniform margin on n = 0) and (M) (uniform margin 3·10⁻⁶ on n = 0, 1/4 ≤ v ≤ 10) do not clash, since A9's family has v ≥ 10 for A ≥ 5; v ≥ 10 forces at least 10 small entries, so C2c needs N ≥ 12 and C3a N ≥ 13.

**Worst example.** (1,1,1,1): satisfies (E-i) and tail set = {ε₁ = ε₂ = +, R > 0}, yet tail = 1/16.

**Falsification test.** src/r6EASM_test.py (own code; `python3 -m src.r6EASM_test --seed 20261221 --nrand 130000`; output logs/r6EASM_main.out; smoke run logs/r6EASM_smoke.out). Integer vectors; every comparison with √(2S) by squaring; v vs 1/4 and 10 via the sign of A + B√(2S) by squaring; each case has an independent predicate. Results: see "Stage 1 test results" below.

**Stage 1 test results** (EXACT-FINITE; logs/runs.jsonl records 2026-12-22T00:00:52Z smoke, T00:01:31Z main, named run 00:02Z; src/r6EASM_test.py sha256 44ebcf91…f3b699, src/r6EASM_named.py sha256 46a61458…e2585ba5; logs/r6EASM_main.out sha256 9040df1d…6f73694, logs/r6EASM_named.out sha256 8d327c03…b59b202).

(a) 214,074 integer vectors (214,072 of length ≤ 14 incl. zeros, full sign enumeration; 2 of length 18 by exact convolution; 197,814 with a negative entry, 99,623 with a zero, 192,414 unsorted). Unassigned 0, doubly assigned 0.

| case | vectors | equality | c₀>0 | c₀>0, ΣT>0 | c₀>0, ΣT=0 | minimal centre (2 patterns) |
|---|---|---|---|---|---|---|
| C0 N≤2 | 30271 | 0 | 30271 | 0 | 30271 | 0 |
| C1 N=3 | 27817 | 22423 | 5394 | 0 | 5394 | 5394 |
| C2a n=0, v≤1/4 | 2107 | 0 | 2107 | 3 | 2104 | 0 |
| C2b n=0, 1/4<v<10 | 57900 | 0 | 57900 | 51423 | 6477 | 325 |
| C2c n=0, v≥10 | 5379 | 0 | 5379 | 1445 | 3934 | 0 |
| C3a n∈{1,2}, v≥10 | 592 | 2 | 590 | 0 | 590 | 0 |
| C3b n∈{1,2}, v<10 | 70073 | 20958 | 49115 | 12635 | 36480 | 11772 |
| C4 n≥3 | 19935 | 11207 | 8728 | 168 | 8560 | 2250 |

Boundaries hit: N=1 14029; N=2 16242; N=3 27817; h=0 5418; a₃=h 8582 (some aᵢ=h 11286); v=1/4 exactly 2356; v=10 exactly 5937; n∈{1,2} with v≥10 592; n≥3 with v<1/4 16057; v=0 with n=2 9331, with n≥3 14738, with n=1 (N≥4) 0 (impossible); c₀=0 with n=0, N≥3: 0; ΣT=0 with c₀>0: 93810. Weak spot: C3a has no vector with c₀>0 and ΣT>0, C2a only 3, C4 only 168 (logged in logs/uncovered.md).

(b) Violations: 0 of each of: identity C-0013, tail ≤ 1/8, tail=1/8 ⇔ c₀=0, and at the 54,590 equality vectors (E-i), (E-ii), s < √2 − d, tail set = {ε₁=ε₂=+, R>0}, no boundary pattern, no central pattern with |R| = h. Component conclusions checked wherever the packet hypotheses hold (not only in the assigned case, so the overlaps v=1/4, v=10 are tested from both sides): A3, A4, A6 (ΣT<c₀ when c₀>0; largest ΣT/c₀ seen 1/3), A7, A8, (M) with the 3·10⁻⁶ margin, X: 0 violations. 3000 convolution-vs-enumeration cross-checks: 0 mismatches. Converse of (E-i): 93,810 vectors satisfy (E-i) with tail ≠ 1/8; 41,072 have tail set = {ε₁=ε₂=+, R>0} with tail ≠ 1/8.

(c) Named: (15,15,5,2) C3b n=2, tail 2/16; (313,217,104,32,32) C3b n=1, 4/32; (7,7,3,3,3,1) C4 n=3, 8/64; (160,158,18,1^15) C3a n=1 v≥10, 32768/262144 — all equality with c₀=0, ΣT=0. Separate run: 20,000 (K1,K2,1^k), k odd: 11,843 equality, equality ⇔ (K1−K2)²+2k ≤ 2(K1+K2) on all; 20,000 (x,y,y): 13,142 equality, ⇔ x<4y on all; 6,000 ±1 perturbations of scaled named vectors: 5,941 equality, 33 with minimal centre. Constructed (11,9,2^10): a₃=h and v=10 exactly, tail 386/4096; (145,25,16,12): v=1/4 exactly, tail 0.

**Next step.** Stage 2: compare with the worker's reduction and read the registry records for the conditions inherited by Theorem E.

---

**Stage 1 frozen** 2026-12-22T00:03:13Z, sha256 of everything above this rule: 7e9362ca8b2a06be4b5e17bde98d0e5969a33027bcf703e631ede95e5be73c15. (An earlier freeze at 00:02:32Z, sha256 92cdab28…93516c, was superseded by a rewording of the (E-i) paragraph and the verdict line made before any Stage 2 file was opened.)

## Stage 2 (after the freeze)

Sources read (local, 2026-12-22 00:03Z–00:05Z): memos/equality_analysis.md lines 86–113 (§5); claims/claims.jsonl records C-0073, C-0075, C-0076, C-0077, C-0083, C-0084, C-0081, C-0082, C-0057 in full, and for the dependency closure C-0003, C-0013, C-0062, C-0065, C-0066, C-0067, C-0068, C-0069, C-FINAL (status, statement, assumptions, boundaries, reviewer). No network.

**Worker's reduction vs my split.** Same partition. Worker: {h = 0 or N ≤ 3} / n ≥ 3 / v ≥ 10 (any n) / n = 0, v ≤ 1/4 / E2′ (n = 0, 1/4 < v < 10) / E3′ (n ∈ {1,2}, v < 10) = my C0∪C1 / C4 / C2c∪C3a (∪ part of C4) / C2a / C2b / C3b. Differences, none a gap: (i) the worker's rows "n ≥ 3" and "v ≥ 10" overlap (same component); (ii) for n = 0, v ≥ 10 the worker's table cites §3 alone; strictness also needs c₀ > 0 (§4a), which the worker states below the table; (iii) E3′ is "c₀ > 0 ⇒ c₀ > ΣT", Theorem X is "ΣT > 0 ⇒ c₀ > ΣT": X ⇒ E3′ with the ΣT = 0 case from C-0013; (M) ⇒ E2′; (iv) §5 has no (E-i) and no "in that case" statements — those exist only in packet Part 5; (v) the worker's "nothing here uses C-FINAL" is true of §1–§4 only: the completed theorem uses C-FINAL through C-0084.

**Registry vs the packet statements I used.**
- C-0073 (CHECKED, EA) = A3 and most of A4. The record's statement omits "h ≥ 0, h = 0 iff N = 2 and a₁ = a₂" and "c₀ = 1 for N ≤ 2", both used by the assembly (trivial; the reviewer field says A1–A4 were proved blind).
- C-0075 (CHECKED, EA) = A6 (κ < 0.869 instead of ≤; immaterial). Conditional on C-0062 (T1–T10). EA had 61 test vectors with v ≥ 10; this audit adds 5,971 with n ≤ 2 and v ≥ 10 (0 violations).
- C-0076 (CHECKED, EA) = A7, A8, A9. A8 by Chebyshev only. Boundaries text still calls E2′ "open" (stale).
- C-0077 (CHECKED as a reduction, EA) = A10 = the worker's §5. Boundaries still say "E2′ and E3′ themselves are open" (stale); dependencies do not list C-0083, C-0084.
- C-0083 (CHECKED, CVB) = (M), identical (closed range 1/4 ≤ v ≤ 10, margin 3·10⁻⁶). Computer-assisted (561,018-node cover). "CHECKED conditional on C-0067", in its quantitative form: the bounds 0.999996059…, 0.999995276… are in C-0067's boundaries field, not in its statement, which is only "(9) holds". Certificates are outside the repo (scratchpad, regenerable). The margin is the whole source of strictness in C2b.
- C-0084 (CHECKED, XA and XB) = Theorem X, identical. Depends on C-0065, C-0066 (tables, 84 and 16 rows), C-FINAL (one auxiliary vector), C-0013; "inputs not re-audited here: sections 4–5 themselves and C-FINAL"; nine table mutants of undecided validity (C-0065/66). v = 10 excluded, as in my split.
- C-0081 (O1), C-0082 (C2): CHECKED, as in the packet, both on C-FINAL. Not needed by the Stage 1 proof.
- C-0057: still CONJECTURAL, reviewer null, dependencies are evidence records (C-0056, C-0064, C-0070). Its statement assumes h > 0 and is the (E-ii) form only: no reduction of general real vectors, no N ≤ 2 / h = 0, no (E-i), no consequences; its remark that the "if" direction is unaudited is superseded by C-0073. No registry record states Theorem E as assembled.

**Dependency list of Theorem E (registry level).** Direct: C-0013, C-0073, C-0075, C-0076, C-0083, C-0084 (C-0077 is the reduction record). Closure: C-0003, C-0013, C-0062, C-0065, C-0066, C-0067, C-0068, C-0069, C-0073, C-0075, C-0076, C-0083, C-0084, C-FINAL. Acyclic: nothing in the closure of C-FINAL depends on C-0057 or on C-0073…C-0084. By case: "if", C0, C1 ← C-0073; C2a ← C-0076; C2b ← C-0083 ← C-0067, C-0069; C2c, C3a, C4 ← C-0075 ← C-0062 (C2c also C-0076); C3b ← C-0084 ← C-0065, C-0066, C-FINAL ← C-0062, C-0067, C-0068. Computer-assisted: C-0083, C-0069, C-0068 (covers; one known checker hole in C-0068, pinned by a direct count), C-0067 (233 polynomial certificates), C-0065, C-0066 (tables), C-0084 (two table facts), C-0062 (exact constant tables). Free of machine input: C-0003, C-0013, C-0073, and the parts of C-0076 used here. So the "only if" direction is computer-assisted in C2b and C3b, and rests on Theorem 3's constants in C2c, C3a, C4; the "if" direction and N ≤ 3 are not.

**Stage 2 verdict.** Unchanged: the assembly is PROVED-BLIND from the components as recorded; every component is CHECKED with the statement used. Theorem E therefore carries exactly the caveats of C-FINAL plus those of C-0083 (tightened cover, conditional on C-0067's quantitative bounds) and C-0084 (tables; C-FINAL). To fix before registering: reword (E-i) (reading R2); add the two A4 facts to C-0073's statement; refresh the stale "open" text in C-0076, C-0077; replace C-0057's dependencies by the proof records.

**Next step.** Human reading of C-0083's black-box margin and of C-0084 together with round-4 sections 4–5; a targeted exact search for c₀ > 0, ΣT > 0 vectors in C3a (none in my sample).
