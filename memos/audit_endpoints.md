# Audit Q: endpoint / half-atom audit of Theorem P+ and the LP cells (Phase 5 Task 3)

Auditor Q (Opus), 2026-12-21. I read TARGET.md, CLAUDE.md and the claim statements first. For C-0003, C-0013 (E1, E7), LP-0, Lemma R/R′, L2, E3, T1, T2 and the ZB inclusions, I derived the endpoint convention each step needs before I opened the worker's argument. HINTS.md was not opened.

**Source check.** Keller–Klein arXiv:2006.16834v4 PDF, fetched 2026-12-21, sha256 bf7b852f…e986, text extracted locally. Theorem 1.2 (p. 2, (1)) is Pr[|X| ≤ 1] ≥ 1/2, **closed**. The ⟨a,b⟩ half-atom notation is (6), p. 4. Theorem 3.1 is (14)–(15), p. 7. The transcription in memos/referee_external.md §2.5 matches these pages.

**Structural remark.** a ↦ Pr(a·ε > √2) is lower semicontinuous, so the set where the target fails is open. Writing ≤ or < in a region hypothesis therefore cannot change whether a region claim is true, wherever the region is the closure of its interior. The endpoint risk lies in intermediate statements: S, the packing inequality, the window rows and the CDF conversions. Those are what the table and the exact tests target.

## Table (47 steps; M = MATCH)
| # | claim | step | convention used | permitted | | evidence |
|---|---|---|---|---|---|---|
| 1 | C-0003 | Pr(R>s)=½H(s), s ≥ 0 | strict both sides | symmetry, s ≥ 0 (s = √2−a ≥ 0) | M | rederived |
| 2 | C-0013 E1 | p = 1−H(h) | p inclusive, H strict | complement | M | rederived; audit_E.py control |
| 3 | C-0013 E0 | Q=0 ⇒ X ≤ t ⇒ Pr(X>t)=0 | strict target | needs strict ((1,1) gives 1/4 inclusive) | M | rederived |
| 4 | C-0013 E7 | H(cut) ≤ H(cutoff) for cutoff ≤ cut | H nonincreasing | any convention | M | rederived |
| 5 | C-0004 P1 | 1{r>u₁}+1{r>u₂} ≤ λr² pointwise; a² = 8/9 allowed | strict indicators | majorant valid even at r = u_k | M | rederived; 47 exact P1-boundary vectors (e.g. (4,1,1)) |
| 6 | C-0019 P2 | Σ1{r>s_k} ≤ λr²; Q = min allowed | strict | same | M | rederived; 53 exact boundary hits |
| 7–9 | C-0018 L1 | τ = first S_k ≥ ℓ, ℓ>0; S_τ ∈ [ℓ, ℓ+m) | closed–open overshoot | S_{τ−1} < ℓ | M | rederived |
| 10 | C-0018 L2 | Pr[u,u+w] ≤ Pr[−h,h) ≤ p | closed → half-open ⊂ closed p | from 7–9: lower end ≥, upper end < | M | rederived (also as a case of Lemma R′) |
| 11 | C-0018 Cov | [−y_K,y_K] ⊆ closed pieces | closed, overlaps overcount | union bound | M | rederived |
| 12 | C-0018 L3 | Pr(\|R\| ≥ 2√Q) ≤ ¼; {\|R\|<2√Q} ⊆ {\|R\| ≤ y_K} | Chebyshev inclusive | Markov on R² | M | rederived |
| 13 | C-0018 L4 | Pr(\|R\|>y) ≥ 1−Pr(\|R\| ≤ y_K) on (y_{K−1},y_K] | strict H, closed p-cover | layer cake ∫2yPr(\|R\|>y) | M | rederived |
| 14 | C-0018 L5 | Pr(R>x) ≤ Pr(R ≥ x) ≤ e^{−x²/2Q} | Hoeffding inclusive | Chernoff gives ≥ | M | rederived |
| 15 | C-0018 L6/L7 | p ≥ T̄ ≥ H-sum | no atoms involved | – | M | read |
| 16 | C-0025 | +++: Pr(R₃>−g) = 1−Pr(R₃ ≥ g) | strict→inclusive by symmetry | exact | M | rederived |
| 17 | C-0025 | window Pr(c−h ≤ R₃ ≤ c+h) | closed both ends; six tails strict | 1−Pr(≤h−c)−Pr(>h+c), h ≥ 0 | M | rederived |
| 18 | C-0026 P4 | Pr(R₃>T)=0 iff L₃ ≤ T | strict; equality L₃ = T_b allowed | max R₃ = L₃ | M | 157 exact P4-boundary hits |
| 19 | C-0027 P5 | I_k = (T, L₃] ⊆ [ℓ_k, ∞) | open–closed | ℓ_k ≤ T | M | rederived |
| 20 | C-0027 | image ⊆ [α_k, α_{k+1}) | ≥ from y ≥ ℓ, x ≤ L₃; < from y < ℓ+m | L1 | M | rederived |
| 21 | C-0027 | disjoint half-open windows in closed W; Λ ≤ 2h inclusive | – | – | M | packing tested exactly, 97 vectors |
| 22 | C-0027 | ℓ_k > 0 strictly (τ ≥ 1) | ℓ_k > c ≥ 0 | needs T_b ≥ c+h | M | rederived |
| 23 | C-0029 ZB | {W* ≤ t−m′} ⊆ {W ≤ t} ⊆ {W* ≤ t+m′} | closed CDF | \|W−W*\| ≤ m′ | M | rederived |
| 24 | C-0029 ZB | Pr(W<t) by left limits | lower: limit of Φ(s−m′)−e; upper: Pr(W<t) ≤ Pr(W ≤ t) | both valid | M | rederived |
| 25 | C-0029 ZB | Stein equation at w = t irrelevant | W* has a density | – | M | read |
| 26 | C-0029/30 (0) | p = 1−2Pr(W>1/z), H = 2Pr(W>·) | only lower bounds on Pr(W ≤ t) used | ZB / BE closed CDF | M | rederived |
| 27 | C-0006, C-0030 | Pr(S>√2) = 1−Pr(S ≤ √2) ≤ Φ̄+δ | closed CDF | Tyurin sup_x\|Pr(S ≤ x)−Φ\| (statement not reopened) | M | analysis.md |
| 28 | C-0034 §0 | Pr(W>T) ≤ Pr(W*>T−m′) = Φ̄−D | strict, W* continuous | – | M | rederived |
| 29 | C-0034 L1 | applied at t_k ≥ 0 only | t₁ = (1−μ)/z > 0 | needs μ < 1; max per-cell κ₊ = 331/512 (logs/gplus_cert_A/B.out) | M | computed |
| 30 | C-0034 L1 | q(t) = Σ(a_i/2)Pr(\|Y_i−t\| < a_i) ≤ M(t) = E[W; W>t] | open interval (lsc) vs strict M (right-continuous) | lsc + right-continuity ⇒ ≤ everywhere | M | rederived; worker test min gap 0 attained |
| 31 | C-0034 L1 | atom term −tK(t−Y_i), K(±a) = 0 | open support | no boundary mass | M | rederived |
| 32 | C-0034 L3 | Pr(t−δ < W* ≤ t) ≥ δM(t) | W* continuous | – | M | read |
| 33 | C-0035 | z<½ → LP-0 (Q ≤ h²/4 ⇒ all four LP-0 terms); [½,8) → G+; z ≥ 8 → R(¼, 2.47) | closed/half-open partition | – | M | rederived |
| 34 | C-0036 (M) | window = Pr(W ≤ (c+h)/s) − Pr(W < (c−h)/s) | left limit at the lower end | step 24 | M | rederived |
| 35 | C-0036 | tails 1−Pr(W ≤ T/s); T ≥ L₃ → 0 | strict | – | M | rederived |
| 36 | C-0036 G_k | T < −L_k → 1; T ≥ L_k → 0; T = −L_k uses ZB | strict | valid | M | rederived |
| 37 | C-0036 (T),(B) | closed boxes / bands cover | closed | – | M | read |
| 38 | C-0005 | G1 ≤ Pr(\|R\|>σ) = 1−Pr(\|R/σ\| ≤ 1) ≤ ½ | closed Tomaszewski | KK Thm 1.2 closed (PDF p. 2) | M | PDF; 1096 exact checks, equality at (4,1,1) |
| 39 | C-0005 | G2 = 0 iff ‖r‖₁ ≤ √2+a | strict | – | M | 161 exact boundary hits |
| 40 | C-0020 | tails 1{s+m>c} ≤ 1{s>c₀−m₁}, 1{\|s−m\|>c} ≤ 1{s>c₀+m₀ or s<m₁−c₀} | strict, enlarged | cuts monotone in (x,μ) | M | src/lp_cert.py gbar |
| 41 | C-0020 | p-sets shrunk: s ≤ 1−m₁, [m₁−1, m₀+1] | closed | ⊆ true closed sets | M | same |
| 42 | C-0020 | Φ ≥ 0 at breakpoints (exact) and on the open pieces (closure min) | – | all jump points listed | M | lp_cert.py min_phi |
| 43 | C-0021/32 | T1 ψ: s ≤ ρ₁−m₀ and [m₀−ρ₁, m₁+ρ₁], ρ₁ ≥ √x₁; T2 χ: s ≤ ρ₂ | closed, enlarged | KK closed | M | lp_cert.py psi/chi |
| 44 | C-0031 | Env θ thresholds strict; Env2 four shifts ±m±m₂, closed neg. sets; Psi2 closed | – | – | M | lp2_core.py, lp2_peel2.py |
| 45 | C-0031 | Mesh.rng inside/meet with lo/hi closed flags | inside ⊆ set ⊆ meet | verified case by case | M | lp2_core.py |
| 46 | C-0031 | WIN: ½·inside[u,u+w] ≤ ½·meet(I⁺)+½·meet(I⁻), I⁺ = [max(a,0),b), I⁻ = (−b,−a]∩[0,∞) or [0,−a] | Lemma R′: closed far window vs half-open near window; at 0 the two halves give full mass; u = 0 far side undercounts (safe) | Lemma R′, rederived incl. ℓ = 2m | M | lp2_core.py win_row |
| 47 | C-0031 | HO: inside [v,∞) ≤ 2e^{−v²/2v_hi}; HT layer cake on (t_N, ∞) | Hoeffding inclusive; strict tail | – | M | rederived |

Keller–Klein Thm 3.1 / App. A.6 / Lemma 3.2 / Prop 4.2 and the ⟨·,·⟩ convention are **used by no in-scope claim**. I grepped all route memos; route_lp.md says explicitly "Thm 3.1 not used". The only Keller–Klein input is Thm 1.2, which is closed: steps 38 and 43.

## Exact attack (src/audQ_endpoints.py sha256 cc338398…, output logs/audQ_endpoints.out sha256 187d371c…, logs/runs.jsonl "all v2", 64 s)
- **S level.** 515,618 (R, h) pairs fall in some claimed S-region. In 79,103 of them an atom of |R| sits exactly at h, A, B or C. The values of h are atoms, r−2m, r−4m, r±m, Q/r, 2Q/r, rational roots of Q/h+h/2 = r, and μ/x cell edges, each also ±1/1024. **0 violations.** Minimum slack by region: R 0.0563, G+ 0.0923, G-self 0.988, G-BE 0.579, LP1-VF 0.125, LP1-T 0.125, LP2-uncond 0.115, LP2-T 0.147.
- **Unit vectors with Σw² = 2j²**, so t = 2j is an integer and every signed sum, h and E3 level can be hit exactly. There were 6,613 of them. Boundary equalities hit exactly: P1 47, P2 53, P3 97, P4 157, P5 62, P6 30, P7 5, C-0005 161. **0 violations.** Maximum strict Pr: P4/P5/C-0005 1/8 at (5,4,3); P3 0.0983; P6 0.0883; P7 0.0867. S at the true h held on 1,332 P3/P6 vectors (min slack 0.214). The packing intermediate held on 97 (min 0.0137). Tomaszewski held on 1,096 (min 0, equality).
- **Non-integer t.** 1,837 nearest-integer pairs straddle the P3, P6 and P7 boundaries. **0 violations**. Maximum Pr: P6 0.0953, P3 0.1010.
- One earlier logged run with argument "UB" matched no branch. Its record in runs.jsonl is empty and is not evidence.

## Proposed demotions
None.

## Fixes
None needed.

## Not checked
- Numeric rounding inside the certificates: gauss_cert/gplus_cert index helpers, the G3 box rounding, lp_cert sqrt_up beyond its assert, and re-verification of lp2_certs*.jsonl. Only the convention logic was read.
- The Tyurin statement was not reopened. The proof of Keller–Klein Thm 1.2 was not audited.
- The general (R-hand) formula region, memos/route_gauss3.md §5, and the region form of G_k.
- The P7 exact-boundary tests are few (5 equalities; the 151²·Q₃ = 4096²·a₄² equality cannot be hit with small integers).
- Forward note for Task 1: Prop 4.2 controls the inclusive event. Pr(X>√2) ≤ Pr(X ≥ √2), so an inclusive bound is the safe direction. Any LP or segment use of Thm 3.1 or A.6 would need a fresh audit of the ⟨·,·⟩ half-atoms.
