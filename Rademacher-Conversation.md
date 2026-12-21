# Rademacher sums and the strict √2 tail

**Conversation archive · 20–21 December 2026**

The discussion asks whether every finite unit-variance Rademacher sum satisfies

$$
\Pr\!\left(\sum_{i=1}^{n}a_i\varepsilon_i>\sqrt{2}\right)\le\frac18.
$$

**Status at the end of the conversation** — The unrestricted case remains unresolved here. [Jump to the remaining gap](#remaining-gap).

## Contents

1. [Literature review](#literature-review)
2. [Two integer weights and unit signs](#two-integer-weights-and-unit-signs)
3. [PDF request](#pdf-request)
4. [Three integer weights and unimodality](#three-integer-weights-and-unimodality)
5. [Peeling and two-value residuals](#peeling-and-two-value-residuals) · [Two-value theorem](#two-value-theorem) · [General sufficient conditions](#general-sufficient-conditions) · [Small coefficients](#small-coefficients)
6. [Archive request](#archive-request)

**Included documents and code** — [Literature report and search log](#literature-report) · [Two-weight proof and code](#two-weight-proof) · [Three-weight proof](#three-weight-proof) · [Three-weight verifier](#three-weight-verifier) · [Two-block verifier](#two-block-verifier)

*Archive note.* The user prompts and substantive replies are in conversation order. The first two replies are represented by the saved literature report and the mathematical text of the five-page PDF because their full original chat wording was unavailable. Later replies have been transcribed with Markdown math and internal links. Routine progress updates are omitted. The appendices preserve the earlier documents and code for offline use. Mathematical claims and verification results record the work as originally discussed.

---

## Literature review

**User**

> You are a LITERATURE REFEREE for one open question in probability. Your job is to find out whether this question, or any stronger / equivalent / overlapping result, already exists in the literature or in AI/formalization registries, and to report with exact provenance. You do NOT attempt to prove or disprove the question yourself.  
>
> **THE QUESTION**  
>
> For every n ≥ 1 and every real vector (a_1, ..., a_n) with Σ a_i² = 1, with ε_i independent uniform ±1 (Rademacher) signs:  
> Pr( Σ a_i ε_i > √2 ) ≤ 1/8.  
> The inequality in the event is STRICT (>). Zeros and repeated coefficients are allowed. Equivalent form: at least 3/4 of the hypercube {±1}^n lies in the closed slab |a·ε| ≤ √2.  
> Known facts: three equal weights (1/√3, 1/√3, 1/√3) give exactly 1/8, so the bound is sharp. Two equal weights give Pr(≥ √2) = 1/4, so the INCLUSIVE (≥) version is false. The question is attributed to Hollom and Portier (see below). It is a strict-tail cousin of Tomaszewski's conjecture Pr(|Σ a_i ε_i| ≤ 1) ≥ 1/2, proved by Keller and Klein (2020/2022).  
>
> **STANDING RULES**  
>
> 1. Evidence before claims. Never say a source says something unless you actually opened it and can give URL, page number, and theorem/equation/conjecture number. Memory of a paper is NOT a source. If you could not open a page, say "NOT OPENED" and move on.  
> 2. Record every source you actually read in a table: URL | title | authors | version/date | page | theorem or conjecture number | exact statement (quoted or faithfully paraphrased) | normalization and endpoint convention | relevance.  
> 3. Normalization and endpoint conventions are the main trap. For every result, write down explicitly: (a) is the sum normalized by Σa_i² = 1, by Σ|a_i|, or not at all; (b) is the tail event strict (>) or inclusive (≥); (c) one-sided or two-sided (|·|); (d) does it hold for all n or asymptotically; (e) any restrictions (e.g. all coefficients equal, bounded coefficients, n large). A result that looks identical but differs in one of these is NOT the same result. Say so explicitly.  
> 4. Absence in one search is not novelty. Search at least the alternative terminologies listed below before concluding something is not in the literature, and state exactly which searches you ran (engine, query string, date).  
> 5. Unusual hosts: a preprint that exists only on a personal site, a small repository, or an AI-generated-paper site is not confirmed until you find it on arxiv.org, a DOI, or a journal page. Report it as UNCONFIRMED otherwise. Do not treat AI-generated papers as prior results; note them but flag them.  
> 6. Read-only. Do not post, email, open issues, or contact anyone.  
> 7. Reply style: deliverable first, no recaps, no filler.  
>
> **MANDATORY RECHECKS (open each one; do not rely on memory)**  
>
> **A.** Hollom & Portier, "Tomaszewski's conjecture via ..." or similar — arXiv 2306.07811. Go to §6, Conjecture 6.2, around p.23 of the arXiv version. Also the journal version, Random Structures & Algorithms, doi:10.1002/rsa.70024, Conjecture 6.1 around p.21. Quote the exact statement of the conjecture in both versions, note any difference between the two (strict vs inclusive, constant, normalization), and note whether the journal version adds any remarks, partial results, or references. Also open the repo github.com/LawrenceHollom/rademacher-prod and report what it contains (code? data? verified ranges? any claim of a counterexample search?). If GitHub is blocked, say so.  
>
> **B.** Keller & Klein, "Proof of Tomaszewski's conjecture on randomly signed sums", arXiv 2006.16834 (and the Advances in Mathematics version if reachable). Report precisely: Theorem 1.2, Theorem 3.1, Proposition 4.2, and Appendix A.6. For each, give the exact statement including every numerical endpoint of every segment/interval they use (e.g. ranges of the largest coefficient a_1, thresholds like 1/2, 3/4, etc.). The purpose is to see which of their intermediate tail bounds (e.g. bounds of the form Pr(X ≥ t) ≤ c for specific t) transfer to the √2 / 1/8 question and which don't. Flag any lemma that gives a one-sided tail bound at a threshold near √2 or near 1.  
>
> **C.** "Barritz" — a claimed arXiv-style identifier 2612.03467, reportedly hosted at hexagonmath.org, zenodo.org/records/23287043, and aixiv.online. Determine whether this paper exists on arxiv.org under that or any ID, whether it has a DOI, who the author actually is, and what it claims. If it only exists on the unusual hosts, mark it UNCONFIRMED and summarize its claim without treating it as established. Do not cite it as prior work unless confirmed.  
>
> **D.** Pinelis, arXiv 1204.1761 (optimal / exact bounds on Rademacher tails, Student-type statistics). Report the main theorem(s), the exact tail bounds given, and whether any of them is a one-sided bound at threshold √2 under Σa_i² = 1.  
>
> **E.** Student-statistic / self-normalized tail claims: arXiv 2508.13226 versus arXiv 2509.02410, and any later revisions of either. These may claim optimal tails for the Student statistic or self-normalized sums that imply Rademacher tail bounds. Report what each claims, whether one supersedes or refutes the other, the latest version date, and whether any claimed bound specializes to Pr(Σ a_i ε_i > √2) ≤ 1/8.  
>
> **F.** Bentkus & Dzindzalieta, doi:10.3150/14-BEJ603 (Bernoulli, "A tight Gaussian bound for weighted sums of Rademacher random variables"). Report the main theorem, the exact constant, and the value of their bound at t = √2. Compare to 1/8. State whether their bound is strict or inclusive.  
>
> **ADDITIONAL TARGETED SEARCHES (run all; log each query)**  
>
> Run these on Google Scholar, arXiv search (full text and abstract), Semantic Scholar, MathOverflow, and MathSciNet/zbMATH if reachable:  
>
> - "Rademacher sums" tail √2 1/8
> - "weighted Bernoulli sums" tail bound
> - "randomly signed sums" tail
> - "Tomaszewski conjecture" variants / strengthening / one-sided / strict
> - "Hollom Portier" conjecture
> - "cube slab" / "hypercube slab" / "fraction of the cube in a slab"
> - "Chvátal conjecture" Rademacher (a related conjecture about Pr(|Σ| ≤ ...))
> - "Oleszkiewicz" Rademacher tail
> - "Hitczenko Kwapień" Rademacher
> - "Montgomery-Smith" Rademacher tail
> - "Dzindzalieta" Rademacher tail / "optimal Student tail" / "self-normalized sums" optimal bound
> - "Pinelis" Rademacher / Student / "exact tail"
> - "Bentkus" Rademacher "tail"
> - "Efron's inequality" / "Eaton's inequality" Rademacher sum
> - "Khinchin" / "Khintchine" inequality sharp tail
> - "tail jump" / "atom at threshold" Rademacher
> - "sum of signs" "three-quarters" / "3/4 of the hypercube"
> - "unimodal" "Rademacher" "lattice" tail
>
> Also check the forward citations (papers citing) of Hollom–Portier arXiv 2306.07811 and of Keller–Klein arXiv 2006.16834 since January 2023, and list any that mention a one-sided tail at √2, the constant 1/8, or a strict-tail version.  
>
> **AI REGISTRIES AND FORMALIZATION**  
>
> - Search for the question on: the Erdős Problems site (erdosproblems.com) and any "open problems solved by AI" registries or lists you can find; GitHub for repositories mentioning "Hollom" "Portier" "Rademacher" or "Tomaszewski"; Lean mathlib / Lean Zulip / Isabelle AFP for formalizations of Tomaszewski or Rademacher tail bounds; the Formal Conjectures repository (github.com/google-deepmind/formal-conjectures) for any statement of this conjecture or Tomaszewski.
> - Report any claimed AI-generated proof or disproof with its host and whether it has independent verification.
>
> **DELIVERABLE (write it as a single Markdown document)**  
>
> 1. VERDICT (≤ 5 lines): Is the question (a) already proved, (b) already disproved, (c) open with known partial results, or (d) open with nothing closer than Keller–Klein? Give the single strongest known result that bears on it, with its exact statement and provenance.  
> 2. SOURCE TABLE: one row per source actually opened, with the columns in Rule 2. Mark NOT OPENED rows separately.  
> 3. CONVENTION COMPARISON: a table of every tail bound found, with columns: source | theorem | event (strict/inclusive, one/two-sided) | normalization | threshold t | bound | holds for all n? | restrictions | value at t = √2 under Σa² = 1 | implies target? (yes / no / partially, with reason).  
> 4. CLOSEST RESULTS: for the 3–5 closest results, explain in a few sentences exactly what gap separates them from the target (e.g. "gives ≤ 0.146 at √2, target needs 0.125"; "inclusive version, which is false at n=2"; "only for n ≥ 20").  
> 5. UNCONFIRMED / SUSPECT ITEMS: anything on unusual hosts, AI-generated, or unverifiable, with what you tried.  
> 6. SEARCH LOG: every query string, engine, date, and the number of relevant hits.  
> 7. BLOCKED: every URL you could not open and the error.  
> 8. RECOMMENDED NEXT STEPS for the research team (≤ 10 lines): which known lemmas to import, which references to read in full, and any sign that someone is actively working on this.  
>
> Date of this review: fill in today's date. Previous review was 19 Dec 2026; prioritize anything that appeared after that.  

**Assistant**

*From the saved referee report.*

**(c) Apparently open, with partial results.** I found neither a verified proof nor a counterexample, including in the priority window. Coverage of native indexes was incomplete.  
**Strongest unrestricted strict upper bound located at this point** — Keller & Klein, [Theorem 1.2 and (1)–(2), p. 2](https://arxiv.org/pdf/2006.16834#page=2). For every finite unit-variance Rademacher sum, $P(|X|\le1)\ge1/2$, hence $P(X>t)\le1/4$ for every $t\ge1$. They establish sharpness on $[1,\sqrt2)$, which excludes √2.  
The exact $1/8$ is [Hollom & Portier, journal Conjecture 6.1, p. 21](https://onlinelibrary.wiley.com/doi/pdf/10.1002/rsa.70024#page=21). Published normal approximation bounds suffice in restricted regimes. The directly targeted Barritz claims are AI-assisted, partial and independently unverified.

[Read the complete report, source tables, search log and limitations](#literature-report).

---

## Two integer weights and unit signs

**User**

> Prove or disprove the following, with full rigor.  
>
> For integers K₁ ≥ K₂ ≥ 1 and k ≥ 0, let a = (K₁, K₂, 1, 1, …, 1) with k ones, normalized to unit ℓ² norm: N² = K₁² + K₂² + k. Let ε_i be independent uniform ±1 signs and X = (K₁ε₁ + K₂ε₂ + Σ_{j=1}^k ε_j') / N.  
>
> Claim: Pr(X > √2) ≤ 1/8 for all K₁, K₂, k. (Strict inequality in the event.)  
>
> Known: equality holds for K₁ = K₂ = a and every odd k ≤ 2a. The value for (118, 116, k = 376) is 0.11986. The tail is an explicit sum of binomial coefficients: conditioning on the two large signs, X > √2 iff the sum of the k unit signs exceeds √2·N − (±K₁ ± K₂), so the probability is (1/4)·Σ over the four sign choices of Pr(Bin-walk > threshold), each a partial binomial sum.  
>
> Approach suggestions (use any): write the four thresholds explicitly and show the four partial binomial sums total ≤ 1/2; use unimodality / log-concavity of binomial coefficients; for large k use the Berry–Esseen-type bound for symmetric binomials (Mattner–Schulz, arXiv 1404.7657, Kolmogorov error < 1/√(2πk)) with the crossover certified; for small k enumerate exactly. Keep every inequality exact — the claim is tight on an infinite family, so any approximation must be shown to have slack at the specific vectors where it's applied.  
>
> Output: either a complete proof with every step justified, or an explicit (K₁, K₂, k) with the exact rational probability > 1/8 and the arithmetic to verify it, or a precise statement of the sub-case you could not close and why.  

**Assistant**

*From the saved proof.*

The claim is true. Equality holds exactly when $k$ is odd and $(K_1-K_2)^2+2k\le 2(K_1+K_2)$.

[Read the full proof and the 39,800-comparison verifier](#two-weight-proof).

---

## PDF request

**User**

> give this to me as a file  

**Assistant**

[Rademacher-Strict-Tail-Proof.pdf](#two-weight-proof)

Includes the complete proof, equality characterization, and executable Python verifier. All 39,800 exact comparisons passed.

---

## Three integer weights and unimodality

**User**

> Background: the following is proved (do not re-prove it). For integers K₁ ≥ K₂ ≥ 1, k ≥ 0, with S = Σ_{j=1}^k ε'_j a symmetric ±1 walk, N² = K₁² + K₂² + k, and X = (K₁ε₁ + K₂ε₂ + S)/N: Pr(X > √2) ≤ 1/8, with equality iff k is odd and (K₁−K₂)² + 2k ≤ 2(K₁+K₂). The proof conditions on the two large signs to get four thresholds t₁ ≤ t₂ ≤ t₃ ≤ t₄ for S, writes the symmetric binomial as a mixture of uniform laws U_m on {−m, −m+2, …, m} with weights w_m = (m+1)(p_m − p_{m+2}), uses E R² = 3k+1 where R = m+1, and shows Σ_i Pr(U_m > t_i) is bounded by a function of R whose expectation is < 1/2.  
>
> Task 1. Extend to three integer weights. For K₁ ≥ K₂ ≥ K₃ ≥ 1 and k ≥ 0, N² = K₁² + K₂² + K₃² + k, X = (K₁ε₁ + K₂ε₂ + K₃ε₃ + S)/N, prove or disprove Pr(X > √2) ≤ 1/8. Conditioning on three signs gives eight thresholds; the goal is Σ_{i=1}^8 Pr(S > t_i) ≤ 1 (strict unless at an equality case). Use the same mixture-of-uniforms device: for each R the quantity Σ_i (1 − ℓ(t_i)/R)₊ is piecewise linear in 1/R, so an inequality of the form Σ_i Pr(U_m > t_i) ≤ c₀ + c₂R²/(3k+1) with c₀ + c₂ = 1 suffices. Find the threshold inequalities (analogues of t₂ ≥ k/d etc.) in terms of d = t₁ and the three weights, and handle small k by an exact finite check in integer arithmetic, as before. Characterize equality. Known equality cases to reproduce: (1,1,1) with k = 0 gives exactly 1/8; find all others. Be explicit about which thresholds can be negative (when K₁ > K₂ + K₃ + something) and how strictness at √2 is kept.  
>
> Task 2. The general version. Let R be any symmetric random variable with E R² = σ² that is a mixture of uniform laws on centered sets (equivalently, symmetric and unimodal in the appropriate lattice or continuous sense). Given thresholds 0 < t₁ ≤ t₂ ≤ t₃ ≤ t₄ satisfying the constraints that arise from Reduction E (write them out: with a ≥ b the two largest coefficients, h = √2 − a − b, d = a − b, the thresholds are h, √2 − d, √2 + d, 2√2 − h after scaling, and σ² = 1 − a² − b²), determine whether Pr(R ≤ h) ≥ Pr(|R| > √2 − d) + Pr(|R| > √2 + d) + Pr(|R| > 2√2 − h) follows from unimodality plus the second moment alone. If yes, prove it; this would prove the full conjecture for every coefficient vector whose residual sum is unimodal. If no, give an explicit unimodal symmetric law with the right second moment that violates it, and identify what additional structure of a Rademacher sum (e.g. a bound on the largest residual step m relative to h, or a third/fourth moment, or log-concavity of the lattice distribution) would restore it.  
>
> Task 3. Determine whether every Rademacher sum Σ a_i ε_i with a₁ ≥ a₂ ≥ … is unimodal on its support in a sense strong enough for Task 2, or give the smallest counterexample. (Note: Rademacher sums with unequal weights can have gaps and non-monotone mass; be precise about which notion of unimodality you use and whether the mixture representation survives.)  
>
> Output for each task: a complete proof, or an explicit counterexample with exact arithmetic, or a precise statement of the sub-case you could not close. Every approximation must be shown to have slack at any equality case where it is applied.  

**Assistant**

**Task 1 is proved, including a complete characterization of equality. Task 2 is false as stated, but a stronger result holds for genuine Rademacher residuals unimodal on a common lattice. Task 3 is false, with minimal counterexamples involving two or three signs depending on the definition.**

#### Complete proofs and verification code

- [Rademacher_Three_Weights_and_Unimodality.md](#three-weight-proof) — Complete mathematical proofs, threshold inequalities, analytic estimates, equality characterization, and counterexamples.
- [verify_rademacher.py](#three-weight-verifier) — Standalone exact-arithmetic verifier using only the Python standard library.

All five verification routines passed, including an independent rerun.

---

### Task 1. Three integer weights

#### Theorem

For every $K_1\ge K_2\ge K_3\ge1$ and $k\ge0$,

$$
\boxed{\Pr(X>\sqrt2)\le\frac18.}
$$

Moreover, let

$$
s=\sqrt{2(K_1^2+K_2^2+K_3^2+k)}-K_1-K_2.
$$

**Equality holds if and only if**

$$
\boxed{
s<\operatorname{dist}\bigl(K_3,\{-k,-k+2,\ldots,k\}\bigr).
}
$$

Equivalently, exactly one of the following two conditions holds.

##### Equality family I

$$
K_3>k
$$

and

$$
K_1+K_2+K_3-k>\sqrt2N.
$$

##### Equality family II

$$
K_3\le k,\qquad K_3+k\text{ odd},
$$

and

$$
\boxed{
(K_1-K_2)^2+2K_3^2+2k
\le2(K_1+K_2).
}
$$

These include $(1,1,1,0)$, every $(a,a,a,0)$, and, for example, $(4,4,1,2)$.

#### Key reduction

Write

$$
a=K_1,\quad b=K_2,\quad c=K_3,\quad
H=\sqrt2N,\quad e=a-b,\quad V=k+c^2.
$$

Set $s=H-a-b$ and $d=s-c$.

The eight ordered thresholds are

$$
\begin{aligned}
t_1&=s-c,\\
t_2&=s+c,\\
t_3&=H-e-c,\\
t_4&=H-|e-c|,\\
t_5&=H+|e-c|,\\
t_6&=H+e+c,\\
t_7&=H+a+b-c,\\
t_8&=H+a+b+c.
\end{aligned}
$$

Only $t_1$ can be negative. Its precise negativity condition is

$$
(a-b)^2+c^2+2k<2c(a+b).
$$

The threshold identities replacing the two-weight inequalities are

$$
\begin{aligned}
H-e&=\frac Vs+\frac{(e-s)^2}{2s},\\
H+e&=\frac Vs+\frac{(e+s)^2}{2s},\\
H+a+b&=\frac{e^2+2V}{s}.
\end{aligned}
$$

In particular,

$$
t_3\ge\max\left(s+c,\frac{k+c^2}{s}-c\right).
$$

Writing $Q(t)=\Pr(S>t)$, symmetry gives the crucial exact identity

$$
\boxed{
Q(s-c)+Q(s+c)
=1-\Pr(c-s\le S\le c+s).
}
$$

This explains the distance formulation of the equality condition, including both closed endpoints.

#### How the proof closes

The complete proof in the document divides the remaining cases as follows.

| Regime | Method | Result |
|---|---|---|
| $s<1$ or $s+c\ge k$ | Exact support and symmetry | All equality cases resolved |
| $1\le k\le440$ in the remaining regime | Exhaustive integer binomial comparisons | Strict inequality |
| $k\ge441,\ d\ge0$ | Eight-threshold uniform-mixture majorant | Strict inequality |
| $k\ge441,\ d<0$ | Binomial log-concavity followed by a seven-threshold mixture majorant | Strict inequality |

The finite reduction covers unbounded integer weights. It requires exactly **14,100,680 comparisons**, all of which passed.

##### An important obstruction to the proposed method

The direct affine majorant in $R^2$ suggested in the question does not always exist when $t_1<0$.

For example, take

$$
(a,b,c,k)=(8,8,8,20).
$$

Here $H=\sqrt{424}$. The sum of the eight conditional tail probabilities is

$$
1\quad\text{for }U_0
$$

and

$$
\frac{12+3\cdot4}{21}=\frac87
\quad\text{for }U_{20}.
$$

Both components have positive mixture weight. Their squared radii are $1$ and $441$, while

$$
\mathbb ER^2=61.
$$

Consequently, every affine majorant of those conditional sums has value strictly greater than $1$ at the required mean.

The proof overcomes this obstruction by first using the decreasing binomial probability ratios

$$
\frac{p_{z+2}}{p_z}=\frac{k-z}{k+z+2}
$$

to translate a conditional right-tail distribution to a centered one. The uniform-mixture method then applies.

---

### Task 2. General unimodal residuals

#### A correction to the reduction

Let $q_i=\Pr(R>t_i)$. The desired conjecture requires

$$
q_1+q_2+q_3+q_4\le\frac12.
$$

By symmetry, the equivalent inequality is

$$
\boxed{
\Pr(|R|\le h)
\ge\sum_{i=2}^4\Pr(|R|>t_i).
}
$$

The question uses $\Pr(R\le h)$ on the left, which equals $1-q_1$. The required left side equals $1-2q_1$.

This distinction matters. In fact, even the weaker displayed inequality fails under unrestricted lattice unimodality.

#### Explicit counterexample

Take

$$
a=b=\frac1{\sqrt{2627}}
$$

and let $R$ be uniform on

$$
\frac1{\sqrt{2627}}\{-75,-45,-15,15,45,75\}.
$$

This is a single centered lattice uniform distribution. It is symmetric, unimodal and log-concave on its grid.

Its second moment is exactly

$$
\mathbb ER^2
=\frac{75^2+45^2+15^2}{3\cdot2627}
=\frac{2625}{2627}
=1-a^2-b^2.
$$

After multiplication by $\sqrt{2627}$, the four thresholds are

$$
\sqrt{5254}-2,\quad
\sqrt{5254},\quad
\sqrt{5254},\quad
\sqrt{5254}+2.
$$

Since

$$
72^2<5254<73^2,
$$

all four thresholds lie strictly between $45$ and $75$.

Therefore,

$$
\Pr(R\le h)=\frac56,
$$

whereas

$$
\sum_{i=2}^4\Pr(|R|>t_i)
=3\cdot\frac13=1.
$$

The claimed inequality would require

$$
\boxed{\frac56\ge1,}
$$

which is false.

#### Stronger positive result

The accompanying proof establishes the following additional theorem.

**If the residual is an actual Rademacher sum whose distribution is unimodal on a single common lattice, and $a,b$ are the two largest coefficients, then**

$$
\boxed{
\Pr(a\varepsilon_1+b\varepsilon_2+R>\sqrt2)
\le\frac18.
}
$$

The corrected reduction also holds for continuous centered uniform mixtures.

The additional Rademacher structure used in the lattice proof is particularly useful. After scaling the lattice spacing to two, the residual weights $w_i$ are integers. Writing

$$
K=\sum_iw_i^2,\qquad M=\max_iw_i,
$$

one obtains simultaneously

$$
\begin{aligned}
R&\equiv K\pmod2,\\
|R|&\le K,\\
b_{\mathrm{scaled}}&\ge M.
\end{aligned}
$$

These restrictions permit the remaining small-variance cases to be certified exactly.

---

### Task 3. Minimal counterexamples to unimodality

There are two different minimal counterexamples.

| Definition of unimodality | Smallest number of signs | Counterexample |
|---|---:|---|
| Mixture of centered uniforms on one fixed lattice | 2 | $(3,1)$ |
| Unimodal masses on the ordered support, ignoring gaps | 3 | $(3,1,1)$ |

#### Fixed-lattice failure

The weights $(3,1)$ give support

$$
-4,-2,2,4
$$

with equal probabilities $1/4$.

The successive gaps are $2,4,2$. Hence the support cannot be a contiguous interval of any equally spaced lattice.

A single sign is itself a centered uniform pair, proving minimality.

#### Failure even on the ordered support

The weights $(3,1,1)$ give the following distribution.

| Value | $-5$ | $-3$ | $-1$ | $1$ | $3$ | $5$ |
|---|---:|---:|---:|---:|---:|---:|
| Probability multiplied by 8 | 1 | 2 | 1 | 1 | 2 | 1 |

In particular,

$$
\Pr(S=3)=\frac14>\frac18=\Pr(S=1).
$$

Thus the masses increase away from the origin.

For two unequal nonzero weights all four support masses are equal. Equal weights give multiplicities $1,2,1$. This proves minimality.

---

#### Verification record

| Exact verification routine | Cases | Result |
|---|---:|---|
| Analytic constant inequalities | 21 | Passed |
| Three-integer-weight finite reduction | 14,100,680 | Passed |
| Unimodal lattice envelope certificates | 39,800 | Passed |
| Residual weights consisting of ones and twos | 2,676,500 | Passed |
| Weaker inequality with a mesh restriction | 16,400 | Passed |

**No floating-point approximations or probabilistic simulations are used.**

The finite portions are computer-assisted proofs with reproducible Python certificates. They have not been formalized in Lean. The unrestricted Rademacher conjecture remains outside the scope of these results because of the unimodality obstruction in Task 3.

---

## Peeling and two-value residuals

**User**

> Background, proved (do not re-prove): for a Rademacher sum a₁ε₁ + a₂ε₂ + R with a₁ ≥ a₂ ≥ every |coefficient| of R, σ² = Var R, h = √2 − a₁ − a₂, d = a₁ − a₂, the target Pr(sum > √2) ≤ 1/8 is equivalent to  
>    Pr(|R| ≤ h) ≥ Pr(|R| > √2−d) + Pr(|R| > √2+d) + Pr(|R| > 2√2−h).   (9)  
> (9) is proved when R is unimodal on a single centered lattice of spacing 2δ ≤ 2a₂, via the mixture-of-uniforms representation and E W² = 3σ²/δ² + 1. It FAILS for general symmetric unimodal laws without the spacing condition. Rademacher residuals with unequal weights are generally NOT lattice-unimodal: (3,1) has gaps, (3,1,1) has mass at 3 exceeding mass at 1.  
>
> Task. Prove (9) for every finite Rademacher residual R = Σ_{i≥3} a_i ε_i with a₂ ≥ a₃ ≥ … , or find an exact counterexample. Suggested route — peel-off induction: write R = a₃ε₃ + R', so the law of R is the average of two translates of R' by ±a₃. The four-tail sum for R is the average over the two translates of the corresponding eight-threshold sums for R'. Iterate until the remaining sum is lattice-unimodal (equal weights, or empty). Determine (i) the exact condition on the 2^r translated threshold sets under which the uniform-mixture bound still closes, (ii) whether the stochastic-domination trick used for negative thresholds in the three-weight case extends, and (iii) where the induction can fail — give the smallest residual (fewest distinct weights) for which it does, with exact arithmetic. Test case to handle first: R with weights (3,1,1) and a₁ = a₂ = 3 before normalization, then (3,1,1,1,…,1), then (3,2,1^k), then (5,3,1^k).  
>
> Second task. Independently of the induction: is (9) true for every residual whose weights take at most two distinct values (m copies of A, k copies of 1, A ≥ 2 integer)? These laws are not lattice-unimodal in general but have an explicit two-parameter structure. Prove it or find a counterexample.  
>
> Rules as before: exact arithmetic for every finite check, every approximation must have proven slack at equality cases, and output either a proof, an exact counterexample, or a precise statement of the sub-case you could not close.  

**Assistant**

### Results

| Question | Status |
|---|---|
| Arbitrary finite Rademacher residual | **Partially solved.** I have not closed the unrestricted case. |
| Exact condition for the translated uniform-mixture argument | **Solved.** A necessary and sufficient two-point inequality. |
| Extension of stochastic domination | **Solved conditionally.** There is an exact tail-ratio criterion, and it fails for some Rademacher sums. |
| Smallest obstruction to the proposed induction | **Two distinct residual weights suffice.** |
| $(3,1^k)$, $(3,2,1^k)$, $(5,3,1^k)$ | **Proved for every $k$** and arbitrary admissible real leading weights. |
| $m$ copies of integer $A\ge2$, $k$ copies of $1$ | **Proved for every $m,k,A$** by an analytic and exact computer-assisted argument. |

I also obtained sufficient conditions for the unrestricted problem that do not require lattice unimodality.

The exact verifier for the two-value theorem completed successfully before the execution environment disconnected. I could not save the new proof and verifier as downloadable files after the disconnection. I include the mathematical argument and reproducible certificate below.

---

### 1. Notation and threshold geometry

Work in arbitrary common units. Write $a\ge b$ for the two largest weights and $V=\operatorname{Var}(R)$.

Put

$$
H=\sqrt{2(a^2+b^2+V)},\qquad
h=H-a-b,\qquad d=a-b.
$$

The four thresholds are

$$
t_1=h,\quad t_2=H-d,\quad t_3=H+d,\quad t_4=2H-h.
$$

I use the supplied equivalence (9) throughout.

If $h=0$, the residual vanishes and the strict tail is zero. Otherwise, from

$$
2hH=h^2+d^2+2V
$$

we obtain the following identities.

$$
\boxed{
\begin{aligned}
t_2&=h+2b=\frac Vh+\frac{(d-h)^2}{2h},\\
t_3&=h+2a=\frac Vh+\frac{(d+h)^2}{2h},\\
t_4&=t_3+2b=t_2+2a=\frac{2V+d^2}{h}.
\end{aligned}}
\tag{10}
$$

In particular,

$$
t_2\ge \max\left(h+2b,\frac Vh\right).
$$

All the arguments below preserve strict inequalities in the tail events.

---

### 2. The requested test cases

A useful elementary observation resolves most of these cases immediately.

Let $G$ denote the sum of the absolute residual weights. If

$$
\boxed{G(G-2b)\le V,}
\tag{11}
$$

then $t_2\ge G$.

Indeed, either $h+2b\ge G$, or $h<G-2b$ and consequently $V/h\ge G$.

Thus all three tails on the right side of (9) vanish.

#### 2.1. The specific example $(3,3;3,1,1)$

Here

$$
H=\sqrt{58},\qquad h=\sqrt{58}-6.
$$

Since $7<\sqrt{58}<8$,

$$
1<h<2.
$$

The residual distribution is

| $R$ | $-5$ | $-3$ | $-1$ | $1$ | $3$ | $5$ |
|---|---:|---:|---:|---:|---:|---:|
| $8\Pr(R=r)$ | 1 | 2 | 1 | 1 | 2 | 1 |

Therefore

$$
\Pr(|R|\le h)=\frac14.
$$

The remaining three thresholds exceed $5$, so their tail probabilities are zero.

The original strict probability is exactly

$$
\boxed{\Pr(X>\sqrt2)=\frac3{32}.}
$$

#### 2.2. All three infinite families

Condition (11), evaluated at the smallest admissible $b$, settles the following ranges.

| Residual | $G$ | $V$ | Range settled |
|---|---:|---:|---|
| $(3,1^k)$ | $3+k$ | $9+k$ | $0\le k\le4$ |
| $(3,2,1^k)$ | $5+k$ | $13+k$ | $k=0$ |
| $(5,3,1^k)$ | $8+k$ | $34+k$ | $0\le k\le5$ |

For $(3,1^5)$, the mass at zero is $10/64$. Each of the three other one-sided tails is at most $1/64$, because $t_2\ge6$. Hence

$$
\Pr(|R|\le h)\ge\frac{10}{64}>
\frac6{64}.
$$

For the remaining ranges, consider the coefficient sequence of

$$
\prod_i(1+x^{w_i}).
$$

These coefficients count assignments by their total negative weight.

| Residual | Coefficient sequence |
|---|---|
| $(3,1^6)$ | $1,6,15,21,21,21,21,15,6,1$ |
| $(3,2,1)$ | $1,1,1,2,1,1,1$ |
| $(5,3,1^6)$ | $1,6,15,21,21,22,27,30,27,22,21,21,15,6,1$ |

Every displayed sequence is symmetric and unimodal.

Multiplication by $1+x$ preserves this property. Indeed, if $P_i$ are the previous coefficients, the consecutive differences of the new sequence are

$$
(P_i+P_{i-1})-(P_{i-1}+P_{i-2})
=P_i-P_{i-2}.
$$

Symmetry and unimodality give the required signs of these differences.

The supplied lattice theorem applies with $\delta=1$.

**Consequently, all three requested infinite families satisfy (9) for every $k\ge0$, including arbitrary real leading weights satisfying the ordering assumption.**

---

### 3. The exact peeling criterion

Peel $r$ signs of weights $c_1,\ldots,c_r$, leaving a terminal sum $T$.

For each $\omega\in\{-1,1\}^r$, define

$$
u_\omega=\sum_{j=1}^r c_j\omega_j.
$$

The translated thresholds form the multiset

$$
\mathcal T=\{t_i-u_\omega:
1\le i\le4,\ \omega\in\{-1,1\}^r\}.
$$

Suppose $T$ is unimodal on the lattice

$$
\delta(p+2\mathbb Z),\qquad p\in\{0,1\}.
$$

Write $W=l+1$ for the number of points in a uniform component with support

$$
\delta\{-l,-l+2,\ldots,l\}.
$$

Then

$$
C=\mathbb EW^2=3\operatorname{Var}(T)/\delta^2+1.
$$

For any real $z$, including negative $z$, put

$$
\ell_p(z)=1+p+2\left\lfloor\frac{z-p}{2}\right\rfloor.
$$

Define

$$
F(W)=
\sum_{i,\omega}
\min\left(2,\max\left(0,
1-\frac{\ell_p((t_i-u_\omega)/\delta)}W
\right)\right).
$$

The clipping at $2$ is essential for negative thresholds.

Counting lattice points shows that every summand is exactly twice the corresponding conditional strict-tail probability.

Thus the desired inequality is

$$
\mathbb EF(W)\le 2^r.
$$

#### Theorem 1. Necessary and sufficient moment condition

Fix the finite set $\mathcal W$ of allowed radii. A proof using only the distribution's normalization, its allowed radii and $\mathbb EW^2=C$ exists if and only if the following two conditions hold.

1. If $W^2=C$ for some allowed $W$, then $F(W)\le2^r$.
2. For every $u,v\in\mathcal W$ with $u^2<C<v^2$,

$$
\boxed{
(v^2-C)F(u)+(C-u^2)F(v)
\le 2^r(v^2-u^2).
}
\tag{12}
$$

##### Proof

Necessity follows by testing a point mass or the two-point distribution

$$
\Pr(W=u)=\frac{v^2-C}{v^2-u^2},
\qquad
\Pr(W=v)=\frac{C-u^2}{v^2-u^2}.
$$

For sufficiency, seek a common affine majorant

$$
F(W)\le2^r+\lambda(W^2-C).
$$

Every $W^2>C$ imposes a lower bound on $\lambda$. Every $W^2<C$ imposes an upper bound.

Condition (12) is precisely the assertion that every lower bound is at most every upper bound.

The first condition handles zero denominators. Hence a common $\lambda$ exists, and taking expectations proves the claim. $\square$

This supplies an exact answer to part (i).

---

### 4. Where the induction fails

#### 4.1. Bounding the two branches separately already fails

Take

$$
(a,b;R)=(3,3;3,1).
$$

Here

$$
H=\sqrt{56}\in(7,8).
$$

After peeling the residual $3$, the positive branch has first threshold

$$
H-9<-1.
$$

Its four conditional tails sum to $1$. In the negative branch they sum to zero.

The average is exactly $1/2$.

Thus requiring both children separately to satisfy the original four-tail bound is invalid.

#### 4.2. Even the combined quadratic majorant can fail

Consider

$$
\boxed{(a,b;R)=(11,11;11,5,5,5,5).}
$$

The initial residual has unequal gaps in its support, so a peel is necessary to reach a common-lattice uniform mixture.

We have

$$
H=\sqrt{926}\in(30,31).
$$

Peeling the $11$ leaves $5S_4$, with translated thresholds

$$
H-33,\quad
H-11\ \text{three times},\quad
H+11\ \text{three times},\quad
H+33.
$$

The eight-tail sums on the uniform components are exactly

| $W$ | $W^2$ | Eight-tail sum $F(W)/2$ |
|---:|---:|---:|
| 1 | 1 | $1$ |
| 3 | 9 | $2/3$ |
| 5 | 25 | $6/5$ |

The required moment is

$$
\mathbb EW^2=3\cdot4+1=13.
$$

But a half-half mixture of $W=1$ and $W=5$ has that same second moment and gives

$$
\frac12\left(1+\frac65\right)
=\frac{11}{10}>1.
$$

Hence the exact moment criterion fails.

The actual walk has eight-tail sum

$$
\frac{11+3}{16}=\frac78,
$$

and therefore original probability

$$
\boxed{\frac7{64}<\frac18.}
$$

This is a failure of the induction certificate, not a counterexample to the conjecture.

Two distinct residual weights are minimal for this obstruction when peeling stops at the first unimodal law. A single distinct residual weight is already covered by the supplied theorem.

Among terminal equal-weight walks, four remaining signs are minimal for a discrepancy of this kind. With at most three signs there are at most two possible radii, whose distribution is fixed by its second moment.

#### 4.3. An obstruction with integer ratio and unit signs

Another example is

$$
(a,b;R)=(4,4;4,1^9).
$$

The residual masses satisfy

$$
\Pr(R=1)=\frac{120}{1024}
<
\frac{135}{1024}=\Pr(R=3).
$$

Thus it is genuinely nonunimodal.

Here $H=\sqrt{114}\in(10,11)$. Peeling the $4$ leaves $S_9$.

At $W=2,10$, the eight-tail sums are respectively $1,6/5$. The mixture having probabilities $3/4,1/4$ has the correct second moment

$$
\frac34\cdot4+\frac14\cdot100=28=3\cdot9+1
$$

but would give

$$
\frac34+\frac14\cdot\frac65
=\frac{21}{20}>1.
$$

The actual strict probability is

$$
\frac{382+3\cdot10}{8\cdot512}
=\boxed{\frac{103}{1024}}.
$$

---

### 5. Does stochastic domination extend?

There is an exact answer.

For a symmetric law $T$ on a parity grid, define

$$
B_j=\Pr(T\ge p+2j),\qquad j\ge0.
$$

The conditional overshoot

$$
T-(p+2j)\mid T\ge p+2j
$$

is stochastically dominated by

$$
T-p\mid T\ge p
$$

for every applicable $j$ if and only if

$$
\boxed{B_{j+l}B_0\le B_jB_l
\qquad\text{for every }j,l\ge0.}
\tag{13}
$$

This follows by writing out the conditional upper-tail probabilities.

A sufficient condition is log-concavity of the masses on the common grid, without gaps.

Indeed the ratios

$$
\frac{\Pr(T=p+2j+2i)}{\Pr(T=p+2i)}
$$

are then nonincreasing in $i$. The same remains true after conditioning and normalization, which proves stochastic domination.

##### Exact failure at a translated threshold

Take

$$
(a,b;R)=(7,7;3,3,3,1).
$$

Peel one $3$. The remaining sum $T$ has weights $(3,3,1)$.

Its masses are $2/8$ at each of $\pm1$, and $1/8$ at each of $\pm5,\pm7$.

Put

$$
H=\sqrt{252},\qquad h=H-14,\qquad
x=3-h,\qquad v=2h.
$$

Then

$$
1<x<2,\qquad 4<x+v<5,\qquad 1<v-1<3.
$$

Writing $Q_T(t)=\Pr(T>t)$, the proposed translated comparison gives

$$
\frac{Q_T(x+v)}{\Pr(T\ge x)}
=1
>
\frac12
=\frac{Q_T(v-1)}{\Pr(T\ge1)}.
$$

The actual eight-tail sum is nevertheless

$$
\frac68+\frac28=1.
$$

So (9) holds with equality.

**The stochastic-domination trick extends to terminal binomial walks and more generally to laws satisfying (13). It does not extend to arbitrary intermediate Rademacher residuals.**

---

<a id="two-value-theorem"></a>

### 6. The second task — complete two-value theorem

#### Theorem 2

Let

$$
R=A S_m+S_k,
$$

where the two standard sign walks are independent, $A\ge2$ is an integer, and $m,k\ge0$.

For arbitrary real leading weights $a\ge b\ge A$ when $m>0$,

$$
\boxed{
\Pr(|R|\le h)\ge
\sum_{i=2}^4\Pr(|R|>t_i).
}
$$

If one block is absent, the given common-lattice result suffices.

The proof separates $h<A$ from $h\ge A$. This separation is important because the largest residual step can jump across the central interval in the first regime.

#### 6.1. A useful uniform-mixture estimate

Suppose $W>0$,

$$
\mathbb EW^2\le3L^2
$$

and $0\le e_1\le\cdots\le e_l$. Write $P_j=\sum_{i\le j}e_i$.

A sufficient condition for

$$
\mathbb E\sum_{i=1}^l(1-e_i/W)_+\le1
$$

is the existence of $0<u\le1$ such that

$$
\boxed{
\frac{P_j}{L}\ge
\frac23\frac{(j-1+u)^{3/2}}{\sqrt u}
\quad(1\le j\le l).
}
\tag{14}
$$

Indeed the sum inside the expectation equals

$$
\max_{0\le j\le l}(j-P_j/W).
$$

Multiplying the desired pointwise inequality by $W$ and maximizing

$$
(j-1+u)W-\frac{uW^3}{3L^2}
$$

gives exactly (14). The resulting majorant is

$$
1-u+\frac{uW^2}{3L^2}.
$$

For later use, suppose

$$
P_j\ge a_js+b_jK/s-\lambda j,\quad
\sqrt K\ge N,\quad K/L^2\ge\rho.
$$

Set $D=s/L$ and $u=\min(1,\beta D^2)$.

For $j\ge2$, sufficient conditions for (14) are

$$
\begin{aligned}
\left(1-\frac{\lambda j}{2N\sqrt{a_jb_j}}\right)\rho&\ge\eta,\\
9\eta^2\beta b_j^2&\ge4(j-1)^3,\\
9\eta^2a_jb_j&\ge j^3.
\end{aligned}
\tag{15}
$$

The first follows into the desired comparison by arithmetic–geometric mean. For $u=1$, apply arithmetic–geometric mean again.

For $u=\beta D^2\le1$, the remaining inequality is

$$
\eta\left(\frac{a_ju}{\sqrt\beta}
+b_j\sqrt\beta\right)
\ge\frac23(j-1+u)^{3/2}.
$$

Its left side is affine and its right side convex in $u$. The last two conditions of (15) establish the endpoints.

---

#### 6.2. The range $h\ge A$ and large variance

Scale by $A$, writing

$$
K=m+\frac{k}{A^2},\qquad s=\frac hA\ge1.
$$

Suppose first that $K\ge400$.

##### A shifted-uniform representation

Condition $S_k/A$ on its residue class modulo $2$.

Within each class the masses decrease with absolute value. Each of its positive superlevel sets is a consecutive step-two string whose midpoint $c$ satisfies

$$
|c|\le1.
$$

This follows by intersecting the residue class with a centered interval.

Consequently $S_k/A$ is a mixture of uniforms on step-two strings with midpoints in $[-1,1]$.

Adding an independent sign of weight one preserves this representation. A uniform string becomes the mixture of its expanded and contracted strings, both with the same midpoint. This follows directly by counting the two endpoint masses and the interior masses.

After adding all $m$ signs, the representation survives.

For any resulting component with $W$ points and midpoint $c$, the second moment is

$$
c^2+\frac{W^2-1}{3}.
$$

Hence

$$
\mathbb EW^2\le3K+1.
$$

For every $t\ge1$, at least

$$
\min(W,\lfloor t\rfloor)
$$

of its points lie in $[-t,t]$. If $t\ge W$, all the points lie there. Otherwise the interval contains all points it would contain in the infinite grid, because the nearest excluded point has absolute value at least $W$.

Therefore

$$
\Pr(|R/A|>t)
\le
\mathbb E(1-\lfloor t\rfloor/W)_+.
$$

Apply (14) with

$$
L^2=K+\frac13,\qquad
u=\min(1,s^2/L^2).
$$

The first threshold satisfies the required inequality since

$$
\lfloor s\rfloor>s-1\ge2s/3
$$

when $s\ge3$, and for $1\le s<3$,

$$
\frac{2uL}{3}\le\frac{2s^2}{3L}<1.
$$

For $j=2,3,4$, (10) gives the following lower bounds on the partial sums before rounding.

| $j$ | $a_j$ | $b_j$ |
|---:|---:|---:|
| 2 | 1 | 1 |
| 3 | 2 | 2 |
| 4 | 2 | 4 |

The rounding loss is at most $j$.

Conditions (15) hold with

$$
\lambda=1,\quad N=20,\quad
\rho=\frac{1200}{1201},\quad
\eta^2=\frac89,\quad\beta=1.
$$

In particular,

$$
\left(\frac{1140}{1201}\right)^2>\frac89,
$$

and the remaining tests are just

$$
8b_j^2\ge4(j-1)^3,\qquad
8a_jb_j\ge j^3.
$$

This proves (9) for $h\ge A$, $K\ge400$.

---

#### 6.3. The range $h\ge A$ and bounded variance

If $s\ge2\sqrt K$, the four two-sided tails sum to at most

$$
4K/s^2\le1
$$

by the second moment.

The remaining domain is covered by the following exact checks.

| Variance | Weight ratio | Domain | Successful checks |
|---|---|---|---:|
| $K<16$ | $2\le A\le6$ | $1\le s<8$ | 190,200 |
| $K<16$ | $A\ge7$ | $1\le s\le8$ | 555 boxes |
| $16\le K<400$ | $A\ge2$ | $1\le s\le40$ | 40,559 boxes |

The boxes cover continua of real parameters. They do not restrict the leading weights to integers.

##### Direct integer check

For the first row, return to the original units. Put

$$
V=mA^2+k,\qquad G=mA+k.
$$

Let $q$ be the largest integer of parity $V$ at most $h$, and put $z=q+2$.

The four lower thresholds are

$$
\begin{aligned}
q,\qquad
u&=\max(q+2A,\lfloor V/z\rfloor),\\
v&=\max\left(u,\left\lfloor\frac{2V+z^2}{2z}\right\rfloor\right),\\
w&=\max(v,\lfloor2V/z\rfloor).
\end{aligned}
$$

These follow from (10). For the additional term in $v$, use monotonicity of $V/x+x/2$ up to $\sqrt{2V}$. If $z^2>2V$, that term is redundant since $V/z+z/2<z\le u$.

Let $P_l$ be the coefficient of $x^l$ in

$$
(1+x^A)^m(1+x)^k,
$$

and $C_r=\sum_{l<r}P_l$.

The number of assignments strictly exceeding an integer $t$ is exactly

$$
T(t)=C_{\max(0,\lfloor(G-t+1)/2\rfloor)}.
$$

The following check uses only integer arithmetic.

```python
from itertools import accumulate

def check_direct():
    """1<=h/A<8, m+k/A^2<16, 2<=A<=6."""
    def add_sign(P, step):
        return [x+y for x,y in zip(P+[0]*step, [0]*step+P)]
    count = 0
    for A in range(2, 7):
        base = [1]
        for m in range(1, 16):
            base = add_sign(base,A)
            P = base
            for k in range(A*A*(16-m)):
                V = m*A*A+k
                G = m*A+k
                C = [0]+list(accumulate(P))
                def T(t):
                    return C[max(0, (G-t+1)//2)]
                for q in range(A-1+(A-1+V)%2, 8*A, 2):
                    z = q+2
                    u = max(q+2*A,V//z)
                    v = max(u,(2*V+z*z)//(2*z))
                    w = max(v,2*V//z)
                    if 2*(T(q)+T(u)+T(v)+T(w)) > C[-1]:
                        raise ArithmeticError(("direct", m, A, k, q))
                    count += 1
                P = add_sign(P,1)
    return count
```

The result was **190,200**.

##### The continuous-parameter certificate

This is the main device that removes the unbounded integer $A$.

Continue in scaled units, so the residual is

$$
S_m+\frac{S_k}{A}.
$$

Define integer constants

$$
D=256,\qquad B=4096.
$$

For the second row take $v=37$, and for the third row $v=128$. In both cases

$$
D/A\le v.
$$

A box specifies

$$
L/D\le K\le U/D,\qquad
l/D\le s\le u/D.
$$

From (10), calculate integer lower bounds $q_i\le Dt_i$, always rounding down.

The verifier optionally splits into either of the following two pairs of subcases.

- $t_2\ge4$ or $t_2<4$. In the latter case,

$$
(d-s)^2<8s-2K.
$$

- $d\le s/3$ or $d\ge s/3$. These imply respectively

$$
t_2\ge K/s+2s/9,\qquad
t_3\ge K/s+8s/9.
$$

Now condition on a coarse atom $S_m=j/D$ with integer multiplicity $p_j$.

Decompose $S_k$ into its uniform components, and put

$$
W=\frac{D(r+1)}A
$$

for a component with radius $r$. Then

$$
\mathbb EW^2\le3(U-mD)D+v^2=:C.
$$

For each threshold put

$$
e_i=
\begin{cases}
q_i-j-v,&q_i<j,\\
\max(0,q_i-j-v),&q_i\ge j.
\end{cases}
$$

Twice the corresponding conditional tail probability is bounded by

$$
\operatorname{clip}(1-e_i/W,0,2).
$$

To prove this, add independent uniform noise on $[-D/A,D/A]$ to the scaled fine component. It becomes continuous uniform on $[-W,W]$. Lowering the threshold by $v$ accounts for the entire possible displacement. At a nonnegative threshold symmetry also supplies the bound one on the doubled tail.

There is a further exact improvement. Since

$$
t_1+t_4=t_2+t_3=2H,
$$

when $DH\ge j$ each paired sum of conditional probabilities is at most one by symmetry. We may then replace the corresponding pair of $e_i$'s by zero whenever their sum is negative.

Let

$$
P=2^m
$$

and define

$$
G(W)=\sum_jp_j
\sum_{i=1}^4W\operatorname{clip}(1-e_i/W,0,2).
$$

For each box the verifier seeks an integer $1\le n\le B$ such that

$$
\boxed{
BC(G(W)-PW)\le nPW(W^2-C)
\quad\text{for every }W>0.
}
\tag{16}
$$

Averaging (16) after division by $BCPW$ proves the desired result because $\mathbb EW^2\le C$.

Verification over all real $W>0$ is exact. The function $G$ is piecewise linear. On a piece $G(W)=aW+b$, inequality (16) becomes

$$
NW^3-TW-F\ge0,
$$

where

$$
N=nP,\quad T=BC(a-P)+NC,\quad F=BCb.
$$

The only possible interior minimum is

$$
W_*=\sqrt{T/(3N)}.
$$

At this point the necessary and sufficient test is

$$
F\le0,\qquad 4T^3\le27NF^2.
$$

The breakpoints and these tests require no floating-point operations.

Here is the complete box verifier.

```python
from math import comb, isqrt

def block_cover(m, min_K, max_K, max_s, v):
    """Cover min_K<=K<=max_K, 1<=s<=max_s, 256/A<=v."""
    D, B = 256, 4096
    mass = 2**m
    atoms = [((2*j-m)*D, comb(m,j)) for j in range(m+1)]

    def certify(k, K, s, S, branch):
        # [k/D,K/D] x [s/D,S/D]. All threshold variables in units of 1/D.
        z = max(s+2*D, D*k//S)
        y = max(z, D*k//S+s//2, isqrt((2*k+4*D)*D))
        if branch == 1:
            z = max(z,4*D)
        if branch == 2:
            if z >= 4*D:
                return True
            d = max(0, s-isqrt((8*S-2*k)*D)-1)
            y = max(y, z+2*d, D*k//S+s//2+d+d*d//(2*S))
        # Two alternative ways to cover a box by two branches.
        # Branches 1/2 split at t2=4. Branches 3/4 split at d=s_true/3.
        if branch == 3:
            z=max(z,D*k//S+2*s//9)
        if branch == 4:
            y=max(y,D*k//S+8*s//9,z+2*s//3)
        y = max(y,z)
        w = max(y+2*D, 2*D*k//S)
        C = 3*(K-m*D)*D + v*v
        slope = 0
        jumps = {}
        for j,p in atoms:
            e = [q-j-v if q<j else max(0,q-j-v) for q in (s,z,y,w)]
            if max(s+w,z+y) >= 2*j or j*j <= (2*k+4*D)*D:
                for i in range(2):
                    if e[i]+e[3-i] < 0:
                        e[i] = e[3-i] = 0
            for h in e:
                if h <= 0:
                    slope += p
                if h < 0:
                    slope += p
                    jumps[-h] = jumps.get(-h,0)-p
                if h > 0:
                    jumps[h] = jumps.get(h,0)+p

        # Bounds on n from 0+ and each breakpoint. Require 1 <= n <= B.
        low, high = 1, B*(mass-slope)//mass
        if high < low:
            return False
        pieces = []
        base = left = 0
        for x in sorted(jumps):
            a = B*C*((slope-mass)*x + base)
            b = mass*x*(x*x-C)
            if b > 0:
                low = max(low, -((-a)//b))
            elif b < 0:
                high = min(high, a//b)
            elif a > 0:
                return False
            if low > high:
                return False
            pieces.append((left,x,(slope-mass)*B*C,base*B*C))
            slope += jumps[x]
            base -= x*jumps[x]
            left = x
        pieces.append((left,None,(slope-mass)*B*C,base*B*C))

        # Check stationary points of cubic on every open interval.
        while low <= high:
            n = (low+high)//2
            N = n*mass
            for x,y,P,F in pieces:
                T = P+N*C
                if T <= 3*N*x*x or (y is not None and T >= 3*N*y*y):
                    continue
                if F > 0 or 4*T**3 > 27*N*F**2:
                    if T <= 3*N*C:
                        high = n-1
                    else:
                        low = n+1
                    break
            else:
                return True
        return False

    pending = [(min_K*D,max_K*D,D,max_s*D)]
    count = 0
    while pending:
        k,K,s,S = pending.pop()
        if certify(k,K,s,S,0) or (certify(k,K,s,S,3) and certify(k,K,s,S,4)) or (
            certify(k,K,s,S,1) and certify(k,K,s,S,2)
        ):
            count += 1
            continue
        if K-k <= 1 and S-s <= 1:
            raise ArithmeticError(("uncovered box",m,k,K,s,S))
        if K-k > 1 and (S-s <= 1 or (K-k)*D > (S-s)*isqrt(k*D)):
            mid = (k+K)//2
            pending.extend([(mid,K,s,S),(k,mid,s,S)])
        else:
            mid = (s+S)//2
            pending.extend([(k,K,mid,S),(k,K,s,mid)])
    return count

def check_upper_large():
    return sum(block_cover(m, max(16,m), 400, 40, 128) for m in range(1,400))


def check_upper_small():
    return sum(block_cover(m, m, 16, 8, 37) for m in range(1,16))
```

A failure at an interior stationary point with $W_*^2\le C$ excludes every larger slope; a failure with $W_*^2>C$ excludes every smaller slope. This justifies the binary search.

Each failed parameter box is bisected with both children retained. Thus the successful checks establish coverage of the entire specified real domain.

The executed results were

```text
check_upper_small 555 passed
check_upper_large 40559 passed
```

This finishes the range $h\ge A$.

---

#### 6.4. The range $0<h<A$, with $m\ge2$

Return to the original units.

Write

$$
x=A-h,\qquad
D_0=\frac{mAx+k}{h},\qquad Q(t)=\Pr(S_k>t).
$$

By (10),

$$
\begin{aligned}
t_2&\ge mA+D_0,\\
t_3&\ge mA+D_0+h/2,\\
t_4&\ge t_2+2A.
\end{aligned}
$$

Also

$$
D_0\ge x+k/h.
$$

If $k=0$, $h\le1$, or $D_0\ge k$, the three tails vanish.

Assume otherwise.

##### A geometric decay estimate

Define

$$
\rho=
\begin{cases}
0,&2A\ge k,\\
\exp(-2(k+A^2)/(k+1)),&2A<k.
\end{cases}
$$

Then $\rho<1/7$.

For each $t\ge D_0$,

$$
\boxed{Q(t+2A)\le\rho Q(t).}
\tag{17}
$$

Indeed the binomial masses satisfy

$$
\frac{p_{v+2}}{p_v}
=\frac{k-v}{k+v+2}
\le\exp\left(-\frac{2(v+1)}{k+1}\right).
$$

Multiplying over $A$ steps gives

$$
\frac{p_{v+2A}}{p_v}
\le\exp\left(-\frac{2A(v+A)}{k+1}\right).
$$

For $v>t\ge D_0\ge k/h>k/A$, this is at most $\rho$. Summing proves (17).

Conditioning on the coarse signs now gives

$$
\Pr(|R|>t)
\le2^{1-m}(1+\rho)^mQ(t-mA)
$$

for $t\ge mA+D_0$.

The right side of (9) is therefore at most

$$
2^{1-m}(2+\rho)(1+\rho)^mQ(D_0).
$$

For odd $m$, the central mass is at least

$$
2^{1-m}\binom m{(m+1)/2}
\Pr(x\le S_k\le x+2h).
$$

For even $m$, it is at least

$$
2^{-m}\binom m{m/2}(1-2Q(h)).
$$

The relevant middle binomial coefficients grow by a factor at least three when $m$ increases by two, whereas $(1+\rho)^2<3$.

Thus it suffices to check the following three inequalities.

For odd $m\ge3$,

$$
\Pr(x\le S_k\le x+2h)\ge B_3Q(D_0).
\tag{18}
$$

For even $m\ge4$,

$$
1-2Q(h)\ge B_4Q(k/h).
\tag{19}
$$

Here

$$
B_j=\frac{(2+\rho)(1+\rho)^j}{3},
\qquad B_3<\frac{16}{15},\quad B_4<\frac54.
$$

For $m=2$, retain the additional lower bound on $t_3$. It suffices that

$$
1-2Q(h)\ge
\frac{64}{343}\left(8Q(Z)+7Q(Z')\right),
\tag{20}
$$

where

$$
Z=\max(h,k/h),\qquad
Z'=\max(Z,k/h+h/2).
$$

##### Translating the odd central interval

Let $p=k\bmod2$ and $J=\Pr(S_k\ge p)$.

The binomial mass ratios establish the domination from Section 5. If $j$ is the least walk point at least $x$, then $j<x+2$.

Consequently, for every $v>0$,

$$
\frac{Q(x+v)}{\Pr(S_k\ge x)}
\le\frac{Q(v-2+p)}{J}.
$$

Since $D_0\ge x+k/h$, inequality (18) follows from

$$
1-\frac{Q(2h-2+p)}J
\ge B_3\min\left(1,\frac{Q(k/h-2+p)}J\right).
\tag{21}
$$

##### Exact small-$k$ certificate

If $h\ge k$, both even cases are immediate, and the odd case follows from $B_3=2/3$ and $x+2h\ge k$.

For the remaining $1<h<k<400$, put

$$
q=\lfloor h\rfloor,\qquad z=q+1\le A.
$$

For (20), the lower thresholds

$$
u=\max(q,\lfloor k/z\rfloor),\qquad
w=\max\left(u,\left\lfloor
\frac{2k+z^2}{2z}\right\rfloor\right)
$$

are valid.

For the second one, use the fact that

$$
\frac{2A^2+k}{h}-2A+\frac h2
$$

decreases on $0<h\le A$. At $h=z$ it is at least $k/z+z/2$.

The complete check is as follows.

```python
from math import comb
from itertools import accumulate

def check_below():
    """Check all h<A, 1<h<k, 1<=k<400 comparisons for m>=2."""
    count = 0
    for k in range(1, 400):
        P = list(accumulate([0] + [comb(k, i) for i in range(k+1)]))

        def T(t):
            return P[max(0, (k-t+1)//2)]

        p = k % 2
        J = T(p-1)
        for q in range(1, k):
            z = q+1
            C = (1 << k) - 2*T(q)
            u = max(q, k//z)
            w = max(u, (2*k+z*z)//(2*z))
            if 343*C < 64*(8*T(u)+7*T(w)):
                raise ArithmeticError(("m=2", k, q))
            if 4*C < 5*T(k//z):
                raise ArithmeticError(("even m>=4", k, q))

            a, b = (2, 3) if 2*z >= k or (k, q) == (6, 1) else (16, 15)
            if b*(J-T(2*q-2+p)) < a*T(k//z-2+p):
                raise ArithmeticError(("odd m>=3", k, q))
            if (k, q) == (6, 1) and 15*(T(1)-T(2)) < 16*T(3):
                raise ArithmeticError(("odd m>=3, A=2", k, q))
            count += 1
    return count
```

The exceptional pair $(k,q)=(6,1)$ is justified as follows.

If $A\ge3$, then $B_3=2/3$, and the check gives

$$
20\ge\frac23\cdot22.
$$

If $A=2$, then the central interval contains $2$ and $D_0\ge3$. Thus the required integer comparison is

$$
15>\frac{16}{15}\cdot7.
$$

All **79,401** pairs passed.

##### Analytic proof for $k\ge400$

Put

$$
L^2=k+\frac13,\qquad
y=\frac h{\sqrt k},\qquad
\tau=\min(y,1),\qquad
\gamma=\sqrt{\frac{400}{1201}}.
$$

Let $\ell(t)$ equal one plus the greatest integer of parity $k$ at most $t$.

The uniform mixture gives, for positive $\ell(t)$,

$$
\boxed{
1-2Q(t)\ge
\min\left(\frac23,\frac{\ell(t)}{\sqrt3L}\right),
\qquad
2Q(t)\le\frac{4L^2}{9\ell(t)^2}.
}
\tag{22}
$$

For the first inequality, take

$$
b_0=\min(\ell(t),2\sqrt3L/3)
$$

and use the tangent to $1/W$, regarded as a convex function of $W^2$, at $3L^2$.

Pointwise,

$$
\min(1,\ell(t)/W)
\ge\frac{b_0}{\sqrt3L}
\left(\frac32-\frac{W^2}{6L^2}\right).
$$

The right side is at most one. Taking expectations proves the first bound.

The second follows from

$$
\max_{z\ge0}z^2(1-z)_+=\frac4{27}.
$$

###### Odd $m\ge3$ and even $m\ge4$

Suppose $y\le1$. The lengths at $k/h-2+p$ and $k/h$ are at least $(17/20)k/h$. Hence at either point

$$
2Q(t)\le
\frac49\frac{1201}{1200}
\left(\frac{20}{17}\right)^2y^2
<\frac58y^2.
$$

It therefore suffices to prove

$$
1-2Q(2h-2+p)\ge\frac23y^2
$$

and

$$
1-2Q(h)\ge\frac{25}{64}y^2.
$$

For $1<h\le4$, both lengths are at least one, and

$$
\frac1{\sqrt3L}\ge\frac{32}{3k}.
$$

For $h\ge4$, the two lengths exceed $5h/4$ and $3h/4$, respectively. Use (22) and the exact comparisons

$$
\frac54\gamma>\frac23,\qquad
\frac34\gamma>\frac{25}{64}.
$$

If $y\ge1$, then $A>h\ge\sqrt k$, giving $\rho<1/40$. This follows from $4k/(k+1)>39/10$ and the exponential series through degree six.

Thus

$$
B_3<\frac34,\qquad B_4<\frac45.
$$

The odd translated left side is at least

$$
1-\frac49\frac{1201}{1200}
\left(\frac{20}{37}\right)^2>\frac34.
$$

The even central mass is greater than $2/5$, using $\ell(h)>19\sqrt k/20$, while $B_4Q(k/h)<2/5$.

This proves both cases.

###### The remaining multiplicity $m=2$

The bounds (22) imply

$$
Q(Z)<\frac{\tau^2}{4},
\qquad Q(Z')<\frac{\tau}{8}.
$$

For the first, use $Z\ge\sqrt k/\tau$ and

$$
\frac29\frac{1201}{1200}
\left(\frac{20}{19}\right)^2<\frac14.
$$

For the second, when $y\ge1$, use $Z'\ge\sqrt{2k}$. When $y\le1$, use

$$
\ell(Z')>
\frac{\sqrt k}{y}\left(\frac{19}{20}+\frac{y^2}{2}\right)
$$

and

$$
\left(\frac{19}{20}+\frac{y^2}{2}\right)^2
\ge 2(19/20)^{3/2}y
>
\frac{16}{9}\frac{1201}{1200}y.
$$

The right side of (20) is now bounded above by

$$
\frac{64}{343}(2\tau^2+7\tau/8).
$$

For $h<8$, use the alternative bound $Q(Z')\le Q(Z)$, giving $240\tau^2/343$.

The following comparisons complete the proof.

| Range | Upper bound on required mass divided by $\tau$ | Lower bound on central mass divided by $\tau$ |
|---|---:|---:|
| $1<h<8$ | $96/343$ | $\gamma/2$ |
| $8\le h<15$ | $152/343$ | $7\gamma/8$ |
| $h\ge15$ | $184/343$ | $14\gamma/15$ |

The right column exceeds the middle column in each row, by squaring the positive rational expressions.

This finishes $m\ge2$ and $h<A$.

---

#### 6.5. The single coarse sign $m=1$

This is precisely the negative-first-threshold part of the three-weight proof from our previous exchange. Its inequalities only use $a\ge b\ge A$, so the leaders may be real.

For completeness, the specific certificate needed here is the following.

For $h+A\ge k$, or $h<1$, the result follows directly from the support and (10), exactly as in the previous three-weight result.

Otherwise $1\le h<A$, $h+A<k$.

For $k\le440$, use the integer lower thresholds of that proof.

```python
from math import comb
from itertools import accumulate

def check_one_below():
    """m=1, h<A and h+A<k, for 1<=k<=440. q=floor(h)<A."""
    count = 0
    for k in range(1, 441):
        P = list(accumulate([0]+[comb(k,i) for i in range(k+1)]))
        def T(t):
            return P[max(0, (k-t+1)//2)]
        limit = 1 << k
        for A in range(2, k):
            V = k+A*A
            for q in range(1, min(A,k-A)):
                z = q+1
                u = max(q+A, V//z-A)
                v = max(u, (2*V+z*z)//(2*z)-A)
                w = max(v, 2*V//z-A)
                if (T(q-A)+T(q+A)+T(u)+T(u+2*A)
                    +T(v)+T(v+2*A)+T(w)+T(w+2*A)) >= limit:
                    raise ArithmeticError(("one below", k, A, q))
                count += 1
    return count
```

These are the four bounds in (6) shifted by $\pm A$, using $h\in[q,q+1)$, with the lower bounds on $t_2-A,t_3-A,t_4-A$ strengthened by their ordering.

This check passed **7,026,250** cases.

For $k\ge441$, set $x=A-h$ and $M=\max(2h,k/h)$. After subtracting $x$, the seven remaining translated thresholds are bounded below by

$$
2h,\ M,\ M,\ M+2h,\ M+2h,\ M+2h,\ M+4h.
$$

Indeed $t_2-A-x\ge\max(2h,(k+x^2)/h)$ by (10), and the subsequent increments are $0,2d,2A,2d+2A,2a,2a+2A$ in multiset order.

Apply the binomial translation comparison of Section 6.4, lowering each displayed threshold by $2-p$. It suffices that the corresponding seven tails sum to at most $1/2$.

For (14) use $L^2=k+1/3$, $s=h$, $\beta=4$.

The first rounded length is

$$
p+2\lfloor h\rfloor-1\ge1.
$$

For $1\le h\le2$ use $2uL/3\le8h^2/63<1$. For $2\le h\le5$ use $2h-3>8h^2/63$, and for $h\ge5$ use $2h-3\ge4h/3\ge2uL/3$.

For $j=2,\ldots,7$, the pairs in (15) are

$$
(2,1),(2,2),(4,3),(6,4),(8,5),(12,6).
$$

Use

$$
\lambda=3,\quad N=21,\quad
\rho=\frac{1200}{1201},\quad\eta=\frac78.
$$

All three comparisons in (15) hold by direct substitution.

This proves the last case and completes Theorem 2. $\square$

##### Executed verification record

```text
check_one_below    7026250 passed
check_below          79401 passed
check_direct        190200 passed
check_upper_small      555 passed
check_upper_large    40559 passed
```

The finite parts of this theorem are computer-assisted. They have not been formally verified in Lean.

---

<a id="general-sufficient-conditions"></a>

### 7. Further progress on the unrestricted problem

I obtained the following results independently of the two-value argument.

#### Theorem 3. A sufficient condition in terms of the threshold $h$

For an arbitrary finite residual, define

$$
v=\frac1{h^2}
\sum_{\substack{i\ge3\\ |a_i|\le h}}a_i^2,
\qquad
n=\#\{i\ge3:|a_i|>h\}.
$$

Then (9) holds whenever

$$
\boxed{v\ge10\quad\text{or}\quad n\ge3.}
$$

No lattice assumption is required.

##### Proof

Scale by $h$, so that the central threshold becomes one.

Write the residual as $Y+Z$, where $Y$ contains the weights $w_i\le1$ and $Z$ contains the $n$ weights $b_l>1$.

Put

$$
L=\sum_l b_l,\qquad
\Delta=\sum_l(b_l^2-b_l).
$$

The scaled variance is $v+L+\Delta$.

For any $x\ge0$, define

$$
p_x=\Pr(|Y-x|\le1),
$$

$$
f(y)=\min(1,\max(0,(y-x+1)/2)),
$$

and

$$
F(t)=\mathbb E[e^{tY}f(Y)].
$$

Conditioning on $Y_i=Y-w_i\varepsilon_i$ yields

$$
\begin{aligned}
F'(t)-\sum_iw_i\tanh(tw_i)F(t)
=\frac12\sum_iw_i\mathbb E\left[
\frac{e^{tY_i}}{\cosh(tw_i)}
\big(f(Y_i+w_i)-f(Y_i-w_i)\big)
\right].
\end{aligned}
$$

A positive difference requires at least one endpoint in $[x-1,x+1]$, since $2w_i\le2$. Its probability is at most $2p_x$.

If $Y_i\le x+1$, the difference is at most $w_i$. If $Y_i>x+1$, it is at most $w_i/2$, and the exponential factor is at most $2e^{t(x+1)}$.

Using $\tanh(tw_i)\le tw_i$, we obtain

$$
\boxed{F'(t)-vtF(t)\le ve^{t(x+1)}p_x.}
\tag{23}
$$

At $t=0$, symmetry also gives

$$
vp_x\ge
\mathbb E[\mathbf1_{Y>0}Y(f(Y)-f(-Y))].
\tag{24}
$$

In particular,

$$
Q_Y(x+1)\le\frac{v}{x+1}p_x,
\qquad F(0)\le(1+v)p_x.
$$

Integrating (23) with the factor $e^{-vt^2/2}$, for $D>0$ and $T\ge x+1$, $T\ge v+\Delta+z$, $x\le\Delta+\eta$, gives

$$
Q_Y(T)\le C_\eta(D,v)e^{-Dz}p_x
\tag{25}
$$

where

$$
C_\eta(D,v)=
e^{(D^2/2-D)v}
\left(1+v+
v\int_0^D e^{(1+\eta)t-vt^2/2}\,dt\right).
$$

Choose a large-sign assignment with equally many positive and negative signs for even $n$, or counts differing by one for odd $n$. Among these assignments choose one minimizing $p_x$, where $x=|Z|$.

Write its value as $p$. Then

$$
x\le\Delta+\eta,\qquad \eta=n\bmod2,
$$

because $\sum_l(b_l-1)\le\Delta$.

The number of such balanced assignments is

$$
B_{2r}=B_{2r-1}=\binom{2r}{r}.
$$

Consequently

$$
2^n\Pr(|Y+Z|\le1)\ge B_np.
$$

If exactly $j$ large signs are negative, the three remaining one-sided thresholds for $Y$ are bounded below by

$$
v+\Delta+2j,\quad
v+\Delta+2j+\frac12,\quad
v+\Delta+2j+n.
\tag{26}
$$

This uses (10).

##### Case $v\ge10$

All thresholds in (26) exceed $x+1$.

Take $D=1$ in (25). Since $2t-vt^2/2\le2/v$,

$$
C_\eta(1,v)\le
e^{-v/2}(1+v+ve^{2/v})
\le e^{-v/2}(1+9v/4)<\frac16.
$$

The last expression decreases for $v\ge10$, and $e^5>141$.

Twice the three-tail sum, multiplied by $2^n$, is therefore at most

$$
(1+e^{-2})^n p\le B_np.
$$

Here $1+e^{-2}<\sqrt2$ and $B_n\ge2^{n/2}$.

This proves the first case.

##### Case $n\ge3$

First handle the first two thresholds with $j=0$.

Put $T=v+\Delta$ and

$$
g(y)=y(f(y)-f(-y)),\qquad y>0.
$$

I claim that

$$
Q_Y(T)+Q_Y(T+1/2)\le2p.
\tag{27}
$$

If $v\ge x+1$, this follows immediately from (24).

Otherwise set

$$
\beta=\frac2{x+1},\qquad \alpha=2-\beta v>0.
$$

For $y>T+c$, $c=0,1/2$,

$$
g(y)\ge(v+c)\min((v+c)/2,1).
$$

Indeed $x\le\Delta+1$. If $x+y\ge1$ this follows from $f(-y)=0$; otherwise $f(y)-f(-y)=y$.

In particular, for the two respective values of $c$, the lower bounds are $v-1/2$ and $v$.

It follows pointwise on $y>0$ that

$$
\mathbf1_{y>T}+\mathbf1_{y>T+1/2}
\le
\alpha\mathbf1_{|y-x|\le1}+\beta g(y).
$$

For $y\ge x+1$ the second term alone is at least two. For $x-1<y<x+1$, use the two lower bounds just established and $\beta\le2$.

Taking expectations and applying (24) proves (27).

For all the remaining thresholds use (25), with $q=e^{-2D}$.

The required total is bounded by

$$
p\left[
4+2C_\eta(D,v)
\left\{
((1+q)^n-1)(1+e^{-D/2})
+(1+q)^ne^{-nD}
\right\}\right].
\tag{28}
$$

It suffices to show that the bracket is at most $B_n$.

The following uniform constants suffice.

| Range | $D$ | $C_0(D,v)$ upper bound | $C_1(D,v)$ upper bound |
|---|---:|---:|---:|
| $0\le v\le7/2$ | $2$ | $9$ | $61/5$ |
| $v\ge7/2$ | $3/2$ | $3$ | $31/8$ |

Here are exact details of their verification.

For the second row, use

$$
(1+\eta)t-vt^2/2\le(1+\eta)^2/(2v).
$$

The resulting bounds decrease for $v\ge7/2$. At $v=7/2$, use $e^{4/7}<9/5$ and $e^{1/7}<7/6$.

For the first row let

$$
I_\eta(v)=\int_0^2 e^{(1+\eta)t-vt^2/2}\,dt.
$$

At $v=i/2$, the following rational upper bounds apply.

| $i$ | $I_0(i/2)$ | $I_1(i/2)$ |
|---:|---:|---:|
| 0 | $13/2$ | $28$ |
| 1 | $41/10$ | $151/10$ |
| 2 | $29/10$ | $9$ |
| 3 | $11/5$ | $59/10$ |
| 4 | $9/5$ | $21/5$ |
| 5 | $3/2$ | $16/5$ |
| 6 | $13/10$ | $13/5$ |
| 7 | $6/5$ | $11/5$ |

To verify each entry, use $f_j=e^{(1+\eta)j/3-vj^2/18}$ and

$$
I_\eta(v)\le
\frac{e^{v/72}}6
\left(f_0+2\sum_{j=1}^5f_j+f_6\right).
$$

The quadratic exponent exceeds its chord by at most $v/72$ on each interval of length $1/3$, after which convexity of the exponential gives the bound.

The function $I_\eta(v)$ is convex in $v$. Interpolate each pair of consecutive upper bounds $M_i,M_{i+1}$. The upper bound for $1+v+vI_\eta(v)$ on that interval is a quadratic whose three Bernstein coefficients are

$$
1+\frac{i(1+M_i)}2,
$$

$$
1+\frac{(i+1)(1+M_i)+i(1+M_{i+1})}{4},
$$

$$
1+\frac{(i+1)(1+M_{i+1})}{2}.
$$

Substitution gives the two stated constants.

For all exponential comparisons in this proof one may use the following rational enclosure, which I checked for the numerical bounds above. For $0\le t\le8$,

$$
\sum_{i=0}^{20}\frac{t^i}{i!}
\le e^t\le
\sum_{i=0}^{20}\frac{t^i}{i!}
+
\frac{t^{21}}{21!(1-t/22)}.
$$

Use reciprocals for negative arguments.

Finally, substitution into (28) bounds its coefficient by the following rational expressions.

| Case | Upper bound |
|---|---|
| $n=3,\ D=2$ | $4+\frac{122}{5}\left[\frac{11}{8}((55/54)^3-1)+(55/54)^3/400\right]<6$ |
| $n=3,\ D=3/2$ | $4+\frac{31}{4}\left[\frac32((21/20)^3-1)+(21/20)^3/80\right]<6$ |
| $n=4,\ D=2$ | $4+18\left[\frac{11}{8}((55/54)^4-1)+(55/54)^4/2000\right]<6$ |
| $n=4,\ D=3/2$ | $4+6\left[\frac32((21/20)^4-1)+(21/20)^4/400\right]<6$ |

These are strictly below $B_3=B_4=6$.

For $n\ge5$, a common upper bound is

$$
G_n=4+\frac{122}{5}
\left[
\frac32((21/20)^n-1)
+\frac{(21/20)^n}{1000}
\right].
$$

Direct substitution gives $G_5<G_6<20=B_5=B_6$. The formula also gives $G_{n+2}<2G_n$ for $n\ge5$, while $B_{n+2}\ge2B_n$.

This completes the proof of Theorem 3. $\square$

---

<a id="small-coefficients"></a>

### 8. An independent result for small largest coefficient

The following argument is unrelated to the peeling induction.

#### Theorem 4

Suppose

$$
Y=\sum_i a_i\varepsilon_i,\qquad
\sum_i a_i^2=1,\qquad
\max_i|a_i|\le\frac14.
$$

Then

$$
\boxed{
\Pr(|Y|\le\sqrt2)
\ge\frac{75263587}{10^8}>\frac34.
}
$$

Equivalently,

$$
\Pr(Y>\sqrt2)
\le\frac{24736413}{2\cdot10^8}
<\frac18.
$$

##### Proof

Let $\lambda=\pi/(2\sqrt2)$, and let $T_j$ denote the Chebyshev polynomials satisfying $T_j(\cos t)=\cos(jt)$.

Consider the polynomial

$$
P(z)=10^{-4}\sum_{j=0}^9c_jT_j(z),
$$

with integer coefficient vector

$$
(c_j)=
(3805,6855,1113,-1649,-1352,
1067,669,-288,-677,452).
$$

It satisfies

$$
P(z)\le\mathbf1_{\{z\ge0\}}
\qquad(-1\le z\le1).
$$

For an exact verification, on each interval write $z=(i+u)/4$, $0\le u\le1$, $i=-4,\ldots,3$.

If

$$
10000P((i+u)/4)=\sum_lp_lu^l,
$$

the degree-nine Bernstein coefficients are

$$
B_s=\sum_{l=0}^sp_l\frac{\binom sl}{\binom9l}.
$$

The maxima of these coefficients on the eight respective intervals are bounded above by

$$
(-5,-6,-82,-6,6863,9946,9994,9995).
$$

Since the Bernstein basis is nonnegative and sums to one, this establishes the required polynomial inequality.

By independence,

$$
\phi(t)=\mathbb E\cos(tY)=\prod_i\cos(a_it).
$$

For $0\le t\le4\pi$,

$$
|\phi(t)|
\le\exp\left(-\frac12\min(t,4\pi-t)^2\right).
$$

Indeed

$$
\operatorname{dist}(a_it,\pi\mathbb Z)
\ge |a_i|\min(t,4\pi-t),
$$

and $\cos x\le e^{-x^2/2}$ on $[0,\pi/2]$.

For $j=1,2$, we also have

$$
\phi(j\lambda)\ge\cos(j\lambda/4)^{16}.
$$

This follows from the decrease of $\log(\cos x)/x^2$ on $(0,\pi/2)$, using

$$
\frac{\log\cos x}{x^2}
=-\int_0^1u\frac{\tan(ux)}{ux}\,du
$$

and convexity of the tangent.

Also $\phi(5\lambda)\ge0$ since $5\lambda/4<\pi/2$.

Define

$$
(b_j)=(10000,5350,730,40,1,0,-1,1,12,-380).
$$

The preceding bounds imply

$$
c_j\phi(j\lambda)\ge c_jb_j/10000
$$

for every index.

For the rational numerical checks use

$$
3.141<\pi<3.142,\qquad
1.11<\lambda<1.111.
$$

For $j=1,2$, the alternating cosine polynomial through degree six at $1111j/4000$ supplies the lower bound.

For $j=3,4,6,7,8,9$, set

$$
r=\min\left(\frac{111j}{100},
\frac{12564-1111j}{1000}\right).
$$

The required checks are

$$
|b_j|\sum_{l=0}^{24}\frac{(r^2/2)^l}{l!}
\ge10000.
$$

Therefore

$$
\begin{aligned}
\Pr(\cos(\lambda Y)\ge0)
&\ge\mathbb EP(\cos(\lambda Y))\\
&\ge\frac{\sum_jc_jb_j}{10^8}\\
&=\frac{75288587}{10^8}.
\end{aligned}
$$

Now

$$
\{\cos(\lambda Y)\ge0\}
\subseteq
\{|Y|\le\sqrt2\}\cup\{|Y|\ge3\sqrt2\}.
$$

The elementary moment-generating-function bound

$$
\mathbb Ee^{tY}\le e^{t^2/2}
$$

gives

$$
\Pr(|Y|\ge3\sqrt2)\le2e^{-9}<\frac1{4000}.
$$

The final strict inequality follows already from the exponential series through degree 24.

Subtracting this error proves the theorem. $\square$

Here is the rational verification of the polynomial certificate.

```python
from fractions import Fraction as F
from math import comb, factorial

c = [3805,6855,1113,-1649,-1352,
     1067,669,-288,-677,452]

bounds = [-5,-6,-82,-6,6863,9946,9994,9995]

for i in range(-4,4):
    T = [[1]+[0]*9,
         [F(i,4),F(1,4)]+[0]*8]

    for j in range(2,10):
        T.append([
            (i*T[-1][l]+(T[-1][l-1] if l else 0))/F(2)
            - T[-2][l]
            for l in range(10)
        ])

    p = [sum(c[j]*T[j][l] for j in range(10))
         for l in range(10)]

    B = [sum(p[l]*comb(s,l)/comb(9,l)
             for l in range(s+1))
         for s in range(10)]

    if max(B) > bounds[i+4]:
        raise ArithmeticError((i,max(B)))

b = [10000,5350,730,40,1,0,-1,1,12,-380]

for j in (1,2):
    x = F(1111*j,4000)
    if (1-x*x/2+x**4/24-x**6/720)**16 < F(b[j],10000):
        raise ArithmeticError(j)

def lower_exp(x):
    return sum(x**l/factorial(l) for l in range(25))

for j in (3,4,6,7,8,9):
    r = min(F(111*j,100),
            F(4*3141-1111*j,1000))
    if lower_exp(r*r/2)*abs(b[j]) < 10000:
        raise ArithmeticError(j)

if lower_exp(F(9)) <= 8000:
    raise ArithmeticError("wrap")

L = F(sum(u*v for u,v in zip(c,b)),10**8)

if L-F(1,4000) <= F(3,4):
    raise ArithmeticError("target")
```

---

<a id="remaining-gap"></a>

### 9. Precise remaining gap

I do not have a complete proof or a counterexample for arbitrary finite Rademacher residuals.

Combining the results above, an unresolved counterexample would have to satisfy all of the following necessary conditions, in normalized units.

$$
\boxed{
\begin{aligned}
a_1&>\frac14,\\
\#\{i\ge3:|a_i|>h\}&\le2,\\
\sum_{\substack{i\ge3\\ |a_i|\le h}}a_i^2&<10h^2.
\end{aligned}
}
$$

In addition:

- Its residual cannot satisfy the supplied common-lattice unimodality hypothesis.
- It cannot belong to the two-value integer-ratio family proved in Theorem 2.
- It must have positive central mass. If the central interval is empty, the other three tails necessarily vanish. To see this, scale $h=1$, greedily balance the large signs to obtain $|Z|\le c=\max b_l$, and walk the small signs from minus their total weight $D$ to plus $D$ in increments at most two. Absence of a central point forces $c>D+1$, whence $\Delta\ge c(c-1)>D$ and the second threshold exceeds the entire residual support.
- Its residual absolute-weight sum must exceed $V/h$, since otherwise the last three tails vanish by (10).

The main obstruction is now explicit. **Peeling preserves the exact probability calculation, but the second-moment certificate discards information that is necessary even for some two-value residuals.** The additional binomial structure recovers that information in Theorem 2. I have not established an analogous recovery mechanism for the remaining arbitrary-weight cases.

---

## Archive request

**User**

> can you give me an md file or something like that so i can save convo as a file?  

---

## Archived documents

The first proof includes the full Python check. The longer referee report appears last so that the conversation and proof sections stay together.

---

## Two-weight proof

[Back to contents](#contents)

*Mathematical text and code from Rademacher-Strict-Tail-Proof.pdf, converted to Markdown.*

### A sharp strict-tail bound for Rademacher sums with two integer weights

Let $K_1\ge K_2\ge 1$ and $k\ge 0$ be integers. Let $\varepsilon_1, \varepsilon_2, \varepsilon'_1, \ldots , \varepsilon'_k$ be independent signs, each uniformly distributed on $\{-1,1\}$. Write

$$
S=\sum_{j=1}^{k}\varepsilon'_j,\qquad N=\sqrt{K_1^2+K_2^2+k},\qquad X=\frac{K_1\varepsilon_1+K_2\varepsilon_2+S}{N}.
$$

**Theorem**

$$
\Pr(X>\sqrt{2})\le \frac{1}{8}.
$$

Equality holds exactly when $k$ is odd and $(K_1-K_2)^2+2k\le 2(K_1+K_2)$.

#### 1. Reduction to four tails

Set $A=K_1+K_2$, $B=K_1-K_2$, and $H=\sqrt{2}N=\sqrt{A^2+B^2+2k}$. The four thresholds, in nondecreasing order, are

$$
t_1=H-A,\qquad t_2=H-B,\qquad t_3=H+B,\qquad t_4=H+A.
$$

For $Q(t)=\Pr(S>t)$, conditioning on the two leading signs gives

$$
\Pr(X>\sqrt{2})=\frac{1}{4}\sum_{i=1}^{4}Q(t_i).\qquad \text{Our goal is}\qquad \sum_{i=1}^{4}Q(t_i)\le \frac{1}{2}. \tag{1}
$$

If $k=0$, then $H\ge A$ and the probability is zero. Assume $k\ge 1$ and put $d=t_1>0$. Solving $H=A+d$ gives $H=(d^2+B^2+2k)/(2d)$. Hence

$$
t_2=\frac{k}{d}+\frac{(B-d)^2}{2d}\ge \frac{k}{d},\qquad t_3=\frac{k}{d}+\frac{(B+d)^2}{2d}\ge \frac{k}{d}+\frac{d}{2}, \tag{2}
$$

$$
t_4=\frac{B^2+2k}{d}\ge \frac{2k}{d},\qquad t_2=d+2K_2\ge d+2. \tag{3}
$$

#### 2. The equality regime

If $d<1$, then $t_2\ge k/d>k$, so the last three tails vanish. By symmetry, $Q(d)$ equals $1/2$ for odd $k$. For even $k$ it is $[1-\Pr(S=0)]/2<1/2$.

The strict cutoff matters. Since $A$ and $B$ are integers,

$$
d<1  \iff\quad B^2+2k<2A+1  \iff\quad B^2+2k\le 2A.
$$

It remains to prove strict inequality in (1) whenever $d\ge 1$.

#### 3. A comparison for the four lattice tails

Assume $d\ge 1$. The symmetric binomial walk can be written as a mixture of uniform distributions on centered sets of equally spaced integers. This lets us control all four tails using a single second moment.

##### The uniform mixture

Write $p_m=\Pr(S=m)$, extended by zero outside the support. For each nonnegative $m\le k$ with $m\equiv k$ modulo $2$, let $U_m$ be uniform on $\{- m,- m+2,\ldots ,m\}$. Define

$$
w_m=(m+1)(p_m-p_{m+2})\ge 0,\qquad \text{since}\qquad \frac{p_{m+2}}{p_m}=\frac{k-m}{k+m+2}\le 1.
$$

At every support point $s$, summing over the same parity gives

$$
\sum_{m\ge |s|}\frac{w_m}{m+1}=\sum_{m\ge |s|}(p_m-p_{m+2})=p_{|s|}=\Pr(S=s).
$$

Thus the weights sum to one and the mixture has the law of $S$. Select $m$ with probability $w_m$ and set $R=m+1$. The mean square of $U_m$ is $m(m+2)/3=(R^2-1)/3$, obtained by averaging $(- m+2j)^2$ over $j=0,\ldots ,m$. As $\mathbb E S^2=k$,

$$
\mathbb E R^2=3k+1=3h^2,\qquad h=\sqrt{k+1/3}. \tag{4}
$$

##### Keeping the endpoint strict

For $t\ge 1$, let $\ell(t)$ be one more than the greatest integer at most $t$ having the parity of $k$. Then $\ell(t)>t-1$ and $\ell(t)\ge 1$. Counting the points strictly above $t$ gives

$$
2\Pr(U_m>t)=\left(1-\frac{\ell(t)}{R}\right)_{+},\qquad v_{+}=\max\{v,0\}. \tag{5}
$$

Put $\ell_i=\ell(t_i)$, $L_0=0$ and $L_j=\ell_1+\cdots +\ell_j$. It suffices to find $0<u\le 1$ such that

$$
\frac{L_j}{h}>\frac{2}{3}\,\frac{(j-1+u)^{3/2}}{\sqrt{u}}\qquad (j=1,2,3,4). \tag{6}
$$

Indeed, the maximum of $(j-1+u)r-ur^3/(3h^2)$ over $r\ge 0$ occurs at $r=h\sqrt{(j-1+u)/u}$. Its value is $h$ times the right side of (6). Since the $\ell_i$ are ordered,

$$
\sum_{i=1}^{4}\left(1-\frac{\ell_i}{R}\right)_{+}=\max_{0\le j\le 4}\left(j-\frac{L_j}{R}\right)<1-u+\frac{uR^2}{3h^2}.
$$

The maximum selects exactly the positive terms. For $j=0$ the strict inequality holds because $R>0$. Taking expectations and using (4) and (5) now gives $2[Q(t_1)+\cdots +Q(t_4)]<1$, as required.

#### 4. The analytic estimate for large walks

Suppose $k\ge 400$, so $h\ge 20$. Define $D=d/h$ and $u=\min\{D^2,1\}$. We verify (6) separately for the first threshold and the other three partial sums.

##### The first threshold

For $j=1$ we need $\ell_1>2uh/3$. If $1\le d<3$, then $2uh/3=2d^2/(3h)<3/10$ while $\ell_1\ge 1$. If $d\ge 3$, then $uh\le d$ and $\ell_1>d-1\ge 2d/3\ge 2uh/3$.

##### The remaining partial sums

By (2), $t_1+t_2\ge d+k/d$. The next two sums are $d+2H$ and $4H$. Substituting the expression for $H$ and dropping nonnegative terms gives

$$
\sum_{i=1}^{j}t_i\ge a_jd+\frac{b_jk}{d},\qquad j=2,3,4,
$$

where the first three columns below specify the coefficients. The other columns record the integer comparisons used in the proof.

| $j$ | $a_j$ | $b_j$ | $8a_jb_j$ | $j^3$ | $2b_j^2$ | $(j-1)^3$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 8 | 8 | 2 | 1 |
| 3 | 2 | 2 | 32 | 27 | 8 | 8 |
| 4 | 2 | 4 | 64 | 64 | 32 | 27 |

Write $V_j=a_jd+b_jk/d$. By the arithmetic–geometric mean inequality, $V_j\ge 2\sqrt{a_jb_jk}\ge j\sqrt{k}$. Hence $L_j>V_j-j\ge (19/20)V_j$. Since $k/h^2\ge 1200/1201$,

$$
\frac{L_j}{h}>\frac{19}{20}\,\frac{1200}{1201}\left(a_jD+\frac{b_j}{D}\right)>\frac{2\sqrt{2}}{3}\left(a_jD+\frac{b_j}{D}\right). \tag{7}
$$

The last comparison follows by squaring, since $(1140/1201)^2-8/9=157192/12981609>0$. Thus (6) follows once we show

$$
\sqrt{2u}\left(a_jD+\frac{b_j}{D}\right)\ge (j-1+u)^{3/2}. \tag{8}
$$

For $D\ge 1$, we have $u=1$. The left side of (8) is at least $2\sqrt{2a_jb_j}$, which is at least $j^{3/2}$ by the table.

For $0<D\le 1$, substitute $u=D^2$. We need $\sqrt{2}(a_ju+b_j)\ge (j-1+u)^{3/2}$. The left side is affine in $u$ and the right side is convex. At $u=0$ the claim follows from $2b_j^2\ge (j-1)^3$. At $u=1$ it follows from $2(a_j+b_j)^2\ge 8a_jb_j\ge j^3$. The inequality therefore holds throughout $[0,1]$.

Together with the strict comparison (7), this proves (6) and finishes the case $k\ge 400$.

#### 5. Reduction to finitely many binomial sums

Now assume $1\le k<400$ and $d\ge 1$. If $d\ge k$, all four tails vanish. Otherwise we can remove both unbounded integer weights from the calculation by grouping values of $d$ that give the same first tail.

##### Integer cutoffs

Let $m$ be the greatest integer at most $d$ with $m\equiv k$ modulo $2$, and put $b=m+2$. Then $0\le m<k$, $m\le d<b$, and $Q(d)=Q(m)$ because the walk is supported on integers of that parity. Define

$$
c_2=\max\{b,\left\lfloor \frac{k}{b}\right\rfloor\},\qquad c_3=\max\{c_2,\left\lfloor \frac{2k+b^2}{2b}\right\rfloor\},\qquad c_4=\max\{c_3,\left\lfloor \frac{2k}{b}\right\rfloor\}.
$$

We verify that each $c_i$ is a lower bound for its corresponding threshold.

- $t_2$  
  By (2) and (3), $t_2\ge d+2\ge b$ and $t_2\ge k/d>k/b$. The inequality $t_2\ge d+2$ uses the hypothesis $K_2\ge 1$.

- $t_3$  
  We have $t_3\ge t_2$ and $t_3\ge k/d+d/2$. If $b^2\le 2k$, the derivative of $k/x+x/2$ is nonpositive for $0<x\le b$, so $t_3\ge k/b+b/2$. If $b^2>2k$, then $k/b+b/2<b\le c_2$, so the additional cutoff is redundant.

- $t_4$  
  By (3), $t_4\ge 2k/d>2k/b$, and the ordering gives $t_4\ge t_3$.

Since $Q$ is nonincreasing, we obtain

$$
\sum_{i=1}^{4}Q(t_i)\le Q(m)+Q(c_2)+Q(c_3)+Q(c_4). \tag{9}
$$

##### The integer comparison

For every nonnegative integer $a$, count sign assignments with $S>a$. If exactly $i$ of the $k$ signs are negative, then $S=k-2i$. Thus $S>a$ means $2i\le k-a-1$, and

$$
T_k(a)=2^kQ(a)=\sum_{i=0}^{\lfloor (k-a-1)/2\rfloor}\binom{k}{i}.
$$

An empty sum equals zero. The subtraction of one retains the strict endpoint even when $a$ is a possible value of $S$. By (9), it suffices to check

$$
T_k(m)+T_k(c_2)+T_k(c_3)+T_k(c_4)<2^{k-1}. \tag{10}
$$

Every admissible pair of leading weights falls into one of these cases. The check on the next page includes every possible $m$ for each $k$, even when no pair realizes that particular interval.

#### 6. Exact verification and conclusion

The Python 3.8+ code below checks (10) with integer arithmetic. It builds the cumulative sums $C[r]$ of the first $r$ binomial coefficients in row $k$. The number of terms in $T_k(a)$ is $\max\{0,\lfloor (k-a+1)/2\rfloor\}$, which explains the index in the function T.

```python
from math import comb

checks = 0

for k in range(1, 400):
    # C[r] = sum of comb(k, i) for 0 <= i < r
    C = [0]
    for i in range(k + 1):
        C.append(C[-1] + comb(k, i))

    # Count sign assignments with S > a
    def T(a):
        return C[max(0, (k - a + 1) // 2)]

    for m in range(k % 2, k, 2):
        b = m + 2
        c2 = max(b, k // b)
        c3 = max(c2, (2*k + b*b) // (2*b))
        c4 = max(c3, 2*k // b)

        total = T(m) + T(c2) + T(c3) + T(c4)
        if total >= 2**(k - 1):
            raise ArithmeticError((k, m))
        checks += 1

print(checks)
```

The program completed without raising an exception and printed 39800. This agrees with the number of pairs in the two loops,

$$
\sum_{k=1}^{399}\lfloor k/2\rfloor=2\sum_{i=1}^{199}i=39{,}800.
$$

##### Conclusion

For $d\ge 1$, the analytic comparison in Section 4 and the finite check in Sections 5 and 6 give strict inequality in (1). Section 2 covers $d<1$, while $k=0$ gives probability zero. Therefore

$$
\Pr(X>\sqrt{2})\le \frac{1}{8},
$$

with equality if and only if $k$ is odd and $(K_1-K_2)^2+2k\le 2(K_1+K_2)$. In particular, for $K_1=K_2=a$, equality holds for precisely the odd integers $k\le 2a$.

---

## Three-weight proof

[Back to contents](#contents)

### The strict Rademacher tail with three integer weights and with a unimodal residual

**21 December 2026 · Proof with an exact finite certificate**

#### Results

1. For three integer weights and $k$ unit signs, the one-sided strict tail above $\sqrt2$ is at most $1/8$. Write $c=K_3$ and $s=\sqrt2N-K_1-K_2$. Equality holds precisely when
   $$
   s<\operatorname{dist}(c,\{-k,-k+2,\ldots,k\}).
   $$
2. The proposed inequality for arbitrary symmetric unimodal laws fails on a lattice. Its left side also needs a correction to give the desired reduction. The corrected inequality holds for continuous centered uniform mixtures and for every Rademacher residual unimodal on a single equally spaced lattice, provided the two conditioned coefficients are the two largest.
3. Two signs suffice to obstruct a common lattice mixture. Three suffice to violate unimodality even if one ignores gaps and examines only the ordered masses.

The finite parts below are reproducible with the accompanying Python 3.8+ program **verify_rademacher.py**. All comparisons use integers or rational numbers. The proof uses the given uniform-mixture representation of the walk.

#### A common estimate for uniform mixtures

Use units in which the grid is $p+2\mathbb Z$, $p\in\{0,1\}$. A centered uniform component has support $\{-m,-m+2,\ldots,m\}$ with $m\equiv p\pmod2$. Write $W=m+1$. If the mixture has variance $K$, then
$$
\mathbb E W^2=3K+1=3L^2,\qquad L=\sqrt{K+1/3}.
$$
Indeed, each component has second moment $(W^2-1)/3$. For $t\ge0$, set
$$
\ell(t)=1+p+2\left\lfloor\frac{t-p}{2}\right\rfloor.
$$
Then $\ell(t)\ge0$, $\ell(t)>t-1$ and, by counting points,
$$
2\Pr(U_m>t)=(1-\ell(t)/W)_+.
$$
Here $x_+=\max(x,0)$. For continuous mixtures of uniforms on $[-W,W]$ take $\ell(t)=t$ and $L=\sqrt K$. At $W=0$ the conditional strict tail at a nonnegative threshold is zero.

Assume $L>0$. For ordered nonnegative thresholds $z_1,\dots,z_n$, put $P_j=\sum_{i=1}^j\ell(z_i)$ and $P_0=0$. To prove that the sum of their one-sided tails is less than $r/2$, it suffices to find $0<u\le r$ such that, whenever $j-r+u>0$,
$$
\frac{P_j}{L}>\frac{2}{3}\frac{(j-r+u)^{3/2}}{\sqrt u}. \tag{1}
$$
In fact, for $W>0$,
$$
\sum_i (1-\ell(z_i)/W)_+
=\max_{0\le j\le n}\left(j-\frac{P_j}{W}\right)
<r-u+\frac{uW^2}{3L^2}.
$$
For each $j$, multiply the desired inequality by $W$ and maximize $(j-r+u)W-uW^3/(3L^2)$. Its maximum on $W\ge0$ is $L$ times the right side of (1) for a positive linear coefficient. Otherwise the cubic is strictly negative at $W>0$. Taking expectations proves the claim. A continuous mixture with an atom at zero still gives strictness if $K>0$ and all thresholds are positive.

##### Checking the numerical constants

Take $\beta,n_0,\eta>0$ and $\lambda\ge0$. Let $D=s/L>0$, $u=\min(U,\beta D^2)$, $0<U\le r$. Suppose $j>r$ and
$$
P_j>V_j-\lambda j,\qquad V_j=A_js+B_jK/s.
$$
Here $A_j,B_j>0$. Write $A=A_j$, $B=B_j$ in this paragraph. If $\sqrt K\ge n_0$ and $1\ge K/L^2\ge\rho>0$, the three sufficient numerical tests are
$$
\begin{aligned}
\left(1-\frac{\lambda j}{2n_0\sqrt{AB}}\right)\rho&>\eta,\\
9\eta^2\beta B^2&\ge4(j-r)^3,\\
9\eta^2 UAB&\ge(j-r+U)^3.
\end{aligned}\tag{2}
$$
Indeed $V_j\ge2\sqrt{ABK}$, so the first test gives $P_j/L>\eta(AD+B/D)$. When $u=U$, use $AD+B/D\ge2\sqrt{AB}$ and the last test. When $u=\beta D^2\le U$, it suffices to show
$$
\eta(Au/\sqrt\beta+B\sqrt\beta)\ge \tfrac23(j-r+u)^{3/2}.
$$
The left side is affine in $u$ and the right side is convex. The middle test gives the endpoint $0$ and the last test gives $U$ by the same arithmetic–geometric mean inequality.

For the lattice tables below use $\rho=1200/1201$, valid for $K\ge400$. All three tests can be checked by substitution. The program checks all 21 rows as well. To test the first line with $f=\lambda j/(2n_0\sqrt{AB})$, it checks $f^2<1$, $y=1+f^2-\eta^2/\rho^2>0$ and $y^2>4f^2$. These are rational tests.

#### 1. Three integer weights

Put $a=K_1$, $b=K_2$, $c=K_3$, $p_0=a+b$, $e=a-b$ and
$$
V=k+c^2,\quad H=\sqrt2N=\sqrt{p_0^2+e^2+2V},\quad
s=H-p_0>0,\quad d=s-c.
$$
Let $Q(t)=\Pr(S>t)$. The ordered thresholds are
$$
d,\quad s+c,\quad H-e-c,\quad H-|e-c|,\quad
H+|e-c|,\quad H+e+c,\quad H+p_0-c,\quad H+p_0+c.
$$
Indeed they arise from the four centers $s,H-e,H+e,H+p_0$ with shifts $\pm c$. The order uses $a\ge b\ge c$. The target is $\sum_i Q(t_i)\le1$, since conditioning gives a factor $1/8$.

Only $t_1=d$ can be negative. This occurs exactly when $e^2+c^2+2k<2p_0 c$. In particular, when $a>b+c$, the threshold for the signs $(+,-,-)$ is $H-a+b+c>0$.

The threshold identities used below follow from $H=(s^2+e^2+2V)/(2s)$. They give
$$
\begin{aligned}
H-e&=s+2b=V/s+(e-s)^2/(2s),\\
H+e&=V/s+(e+s)^2/(2s)\ge V/s+s/2,\\
H+p_0&=(e^2+2V)/s\ge2V/s.
\end{aligned}\tag{3}
$$
Thus all identities are in terms of $s=d+c$ and the weights. In particular $t_3\ge\max(s+c,V/s-c)$.

##### Equality and elementary cases

The first two tails satisfy the exact identity
$$
Q(s-c)+Q(s+c)=1-\Pr(c-s\le S\le c+s). \tag{4}
$$
Both endpoints in the central interval are included. If $s+c\ge k$, all tails after the first vanish, so equality is equivalent to $c-s>k$. If $s<1$, then $t_3\ge V/s-c>k$ since $c^2\ge c$. Equality is again exactly the absence of a walk point in the closed interval of (4).

It remains to show **strict** inequality for
$$
s\ge1,\qquad s+c<k. \tag{5}
$$
The interval then contains a walk point, since its length is at least two and its center is in $[0,k]$. Consequently the complete equality condition will be
$$
\boxed{\quad c>k,\ s<c-k\qquad\text{or}\qquad c\le k,\ c+k\text{ odd},\ s<1.\quad} \tag{6}
$$
In the second alternative $s<1$ is equivalent to $e^2+2(c^2+k)\le2p_0$ by squaring and using integrality. For $k=0$, (6) means $a+b+c>\sqrt{2(a^2+b^2+c^2)}$, which includes $(1,1,1)$. For example, $(a,b,c,k)=(4,4,1,2)$ belongs to the second alternative.

##### Finite proof under (5) for $k\le440$

Let $q=\lfloor s\rfloor$ and $z=q+1$. Thus $1\le c<k$ and $1\le q<k-c$. Define
$$
u_0=\max(q+c,\lfloor V/z\rfloor-c),\quad
v_0=\max(u_0,\lfloor(2V+z^2)/(2z)\rfloor-c),\quad
w_0=\max(v_0,\lfloor2V/z\rfloor-c).
$$
These are lower bounds for $H-e-c,H+e-c,H+p_0-c$, respectively. For the middle bound use (3) and the fact that $V/x+x/2$ is nonincreasing up to $\sqrt{2V}$. If $z^2>2V$, the proposed extra term is smaller than $z-c\le q+c$, so it is redundant. The other bounds follow directly from (3) and ordering.

Let $T(t)=\sum_{i=0}^{\lfloor(k-t-1)/2\rfloor}\binom{k}{i}$ for integer $t$ in the range used here, interpreting an empty sum as zero. This counts exactly the assignments with $S>t$, since $S=k-2i$. The subtraction of one enforces strictness. The sum of the eight probabilities is at most
$$
2^{-k}\sum_{x\in(q-c,u_0,v_0,w_0)}(T(x)+T(x+2c)),
$$
where repeated terms are counted. The following exhaustive check returned **14,100,680** and raised no exception. No bound on $a$ or $b$ is needed.

~~~python
from math import comb
count = 0
for k in range(1, 441):
    P = [0]
    for i in range(k+1):
        P.append(P[-1] + comb(k, i))
    def T(t):
        return P[max(0, (k-t+1)//2)]
    for c in range(1, k):
        V = k+c*c
        for q in range(1, k-c):
            z = q+1
            u = max(q+c, V//z-c)
            v = max(u, (2*V+z*z)//(2*z)-c)
            w = max(v, 2*V//z-c)
            if sum(T(x)+T(x+2*c) for x in (q-c,u,v,w)) >= 2**k:
                raise ArithmeticError((k,c,q))
            count += 1
print(count)
~~~

##### Large walks with $d\ge0$

Take $K=k\ge441$, $L=\sqrt{k+1/3}$, $D=s/L$. We use (1) with $r=2$ and
$$
u=\min(U,2D^2),\qquad
U=\begin{cases}2&c\le3s/7,\\1&c>3s/7.\end{cases}
$$
For $j=1$ a check is needed only if $u>1$. Then $s>L/\sqrt2>14$, and $\ell(d)>d-1\ge4s/7-1>s/2$. The required right side of (1) times $L$ is at most $\sqrt2\,s/3<s/2$, since $u-1\le u/2$ and $u\le2D$.

For $j=2$ we have $P_2>2s-2$ and $P_2\ge2$ since $s+c\ge2$. If $s\ge3$, use $2s-2\ge4s/3\ge2uL/3$. If $s<3$, then $2uL/3\le4s^2/(3L)<2$.

For $j\ge3$ let $T_j=\sum_{i=1}^j t_i$. The two right columns give $(A_j,B_j)$ with $T_j\ge A_js+B_jk/s$.

| $j$ | $T_j$ | $U=2$ | $U=1$ |
|---|---|---|---|
| 3 | $2s+H-e-c$ | $(7/4,1)$ | $(7/4,1)$ |
| 4 | $2s+2H-2\max(e,c)$ | $(2,2)$ | $(2,2)$ |
| 5 | $2s+3H-e-c$ | $(13/4,3)$ | $(13/4,3)$ |
| 6 | $2s+4H$ | $(4,4)$ | $(4,4)$ |
| 7 | $s+6H-c$ | $(95/24,6)$ | $(9/2,6)$ |
| 8 | $8H$ | $(4,8)$ | $(27/5,8)$ |

For row 3 use $c^2/s-c\ge-s/4$. In row 4 both $H-e$ and $H-c$ are at least $k/s$. In row 5 use $3e^2/(2s)-e\ge-s/6$ and $3c^2/s-c\ge-s/12$. Row 6 follows from the formula for $H$. For rows 7 and 8, writing $v=c/s$, the coefficients of $s$ after dropping the $e^2$ terms are $4+6v^2-v$ and $4+8v^2$. Their unrestricted minima are $95/24$ and $4$. For $v>3/7$ the stated improved lower bounds follow by evaluating at $3/7$ and using monotonicity.

Now $P_j>T_j-j$. The table satisfies (2) with
$$
(r,\beta,\eta^2,\lambda,n_0)=(2,2,8/9,1,21).
$$
For instance, the last two tests reduce to $4B_j^2\ge(j-2)^3$ and $8UA_jB_j\ge(j-2+U)^3$. Thus (1) proves the desired strict bound.

##### Large walks with $d<0$

Keep $K=k\ge441$, $L=\sqrt{k+1/3}$ and $D=s/L$. Here $x=c-s>0$ and $Q(d)=1-\Pr(S\ge x)$. We need the remaining seven tails to sum to less than $\Pr(S\ge x)$, which is positive by (5).

A direct quadratic majorant for the original eight tails need not exist. For example, take $a=b=c=8$, $k=20$. Then $H=\sqrt{424}\in(20,21)$. The sum of the eight conditional tails equals $1$ for the component $m=0$ and $(12+3\cdot4)/21=24/21$ for $m=20$. Both components have positive mixture weight. Since $1<3k+1<441$, any affine majorant in $W^2$ has value strictly greater than $1$ at $3k+1$. We first translate the conditional right tail using the binomial mass ratios.

Let $p=k\bmod2$, and let $y$ be the smallest support point at least $x$. Then $p\le y<x+2$. The law of $S-y$ given $S\ge y$ is stochastically dominated by that of $S-p$ given $S\ge p$. Indeed, with $p_z=\Pr(S=z)$ the ratio
$$
p_{z+2}/p_z=(k-z)/(k+z+2)
$$
decreases with $z$. Thus $p_{y+2i}/p_{p+2i}$ is nonincreasing in $i\ge0$ wherever the denominator is positive, extending the numerator by zeros. The same is true after normalization. The average of this normalized ratio under the second law is one, and its average over any upper tail is at most one. This proves the dominance. For $v\ge2$ it follows that
$$
\frac{Q(x+v)}{\Pr(S\ge x)}
\le\frac{Q(v-2+p)}{\Pr(S\ge p)}. \tag{7}
$$
Indeed $S>x+v$ implies $S-y>v-2$ because $y<x+2$.

Set $M=\max(2s,k/s)$. By (3),
$$
t_3-x\ge\max\bigl(2s,(k+x^2)/s\bigr)\ge M.
$$
The differences from $t_3$ of the six thresholds beginning at $t_3$, as a multiset, are $0,2e,2c,2e+2c,2a,2a+2c$. Since $a\ge c>s$, the seven thresholds starting at $t_2$ are bounded from below, after subtracting $x$ and matching terms, by
$$
(v_i)=(2s,M,M,M+2s,M+2s,M+2s,M+4s).
$$
Because $\Pr(S\ge p)\ge1/2$, (7) shows that it suffices to prove $\sum_iQ(v_i-2+p)<1/2$.

Use (1) with $r=1$, $U=1$, $\beta=4$, $u=\min(1,4D^2)$. These translated thresholds are nonnegative and $\ell(v_i-2+p)>v_i-3$. For $j=1$ the rounded length is $p+2\lfloor s\rfloor-1\ge1$. We need it to exceed $2uL/3$.

- If $1\le s\le2$, then $2uL/3\le8s^2/63<1$.
- On $[2,5]$, $2s-3>8s^2/63$ by concavity of the difference and its positive endpoint values.
- For $s\ge5$, $2s-3\ge4s/3\ge2uL/3$ because $u\le2D$.

For $j=2,\ldots,7$, summing the $v_i$ and using $M\ge k/s$ gives $P_j>A_js+B_jk/s-3j$ with the ordered pairs given by
$$
(2,1),\ (2,2),\ (4,3),\ (6,4),\ (8,5),\ (12,6).
$$
These satisfy (2) with $(r,\beta,U,\eta^2,\lambda,n_0)=(1,4,1,49/64,3,21)$. This proves the strict estimate by (1) and (7), completing Task 1 including (6).

#### 2. The four-threshold reduction

In this section we reset notation. Let $a\ge b\ge0$, $a^2+b^2\le1$, $\sigma^2=1-a^2-b^2$, $h=\sqrt2-a-b>0$ and $d=a-b$. Let $R$ be independent of the two conditioned signs, symmetric and of variance $\sigma^2$. The ordered thresholds are
$$
t_1=h,\quad t_2=\sqrt2-d,\quad t_3=\sqrt2+d,\quad t_4=2\sqrt2-h.
$$
The useful constraints, valid also after common rescaling, are
$$
\begin{aligned}
t_2&=h+2b=\sigma^2/h+(d-h)^2/(2h),\\
t_3&=h+2a=\sigma^2/h+(d+h)^2/(2h),\\
t_4&=(d^2+2\sigma^2)/h.
\end{aligned}\tag{8}
$$
Write $q_i=\Pr(R>t_i)$. The desired strict-tail bound for $a\varepsilon_1+b\varepsilon_2+R$ is $\sum_i q_i\le1/2$. Equivalently,
$$
\underbrace{\Pr(|R|\le h)}_{1-2q_1}
\ \ge\ \sum_{i=2}^4\Pr(|R|>t_i). \tag{9}
$$
The question's displayed left side is $\Pr(R\le h)=1-q_1$. It gives a weaker inequality.

##### A counterexample even to the weaker inequality

Take $a=b=1/\sqrt{2627}$ and let $\sqrt{2627}\,R$ be uniform on $\{-75,-45,-15,15,45,75\}$. This is one centered lattice uniform, hence also log-concave on its grid. Its unscaled second moment is
$$
(75^2+45^2+15^2)/3=2625,
$$
so the required normalized variance holds. Multiplying all thresholds by $\sqrt{2627}$ gives $\sqrt{5254}-2,\sqrt{5254},\sqrt{5254},\sqrt{5254}+2$. Because $72^2<5254<73^2$, every threshold lies strictly between $45$ and $75$ in those units. The proposed comparison is $5/6\ge3(1/3)=1$, which is false. Here the half-spacing of the residual is larger than $b$. The law tests precisely the assertion based only on unimodality and the second moment.

Even half-spacing at most $b$ does not suffice for (9) for an arbitrary law. In units before division by $\sqrt{30}$, take the two weights equal to one and use a residual with mass $3/10$ from an atom at zero and $7/10$ from the uniform on $\{-10,-8,\ldots,10\}$. The variance is $(7/10)\cdot40=28$. The four thresholds are $\sqrt{60}-2,\sqrt{60},\sqrt{60},\sqrt{60}+2$. Their one-sided tails sum to $(7/10)(3+2+2+1)/11=28/55>1/2$.

##### Continuous and fine-lattice laws

The corrected inequality (9) holds for any continuous centered uniform mixture. It also holds on a common grid of spacing $2\delta$ if $0<\delta\le\min(h,\sigma/20)$. Variance zero is immediate. In the lattice case divide all quantities by $\delta$ and use $K=\sigma^2/\delta^2\ge400$, $s=h/\delta\ge1$. In the continuous case let $K=\sigma^2$, $s=h$, $L=\sqrt K$.

Use (1) with $r=1$, $u=\min(1,(s/L)^2)$. For $j=1$ the continuous length is $s>2uL/3$. On the grid, if $s\ge3$, then $\ell(s)>s-1\ge2s/3$. If $1\le s<3$, use $\ell(s)\ge1>2s^2/(3L)$. For $j=2,3,4$, (8) gives lower bounds $A_js+B_jK/s$ on the sums of the first $j$ thresholds with
$$
(A_j,B_j)=(1,1),\ (2,2),\ (2,4).
$$
In fact the last two sums are $s+2\sqrt2$ and $4\sqrt2$ in the original units, and $\sqrt2=(h^2+d^2+2\sigma^2)/(2h)$. On the lattice (2) holds with $(r,\beta,U,\eta^2,\lambda,n_0)=(1,1,1,8/9,1,20)$. In the continuous case there is no rounding loss, so $P_j/L\ge A_jD+B_j/D>\sqrt{8/9}(A_jD+B_j/D)$, and the same two endpoint tests apply. This proves (9).

##### All Rademacher residuals unimodal on one common grid

Suppose the residual is an actual finite Rademacher sum with each coefficient of absolute value at most $b$, and its masses are unimodal on one centered grid of spacing $2\delta$. No smallness assumption on $\delta$ is needed here.

Divide by $\delta$. Flipping any one sign changes the sum by twice that coefficient, so all scaled residual weights are integers. Ignore zeros, change signs of weights as necessary, and write these integers as $w_i>0$. Put
$$
K=\sum_iw_i^2,\qquad M=\max_iw_i,\qquad s=h/\delta.
$$
The zero residual is immediate. Otherwise $b/\delta\ge M$, all support points have parity $K$ since $w_i^2\equiv w_i\pmod2$, and the support is in $[-K,K]$ since $\sum_i w_i\le K$.

If $s<1$, the second scaled threshold is at least $K/s>K$, so (9) holds. If $s\ge K$ all tails vanish. If $K\ge400$ and $s\ge1$, we have already proved (9). This leaves $1\le K<400$ and $1\le s<K$.

Let $m$ be the greatest integer at most $s$ of parity $K$ and $z=m+2$. Given a lower bound $B$ for $b/\delta$, define
$$
u_0=\max(m+2B,\lfloor K/z\rfloor),\quad
v_0=\max(u_0,\lfloor(2K+z^2)/(2z)\rfloor),\quad
w_0=\max(v_0,\lfloor2K/z\rfloor).
$$
The four scaled thresholds are bounded below by $(m,u_0,v_0,w_0)$, by (8) and the same decreasing-function argument as in Task 1. Here $B\ge1$ ensures $u_0\ge z$.

**If $M\ge3$**, take $B=3$. Write $C=3K+1$ and $E_i$ for the rounded lengths $\ell$ at the four integer lower bounds. For each pair $(K,m)$ the program finds an integer $v\in[0,24]$ satisfying
$$
24C\left[\sum_i(W-E_i)_+-W\right]\le vW(W^2-C) \tag{10}
$$
for every $W=1+(K\bmod2),3+(K\bmod2),\ldots,K+1$. These are all possible uniform components by the support and parity restrictions. Dividing by $24CW$ and taking expectations proves $2\sum q_i\le1$ since $\mathbb E W^2=C$.

The check considers $K=1,\ldots,399$ and $m=K\bmod2,K\bmod2+2,\ldots,K-2$. It intersects $[0,24]$ with each integer constraint $A\le vB'$ in (10), taking the ceiling $A/B'$ as a lower bound for $B'>0$ and the floor as an upper bound for $B'<0$. At $B'=0$ it checks $A\le0$. All **39,800** intersections were nonempty.

**If $M\le2$**, let $i$ count the ones and $j$ the twos, so $K=i+4j$, $W_0=i+2j$. Use $B=M$. Let $P_l$ be the coefficient of $x^l$ in $(1+x)^i(1+x^2)^j$. Then $P_l$ counts sign assignments of value $W_0-2l$. Set $C_r=\sum_{l<r}P_l$ for $r\ge0$. For each of the four lower bounds $t$, the exact number of assignments exceeding $t$ is
$$
C_{\max(0,\lfloor(W_0-t+1)/2\rfloor)}.
$$
The verifier forms the coefficients by adding shifted copies of the current coefficient array. It checks that twice the sum of the four counts is at most $2^{i+j}$, for $0\le j\le99$, $0\le i<400-4j$ and all the indicated $m$. All **2,676,500** comparisons passed. This finishes the corrected reduction for every fixed-grid unimodal Rademacher residual.

For the original vector, the excluded endpoint $h=0$ forces $a=b=1/\sqrt2$ and zero residual by equality in Cauchy–Schwarz. The strict tail there is zero. A single nonzero coefficient is also immediate.

##### If the mesh restriction alone is intended in Task 2

For completeness, the *weaker* inequality as written does hold for every common-lattice unimodal law when its half-spacing $\delta$ is at most $b$. This distinguishes the two possible meanings of “two largest” in the absence of a residual sign representation.

Scale by $\delta$ as before, put $K=\sigma^2/\delta^2$, $s=h/\delta$ and allow $K$ to be real. We need $q_1+2q_2+2q_3+2q_4\le1$. For $K\ge400$ and $s\ge1$, the fine-lattice proof applies. For $K\ge400$ and $s<1$, the last three thresholds exceed $K$, and the left side is at most $1/2+3/K$ by symmetry and the second moment. For $K<400$, $s\ge40$, the bound is $7K/(2s^2)<1$ by the same argument.

For $K<400$, $s<40$, put $n=\lfloor K\rfloor$, $C=3n+4$ and take the greatest grid point $m\le s$, so $-1\le m\le39$ and $p=m\bmod2$. Use the preceding cutoffs with $K$ replaced by $n$, $B=1$ and $m+2B$ replaced by $\max(m,0)+2$. These are valid for the last three thresholds by (8), since $s>0$, $s<m+2$ and $b/\delta\ge1$. The first rounded length is $m+1$ even when $m=-1$. Denote the other three lengths at the cutoffs by $E_2,E_3,E_4$.

For every one of the **16,400** pairs $(n,m)$ the program verifies that some $v\in\{3,5,6\}$ satisfies
$$
3C\left[(W-m-1)_++2\sum_{i=2}^4(W-E_i)_+\right]
\le W\bigl(6C+v(W^2-C)\bigr)
$$
for $W=1+p,3+p,\ldots$ below $100$. For $W\ge100$ this follows from $C\le1201$ and $6+3(10000/1201-1)>21$, since the bracket is at most $7W$. Dividing by $6CW$ and using $\mathbb E W^2=3K+1<C$ proves the weaker inequality. The second counterexample above shows why this observation alone cannot establish (9).

#### 3. Minimal counterexamples to unimodality

For a fixed centered grid of spacing $2\delta$, include zero masses at every missing grid point. Require masses to be nonincreasing with distance from the origin. This is equivalent to a mixture of nested grid uniforms. One direction follows by adding their masses. For the other, write $p_m$ for the mass at $m\delta$, take the nonnegative weights $(m+1)(p_m-p_{m+2})$ and telescope over the allowed parity. This common grid supplies the same rounding function for all components.

**Failure of a common grid mixture occurs at two signs.** The weights $(3,1)$ give support $-4,-2,2,4$, with all four masses $1/4$. The successive gaps are $2,4,2$. No equally spaced grid can have this support as a contiguous centered interval. Equivalently, any grid containing these points has spacing at most two and must contain a missing point between $-2$ and $2$. One sign is itself uniform on a centered pair.

**Failure of unimodality even on the ordered support occurs at three signs.** The weights $(3,1,1)$ give support $-5,-3,-1,1,3,5$ and respective counts $1,2,1,1,2,1$ out of eight. The mass at $3$ exceeds that at $1$. With two nonzero signs the four masses are equal for unequal absolute weights, and equal absolute weights give counts $1,2,1$. Zero weights do not affect the distribution. Thus three is minimal under this weaker definition.

Dividing either example by its Euclidean norm preserves the obstruction. To realize the examples as residuals after removing two largest coefficients, prepend two weights of size three and then normalize. Allowing a different grid for every component would admit every symmetric law by mixing the centered pairs $\{-x,x\}$, but would remove the common rounding function needed above.

#### Verification record

Run **python3 verify_rademacher.py**. The expected output is

~~~text
check_tables 21 passed
check_three_weights 14100680 passed
check_lattice_envelopes 39800 passed
check_ones_and_twos 2676500 passed
check_weak_inequality 16400 passed
~~~

The finite parts are exhaustive computer-assisted checks. No numerical approximation, simulation, or normal approximation is used.

---

## Three-weight verifier

[Back to contents](#contents)

**verify_rademacher.py**

```python
"""Exact checks for the three-weight and lattice-unimodality proofs.
Run with Python 3.8 or newer. Only standard library modules are needed.
The code uses explicit exceptions so it also works with python -O.
"""

from fractions import Fraction as F
from itertools import accumulate
from math import comb


def check_tables():
    # Each group gives (r, beta, U, eta^2, loss, lower bound on sqrt(K),
    # lower bound on K/L^2, first j, sequence of (a_j,b_j)).
    pos = [(F(7, 4), 1), (2, 2), (F(13, 4), 3), (4, 4)]
    groups = [
        (2, 2, 2, F(8, 9), 1, 21, F(1200, 1201), 3,
         pos + [(F(95, 24), 6), (4, 8)]),
        (2, 2, 1, F(8, 9), 1, 21, F(1200, 1201), 3,
         pos + [(F(9, 2), 6), (F(27, 5), 8)]),
        (1, 4, 1, F(49, 64), 3, 21, F(1200, 1201), 2,
         [(2, 1), (2, 2), (4, 3), (6, 4), (8, 5), (12, 6)]),
        (1, 1, 1, F(8, 9), 1, 20, F(1200, 1201), 2,
         [(1, 1), (2, 2), (2, 4)]),
    ]
    rows = 0
    for r, beta, cap, eta2, loss, root, ratio, start, pairs in groups:
        for j, (a, b) in enumerate(pairs, start):
            # f^2 = (loss*j/(2*root*sqrt(a*b)))^2.
            # Check (1-f)*ratio > eta via 1+f^2-eta^2/ratio^2 > 2f.
            f2 = F((loss*j)**2, 4*root**2) / (a*b)
            y = 1 + f2 - eta2/ratio**2
            if not (f2 < 1 and y > 0 and y*y > 4*f2):
                raise ArithmeticError(("rounding", r, beta, cap, j))
            if 9*eta2*beta*b*b < 4*(j-r)**3:
                raise ArithmeticError(("left endpoint", r, beta, cap, j))
            if 9*eta2*cap*a*b < (j-r+cap)**3:
                raise ArithmeticError(("right endpoint", r, beta, cap, j))
            rows += 1
    return rows


def check_three_weights():
    count = 0
    for k in range(1, 441):
        P = [0]
        for i in range(k+1):
            P.append(P[-1] + comb(k, i))

        def T(t):
            return P[max(0, (k-t+1)//2)]

        limit = 1 << k
        for c in range(1, k):
            V = k+c*c
            for q in range(1, k-c):
                z = q+1
                u = max(q+c, V//z-c)
                v = max(u, (2*V+z*z)//(2*z)-c)
                w = max(v, 2*V//z-c)
                total = (T(q-c)+T(q+c)+T(u)+T(u+2*c)
                         +T(v)+T(v+2*c)+T(w)+T(w+2*c))
                if total >= limit:
                    raise ArithmeticError(("three weights", k, c, q))
                count += 1
    return count


def cuts(K, m, M):
    # Four lower bounds for thresholds in the common lattice units.
    z = m+2
    u = max(max(m, 0)+2*M, K//z)
    v = max(u, (2*K+z*z)//(2*z))
    return m, u, v, max(v, 2*K//z)


def check_lattice_envelopes():
    count = 0
    for K in range(1, 400):
        C = 3*K+1
        for m in range(K%2, K, 2):
            L = [t+1-(t-K)%2 for t in cuts(K, m, 3)]
            low, high = 0, 24
            for R in range(1+K%2, K+2, 2):
                total = sum(max(0, R-e) for e in L)
                A, B = 24*C*(total-R), R*(R*R-C)
                # Intersect the integer interval with A <= slope*B.
                if B > 0:
                    low = max(low, -((-A)//B))
                elif B < 0:
                    high = min(high, A//B)
                elif A > 0:
                    raise ArithmeticError(("zero denominator", K, m, R))
            if low > high:
                raise ArithmeticError(("empty interval", K, m))
            count += 1
    return count


def add_sign(P, w):
    return [x+y for x, y in zip(P+[0]*w, [0]*w+P)]


def check_ones_and_twos():
    count = 0
    base = [1]
    for j in range(100):
        P = base
        for i in range(400-4*j):
            K = i+4*j
            M = 2 if j else 1
            W = i+2*j
            C = [0]+list(accumulate(P))
            for m in range(K%2, K, 2):
                total = sum(C[max(0, (W-t+1)//2)] for t in cuts(K, m, M))
                if 2*total > C[-1]:
                    raise ArithmeticError(("ones and twos", i, j, m))
                count += 1
            P = add_sign(P, 1)
        base = add_sign(base, 2)
    return count


def check_weak_inequality():
    # Optional result for the one-sided left side and lattice half-mesh <= b.
    count = 0
    for n in range(400):
        C = 3*n+4
        for m in range(-1, 40):
            p = m%2
            L = [t+1-(t-p)%2 for t in cuts(n, m, 1)[1:]]

            def valid(R, u):
                total = max(0, R-m-1)+2*sum(max(0, R-e) for e in L)
                return 3*C*total <= R*(6*C+u*(R*R-C))

            if not any(all(valid(R, u) for R in range(p+1, 100, 2))
                       for u in (3, 5, 6)):
                raise ArithmeticError(("weak inequality", n, m))
            count += 1
    return count


if __name__ == "__main__":
    for function, expected in [
        (check_tables, 21),
        (check_three_weights, 14100680),
        (check_lattice_envelopes, 39800),
        (check_ones_and_twos, 2676500),
        (check_weak_inequality, 16400),
    ]:
        actual = function()
        if actual != expected:
            raise ArithmeticError((function.__name__, actual, expected))
        print(function.__name__, actual, "passed", flush=True)
```

---

## Two-block verifier

[Back to contents](#contents)

**verify_two_blocks.py**

This standalone script collects the five checks from the two-value argument. The polynomial check is included in the [small-coefficient section](#small-coefficients).

```python
"""Exact checks for Rademacher peeling and two integer-valued blocks.

Run this file with Python 3.8 or newer. No third-party dependencies.
All failures raise exceptions even when run with python -O.
"""
from math import comb, isqrt
from itertools import accumulate


def check_one_below():
    """m=1, h<A and h+A<k, for 1<=k<=440. q=floor(h)<A."""
    count = 0
    for k in range(1, 441):
        P = list(accumulate([0]+[comb(k,i) for i in range(k+1)]))
        def T(t):
            return P[max(0, (k-t+1)//2)]
        limit = 1 << k
        for A in range(2, k):
            V = k+A*A
            for q in range(1, min(A,k-A)):
                z = q+1
                u = max(q+A, V//z-A)
                v = max(u, (2*V+z*z)//(2*z)-A)
                w = max(v, 2*V//z-A)
                if (T(q-A)+T(q+A)+T(u)+T(u+2*A)
                    +T(v)+T(v+2*A)+T(w)+T(w+2*A)) >= limit:
                    raise ArithmeticError(("one below", k, A, q))
                count += 1
    return count


def check_direct():
    """1<=h/A<8, m+k/A^2<16, 2<=A<=6."""
    def add_sign(P, step):
        return [x+y for x,y in zip(P+[0]*step, [0]*step+P)]
    count = 0
    for A in range(2, 7):
        base = [1]
        for m in range(1, 16):
            base = add_sign(base,A)
            P = base
            for k in range(A*A*(16-m)):
                V = m*A*A+k
                G = m*A+k
                C = [0]+list(accumulate(P))
                def T(t):
                    return C[max(0, (G-t+1)//2)]
                for q in range(A-1+(A-1+V)%2, 8*A, 2):
                    z = q+2
                    u = max(q+2*A,V//z)
                    v = max(u,(2*V+z*z)//(2*z))
                    w = max(v,2*V//z)
                    if 2*(T(q)+T(u)+T(v)+T(w)) > C[-1]:
                        raise ArithmeticError(("direct", m, A, k, q))
                    count += 1
                P = add_sign(P,1)
    return count


def check_below():
    """Check all h<A, 1<h<k, 1<=k<400 comparisons for m>=2."""
    count = 0
    for k in range(1, 400):
        P = list(accumulate([0] + [comb(k, i) for i in range(k+1)]))

        def T(t):
            return P[max(0, (k-t+1)//2)]

        p = k % 2
        J = T(p-1)
        for q in range(1, k):
            z = q+1
            C = (1 << k) - 2*T(q)
            u = max(q, k//z)
            w = max(u, (2*k+z*z)//(2*z))
            if 343*C < 64*(8*T(u)+7*T(w)):
                raise ArithmeticError(("m=2", k, q))
            if 4*C < 5*T(k//z):
                raise ArithmeticError(("even m>=4", k, q))

            a, b = (2, 3) if 2*z >= k or (k, q) == (6, 1) else (16, 15)
            if b*(J-T(2*q-2+p)) < a*T(k//z-2+p):
                raise ArithmeticError(("odd m>=3", k, q))
            if (k, q) == (6, 1) and 15*(T(1)-T(2)) < 16*T(3):
                raise ArithmeticError(("odd m>=3, A=2", k, q))
            count += 1
    return count


def block_cover(m, min_K, max_K, max_s, v):
    """Cover min_K<=K<=max_K, 1<=s<=max_s, 256/A<=v."""
    D, B = 256, 4096
    mass = 2**m
    atoms = [((2*j-m)*D, comb(m,j)) for j in range(m+1)]

    def certify(k, K, s, S, branch):
        # [k/D,K/D] x [s/D,S/D]. All threshold variables in units of 1/D.
        z = max(s+2*D, D*k//S)
        y = max(z, D*k//S+s//2, isqrt((2*k+4*D)*D))
        if branch == 1:
            z = max(z,4*D)
        if branch == 2:
            if z >= 4*D:
                return True
            d = max(0, s-isqrt((8*S-2*k)*D)-1)
            y = max(y, z+2*d, D*k//S+s//2+d+d*d//(2*S))
        # Two alternative ways to cover a box by two branches.
        # Branches 1/2 split at t2=4. Branches 3/4 split at d=s_true/3.
        if branch == 3:
            z=max(z,D*k//S+2*s//9)
        if branch == 4:
            y=max(y,D*k//S+8*s//9,z+2*s//3)
        y = max(y,z)
        w = max(y+2*D, 2*D*k//S)
        C = 3*(K-m*D)*D + v*v
        slope = 0
        jumps = {}
        for j,p in atoms:
            e = [q-j-v if q<j else max(0,q-j-v) for q in (s,z,y,w)]
            if max(s+w,z+y) >= 2*j or j*j <= (2*k+4*D)*D:
                for i in range(2):
                    if e[i]+e[3-i] < 0:
                        e[i] = e[3-i] = 0
            for h in e:
                if h <= 0:
                    slope += p
                if h < 0:
                    slope += p
                    jumps[-h] = jumps.get(-h,0)-p
                if h > 0:
                    jumps[h] = jumps.get(h,0)+p

        # Bounds on n from 0+ and each breakpoint. Require 1 <= n <= B.
        low, high = 1, B*(mass-slope)//mass
        if high < low:
            return False
        pieces = []
        base = left = 0
        for x in sorted(jumps):
            a = B*C*((slope-mass)*x + base)
            b = mass*x*(x*x-C)
            if b > 0:
                low = max(low, -((-a)//b))
            elif b < 0:
                high = min(high, a//b)
            elif a > 0:
                return False
            if low > high:
                return False
            pieces.append((left,x,(slope-mass)*B*C,base*B*C))
            slope += jumps[x]
            base -= x*jumps[x]
            left = x
        pieces.append((left,None,(slope-mass)*B*C,base*B*C))

        # Check stationary points of cubic on every open interval.
        while low <= high:
            n = (low+high)//2
            N = n*mass
            for x,y,P,F in pieces:
                T = P+N*C
                if T <= 3*N*x*x or (y is not None and T >= 3*N*y*y):
                    continue
                if F > 0 or 4*T**3 > 27*N*F**2:
                    if T <= 3*N*C:
                        high = n-1
                    else:
                        low = n+1
                    break
            else:
                return True
        return False

    pending = [(min_K*D,max_K*D,D,max_s*D)]
    count = 0
    while pending:
        k,K,s,S = pending.pop()
        if certify(k,K,s,S,0) or (certify(k,K,s,S,3) and certify(k,K,s,S,4)) or (
            certify(k,K,s,S,1) and certify(k,K,s,S,2)
        ):
            count += 1
            continue
        if K-k <= 1 and S-s <= 1:
            raise ArithmeticError(("uncovered box",m,k,K,s,S))
        if K-k > 1 and (S-s <= 1 or (K-k)*D > (S-s)*isqrt(k*D)):
            mid = (k+K)//2
            pending.extend([(mid,K,s,S),(k,mid,s,S)])
        else:
            mid = (s+S)//2
            pending.extend([(k,K,mid,S),(k,K,s,mid)])
    return count

def check_upper_large():
    return sum(block_cover(m, max(16,m), 400, 40, 128) for m in range(1,400))


def check_upper_small():
    return sum(block_cover(m, m, 16, 8, 37) for m in range(1,16))

if __name__ == "__main__":
    for test in [check_one_below, check_below, check_direct,
                 check_upper_small, check_upper_large]:
        print(test.__name__, test(), "passed", flush=True)
```

---

## Literature report

[Back to contents](#contents)

### The strict Rademacher tail at √2

**Literature referee report · 20 December 2026 · New York**  
Priority window since the 19 December review. Final cross-checks continued after midnight on 21 December. Read-only review of the literature, claims and public registries. No proof search, simulation, certificate execution or formal verification.

#### 1. Verdict

**(c) Apparently open, with partial results.** I found neither a verified proof nor a counterexample, including in the priority window. Coverage of native indexes was incomplete.  
**Strongest unrestricted strict upper bound located at this point** — Keller & Klein, [Theorem 1.2 and (1)–(2), p. 2](https://arxiv.org/pdf/2006.16834#page=2). For every finite unit-variance Rademacher sum, $P(|X|\le1)\ge1/2$, hence $P(X>t)\le1/4$ for every $t\ge1$. They establish sharpness on $[1,\sqrt2)$, which excludes √2.  
The exact $1/8$ is [Hollom & Portier, journal Conjecture 6.1, p. 21](https://onlinelibrary.wiley.com/doi/pdf/10.1002/rsa.70024#page=21). Published normal approximation bounds suffice in restricted regimes. The directly targeted Barritz claims are AI-assisted, partial and independently unverified.

#### 2. Source table

**Reading key.** $X=\sum a_i\varepsilon_i$ with independent fair signs. **U** means all finite dimensions $n\ge1$, real coefficients, $\sum a_i^2=1$, allowing zeros and ties unless a row says otherwise. Removing zero terms, absorbing signs and sorting gives $a_1\ge\cdots\ge a_m>0$. Set $M=\max|a_i|$, $\rho=\sum|a_i|^3$, $r=\sqrt2$, $s=\sqrt3$, $Z\sim N(0,1)$, $\Phi$ its CDF, $\phi$ its density and $I=1-\Phi$. **U≤** allows squared norm at most one. No U result is normalized by the sum of absolute weights. “Closed” on a slab includes both boundary hyperplanes. One-sided and two-sided events are written explicitly.

The table has 83 rows. For the main comparisons read H1–H2, K1–K2, P1–P3, B1 and E1–E2. The Barritz manuscript and its records appear under Bz1–Bz4. The [exact texts](#24-hollomportier-publication-changes-and-computation), [Keller–Klein audit](#25-kellerklein-exact-statements-and-endpoint-audit), [comparison tables](#3-convention-comparison) and [search log](#6-search-log) can be read independently.

Pages are printed PDF pages unless identified as reprint pages. HTML, code and abstract records have no fixed pages, so the table gives the visible heading, equation, declaration or record instead. The source ID also identifies the row in subsequent tables. Multiple views of the same edition appear together. An abstract-only or index-only row documents only what was visible there. An inaccessible item is listed separately in §7.

##### 2.1 Primary texts, versions and close comparisons

| URL | Title | Authors | Version / date | Page | Theorem / item | Statement or finding | Normalization and endpoints | Relevance |
|---|---|---|---|---|---|---|---|---|
| [H1](https://arxiv.org/pdf/2306.07811) · [record](https://arxiv.org/abs/2306.07811) | Tight lower bounds for anti-concentration of Rademacher sums and Tomaszewski’s counterpart problem | Lawrence Hollom, Julien Portier | arXiv 2306.07811v1, 13 Jun 2023 | 1–3, 22–23 | Thm 1.1, §6 Problem 6.1, Conj 6.2 | Exact infimum of P(∣X∣≥y) for y≥0. The supremum F(x)=sup P(X>x) is conjectured to have the three values below. | U, inclusive two-sided lower vs strict one-sided upper | Exact question in first branch. |
| [H2](https://onlinelibrary.wiley.com/doi/pdf/10.1002/rsa.70024) · [DOI](https://doi.org/10.1002/rsa.70024) · [HTML](https://onlinelibrary.wiley.com/doi/10.1002/rsa.70024) | Tight Anti-Concentration of Rademacher Sums | Hollom, Portier | Random Structures & Algorithms 67(1), e70024, 1 Aug 2025 | 1–2, 7–8, 21–25 | Thms 1.1–1.3, Lem 3.6, §6 Problem 1, Conj 6.1, Thms 6.2–6.4, App A | Same F and conjecture. Lower envelope attained with 1, 2, 3, 5, 6 or 7 equal nonzero weights. At y=1 the lower bound is 7/32. | U after deletion of zeros, positive weights. Separate vector extension. | Journal control text. |
| [HG](https://github.com/LawrenceHollom/rademacher-prod) | rademacher-prod | LawrenceHollom, companion to H1 | main, inspected 20 Dec 2026 | HTML | README, Using the code, Syntax, Enforcing manual bounds | Rust implementation, generator, lookup and case runner. README reports 42 input files. | README writes P(X≤s√Var X)≥p. See caveat below. | Scope of computer work. |
| [HC](https://github.com/LawrenceHollom/rademacher-prod/blob/main/CITATION.cff) | rademacher-prod / CITATION.cff | Lawrence Hollom | v1.0.0, placeholder release date | HTML | citation fields | Names Hollom and records a software version. No result stated. | No tail | Software attribution only. |
| [K1](https://arxiv.org/pdf/2006.16834) · [record](https://arxiv.org/abs/2006.16834) | Proof of Tomaszewski’s Conjecture on Randomly Signed Sums | Nathan Keller, Ohad Klein | arXiv 2006.16834v4, 3 Aug 2021, v1 30 Jun 2020 | 2–11, 14–15, 18–25, 28, 35–39, 40–49 | Thms 1.2, 3.1, Prop 4.2, Apps A.6, B, §9 Problem 9.1 | P(∣X∣≤1)≥1/2, P(X>t)≤1/4 for t≥1, F(t)=1/4 on [1,r). Detailed statements in §2.5. | U, comparisons also homogeneous | Strongest uniform strict upper bound located. |
| [K2](https://www.sciencedirect.com/science/article/pii/S0001870822003759) | Proof of Tomaszewski’s conjecture on randomly signed sums | Keller, Klein | Advances in Mathematics 407, 108558, 8 Oct 2022, doi 10.1016/j.aim.2022.108558 | HTML §§1–4, 9 | Thms 1.2, 3.1, 4.1, Props 4.2–4.4, Lem 4.6, (33)–(38), (50) | Same central theorem and segment and smoothing bounds. C≤0.5583 in the Berry–Esseen discussion. | U, CDF ≤ and strict right complement | Sharper C than v4. §3 points to [31, App A.6]. |
| [KC](https://github.com/ohadkel/tomaszewski-problem/blob/master/formal_verification.py) | tomaszewski-problem / formal_verification.py | ohadkel | master, inspected 20 Dec | HTML source | integrate, prawitz_bound2 | Numerical Python verification routines for the smoothing estimate. | CDF estimates with input parameters | No Lean proof inferred from filename. |
| [D1](https://arxiv.org/pdf/2104.10005) | Probability Mass of Rademacher Sums Beyond One Standard Deviation | Vojtěch Dvořák, Ohad Klein | v4, 28 Jul 2022 | 2, 11–13 | Thms 1.1–1.3, (12)–(13) | One-sided lower bounds 6/64 at ≥1, 1/16 at >1 with two positive weights, 1/4 at >0.35. D includes 1.42. | Thresholds in standard deviations, finite sums | Opposite direction, computational precursor. |
| [DC](https://github.com/ohadkel/oleszkiewicz-problem) | oleszkiewicz-problem | ohadkel, credited to Dvořák and Klein by HG | inspected 20 Dec | HTML | repository root | Numerical companion for the lower-tail problem cited by HG. | D1 context | Earlier implementation. |
| [P1](https://arxiv.org/pdf/1204.1761) · [record](https://arxiv.org/abs/1204.1761) | On the supremum of the tails of normalized sums of independent Rademacher random variables | Iosif Pinelis | v1, 8 Apr 2012, Statistics & Probability Letters 99 (2015), 131–134 | 1–5 | (1)–(8), Prop 1, (12) | The supremum of P(X≥x) can exceed the supremum over equal nonzero weights. Explicit witness at √(37/5). | Unit ℓ² sequences, inclusive one-sided | Refutes a general extremizer conjecture. |
| [P2](https://arxiv.org/pdf/1007.2137) | An asymptotically Gaussian bound on the Rademacher tails | Pinelis | v3, 18 Jul 2011 | 2, 4–5 | Thm 1.1 (1.7)–(1.8), Cor 1.4 | P(X≥x)≤I(x)+Cφ(x)/(9+x²) for x>0. Extension to orthant symmetry. | U and self-normalized sums, inclusive | Separate quantitative result. |
| [B1](https://arxiv.org/pdf/1307.3451) | A tight Gaussian bound for weighted sums of Rademacher random variables | V. K. Bentkus, D. Dzindzalieta | Bernoulli 21(2), 1231–1237, 2015, doi 10.3150/14-BEJ603, v2 1 Jun 2015 | electronic reprint 1–3 | Thm 1.1 (1.1), (1.3), Lem 2.1 (2.3)–(2.4), (2.6)–(2.7) | P(X≥x)≤I(x)/(4I(r)) for every real x. Equality at x=r for two equal weights. | U≤, inclusive one-sided | Optimal multiplicative Gaussian factor. |
| [Z1](https://link.springer.com/article/10.1007/s10986-014-9252-x) | A note on random signs | Dainius Dzindzalieta | Lithuanian Mathematical Journal 54, 403–408, 20 Nov 2014 | publisher abstract, article starts 403 | unnumbered abstract display | P(X≥x)≤1/4+(1−√(2−2/x²))/8 for 1<x≤r. | U≤, including infinite series, inclusive | Includes right endpoint. |
| [Z2](https://www.mii.lt/files/doc/lt/doktorantura/apgintos_disertacijos/mii_dis_2014_dzindzalieta.pdf) | Tight Bernoulli Tail Probability Bounds | Dainius Dzindzalieta | Vilnius University PhD, 2014 | 30–31 | Thms 11–12, (3.1.3), (3.1.7)–(3.1.8) | Gaussian factor as B1. The smaller interval formula from Z1 is stated only for 1<x<r. | U≤, inclusive | Right endpoint excluded in Thm 12. |
| [Z3](https://www.mii.lt/files/doc/lt/doktorantura/apgintos_disertacijos/mii_dis_san_2014_dzindzalieta.pdf) | Tiksliosios Bernulio tikimybių nelygybės | Dainius Dzindzalieta | Vilnius dissertation summary, 2014 | 9 | Thms 8–9, Lem 10 | Same two comparisons and a weighted Chebyshev inequality. | U≤, inclusive, second formula on (1,r) | Independent check of printed interval. |
| [E1](https://arxiv.org/pdf/2508.13226v1) · [record](https://arxiv.org/abs/2508.13226v1) · [HTML](https://arxiv.org/html/2508.13226v1) | Worst-case Nonparametric Bounds for the Student T-statistic | David Edelman | 2508.13226v1, 17 Aug 2025 | 1, 3–4 | Thm 1 (4), Lem 1 (6), Cor 1 (7), Thm 2 (8) | Claims a maximum over k equal nonzero weights for each threshold, also after strict atom correction. Claims eventual stabilization. | U, nonnegative, ≥ and > separately | Main result refuted. See §4. |
| [E2](https://arxiv.org/pdf/2508.13226v2) · [record](https://arxiv.org/abs/2508.13226) · [HTML](https://arxiv.org/html/2508.13226v2) · [latest](https://arxiv.org/pdf/2508.13226) | Worst-case Nonparametric Bounds for the Student T-statistic | David Edelman | 2508.13226v2, 2 Sep 2025, cover 3 Sep | 1, 3–6, 8, 11 | (1)–(3), Thm 1, Lem 1, (5)–(7), §3, §5, [7] | Replaces raw tail maximum by a mid-quantile extremum. Again claims a sparse equal-weight optimizer. | U, half of equality mass, also continuous application | Proof challenged. Different objective. |
| [P3](https://arxiv.org/pdf/2509.02410) · [record](https://arxiv.org/abs/2509.02410) | Comment on “Worst-case Nonparametric Bounds for the Student T-statistic”, arXiv:2508.13226 | Iosif Pinelis | 2509.02410v3, 5 Sep 2025, v1 2 Sep, v2 3 Sep | 1–2 | unnumbered comment, refers to E1 Lem 1 (12) and E2 Lem 1 | Rejects v1 main result, identifies defects in v2 proof. | U, distinguishes discrete tails and quantiles | No replacement sharp bound at r. |
| [L1](https://almostsuremath.com/2023/10/08/rademacher-concentration-inequalities/) | Rademacher Concentration Inequalities | George Lowther | Almost Sure, 8 Oct 2023, updated 12 Oct | HTML, Concentration Bounds and Combined Bounds | Conjs 5, 7, 9, Lemmas 6, 8 | Conj 7 line 2 is P(∣X∣≤r)≥3/4. Conj 9 gives P(X≥−r)≥7/8. Lem 6 lists extremal candidates. | Unit variance, series permitted, closed | Exact restatement. Blog, unconfirmed as independent research. |
| [L2](https://almostsuremath.com/2023/10/21/tomaszewskis-conjecture/) | Tomaszewski’s Conjecture | George Lowther | Almost Sure, 21 Oct 2023 | HTML opening | (2)–(3) | Discusses the half-mass problem at one standard deviation. | Unit variance, closed central event | Exposition. |
| [L3](https://mathoverflow.net/questions/366894/a-rademacher-root-7-anti-concentration-inequality) | A Rademacher ‘root 7’ anti-concentration inequality | George Lowther | MathOverflow 366894, 29 Jul 2020, edited 13 May 2021 | HTML question | (*) | Asks for P(∣X∣≥1/√7)≥1/2. Numerical search discussion concerns this inequality. | Unit ℓ² series, two-sided inclusive lower | Different question. |

##### 2.2 Adjacent results and citing papers

| URL | Title | Authors | Version / date | Page | Theorem / item | Statement or finding | Normalization and endpoints | Relevance |
|---|---|---|---|---|---|---|---|---|
| [M1](https://arxiv.org/pdf/1404.7657) | On normal approximations to symmetric hypergeometric laws | Lutz Mattner, Jona Schulz | v1, 30 Apr 2014 | 5 | Thm 1.3 (11)–(14) | Symmetric binomial special case gives Kolmogorov error less than 1/√(2πk) for k signs. | k equal weights, centered and standardized, CDF and left limit | Applies for large equal support. |
| [M2](https://arxiv.org/pdf/1210.1059) · [record](https://arxiv.org/abs/1210.1059) | Sharp upper bounds for the deviations from the mean of the sum of independent Rademacher random variables | Harrie Hendriks, Martien C. A. van Zuijlen | 3 Oct 2012 | 2–3 | (2), Thm 1, Cor 2 | Block minima of P(∣Σ εᵢ∣≤ξ√n) for 0<ξ≤1. At ξ=1 it is ≥1/2 for n≥2. | Equal weights, closed | Range stops at 1. |
| [M3](https://arxiv.org/pdf/1910.11312) | Some explorations on two conjectures about Rademacher sequences | Ze-Chun Hu, Guolie Lan, Wei Sun | v1, 24 Oct 2019 | 8, 11 | Thms 2.6, 3.1 | Equivalent pairing into pairs with product of absolute sums ≤1. Hitczenko–Kwapień bound ≥7/32 for n≤7. | U, closed unit slab or two-sided inclusive outside 1 | Pairing is equivalent to the threshold-1 theorem. |
| [M4](https://arxiv.org/abs/2310.14878) | A note on the Hitczenko-Kwapien conjecture about a Rademacher sequence | Shi-Zhen Liu, Ze-Yu Tao, Ze-Chun Hu | v2, withdrawn 25 Oct 2023 | HTML | withdrawal and abstract | Claim for n=8 of P(∣X∣≥‖a‖₂)≥7/32. Withdrawal says others solved it. | Homogeneous, inclusive | Withdrawn. |
| [M5](https://aps.ecnu.edu.cn/en/article/pdf/preview/10.12460/j.issn.1001-4268.aps.2024.2022121.pdf) | Improved Berry-Esseen Bound for Rademacher Sum | Li Ma, Liu Ye, Xin-Fang Han | Chinese J. Appl. Probab. Stat. 40(6), Dec 2024 | 910–912 | Thm 1 (1) | For x≥0, P(X≤x)−Φ(x)≤Φ(M)−1/2. For x≤0 reverse the CDF difference. | U, n≥2, positive weights, 2ⁿ distinct values, M≥Φ⁻¹(0.75). Also states (1) if the ordered value x at index 2^(n−2)+1 is ≥−M. | Displayed positive-x direction gives a lower tail estimate. Only opening pages accessible. |
| [M6](https://arxiv.org/pdf/1111.6332) | Optimal probability inequalities for random walks related to problems in extremal combinatorics | D. Dzindzalieta, T. Juškevičius, M. Šileikis | v2, 4 Jan 2012 | 1–2 | Thm 1.1 (1.3) | For x>0 compare the inclusive right tail with a simple sign walk of length n or n−1 according to parity. | Independent symmetric increments bounded by 1, no variance constraint | Equal-walk comparison with a different constraint. |
| [M7](https://arxiv.org/pdf/2109.06371) | Tail bounds for empirically standardized sums | Guenther Walther | v3, 19 Mar 2022 | 1–2 | abstract, Thm 1 | Empirical standardization includes Studentized contrasts for i.i.d. normal observations and other families. | Data-dependent scales, normal contrast in Thm 1 | Different statistic. |
| [C1](https://arxiv.org/pdf/2212.01525) | On Tomaszewski’s Cube Vertices Problem | Yiming Li, Yuqin Zhang, Miao Fu | v2, 27 Feb 2023, initial 2022 | 1–2, 4 | (1), Thm 1, [5] | At least 2ⁿ⁻¹/√n vertices in a plank tangent on both sides to the unit ball. | U, closed unit slab | K citation in a revision. |
| [C2](https://arxiv.org/pdf/2304.11459) | Variation comparison between infinitely divisible distributions and the normal distribution | Ping Sun, Ze-Chun Hu, Wei Sun | v2, 10 May 2023 | 1–2, 22 | introduction, [4] | Recalls the half-mass theorem in studying variation comparison. | U at 1, closed, then other distributions | K citation. |
| [C3](https://arxiv.org/pdf/2401.09998) | On the anti-concentration functions of some familiar families of distributions | Ze-Chun Hu, Renming Song, Yuan Tan | v2, 3 Apr 2024 | 1, 14–15 | abstract, §1, [5]–[6] | Studies infima of P(∣Y−EY∣≥y SD(Y)) over distribution families. | Centered, standardized, inclusive | Both citations, opposite direction. |
| [C4](https://arxiv.org/pdf/2408.11034) | On the reverse Littlewood–Offord problem of Erdős | Xiaoyu He, Tomas Juškevičius, Bhargav Narayanan, Sam Spiro | v3, 30 Dec 2024 | 2, 13, 15 | Thm 1.1 proof, Prop 3.11(b), [6] | Conditional probability ≥1/8 of reaching the closed radius-√2 disk in one case. | Planar unit steps, sum of squared norms n | K citation. Numerical false positive. |
| [C5](https://arxiv.org/pdf/2503.15899) | A note on the binomial distribution motivated by Chvátal’s theorem and Tomasewski’s theorem | Zheng-Yan Guo, Ze-Chun Hu, Run-Yu Wang | v1, 20 Mar 2025 | 1–2, 10 | abstract, §1, [8] | P(∣B(n,k/n)−k∣≤SD) minimized at k=1,n−1 over the stated integer range. | Binomial, closed unit SD | K citation. Chvátal lead. |
| [C6](https://arxiv.org/pdf/2503.24202) | Double-jump phase transition for the reverse Littlewood–Offord problem | Lawrence Hollom, Julien Portier, Victor Souza | v1, 31 Mar 2025 | 1, 6, 27 | abstract, §1, [13]–[14] | For planar unit steps the closed radius 1+δ has probability Ωδ(1/n) for fixed δ>0. Studies radius 1 and √2 too. | Unit steps, no unit total variance, asymptotic | Both citations. |
| [C7](https://arxiv.org/pdf/2510.05044) | Parity in vector balancing and reverse Littlewood–Offord problems | Lawrence Hollom, Gregory B. Sorkin | v2, 20 Nov 2026 | 1, 17 | Thm 1.2 (1.1), [8] | For d≥3 and opposite parity, some signing of unit vectors has norm ≤√d−ε(d). | Existence, not a fraction | Cites C6, a distinct paper. |
| [C8](https://arxiv.org/pdf/2510.24568) | Recurrence, transience and anti-concentration of Rademacher random walks | Satyaki Bhattacharya, Edward Crane, Tom Johnston | v2, 19 Dec 2025 | 27, 40 | unnumbered comparison citing [13] | Compares an increment to its own SD, recalling P(∣increment∣≤SD)≥1/2. | Unnormalized walk, finite increment, closed | K citation. |
| [C9](https://arxiv.org/pdf/2602.06758) | The infimum values of three probability functions for the Laplace distribution and the student’s t distribution | Rong-Sheng Hu, Ze-Chun Hu, Zhen Huang, Mu-Xuan Li | v1, 6 Feb 2026 | 2–4, 27 | Thms 1.1, 1.3, [4], [8] | Studies Laplace and t laws as distribution families. Recalls the anti-concentration function. | Distribution-specific, continuous | Both citations. Distinct from worst-case Studentization. |
| [C10](https://arxiv.org/abs/2611.40315) | A sharp parity bound for signed sums of Euclidean unit vectors | Chunyin Zhao, Muwen Li | 30 Nov 2026 | arXiv web text | Thm 1.1 | Opposite parity permits a signing of length ≤√(d−1). | Unit vector steps, existence | The Hollom–Portier–Souza question. |
| [C11](https://arxiv.org/abs/2608.17802) | Fourth-Moment Geometry of Rademacher Sums | Peigan Gao, Jian Qian | 18 Aug 2026 | arXiv web text | Thm 1.1 (3) | For p≥4, E∣X∣ᵖ≤μₚ−(μₚ−1)Σaᵢ⁴, with Gaussian absolute moment μₚ. | U, moments | No endpoint tail theorem in this result. |
| [C12](https://arxiv.org/abs/2608.26421) | Dimension comparison for Student’s statistic under symmetric unimodality | Jacopo Lenzi | 26 Aug 2026 | arXiv web text | abstract | Compares dimensions at moving radius 3+λ/n for self-normalized centered uniform variables. | Continuous, asymptotic | Different threshold and class. |
| [C13](https://arxiv.org/abs/2612.12753) | Third-moment p-Wasserstein bounds for self-normalized central limit theorems | Zhi-Jun Cai, Xiao Fang | 8 Dec 2026 | arXiv web text | abstract and Thm 1.1 | Normal approximation in Wasserstein distance under moment hypotheses. | Self-normalization, convergence rate | No sharp atomic endpoint in this result. |
| [C14](https://arxiv.org/abs/2612.17934) | A sharp bound for weighted Bernoulli sums at their means | Shiao Liu | 11 Dec 2026 | arXiv web text | Thm 1.1 (1)–(2), Prop B.16, [10], [13] | For finite positive weights P(S≥ES)≥p for 0≤p≤1/3 and P(S>ES)≥p for 0<p<1/3. | No ℓ² requirement, Bernoulli(p), threshold mean | Both citations. Strict lower bound. |
| [C15](https://arxiv.org/abs/2608.27908) | A Two-regime Khintchine Inequality and an Improved Bound on the Degree-1 Fourier Weight for Linear Threshold Functions | Xuan Fang, Tianyu Wang | 28 Aug 2026 | arXiv web text | §1, Thm 1, [17] | Studies the first absolute moment and degree-one Fourier weight. Refers to K2 for concentration. | Unit-norm moment problem | K citation. |
| [T1](https://arxiv.org/pdf/2003.06433) | Tomaszewski’s problem on randomly signed sums, revisited | Ravi B. Boppana, Harrie Hendriks, Martien C. A. van Zuijlen | v2, 3 Apr 2020 | 1–2 | Main Theorem, Thm 1 | P(∣X∣≤1)≥0.427685 using the B1 comparison. | U≤, closed | Historical unit slab. |
| [T2](https://arxiv.org/pdf/2003.02588) | An improvement of the Boppana-Holzman bound for Rademacher random variables | Hendriks, van Zuijlen | v2, 28 Jan 2021 | 2 | Thm 1 | P(∣X∣≤1)≥1/2−I(2)/(4I(r)). | U≤, closed | r appears in the constant. |
| [T3](https://arxiv.org/pdf/1112.4988) | On a conjecture concerning the sum of independent Rademacher random variables | Martien C. A. van Zuijlen | v1, 21 Dec 2011 | 2–3 | Thm 1.1 (4)–(7) and consequence | For k²≤n+1<(k+1)², closed unit-SD probability minimized at (k+1)²−2 and maximized at k². Overall ≥1/2. | Equal U | Fixed threshold 1. |
| [T4](https://arxiv.org/pdf/2005.05031) | Improved Bound for Tomaszewski’s Problem | Vojtěch Dvořák, Peter van Hintum, Marius Tiba | v1, 11 May 2020 | 1 | Thm 1.1 | P(∣X∣≤1)≥0.46. | U, closed | Historical unit slab. |
| [T5](https://arxiv.org/pdf/2106.02421) | Rademacher–Gaussian tail comparison for complex coefficients and related problems | Giorgos Chasapis, Ruoyuan Liu, Tomasz Tkocz | v1, 4 Jun 2021 | 2 | Thm 1 (3) | The tail of the norm of a signed vector sum is at most 3824 times that of the Gaussian vector sum with the same coefficients. | No fixed norm, ≥, span dimension two | Rank restriction. |
| [T6](https://arxiv.org/pdf/1101.3286) | On the Berry–Esseen bound for the Student statistic | Iosif Pinelis | v2, 23 May 2012 | 1–2 | Thm 1.1 (1.1) | Uniform self-normalized CDF error in terms of β₃ and centered square moments. For deterministic magnitudes the latter terms vanish. | Independent centered, finite third moments, ≤ CDF | Separate Student result. See §3. |
| [T7](https://arxiv.org/pdf/1704.00350) | Tomaszewski’s problem on randomly signed sums: breaking the 3/8 barrier | Ravi B. Boppana, Ron Holzman | v3, 31 Aug 2017 | 2 | Main Theorem | P(∣X∣≤1)≥13/32. | U≤, closed | Historical unit slab. |
| [T8](https://arxiv.org/pdf/1703.07251) | Linear combinations of Rademacher random variables | Hendriks, van Zuijlen | v1, 21 Mar 2017 | 1 | Thm 1.1 | At least half of the sign vectors satisfy ∣ε·a∣≤‖a‖₂ for n≤9. | Homogeneous, closed | Small n, threshold 1. |
| [T9](https://arxiv.org/pdf/2205.14996) | Recurrence and transience of Rademacher series | Satyaki Bhattacharya, Stanislav Volkov | v2, 13 Oct 2022 | 2 | Thm 1 | For aₙ→∞, ∣aₙ−aₙ₋₁∣→0, recurrence with positive probability at one positive radius implies such recurrence at every positive radius. | Unnormalized infinite walk | Outside date and event. |

##### 2.3 Citation indexes, AI deposits, code and formalization registries

| URL | Title | Authors | Version / date | Page | Theorem / item | Statement or finding | Normalization and endpoints | Relevance |
|---|---|---|---|---|---|---|---|---|
| [C16](https://www.researchgate.net/publication/415252432_Concentration_and_related_inequalities_for_the_Student%27s_t_-distribution) | Concentration and related inequalities for the Student’s t-distribution | Rong-Sheng Hu, Ze-Chun Hu, Zhen Huang, Mu-Xuan Li | Oct 2026, doi 10.1080/03610926.2026.2737740 | ResearchGate record | References, entries H2 and K2 | Both titles visible in references. Full text unavailable. | Unverified | Citation only. Kept distinct from C9. |
| [R1](https://www.researchgate.net/publication/371536914_Tight_lower_bounds_for_anti-concentration_of_Rademacher_sums_and_Tomaszewski%27s_counterpart_problem) | H1 preprint citation record | ResearchGate, Hollom and Portier | Jun 2023 record | HTML | Citations (0) | No entries in this record. | Index | See R2. |
| [R2](https://www.researchgate.net/publication/394196511_Tight_Anti-Concentration_of_Rademacher_Sums) | H2 journal citation record | ResearchGate, Hollom and Portier | Aug 2025 record | HTML | Citations (3) | Lists Edelman, Hu et al. and Hollom–Portier–Souza. | Index | Forward links. |
| [R3](https://www.researchgate.net/publication/342587564_Proof_of_Tomaszewski%27s_Conjecture_on_Randomly_Signed_Sums) | K1 preprint citation record | ResearchGate, Keller and Klein | Jun 2020 record | HTML | Citations (0) | No entries in this record. | Index | See R4. |
| [R4](https://www.researchgate.net/publication/362058206_Proof_of_Tomaszewski%27s_conjecture_on_randomly_signed_sums) | K2 journal citation record | ResearchGate, Keller and Klein | 2022 record | HTML | Citations (23) | Mixture of versions, years and publication types. | Index | Screened by title and visible abstract or excerpt. |
| [R5](https://www.researchgate.net/publication/286145411_A_note_on_random_signs) | A note on random signs | ResearchGate, Dzindzalieta | 2014 record | HTML | DOI and publication data | Identifies 54(4), 403–408. Full text by request. | Index | Used publisher abstract for formula. |
| [F0](https://arxiv.org/abs/2612.03467) · [PDF](https://arxiv.org/pdf/2612.03467) | Entanglement cost of simulating qubit channels | Kun Fang | arXiv 2612.03467v1, 2 Dec 2026 | 1 | title and abstract | Determines the entanglement cost of qubit channel simulation. | No Rademacher event | Definitive identifier collision. |
| [Bz1](https://hexagonmath.org/pdf/2612.03467v1) · [record](https://hexagonmath.org/2612.03467v1) | Coefficient Regimes and Tail Compensation for Rademacher Sums at sqrt(2) | Robert Barritz, AI contributions disclosed | PDF 10 Oct 2026, 2.0-candidate.2, Hexagon v1 17 Dec | 1–7, 9, 11–13, 22–23 | Thms 2.1, 2.2, 4.1, 8.1, 9.1, §10, assurance statement | Restricted regimes only. Author explicitly leaves the full problem open. | U, sorted and padded, both endpoints distinguished | UNCONFIRMED mathematics. Details in §5. |
| [Bz2](https://zenodo.org/records/23287043) | Coefficient Regimes and Tail Compensation for Rademacher Sums at sqrt(2) | Robert Barritz | Zenodo 2.0-candidate.2, 10 Oct 2026, modified 18 Dec | HTML record | version, DOI, creator, files | Version DOI 10.5281/zenodo.23287043. PDF and four supporting ZIP files. | Deposit for Bz1 | Provenance confirmed. Contents of ZIPs not audited. |
| [Bz3](https://aixiv.online/abs/2612.06996) | Coefficient Regimes and Tail Compensation for Rademacher Sums at sqrt(2) | Robert Barritz per aiXiv | aiXiv 2612.06996v1, indexed 18 Dec 2026 | HTML | abstract, summary, AI use | Labels partial progress, source Hexagon. | U, restricted, strict and conditional inclusive | Index, no independent verification located. |
| [Bz4](https://aixiv.online/problems/hollom-portier-conjecture-on-rademacher-tails-at-2) | Hollom–Portier conjecture on Rademacher tails at √2 | aiXiv | entries dated 17 Dec 2026 | HTML | Results (3) | Three partial entries for Bz3. Registry labels question unresolved. | U, strict, one-sided | Third entry conflicts with Bz1. |
| [A1](https://airr.science/papers/ARR-2026-13BSDJ3CF78W0926/) | Vector Tomaszewski Inequalities, Exact Small-n Extremals, and Moment Geometry of Rademacher Quadratic Chaos | Lluis Eriksson | AIRR v1, 10 Dec 2026 | HTML | abstract, screening | Claims rank-specific upper examples 3/16 for infima of closed inside and outside probabilities at 1. | Σ‖vᵢ‖²=1, vector norms | UNCONFIRMED model-screened claim. Different problem. |
| [A2](https://aixiv.online/abs/2612.05708) | A universal 1/16 bound for the vector Tomaszewski problem in Hilbert space and lower bounds for oriented percolation | Tomás Correia | aiXiv 2612.05708, indexed 16 Dec 2026 | HTML | abstract | Claims ≥1/16 for a closed RMS ball in Hilbert space. | Vector RMS, all finite sums | AI-consulted per listing. UNCONFIRMED here. |
| [A3](https://airr.science/papers/ARR-2026-3G35ZE5R679T3SF7/) | The Spherical Tomaszewski Theorem in Dimensions 2, 3, 4, and 5 | Lluis Eriksson | AIRR v1, 8 Dec 2026 | HTML | abstract, screening | Claims closed unit-ball probability ≥1/2 in dimensions 2–5. | Unit ℓ² weights, independent uniform spherical steps | UNCONFIRMED. Different input law. |
| [F1](https://github.com/google-deepmind/formal-conjectures) | formal-conjectures | Google DeepMind and contributors | main, inspected 20 Dec | HTML | README and tree | Project for formal statements. No matching statement verified on the inspected pages. | Index | Repository-wide search blocked. |
| [F2](https://google-deepmind.github.io/formal-conjectures/browse/?subject=Probability+theory+and+stochastic+processes) | Formal Conjectures browser | Google DeepMind | inspected 20 Dec | HTML | Probability subject filter | Filter interface available. Rendered results unavailable. | Index | Incomplete. |
| [F3](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/520.lean) | FormalConjectures/ErdosProblems/520.lean | Google DeepMind and contributors | main, inspected 20 Dec | HTML code | IsRademacherMultiplicative and problem comment | Concerns an almost sure limsup for a random multiplicative function supported on square-free numbers. | Dependent function values, asymptotic | False positive. |
| [F4](https://github.com/leanprover-community/mathlib4) | mathlib4 | Lean community | inspected 20 Dec | HTML | repository root | Lean library root, no target theorem verified here. | Index | Search scope limited. |
| [F5](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Moments/SubGaussian.html) | Mathlib.Probability.Moments.SubGaussian | mathlib contributors | inspected 20 Dec | HTML API | HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun | Independent sub-Gaussian sum tail ≤exp(−t²/(2Σcᵢ)) for t≥0. | MGF parameters cᵢ, inclusive one-sided | Generic Hoeffding theorem. |
| [F6](https://www.cslib.io/cslib-frontier/CslibFrontier/Probability/BitString/Rademacher/Tail.html) | CslibFrontier.Probability.BitString.Rademacher.Tail | Cslib contributors | inspected 20 Dec | HTML docs | dens_sum_mul_signVal_ge_le and dens_abs_sum_mul_signVal_ge_le | Documents a one-sided exponential bound when Σaᵢ²≤V and a two-sided companion. | Finite sign cube, positive V, ≥ | Related Lean declarations. JavaScript required to expand proofs. |
| [F7](https://leanprover-community.github.io/archive/) | Zulip Chat Archive | Lean community | inspected 20 Dec | HTML | archive landing page | Archive and indexed discussion search. No verified matching development found. | Index | Live site failed. |
| [F8](https://www.isa-afp.org/) | Archive of Formal Proofs | Isabelle AFP | inspected 20 Dec | HTML | archive index | No matching entry found in index and site searches. | Index | Probability category URL failed. |
| [F9](https://github.com/teorth/erdosproblems) | erdosproblems | teorth and contributors | inspected 20 Dec | HTML | repository root | Companion repository checked. No matching problem ID confirmed. | Index | Site itself unavailable. |
| [F10](https://github.com/teorth/erdosproblems/wiki/Notable-cases-of-AI-contributions-to-Erd%C5%91s-problems) | Notable cases of AI contributions to Erdős problems | teorth/erdosproblems wiki contributors | inspected 20 Dec | HTML | wiki list | No target solution identified in accessible list. | Index | AI check. |
| [F11](https://epoch.ai/frontiermath/open-problems) | FrontierMath Open Problems | Epoch AI | inspected 20 Dec | HTML | public collection | No matching public entry verified. | Index | Partial public coverage. |
| [F12](https://github.com/alvarlaigna/awesome-ai-math) | awesome-ai-math | alvarlaigna | inspected 20 Dec | HTML | repository README / landing page | No verified matching resolution in the material displayed. | Index | AI check. |
| [F13](https://github.com/DannyExperiments/Resolved-Open-Problems) | Resolved-Open-Problems | DannyExperiments | inspected 20 Dec | HTML | repository README / landing page | No verified matching resolution in the material displayed. | Index | AI check. |
| [F14](https://github.com/adamghaida/ai-hall-of-fame) | ai-hall-of-fame | adamghaida | inspected 20 Dec | HTML | repository README / landing page | No verified matching resolution in the material displayed. | Index | AI check. |
| [F15](https://github.com/proofQED/QED) | QED | proofQED | inspected 20 Dec | HTML | repository README / landing page | No verified matching resolution in the material displayed. | Index | AI check. |
| [F16](https://whataifound.org/) | What has AI actually discovered, proved, or helped solve? | What AI Found | inspected 21 Dec | HTML | public registry | No verified matching resolution in the material displayed. | Index | AI check. |
| [F17](https://airr.science/permanent-results/) | Permanent results deposited on AIRR.SCIENCE | AIRR | inspected 21 Dec | HTML | public registry | No verified matching resolution in the material displayed. | Index | AI check. |

##### 2.4 Hollom–Portier, publication changes and computation

Both versions first fix $\mathcal X$ to be the variance-one Rademacher sums and use $F(x)=\sup_{X\in\mathcal X}P(X>x)$. H1 §6, Problem 6.1 and H2 §6, Problem 1 also write $F(x)=1-\inf_X P(X\ge -x)$. The minus sign matters. The main anti-concentration theorem handles the negative argument of F. H1 pp. 1–2 and H2 pp. 1–2 use finite sums. The positive, ordered convention causes no loss of zero or repeated coefficients.

**[H1 §6, p. 23, exact text](https://arxiv.org/pdf/2306.07811#page=23)**, with mathematical typography normalized

> **Conjecture 6.2.** For $x\in[\sqrt2,2]$, $F(x)$ is characterised as follows.
>
> - $F(x)=1/8$ for $x\in[\sqrt2,\sqrt3)$,
> - $F(x)=1/16$ for $x\in[\sqrt3,2)$,
> - $F(2)=9/256$.

**[H2 §6, p. 21 of 25, exact text](https://onlinelibrary.wiley.com/doi/pdf/10.1002/rsa.70024#page=21)**

> **Conjecture 6.1.** For $x\in[\sqrt2,2]$, $F(x)$ is characterised as follows.
>
> - $F(x)=1/8$ for $x\in[\sqrt2,\sqrt3)$,
> - $F(x)=1/16$ for $x\in[\sqrt3,2)$,
> - $F(2)=9/256$.

**Equivalence.** The question is exactly the upper inequality at the left endpoint of the first branch. The stated three-equal witness and monotonicity make the first branch equivalent, as in L1, Lemma 6 and the paragraph before Conjecture 7. The other two branches are additional claims. At two equal weights all of the upper mass $1/4$ at $r$ is on the boundary. For three equal weights the upper atom $1/8$ is at $\sqrt3$. No continuity of the distribution of X is assumed.

**Publication changes.** Constants, normalization, brackets and strictness match. Both versions recall Keller–Klein on $[1,r)$ and the failure of general equal-weight maximization. H2 specifies the unresolved positive range more explicitly. H1 goes directly to its references. H2 pp. 21–23 adds a higher-dimensional discussion for $Y=\sum v_i\varepsilon_i$, $\sum\|v_i\|^2=1$, $O_d=\inf P(\|Y\|\ge1)$, $T_d=\inf P(\|Y\|\le1)$, and $A=\inf_B P(\xi^\top B\xi\le\operatorname{tr}B)$ over symmetric matrices and sign vectors. Thms 6.2–6.4 identify both limiting infima with A, give nonattainment of A and bound $0.0446\le A\le3/16$. The reference lists (both pp. 23–24) add Ivanisvili–Tkocz, Veraar and Yuan in H2, omit Guy, and retain the relevant Keller–Klein and Pinelis papers. I found no added scalar partial result or new reference resolving this branch. The conspicuous $37/256>1/8$ immediately before §6 in both texts is a **lower** estimate for $P(X\ge1)$ in a subcase.

**What the repository documents.** HG displayed 46 commits, Cargo.toml, src, cases, README and HC. It credits DC. The Rust routine named `generate` saves a numerical table, `D(a,x)` prints a bound for $0\le a\le1$, and `run(file)` uses case parameters. The README describes 42 case files, coefficient boxes, prefix and intermediate sum constraints, contradiction checks and subdivision. It names manual inputs in 0DAA, 0FAA, 0GA, 0CA and 0CB. HC puts “unknown” in the DOI field and “the_future” in the release field. The trees and raw program were inaccessible. I could verify the root listing and README but could not inventory generated data, inspect every case, or verify a committed table.

H2 §3.2, Lemma 3.6 and (6)–(10), pp. 7–8, describe lower bounds for the infimum of $P(X\ge x)$ under a cap on M. The computation uses mesh $1/2000$ on $[0,1]\times[-3,3]$ and 1,000 iterations. H1 §2.3 p. 3 explicitly says D also bounds $P(X>x)$ from below. The authors identify a limitation of this computation at configurations with $P(X\ge s)\ge p$ but $P(X>s)<p$. Those configurations require separate arguments. HG’s case-file description instead prints $P(X\le s\sqrt{\operatorname{Var}X})\ge p$. Those formulas differ. I could not resolve the README wording against the implementation. H2 Appendix A, pp. 24–25, identifies files 1–4 and the 0 family for the anti-concentration thresholds $1/\sqrt7,1/\sqrt5,1/\sqrt3,2/\sqrt6,1$. For example, in the hypothetical counterexample analysis file 1 uses $a_1\le0.378$ and confines the first seven weights within 0.001 of $1/\sqrt7$. The 0A analysis begins at $a_1\ge0.9$ and narrows it to $(0.96,1]$. These are restrictions **under a putative violation**. I found no claim of an exhaustive counterexample search for $P(X>r)$, no certified range of n for that question, and no evidence that a grid containing numbers near r certifies the requested upper bound.

##### 2.5 Keller–Klein, exact statements and endpoint audit

References here use K1 pagination. K2 is the publisher's full HTML article. Its corresponding numbered statements are searchable, but there was no usable publisher PDF page map. K2 §3, immediately after (15), cites [31, Appendix A.6] for other segment types. I checked A.6 in K1.

**[Theorem 1.2, p. 2, (1)–(2)](https://arxiv.org/pdf/2006.16834#page=2).** For $X=\sum_{i=1}^n a_i x_i$, $\sum a_i^2=1$, with independent uniform $x_i\in\{-1,1\}$, the theorem states $P(|X|\le1)\ge1/2$. The next display (2) gives $P(X>t)\le1/4$ for every $t\ge1$. On p. 3, (3) gives $P(|X|<t)\ge P(|X|>1/t)$ for every $t>0$, and the next display gives $P(|X|<1)+P(|X|=1)/2\ge1/2$. [Problem 9.1, p. 28](https://arxiv.org/pdf/2006.16834#page=28) asks for the strict F on all of ℝ and records $F(x)=1/4$ on $[1,\sqrt2)$.

**[Theorem 3.1, pp. 7–8, (14)–(15)](https://arxiv.org/pdf/2006.16834#page=7).** Let $X=\sum a_i x_i$ and $M=\max_i|a_i|$. For all real $A,B,C,D$ satisfying

$$
 |A|\le\min(B,C),\qquad 2M\le C-A,\qquad
 D-C+\min(2M,D-B)\le B-A,
$$

the conclusion is $P(X\in\langle C,D\rangle)\le P(X\in\langle A,B\rangle)$. The statement is scale invariant. The brackets in §2.1, pp. 4–5, (6)–(7) assign

$$
 P(X\in\langle a,b\rangle)=
 \begin{cases}
 P(a\le X\le b)-\frac12P(X=a)-\frac12P(X=b),&a<b,\\
 0,&a\ge b .
 \end{cases}
$$

The introductory Theorem 1.3, (4), p. 3, uses **open** intervals. At a single endpoint the angle mark always counts half mass. This matters for every use near r.

**[Appendix A.6, pp. 35–36](https://arxiv.org/pdf/2006.16834#page=35).** For the comparison in Lemmas 3.6 or 3.7, p. 10, (22)–(25), either of the following hypotheses suffices, with the sorted nonnegative convention in the lemmas.

$$
 \min(|A|,|B|)\le C,\qquad D-C+2M\le B-A
 \quad\text{or}\quad
 |A|\le C,\qquad 2\max(M,D-B)\le C-A.
$$

For **each common type** $T$, $P(X\in T(C,D))\le P(X\in T(A,B))$. All nine choices are $(a,b),(a,b],(a,b\rangle,[a,b),[a,b],[a,b\rangle,\langle a,b),\langle a,b],\langle a,b\rangle$. The injections send interior to interior, C to $[A,B)$, and D to $(A,B]$. For Lemma 3.6 with $A<B<-A$, the appendix changes the prefix flip to the first prefix **strictly exceeding** $Q/2$. It allows particular mixed comparisons when justified, for example (27), p. 11, $P(X\in[C,D\rangle)\le P(X\in(A,B\rangle)$ under (26) with $Q=D-B>0$. It gives no general permission to exclude an atom on just one side.

The application singled out in A.6 is [Lemma E.1, pp. 47–49, (113)–(115), (119)](https://arxiv.org/pdf/2006.16834#page=47). Here $0\le a_n\le\cdots\le a_1\le0.387$, $S_3=a_1+a_2+a_3\ge1$, and some $k\ge4$ has $a_k\in[S_3-1,1-a_1-a_2]$. Put $\sigma^2=1-\sum_{i=1}^3a_i^2$, $X'=\sum_{i\ge4}a_i x_i/\sigma$, $b=a_k/\sigma$, and

$$
 (L_1,L_2,L_4)=\sigma^{-1}(1-S_3,1-a_1-a_2+a_3,1+a_1-a_2-a_3).
$$

The conclusion is $P(L_4<X'<1)\le2P(-L_1<X'\le L_2)$. The two open comparisons use $(A,B,C,D)=(L_1+b,L_2+b,L_4+b,1+b)$ and $(L_1+b,L_4-b,L_2+b,1-b)$ on the sum after removing the kth term.

**[Proposition 4.2, pp. 14–15, (35)](https://arxiv.org/pdf/2006.16834#page=14).** For $a_1\ge\cdots\ge a_n>0$, $\operatorname{Var}X=1$, $T>0$, $q\in[0,1]$, $x\in\mathbb R$ and a standard Gaussian Z, define the following right side $R$, with $k=k(u,x,T)$.

$$
 \Phi(x)-P(X<x)\le R=
 \int_0^q |k|g(Tu)\,du+\int_q^1 |k|h(Tu)\,du
 +\int_0^q k e^{-(Tu)^2/2}\,du+\int_0^x\phi(u)\,du ,
$$
$$
 k(u,x,T)=\frac{(1-u)\sin(\pi u-Tux)}{\sin(\pi u)}-\frac{\sin(Tux)}{\pi},
$$
$$
 g(v)=\begin{cases}
 e^{-v^2/2}-\cos(a_1v)^{1/a_1^2},&a_1v\le\pi/2,\\
 e^{-v^2/2}+1,&\text{otherwise},
 \end{cases}
 \qquad
 h(v)=\begin{cases}
 e^{-v^2/2},&a_1v\le\theta,\\
 (-\cos(a_1v))^{1/a_1^2},&\theta\le a_1v\le\pi,\\
 1,&\text{otherwise}.
 \end{cases}
$$

Here $\theta=1.778\pm10^{-4}$ is the unique root of $e^{-y^2/2}+\cos y=0$ on $[0,\pi]$. The shared endpoint in h is intentional. The complement is $P(X\ge x)\le I(x)+R$, **inclusive**. This proposition contains no printed $1/8$ evaluation at r. I made no new choice or optimization of smoothing parameters.

**Numerical consequences and cases.** K1 §2.4, pp. 6–7 uses the following seven overlapping closed ranges in its overview. Each is for the threshold **1**. No extra split at $a_1=3/4$ is imposed by the four requested items.

| Case | Exact range in overview | Detail in proof |
|---|---|---|
| 1 | $a_1\le0.31$ | §4, especially Prop 4.3 |
| 2 | $a_1+a_2\ge1$ | §5, includes equality |
| 3 | $a_1\ge0.55,\ a_1+a_2\le1$ | §6 uses sum <1 and allows $a_1\in[(1+\sqrt8)/7,1)$ |
| 4 | $a_1\in[0.5,0.55],\ a_1+a_2\le1$ | §7 uses sum <1, splits $a_2\le b_*$ and $a_2\ge b_*$ |
| 5 | $a_1\in[0.31,0.5],\ S_3\le1$ | §8, App C pp. 40–41, interior $0.31<a_1<0.5$, $a_2\le0.19$, or $a_2\ge0.19$ with $a_3\le0.15$ or $a_3\ge0.15$ |
| 6 | $a_1\in[0.387,0.5],\ S_3\ge1$ | §8, App D p. 45 |
| 7 | $a_1\in[0.31,0.387],\ S_3\ge1$ | §8, App E p. 47, intermediate coefficients or ≤4 versus ≥5 large weights |

Here $b_*=(a_1-3+\sqrt{25+10a_1-63a_1^2})/8$. In case 7 the intermediate tests are $a_k\in[S_3-1,1-a_1-a_2]$ for some $k\ge4$, or $k>j>1,\ a_2+a_j+a_k\le1,\ a_j,a_k\ge1-2a_1$. Without these, the large threshold is $1-a_1-a_2$, inclusive.

- **§4, (33)–(34).** K1 p. 14 quotes $C\le0.56$. K2 §4, Thm 4.1 and the specialization immediately after (33), quote $C\le0.5583$. For U the bound is $|P(X\le x)-\Phi(x)|\le C\rho\le CM$. The unit-slab estimate (34) has the factor 2. K2 mentions $M\le0.162$ for that application. The numerical substitution at r in §3 below uses the one-sided CDF.
- **Prop 4.3, p. 15, (36)–(37), p. 18 (49).** $M\le0.31$ gives $P(X<1)\ge\Phi(1)-0.09115\ge0.7501$ and $P(|X|<1)\ge0.5002$. Parameters $T=10,\ q=0.4$. At nine equal weights $M=1/3$ the paper gives $P(|X|<1)=63/128$.
- **Prop 4.4, p. 15 (38), and Lemma 4.6, p. 19 (50).** For $M\le0.22,\ x\ge0$, $P(X\le x)\ge\Phi(x)-\max(0.084,\Phi(M)-1/2)$. For $x\ge0.35$ the error may be taken as 0.084. The proof considers $[0,M),[0,0.2],[\max(M,0.2),0.35]$ and $[0.35,\infty)$. It uses $(A,B,C,D)=(-x,x,x+\epsilon,2x+\epsilon/2)$ as $\epsilon\downarrow0$, giving $P(|X|\le x)\ge P(x<X\le2x)$.
- **[Appendix B.1, pp. 36–37 (84)–(87)](https://arxiv.org/pdf/2006.16834#page=36).** At $M\le0.22,\ T=14.5,\ q=0.4,\ x=1.65$, the CDF difference with $X<x$ is <0.0314 and $P(X<1.65)>0.919$. The proof treats $x\ge1.65$ separately. On $[0.35,1.65]$ it controls the error between successive knots via the Gaussian mass on $[x_i,x_{i+1})$. The interval containing r is **[1.38, 1.65]**. The smaller error at 1.65 does not extend back to r. B.2 pp. 37–39 gives a Riemann-sum error allowance $10^{-5}$ with margin $2\cdot10^{-5}$, alongside the SciPy calculation. All 94 knots from (87) follow.

```
0.35, 0.358, 0.366, 0.374, 0.38, 0.386, 0.39, 0.395, 0.399, 0.403,
0.406, 0.409, 0.412, 0.415, 0.417, 0.419, 0.421, 0.423, 0.425, 0.427,
0.428, 0.429, 0.43, 0.431, 0.432, 0.433, 0.434, 0.435, 0.436, 0.437,
0.438, 0.439, 0.44, 0.441, 0.442, 0.443, 0.444, 0.445, 0.446, 0.447,
0.448, 0.449, 0.45, 0.451, 0.452, 0.453, 0.454, 0.455, 0.456, 0.457,
0.458, 0.459, 0.46, 0.461, 0.462, 0.463, 0.464, 0.466, 0.468, 0.47,
0.472, 0.474, 0.476, 0.478, 0.481, 0.484, 0.487, 0.49, 0.494, 0.499,
0.504, 0.51, 0.517, 0.526, 0.537, 0.55, 0.567, 0.589, 0.61, 0.63,
0.65, 0.67, 0.69, 0.71, 0.73, 0.76, 0.8, 0.85, 0.91, 0.98,
1.07, 1.2, 1.38, 1.65
```

**Additional one-sided comparisons to retain.** These are conditional or weighted comparisons, so a threshold in a transformed variable cannot be read as a uniform tail constant for X.

- **Lemma 2.1, p. 5 (8)–(11).** Eliminate $m<n$ terms, set $\sigma^2=1-\sum_{i\le m}a_i^2>0$, $X'=\sum_{i>m}a_ix_i/\sigma$. The unit-slab claim is equivalent to $\sum_jP(X'>T_j)\le2^{m-2}$, with all $2^m$ thresholds $(1\pm a_1\pm\cdots\pm a_m)/\sigma$ counted with multiplicity. For $m=1,\ t=\sqrt{(1-a_1)/(1+a_1)}$, the comparison is $P(X'\in\langle0,t])\ge P(X'>1/t)$.
- **Lemma 3.2, p. 8 (17)–(18).** For any symmetric variance-one Y and $0=c_0\le\cdots\le c_n=1=d_0\le\cdots\le d_m\le d_{m+1}=\infty$, $\sum_{i=0}^{n-1}(1-c_i^2)P(Y\in\langle c_i,c_{i+1}\rangle)$ dominates each of $\sum_{i=1}^m(d_i^2-d_{i-1}^2)P(Y\ge d_i)$ and $\sum_{i=1}^m(d_i^2-1)P(Y\in\langle d_i,d_{i+1}\rangle)$. The p. 8 illustration compares the half-endpoint segments $\langle0,1\rangle$ and $\langle r,\infty\rangle$.
- **Lemma 5.2, p. 20 (52)–(53).** For two eliminated weights and $n\ge3$, $(L_1,L_2,R_1,R_2)=(a_1+a_2-1,1-a_1+a_2,1+a_1-a_2,1+a_1+a_2)/\sigma$. The equivalent condition is $P(L_1\le X'\le L_2)\ge P(X'>R_1)+P(X'>R_2)$. If $a_1+a_2\ge1$, $0\le L_1<L_2\le R_1<R_2$.
- **Claim 6.1, p. 23 (60)–(62).** When $a_1+a_2<1$ in case 3, the normalized remaining weights are $<t$. The half-endpoint mass of $\langle t,2t\rangle$ is ≤2 times that of $\langle0,t\rangle$, and that of $\langle kt,(k+1)t\rangle$ is ≤4 times it for integers $k\ge2$. The central knots are $0,t,2t,\ldots,1$ capped at 1, and the upper cut is $1/t$.
- **§§7.1–7.2, pp. 24–25 (63)–(68).** Below $b_*$, each of $\langle t,3t/2\rangle,\langle3t/2,1\rangle$ has mass at most that of $\langle0,t\rangle$, with $0<t^2\le1/3$. Above $b_*$, using the two-weight notation, $L_1<0,\ L_2\ge2/3,\ R_1\ge\max(\sqrt{3-L_2^2},r),\ R_2\ge\max(\sqrt{5-2L_2^2},s)$. Both branches allow equality at $b_*$. For $L_2\ge1$, the displayed application is $P(X'\in\langle0,1\rangle)\ge P(X'\ge r)+P(X'\ge s)$. For $L_2<1$ use $0,L_2,1$ and $1,\sqrt{3-L_2^2},\sqrt{5-2L_2^2}$, with $\langle L_2,1\rangle$ compared to $\langle0,L_2\rangle$.
- **Lemma C.1, p. 41 (95).** For $m=3,\ n\ge4$, put $v=|a_1-a_2-a_3|$. The endpoints are $L=(1-S_3,1-a_1-a_2+a_3,1-a_1+a_2-a_3,1-v)/\sigma$, $R=(1+v,1+a_1-a_2+a_3,1+a_1+a_2-a_3,1+S_3)/\sigma$. The sum of the masses of $[-L_1,L_2]$ and $[-L_3,L_4]$ must dominate $\sum_{i=1}^4P(X'>R_i)$. This is the unit-slab reformulation. The same letters in Lemma 5.2 have different definitions.

#### 3. Convention comparison

Numbers in the evaluation column are direct substitutions or event complements, rounded for comparison. They are not additional theorems or new searches for extremizers. $I(r)=0.078649603525\ldots$. “At r” always means in unit-variance coordinates, except where the row explains why no such evaluation applies. In the event column “X” alone is one-sided, “∣X∣” is two-sided. “All” means dimension-free within the stated domain. The uniform columns concern confirmed results unless marked conjecture or claim.

##### 3.1 Direct scalar bounds

| Source | Theorem | Event and endpoint | Norm | t | Bound | All n? | Restrictions | At √2 | Implies target? |
|---|---|---|---|---|---|---|---|---|---|
| H1 / H2 | Conj 6.2 / 6.1 | X>t, strict | U | [r,s), [s,2), 2 | sup 1/8, 1/16, 9/256 | All | Conjectured | 1/8 | Yes if proved |
| L1 | Conjs 5, 7 | ∣X∣≤t, closed | U or ℓ² | [0,1), [1,r), [r,s), [s,2), [2,3/√2) | inf 0, 1/2, 3/4, 7/8, 119/128 | All | Conjectural at and beyond r | 3/4 | Equivalent at r |
| L1 | Conj 9 | X≥−t, inclusive | U or ℓ² | [r,s) | inf 7/8 | All | Conjectured | 7/8 at −r | Equivalent by symmetry |
| K1 / K2 | Thm 1.2, (1)–(2) | ∣X∣≤1, X>t | U | t≥1 | ≥1/2, ≤1/4 | All | None | ≤0.25 | No, twice target |
| K1 | (3) and following display | ∣X∣>1/t vs ∣X∣<t, strict | U | t>0 | outside ≤ inside. At 1 half-weight slab ≥1/2 | All | None | ∣X∣>r bounded by mass inside 1/r | No fixed 1/4 two-sided bound |
| K1 / K2 | Thm 3.1, App A.6 | Common interval types, including open | Any scale | variable | Segment inequality in §2.5 | All | (14), (22) or (24) | No fixed value | No uniform constant |
| K1 | Lem 3.2 (17), §7.2 | X≥r and X≥s, inclusive | Symmetric, unit variance | r,s | Sum ≤ mass of ⟨0,1⟩ | All | §7 uses residual X′ | Variable | No 1/8 |
| K1 / K2 | Thm 4.1 (33), following display | X≤t CDF error, X>t strict | U | all real | ≤I(t)+Cρ, C=0.56 or 0.5583 respectively | All | Useful when ρ small | ≤0.078649604+0.5583ρ in K2 | **Partially**, e.g. ρ≤0.083 gives ≤0.124989 |
| K1 / K2 | Prop 4.2 (35) | X≥t, inclusive by complement | U | real | ≤I(t)+R | All | T>0, q∈[0,1], M in R | 0.078649604+R | Requires certified evaluation |
| K1 / K2 | Prop 4.3 (36)–(37) | X≥1 inclusive, ∣X∣<1 open | U | 1 | ≤I(1)+0.09115, central ≥0.5002 | All | M≤0.31 | ≤0.2499 by nesting | No |
| K1 / K2 | Prop 4.4 (38) | X>t strict | U | t≥0 | ≤I(t)+max(0.084,Φ(M)−1/2) | All | M≤0.22 | ≤0.16572 at cap | No |
| K1 / K2 | Lem 4.6 (50) | X>t strict | U | t≥0.35 | ≤I(t)+0.084 | All | M≤0.22 | ≤0.162650 | No, excess ≈0.037650 |
| K1 | App B.1 (84) | X≥1.65 inclusive | U | 1.65 | <0.081 | All | M≤0.22 | Outside range | No, larger cut |
| B1 | Thm 1.1 (1.1) | X≥t inclusive | U≤ | all real | ≤I(t)/(4I(r)) | All | None | Exactly 0.25 | No, equality at two equal weights |
| B1 | (1.3) | V≥t inclusive | Divide by realized quadratic norm | all real | Same factor | All | Independent symmetric inputs, nontrivial | 0.25 for signs | No |
| B1 | Lem 2.1 (2.3)–(2.4) | ∣Y∣≥a,b or Y≥a,b inclusive | No fixed norm | 0≤a≤b | Weighted moment bound below | All | Symmetry for one side | Unit variance, second moment gives ≤0.25 one-sided at r | No |
| B1 | (2.6)–(2.7) | X≥t inclusive | U | real | ≤I(t)+0.56M | All | Small M helpful | ≤0.078649604+0.56M | Partially, e.g. M≤0.082 |
| Z1 | abstract | X≥t inclusive | U≤, series | (1,r] | ≤1/4+(1−√(2−2/t²))/8 | All | Domain shown | 0.25 | No |
| Z2 / Z3 | Thm 12 / Thm 9 | X≥t inclusive | U≤ | (1,r) | Same expression | All | Open right end | No literal endpoint, limit 0.25 | No |
| K1 | p. 2 attribution to Dzindzalieta | X>t strict | U | (1,r] | Same expression | All | Domain shown | 0.25 | No |
| P1 | (1)–(2), p. 2 | sup P(X≥t) inclusive | ℓ² unit | all real, exact on (0,1] | ≥I(t), equals 1/2 on (0,1] | Sup over dimensions | Lower comparison of suprema | ≥0.0786496, no upper estimate here | No |
| P1 | Prop 1 (7) | X≥t inclusive | Unit ℓ² | √(37/5) | 11/2048 beats every equal support | Example | 11 nonzero terms | Different t | No |
| P2 | Thm 1.1, Cor 1.4 | X≥t, V≥t inclusive | U or self-normalized | t>0 | ≤I(t)+Cφ(t)/(9+t²) | All | Orthant symmetry for V | ≈0.2668642 | No |
| P2 | p. 2 (1.3), historical | X≥t inclusive | U | all real | ≤(2e³/9)I(t) | All | Reported earlier comparison | ≈0.351049 | No |
| P1 | p. 3 (8), proof of Prop 1 | equal sum ≥t inclusive | Unit, k equal | all real | ≤I(t)+0.4748/√k | All k | i.i.d. Berry–Esseen for equal signs | ≤0.078649604+0.4748/√k | Partial, weaker than M1 |
| T6 | Thm 1.1 (1.1), τ₄ | V≤t CDF, V>t strict | realized quadratic norm | all real | ≤I(t)+1.34ρ for U | All | Deterministic magnitudes in this substitution | ≤0.078649604+1.34ρ | Partial, weaker than K2 |
| P2 / F5 / F6 | p. 2 / API declarations | X≥t inclusive | U or proxy variance V | t≥0 | ≤exp(−t²/(2V)) | All | V=1 for U | 0.36787944 | No |
| M1 | Thm 1.3 (13)–(14) | X>t via CDF, X≥t via left limit | Equal support k, weights 1/√k | real | ≤I(t)+dₖ with dₖ<1/√(2πk) | All k | Equal absolute nonzero weights | <0.124716 at k=75 using coarse bound | Partially, k≥75 |
| M6 | Thm 1.1 (1.3) | Sₙ≥t inclusive | Each increment bounded by 1 | t>0 | ≤P(Wⱼ≥t), j=n if n+⌈t⌉ even, else n−1 | All | Independent symmetric, W simple sign walk | j greatest even integer ≤n, P(Wⱼ≥2) | No uniform 1/8 |

For B1 Lemma 2.1, $p>0$ and $0\le a\le b$, the bound is $a^pP(|Y|\ge a)+(b^p-a^p)P(|Y|\ge b)\le E|Y|^p$. For symmetric Y replace both absolute-value events by right tails and halve the right side. B1 p. 3 explicitly gives $P(X\ge1)+P(X\ge\sqrt2)+P(X\ge\sqrt3)+\cdots\le1/2$. For M1, $d_k=\Phi(1/\sqrt k)-1/2$ for odd k and $2^{-k-1}\binom{k}{k/2}$ for even k. The exception involving population size two in the hypergeometric statement does not apply to the binomial case.

##### 3.2 Opposite tails, variants and conditional claims

| Source | Theorem | Event and endpoint | Norm | t | Bound | All n? | Restrictions | At √2 | Implies target? |
|---|---|---|---|---|---|---|---|---|---|
| H1 / H2 | Thm 1.1 / Thm 1.3 | ∣X∣≥t inclusive | U | nonnegative | exact infimum below | All | None | infimum 0 | No, wrong extremum |
| H2 | Thm 1.2 | ∣X∣≥1 inclusive | U | 1 | ≥7/32 | All | None | No upper value | No |
| D1 | Thms 1.1–1.3 | X≥1, X>1, X>0.35 | SD scale | 1, 1, 0.35 | ≥6/64, ≥1/16, ≥1/4 | All eligible | >1 requires two positive weights | No value | No, lower |
| D1 | (12)–(13) | X>t strict | U | 1.42 | >0.04 for M≤0.34, >0.03 for M≤0.43 | All | Numerical lower bounds | Same lower estimates by nesting | No |
| M2 | Cor 2 | ∣X∣≤t closed | Equal U | 1, [√(2/3),1), [√(1/2),√(2/3)) | ≥1/2, 3/8, 5/16 | n≥2 | Equal | Only ≥1/2 by nesting | No |
| M3 / M4 | Thm 3.1 / withdrawn abstract | ∣X∣≥1 inclusive | SD scale | 1 | ≥7/32 | No | n≤7 / n=8 claim | No value | No |
| M5 | Thm 1 (1) | X≤t closed, t≥0 | U | nonnegative | ≤Φ(t)+Φ(M)−1/2 | n≥2 | Distinct sums, large M, see §2 | Does not upper-bound right tail | No |
| T1, T2, T4, T7 | Main, Thm 1, Thm 1.1, Main | ∣X∣≤1 closed | U≤ except T4 U | 1 | ≥0.427685, 1/2−I(2)/(4I(r)), 0.46, 13/32 respectively | All | None | Same central lower bounds by nesting | No |
| T3, T8 | Thms 1.1 | ∣X∣≤1 closed | U | 1 | ≥1/2 | All equal / n≤9 | Equal weights / small n | ≥1/2 by nesting | No |
| T5 | Thm 1 (3) | vector norm ≥t | arbitrary | t≥0 | ≤3824 times matching Gaussian norm tail | Eligible | Span dimension two | No rank-one specialization | No |
| C1 | Thm 1 | ∣X∣≤1 closed | U | 1 | ≥1/(2√n) | All | None | Same weak lower bound by nesting | No |
| C4 | Thm 1.1 proof | ‖sum‖≤r closed | Unit planar steps | r | ≥1/8 conditionally | Case only | Conditioning in proof | Different model | No |
| C8 | p. 27 | ∣increment∣≥SD/2 inclusive | Increment SD | 1/2 | ≥3/16 | Finite increments | Positive variance | No upper value | No |
| C14 | Thm 1.1 | S≥ES and S>ES | Positive Bernoulli weights | Mean | ≥p | All | p≤1/3, strict event 0<p<1/3 | No sign case | No |
| E1 | Thm 1, Cor 1 | X≥t and X>t | U | t>0 | Claimed binomial maxima | All | Invalid general reduction | Inclusive ≥1/4 possible. No validated strict evaluation | No |
| E2 | Thm 1, Table 2 | X>t plus half atom | U | mid-quantile parameter, table t=1.5 | Claimed 0.125 at 1.5 | Claimed finite n and limit | Disputed proof | No tabulated r value | No |
| Bz1 | Thms 2.1, 2.2 | X≥r and X>r | U | r | ≤1/8 | Eligible | a₃≥0.41 or a₃≥0.4 and u≥0 | Claimed 0.125 | Partial claim, conditional |
| Bz1 | Props 3.1, 5.1, 5.2 | ≥r, or both | U | r | Budget formula, ≤1/8, ≤3/32 respectively | Eligible | §5 conditions | Claimed ≤0.125 or ≤0.09375 | Partial claim |
| Bz1 | Thm 4.1 | X>r, X≥r | U | r | ≤1/8, one inclusive exception | No | ≤6 nonzero, u<0 | Exception 1/32 strict, 5/32 inclusive | Partial claim |
| Bz1 | Thm 8.1 | X>r strict | U | r | <1597/12800 | n≥8 | a₈²≥43/400 | <0.124765625 | Partial claim |
| Bz1 | Thm 9.1 | X≥r inclusive | U | r | <31/250 | Eligible | M≤6/25 | <0.124 | Partial claim, computational |
| Bz1 | §10 | X>r, qualified ≥r | U | r | <31999/256000 | n≥8 | a₈≥0.3, positive residual variance for ≥ | <0.12499609375 | Partial claim, conditional |

**H1/H2 exact lower envelope.** For $f(y)=\inf_{X\in\mathcal X}P(|X|\ge y)$, H1 p. 2 and H2 p. 2 give

$$
 f(y)=\begin{cases}
 1 & y=0,\\
 1/2 & 0<y\le1/\sqrt7,\\
 29/64 & 1/\sqrt7<y\le1/\sqrt5,\\
 3/8 & 1/\sqrt5<y\le1/\sqrt3,\\
 1/4 & 1/\sqrt3<y\le2/\sqrt6,\\
 7/32 & 2/\sqrt6<y\le1,\\
 0 & y>1.
 \end{cases}
$$

In particular the one-sided **lower** value $1/8$ belongs to $1/\sqrt3<y\le2/\sqrt6$. D1 p. 13 also lists strict lower estimates $D(0.35,0.35)>1/4,\ D(0.3,1)>3/32,\ D(0.3/\sqrt{0.51},0.3/\sqrt{0.51})>3/16,\ D(0.4,1)>1/12,\ D(0.5,0.5)>1/6,\ D(0.51,1.01)=1/16$. The first argument caps M. These lower guarantees cannot be substituted as upper estimates. For T6, pp. 1–2, (1.1), the observations $Y_i=a_i\varepsilon_i$ have constant squares. The two error terms involving centered squares vanish and the reported fourth triple of constants has $A_3=1.34$.

#### 4. Closest results and the remaining gap

##### 4.1 Keller–Klein and the exact boundary

The difference between K1, (2), and the target is **0.125**. K1 proves a lower bound of 1/2 on the closed slab at 1. The question asks for 3/4 at r. The equal-pair example that saturates K1 below r gives zero strict right tail at r. The sharp range in K1 therefore leaves the endpoint open. The two statements in H1 and H2 and the equivalent formulation in L1 are explicit conjectures.

##### 4.2 Small coefficients and normal approximation

For $M\le0.22$, K1 Lemma 4.6 is a convenient printed estimate but still gives about 0.16265. The simpler K2 specialization after (33) gives $I(r)+0.5583\rho$. Substituting $\rho=0.083$ gives $0.1249885035\ldots$. In particular this covers $M\le0.083$ by the inequality already printed there. **I chose 0.083 solely to illustrate the published formula.** M1 gives an equal-weight check without arbitrary coefficients. These are why the verdict includes partial coverage. I located no independent validation of the substantially larger cutoff 0.24 claimed in Bz1.

##### 4.3 Bentkus–Dzindzalieta and related comparisons

[B1, pp. 1–2](https://arxiv.org/pdf/1307.3451#page=1) gives the optimal multiplicative constant $c_*=[4P(Z\ge\sqrt2)]^{-1}=3.1786555659\ldots$. Its product with $I(r)$ is **exactly 1/4**, double the proposed 1/8. The equality statement uses $X=(\varepsilon_1+\varepsilon_2)/\sqrt2$. The printed event is inclusive. It controls the strict event with the same numerical right side. Z1 reaches the same 1/4 at the closed right endpoint. In Z2 and Z3 the corresponding interval is open at r. The electronically reprinted B1 explicitly warns of repagination, so the page references here are to the reprint.

[P2, Thm 1.1, pp. 4–5](https://arxiv.org/pdf/1007.2137#page=4) uses $C=5\sqrt{2\pi e}\,P(|Z|<1)$ and the further strict comparison $I(t)+C\phi(t)/(9+t^2)<I(t)(1+C/t)$ for $t>0$. Its asymptotic accuracy at infinity gives no sharp value at r. For orthant-symmetric observations and $V=\sum Y_i/\sqrt{\sum Y_i^2}$, P2 Corollary 1.4 applies to V. B1 (1.3) names this self-normalized variable $T_n$. In the usual Student convention, P2 p. 5 and E2 §3 instead give $T=V\sqrt{(n-1)/(n-V^2)}$ when defined. A numerical cutoff on T cannot just be copied to V. For $Y_i=a_i\varepsilon_i$ under U, V is X.

##### 4.4 Pinelis 1204.1761 and the equal-weight obstruction

[P1, pp. 1–3](https://arxiv.org/pdf/1204.1761#page=1) studies $M_*(x)=\sup_{\sum a_i^2=1}P(a\cdot\varepsilon\ge x)$ and the equal-support version $M_{=}(x)=\sup_{j\ge1}P(j^{-1/2}\sum_{i=1}^j\varepsilon_i\ge x)$. I use $M_*$ here to distinguish the paper's M from the coefficient maximum. These are **inclusive** in the rendered PDF. Plain-text extraction can lose the equality stroke. The paper writes Φ for the normal **tail**. Equation (1) gives the Gaussian lower comparison. Page 2 gives $M_*(x)=M_{=}(x)=1/2$ for $0<x\le1$.

In (3), $f^{(n,t)}$ has n copies of $\sqrt{(1-t^2)/n}$, one t and trailing zeros. [Proposition 1, p. 3 (7)](https://arxiv.org/pdf/1204.1761#page=3) gives
$$
 n=10,\quad x=\sqrt{37/5},\quad t=\sqrt{5/37},\qquad
 M_*(x)\ge P(f^{(n,t)}\cdot\varepsilon\ge x)>M_{=}(x).
$$
The proof compares supports through 50,640 computationally and uses $I(x)+0.4748/\sqrt{50641}$ for larger j by (8). On pp. 4–5, (9)–(13), Pinelis discusses Zhubr's finite-dimensional version and the family $x_n=\sqrt{n-3+4/n},\ t_n=1/x_n$ for $n\ge8$, with displayed probability $(n+1)/2^{n+1}$, giving $11/2048$ for the example. Page 5 also reports unrestricted comparisons at $n=8,\ x=\sqrt{11/2}$ and $n=9,\ x=\sqrt{58/9}$. It distinguishes the finite-dimensional comparison from the unrestricted one for large n. I follow the coefficient list in (3) in counting terms. Zhubr's original article was **NOT OPENED**. This result rules out the general optimizer shortcut. It gives neither a $1/8$ upper bound nor a violating example at r.

##### 4.5 Student claims and their revisions

- **[E1 v1, 17 August 2025](https://arxiv.org/pdf/2508.13226v1#page=3).** Let $B_k(t)=2^{-k}\sum_{j=0}^{\lfloor(k-t\sqrt k)/2\rfloor}\binom{k}{j}$, interpreted as zero if the upper limit is negative. Thm 1, (4)–(5), claims $\sup_wP(S(w)\ge t)=\max_{1\le k\le n}B_k(t)$ for every $n\ge1,\ t>0$. Lemma 1, (6), claims equalizing two positive coordinates at fixed squared norm never decreases this tail for $t\ge0$. Corollary 1, (7), claims the strict maximum is $\max_{k\le n}\{B_k(t)-P(k^{-1/2}\sum_{i=1}^k\varepsilon_i=t)\}$. Theorem 2, (8), claims eventual constancy in n for each fixed positive t. The binomial count describes an equal vector. The general maximization is the disputed step.
- **[E2 v2, 2 September 2025](https://arxiv.org/pdf/2508.13226v2#page=1), latest version shown.** The cover reads 3 September. The abstract and (1)–(3) now concern a mid-quantile based on $P(S>t)+\tfrac12P(S=t)\ge\alpha$, with $\alpha<1/2$. The braces in (2) and the use of $M_n(t)$ for a supremum involving α in (3) are inconsistent. Thm 1 still uses $t>0$. Lemma 1, (5)–(7), now claims a two-coordinate rotation raises the upper median on the level set at any positive atom if the nonzero weights are unequal. Section 1.4 still references strict formulas. Section 3 claims an implication for continuous variables. Page 6 Table 2 is explicitly mid-tail, giving 0.125 at **1.5**, 0.0625 at **√3**, and 0.035156 at **2**. There is no row for r. Section 5 p. 8 acknowledges an erroneous earlier claim. A continuous-law statement does not dispose of the atoms of a fixed sign sum.
- **[P3 v3, 5 September 2025](https://arxiv.org/pdf/2509.02410#page=1), latest version shown.** ArXiv's history lists 2, 3 and 5 September 2025. The typeset p. 1 date “5 August 2015” conflicts with the version history. Pinelis directly rejects E1 using P1 Prop 1 and Zhubr, identifies a continuity mismatch and reports failure of E1 (12) at $\alpha=0,\ u=3/8,\ v=5/8,\ t=1/8$. For E2 he questions existence of the maximum in (2), the inference from Lemma 1, a sign in (6), and concavity of a nondegenerate discrete CDF on the positive half-line. His conclusion for v2 is that **at least its proof fails**. It would overstate the comment to report a disproof of every reformulated v2 claim.

E2 supersedes E1 on its own arXiv record. P3 is a separate critical comment. I found no subsequent arXiv version repairing the argument. Neither manuscript supplies a usable specialization to the target.

#### 5. Unconfirmed or suspect items

##### 5.1 Robert Barritz and the identifier collision

**The deposit is confirmed. The mathematics is UNCONFIRMED and excluded from the established results.** [arXiv:2612.03467](https://arxiv.org/abs/2612.03467) is Kun Fang's paper on qubit channels, v1 of 2 December 2026. The number used by [Hexagon](https://hexagonmath.org/2612.03467v1) belongs to that site's namespace. Searches by name, title, number and distinctive phrases found no arXiv record for the Barritz manuscript under another ID. This is a negative search result, not a guarantee against an unindexed or differently titled upload.

The byline, Hexagon contributor credit and [Zenodo record](https://zenodo.org/records/23287043) identify **Robert Barritz**, with ORCID 0009-0009-0515-060X displayed. I could not independently check his ORCID profile. Zenodo lists **version DOI 10.5281/zenodo.23287043**, version 2.0-candidate.2, published 10 October 2026 and modified 18 December. Hexagon v1 is dated 17 December, shows no separate assigned DOI, and names 10.5281/zenodo.22773903 as the master DOI in the contributor comments. I could not resolve the latter independently. I read the [23-page PDF served by Hexagon](https://hexagonmath.org/pdf/2612.03467v1), not a byte-verified copy from Zenodo. The landing page was accessible through a browser despite failed direct service requests. A DOI establishes the deposit's identity. It supplies no peer review.

Hexagon labels the text primarily AI-generated and records limited human understanding. The [aiXiv listing](https://aixiv.online/abs/2612.06996) indexed it on 18 December and relays a declaration of no human author claimed and no named tools. The manuscript itself, p. 22 under “Tools, computation and assurance,” describes Barritz directing the work and ChatGPT and Codex contributing to proofs, code, checking and exposition. It describes a fresh-context review using the same system, limits what was independently rederived, and records no qualified human technical assessment or formalization. I found no independent verification. The [aiXiv problem page](https://aixiv.online/problems/hollom-portier-conjecture-on-rademacher-tails-at-2) counts **three partial entries from one manuscript**. It labels the question unresolved.

##### 5.2 What the manuscript actually claims

All rows below are reports of claims. In the notation of Bz1 take $t=\sqrt2,\ p=a_1,\ q=a_2,\ c=a_3,\ b=a_4,\ S=p+q+c,\ u=S-b-t,\ L=\sum_{i\ge4}a_i$, with sorted nonnegative weights padded by zeros. L is a tail radius, not the normalization.

| Bz1 location | Claim and trust condition |
|---|---|
| [p. 2, Thms 2.1–2.2](https://hexagonmath.org/pdf/2612.03467v1#page=2) | Both probabilities ≤1/8 for $c\ge41/100$, or $c\ge2/5$ and $u\ge0$, conditional on analytic imports and certificate contracts. Strict equality iff $L<S-t$. Inclusive equality iff $L\le S-t$, with the extra vector $(2,2,2,2,1,1)/\sqrt{18}$ in Thm 2.1. |
| p. 4, Prop 3.1 | For $u<0$, put $V=\sum_{i\ge5}a_i^2$, $d_\sigma=t-\sum_{i=1}^4\sigma_i a_i$. Claimed inclusive upper bound $(2+\sum_{\sigma\ne ++++}\min(1,V/d_\sigma^2))/32$. The sufficient sum budget is 2. |
| [p. 5, Thm 4.1](https://hexagonmath.org/pdf/2612.03467v1#page=5) | At most six nonzero weights and $u<0$. Strict ≤1/8 throughout. Inclusive ≤1/8 except at $(2,1,1,1,1,0)/\sqrt8$, with probabilities 5/32 inclusive and 1/32 strict and atom 1/8. Credited in the manuscript to an AI review. |
| pp. 6–7, Props 5.1–5.2 | With $c>0,\ \alpha=S-t,\ \delta_i=2i-\alpha$ for $i=p,q,c$, both ≤1/8 for $\delta_c\le L<\delta_q$. For six heads $p,q,c,b,e,f$ with sum T and actual remainder of radius R, both ≤3/32 if $T-2p+R<t,\ T-2(e+f)+R<t,\ T-2c-R>t$. |
| p. 8, Lem 6.1 | For symmetric Y and $k\ge2$ real thresholds with $\sum d_i\ge0$, the claimed strict sum satisfies $\sum_iP(Y>d_i)\le k-1$. |
| pp. 8–9, Prop 7.1 and Cor 7.2 | For m heads of sum H and independent symmetric remainder Y, subsets A of size j, $k=m/j$ an integer ≥2, $kt-(k-2)H\ge0$, the sum of $P(Y>t-H+2\sum_{i\in A}a_i)$ over A is ≤$\binom mj(k-1)/k$. For eight heads and pairs the cap is 21. |
| p. 9, Thm 8.1 (4.1) | $a_8^2\ge43/400$ gives strict probability $<1597/12800$. |
| [pp. 11–13, Thm 9.1 (5.1)–(5.4)](https://hexagonmath.org/pdf/2612.03467v1#page=11) | $M\le6/25$ gives inclusive probability $<31/250$. Uses K1 Prop 4.2 at $T=13,\ q=1/5$ in the integration notation, with 10,000, 100,000 and 10,000 cells and claimed total allowance 0.0009248. No independent quadrature check made. |
| [p. 13, §10](https://hexagonmath.org/pdf/2612.03467v1#page=13) | Conditional cover for $a_8\ge3/10$ claims strict probability $<31999/256000$. Inclusive conclusion only for positive remaining variance. At eight equal weights it gives 37/256 inclusive and 9/256 strict. |

**Confirmed discrepancy.** Bz4's third entry names $(2,2,2,2,1,1)/\sqrt{18}$ as the inclusive exception in the negative six-support case. Bz1 Thm 4.1 instead gives $(2,1,1,1,1,0)/\sqrt8$. The former is listed as an **equality** case in Thm 2.1. The registry summary is unsafe to use as the theorem statement.

##### 5.3 Other AI and formalization checks

- F1–F4 and F7–F11 yielded no verified formal statement or proof of either the exact target or the scalar Keller–Klein theorem in the material I could access. The Formal Conjectures subject browser returned a filter interface. Direct GitHub code search failed. F3, Erdős 520, concerns a random multiplicative function. I found no basis for assigning this tail question an Erdős problem number.
- F5 is mathlib's independent sub-Gaussian summation theorem. F6 documents finite-bit-string Rademacher tails. The documented one-sided bound is $e^{-1}$ here. I did not compile Lean or check declaration dependencies. Lean Zulip's live page failed, the archive index opened, and the AFP index opened. Those are limited checks.
- F10–F17 supplied no independently verified resolution in the pages seen. A1–A3 concern vector or spherical problems at radius 1. Model screening and deposit status were not treated as verification. L1 is a traceable personal-site restatement. M4 is a withdrawn preprint on a different inequality. No AI-generated disproof of the target was located.

#### 6. Search log

##### 6.1 Forward citations since January 2023

I checked both preprint and journal records. R1–R4 displayed respectively **0, 3, 0 and 23** citation entries. H2's publisher HTML under Article Metrics showed 2 Crossref citations. These are separate snapshots with duplicates, different years and different coverage. A zero on a preprint record is especially uninformative. I screened the visible lists, searched citing text and titles and followed likely matches. In the table, H means H1 or H2 and K means K1 or K2. The source table gives the bibliographic details. A title or abstract screen cannot exclude a formula hidden in the full text.

| Citing source | Cites | Place checked | Match or reason for exclusion |
|---|---|---|---|
| H1 / H2 | K | §6 pp. 23 / 21 | **Exact** strict tail, √2 and 1/8 as a conjecture. |
| L1 | Both | HTML Conjs 5, 7, 9 and links | **Exact** slab and reflected one-sided forms. Exposition, not a research proof. |
| Bz1 | Both | pp. 1–2, 5, 9, 11–13, 23, refs [2]–[3] | **Exact restricted** claims. AI-assisted, see §5. |
| E2 | H | pp. 2–6, 8, 11 [7] | Discusses strict tails and mid-tails, 1/8 at other thresholds. See P3. Earlier E1 separately inspected. |
| C4 | K | p. 13 proof of Thm 1.1, p. 15 [6] | Both √2 and 1/8 appear together. Lower bound conditional on a planar partial sum being in the disk, followed by three further signs. |
| C14 | Both | §1 (1)–(2), App B Prop B.16, refs [10], [13] | Strict exceedance at the mean for biased Bernoulli variables. Occurrences of 1/8 include arithmetic or coefficient restrictions. |
| C8 | K | p. 27, p. 40 [13] | Upper event at half the increment SD in a second-moment lower bound. Original display uses ≥, then writes a strict squared event. No target estimate. |
| C1, C2, C5, C15 | K | C1 pp. 1–2 [5], C2 p. 2 [4], C5 p. 2 [8], C15 §1 [17] | Unit slab, other distribution families, binomial or moment estimates. No target claim identified. C1 is a 2023 revision. |
| C3, C6, C9 | Both | C3 §1 [5–6], C6 p. 6 [13–14], C9 p. 2 [4,8] | Anti-concentration, vector norm events or parametric distributions. C6 discusses √2 in a different normalization. |
| C16 | Both | Indexed references only | October 2026 Student article. Full text **NOT OPENED**. No endpoint determination. |

R2's three visible items correspond to Edelman, C16 and C6. The K record includes both H versions and repeats of other works. Other displayed records concerned gamma and F distributions, sampling discretization, walk recurrence and earlier work. I did not obtain a complete publisher-independent citing corpus. Search terms and failed citation endpoints are below. “Since January 2023” includes updates in this period, distinguished where known.

##### 6.2 How to read the counts

I logged 453 discovery requests, including 40 robots exclusions, plus 186 native-form requests. The discovery tools were OpenAI web search (W, system2), a second web search backend (D, system3), and the arXiv full-text literature index (T, literature_search_query). Native search forms were also requested directly. All dates below are in New York. The search engine may ignore a date operator, so I checked dates on the records used for the verdict.

**Counts use a/b.** The numerator counts relevant sources matched to §2. The denominator counts distinct result URLs or paper identifiers returned to this review. It is a reproducible, deliberately narrow count of documented matches. Generic mentions, unopened leads and other mirrors can be relevant without being counted. It is not an engine's estimate of all matches. Counts use displayed result links, removing fragments and query strings, merging arXiv abstract/PDF/HTML and version links by ID, and grouping alternate primary links for the same work. E1 and E2 count as one arXiv ID, shown as E2 in the search log. Citation pages are separate records. Only matching hosts and paths count in the six site-filter columns. Result windows were limited. **0/0** means no results retained or returned in that window. **R** means robots exclusion, and **NA** means the requested interface failed, with hit count unknown. These are not negative searches.

##### 6.3 Mandatory terminology, 20 December 2026

Every row below represents eight distinct discovery requests and six native requests. W and T used the exact string shown. For each of the next six columns, W used the exact literal prefix in the key, one space, then the unchanged string. The 186 native URL requests used the same strings, URL-encoded, with **NA for every native result count**. §7.1 gives all 186 links. The native arXiv request specified abstract search. The arXiv full-text index was available independently. A search limited to arXiv abstract-page URLs is only a fallback, as are the other site searches. The six site columns must not be interpreted as successful database login or native results.

| GS | AX | SS | MO | ZB | MS |
|---|---|---|---|---|---|
| site:scholar.google.com | site:arxiv.org/abs | site:semanticscholar.org | site:mathoverflow.net | site:zbmath.org | site:mathscinet.ams.org |

| # | Exact query | W | T full text | GS | AX | SS | MO | ZB | MS |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `"Rademacher sums" tail √2 1/8` | 4/8 | 7/8 | 0/0 | 2/4 | 0/0 | 1/7 | 0/0 | R |
| 2 | `"weighted Bernoulli sums" tail bound` | 1/9 | 0/5 | 0/0 | 1/1 | 0/0 | 0/8 | 0/0 | R |
| 3 | `"randomly signed sums" tail` | 2/9 | 3/4 | 0/0 | 3/3 | 0/0 | 1/4 | 0/0 | R |
| 4 | `"Tomaszewski conjecture" variants` | 1/9 | 3/4 | 0/0 | 1/1 | 0/0 | 1/8 | 0/0 | R |
| 5 | `"Tomaszewski conjecture" strengthening` | 3/9 | 4/5 | 0/0 | 0/0 | 0/0 | 1/8 | 0/0 | R |
| 6 | `"Tomaszewski conjecture" one-sided` | 4/9 | 5/7 | 0/0 | 2/2 | 0/0 | 1/8 | 0/0 | R |
| 7 | `"Tomaszewski conjecture" strict` | 1/9 | 7/9 | 0/0 | 0/0 | 0/0 | 1/8 | 0/0 | R |
| 8 | `"Hollom Portier" conjecture` | 2/10 | 2/7 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 9 | `"cube slab"` | 0/8 | 0/4 | 0/0 | 0/0 | 0/0 | 0/1 | 0/0 | R |
| 10 | `"hypercube slab"` | 0/9 | 0/7 | 0/0 | 0/0 | 0/0 | 0/1 | 0/0 | R |
| 11 | `"fraction of the cube in a slab"` | 0/10 | 0/8 | 0/0 | 0/0 | 0/0 | 0/9 | 0/0 | R |
| 12 | `"Chvátal conjecture" Rademacher` | 0/9 | 1/8 | 0/0 | 0/0 | 0/0 | 0/8 | 0/0 | R |
| 13 | `"Oleszkiewicz" Rademacher tail` | 0/10 | 2/7 | 0/0 | 0/1 | 0/0 | 1/8 | 0/0 | R |
| 14 | `"Hitczenko Kwapień" Rademacher` | 2/9 | 5/7 | 0/0 | 1/1 | 0/0 | 0/0 | 0/0 | R |
| 15 | `"Montgomery-Smith" Rademacher tail` | 0/8 | 1/9 | 0/0 | 0/0 | 0/0 | 0/10 | 0/0 | R |
| 16 | `"Dzindzalieta" Rademacher tail` | 3/10 | 5/7 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 17 | `"optimal Student tail"` | 0/9 | 1/9 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 18 | `"self-normalized sums" optimal bound` | 1/10 | 2/10 | 0/0 | 0/0 | 0/0 | 0/4 | 0/0 | R |
| 19 | `"Pinelis" Rademacher` | 0/10 | 3/8 | 0/0 | 0/0 | 0/0 | 0/10 | 0/0 | R |
| 20 | `"Pinelis" Student` | 0/7 | 3/6 | 0/0 | 0/0 | 0/0 | 0/2 | 0/0 | R |
| 21 | `"Pinelis" "exact tail"` | 0/6 | 2/7 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 22 | `"Bentkus" Rademacher "tail"` | 1/10 | 3/6 | 0/0 | 0/0 | 0/0 | 0/2 | 0/0 | R |
| 23 | `"Efron's inequality" Rademacher sum` | 0/10 | 0/5 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 24 | `"Eaton's inequality" Rademacher sum` | 0/10 | 0/8 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 25 | `"Khinchin" inequality sharp tail` | 0/10 | 1/7 | 0/0 | 0/4 | 0/0 | 0/10 | 0/0 | R |
| 26 | `"Khintchine" inequality sharp tail` | 0/10 | 1/7 | 0/0 | 1/4 | 0/0 | 1/10 | 0/0 | R |
| 27 | `"tail jump" Rademacher` | 0/10 | 1/7 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 28 | `"atom at threshold" Rademacher` | 1/9 | 3/7 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 29 | `"sum of signs" "three-quarters"` | 0/10 | 0/8 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | R |
| 30 | `"3/4 of the hypercube"` | 0/9 | 0/7 | 0/0 | 0/0 | 0/0 | 0/9 | 0/0 | R |
| 31 | `"unimodal" "Rademacher" "lattice" tail` | 0/9 | 2/6 | 0/0 | 0/0 | 0/0 | 0/2 | 0/0 | R |

**Retained source IDs for the matrix.** The other four site filters contributed no matching source IDs.

| # | W matches | T matches | AX matches | MO matches |
| --- | --- | --- | --- | --- |
| 1 | F6, Bz4, Bz3, Bz1 | E2, P1, T2, H1, T5, D1, P3 | P2, D1 | L3 |
| 2 | C14 | — | C14 | — |
| 3 | K2, K1 | T2, T1, K1 | K1, T7, T1 | L3 |
| 4 | K2 | M3, M2, T3 | T4 | L3 |
| 5 | K2, T4, K1 | M3, H1, M2, T3 | — | L3 |
| 6 | K2, K1, R4, T4 | C1, H1, M2, T3, K1 | K1, T4 | L3 |
| 7 | K2 | M3, T7, K1, T8, M2, T4, T3 | — | L3 |
| 8 | Bz4, C6 | C3, C10 | — | — |
| 9 | — | — | — | — |
| 10 | — | — | — | — |
| 11 | — | — | — | — |
| 12 | — | C9 | — | — |
| 13 | — | P2, M3 | — | L3 |
| 14 | M4, H2 | H1, M3, C3, D1, K1 | M4 | — |
| 15 | — | P2 | — | — |
| 16 | K2, B1, M6 | K1, T2, T1, P2, T8 | — | — |
| 17 | — | T6 | — | — |
| 18 | C13 | B1, C13 | — | — |
| 19 | — | T5, B1, P2 | — | — |
| 20 | — | P3, E2, T6 | — | — |
| 21 | — | P2, E2 | — | — |
| 22 | B1 | P2, T2, T1 | — | — |
| 23 | — | — | — | — |
| 24 | — | — | — | — |
| 25 | — | P2 | — | — |
| 26 | — | C15 | C15 | L3 |
| 27 | — | E2 | — | — |
| 28 | Bz1 | P1, E2, T3 | — | — |
| 29 | — | — | — | — |
| 30 | — | — | — | — |
| 31 | — | P3, C12 | — | — |

##### 6.4 Additional discovery, forward citation, registry and recency searches

| Request | Dec 2026 | Engine | Exact query | Hits | Retained IDs |
| --- | --- | --- | --- | --- | --- |
| Q0 | 20 | W | `"Barritz" Rademacher Hollom Portier "2612.03467"` | 1/1 | Bz3 |
| Q1 | 20 | W | `"Rademacher" "Hollom" "Portier"  conjecture strict upper tail sqrt 2 2026 proof` | 4/7 | H1, Bz4, C6, Bz3 |
| Q2 | 20 | W | `"A tight Gaussian bound" Dzindzalieta pdf` | 2/6 | B1, Z3 |
| Q3 | 20 | W | `"Proof of Tomaszewski" Keller Klein Advances Mathematics DOI pdf` | 1/10 | L3 |
| Q4 | 20 | W | `"Tight lower bounds" "Hollom" "Portier" pdf random structures` | 1/9 | R1 |
| Q5 | 20 | W | `"Keller" "Klein" "Proof of Tomaszewski’s Conjecture" "10.1016" 2022` | 1/6 | Bz1 |
| Q6 | 20 | W | `"Coefficient Regimes and Tail Compensation" "Barritz" DOI Zenodo` | 2/3 | Bz1, Bz3 |
| Q7 | 20 | W | `site:arxiv.org "Barritz" OR "Coefficient Regimes and Tail Compensation"` | 0/0 | — |
| Q8 | 20 | W | `"Hollom–Portier" "Rademacher" after:2026-12-19` | 2/9 | Bz4, Bz3 |
| Q9 | 20 | W | `"Rademacher" "sqrt(2)" "1/8" probability conjecture "tail" signs` | 4/4 | Bz4, Bz1, K2, Bz3 |
| Q10 | 20 | W | `"Rademacher sums" tail "Portier" december 2026 arxiv AI proof weighted` | 3/10 | Bz3, Bz4, Bz1 |
| R0 | 20 | W | `"Tight Anti-Concentration of Rademacher Sums" references 2026 "Hollom" Rademacher sums` | 2/7 | H2, Bz1 |
| R1 | 20 | W | `"2306.07811" Rademacher references since:2023` | 2/8 | A1, R1 |
| R2 | 20 | W | `"2006.16834" "Rademacher" 2026 site:arxiv.org/pdf` | 0/0 | — |
| R3 | 20 | W | `"Proof of Tomaszewski's conjecture on randomly signed sums" Rademacher "2026" citations` | 1/10 | Bz1 |
| R4 | 20 | W | `site:arxiv.org "Portier" "Hollom" "Rademacher" 2025 2026 Keller` | 1/1 | C6 |
| R5 | 20 | W | `"proof of Tomaszewski's conjecture" "Hollom" "Portier" Rademacher after:2023-01-01` | 2/9 | H2, R1 |
| R6 | 20 | W | `"Hollom" "Portier" "Keller" "Rademacher" "1/8"` | 5/9 | H2, Bz1, R1, R2, L1 |
| R7 | 20 | W | `"Hollom" "Portier" "Rademacher" tail counterexample 6.2 OR 6.1` | 5/8 | Bz4, H2, C6, R1, R2 |
| R8 | 20 | W | `"Hollom" "Rademacher" "sqrt{2}" 2026 probability` | 4/9 | Bz4, C6, Bz3, H2 |
| R9 | 20 | W | `"sharp upper bounds" Dzindzalieta Rademacher (1, sqrt) sums` | 1/10 | M2 |
| R10 | 20 | W | `"maximal probability" Rademacher weighted sums Dzindzalieta bounds "1/8"` | 0/7 | — |
| R11 | 20 | W | `"Edelman" "Pinelis" conjecture "Rademacher" 2026 corrections Student T statistic` | 0/10 | — |
| R12 | 20 | W | `"2508.13226" "2509.02410" "mid-quantile"` | 0/0 | — |
| R13 | 20 | W | `"Barritz" "zenodo" 22773903 Rademacher DOI` | 1/10 | Bz1 |
| R14 | 20 | W | `"Barritz" "23287043" Rademacher sums AI review` | 1/1 | Bz1 |
| R15 | 20 | W | `"Aggregate Head Layers" Rademacher "Barritz"` | 0/0 | — |
| R16 | 20 | W | `"Robert Barritz" "Rademacher" OR "Hollom" site:zenodo.org` | 0/0 | — |
| R17 | 20 | W | `"Rademacher" "Hollom" upper "strict" site:arxiv.org after:2026-12-19` | 0/0 | — |
| R18 | 20 | W | `"Tomaszewski" "signed sums" new proof after:2026-12-19` | 0/7 | — |
| R19 | 20 | W | `site:arxiv.org "sums" "Rademacher" "new" tail "Keller" sharp optimal 2026` | 0/0 | — |
| R20 | 20 | W | `"Barritz" site:arxiv.org author` | 0/0 | — |
| R21 | 20 | W | `site:mathoverflow.net Tomaszewski "Rademacher" upper tail bound 1/8 inequality` | 1/9 | L3 |
| R22 | 20 | W | `site:erdosproblems.com "Hollom" "Portier" Rademacher` | R | — |
| R23 | 20 | W | `site:erdosproblems.com "Tomaszewski" randomly signed sums` | R | — |
| R24 | 20 | W | `site:erdosproblems.com "Rademacher" tail "1/8"` | R | — |
| R25 | 20 | W | `site:github.com "Hollom" "Portier" "Rademacher"` | 1/1 | HG |
| R26 | 20 | W | `site:github.com "Tomaszewski" "Rademacher" proof conjecture` | 1/9 | KC |
| R27 | 20 | W | `site:github.com "Hollom-Portier" Rademacher tail` | 1/3 | HG |
| R28 | 20 | W | `site:github.com/leanprover-community/mathlib4 Rademacher tail Tomaszewski` | 1/5 | F4 |
| R29 | 20 | W | `site:leanprover-community.github.io/mathlib4_docs Rademacher tail probability` | 0/8 | — |
| R30 | 20 | W | `site:leanprover.zulipchat.com "Tomaszewski" OR "Rademacher sums"` | 0/0 | — |
| R31 | 20 | W | `site:leanprover-community.github.io/archive "Hollom" OR "Tomaszewski" OR "Rademacher sums"` | 0/5 | — |
| R32 | 20 | W | `site:isa-afp.org "Tomaszewski" OR "Rademacher sums"` | 0/0 | — |
| R33 | 20 | W | `site:isa-afp.org "Rademacher" tail inequality Hoeffding` | 0/3 | — |
| R34 | 20 | W | `site:github.com/google-deepmind/formal-conjectures Tomaszewski OR Rademacher OR "Portier"` | 1/10 | F3 |
| R35 | 20 | W | `site:google-deepmind.github.io/formal-conjectures Tomaszewski OR Rademacher OR "Portier"` | 1/3 | F2 |
| R36 | 20 | W | `"open problems solved by AI" mathematics registry Lean list` | 1/8 | F11 |
| R37 | 20 | W | `"AI" "Tomaszewski" "Rademacher" formalization Lean GitHub proof theorem` | 4/10 | A2, A3, H2, A1 |
| R38 | 20 | W | `"Hollom-Portier" OR "Hollom–Portier" "Lean" proof math formalization Rademacher` | 2/8 | Bz4, A1 |
| R39 | 20 | W | `site:ai-proofs.com "Rademacher" OR "Tomaszewski"` | 0/0 | — |
| R40 | 20 | W | `site:erdosproblems.ai "Tomaszewski" OR "Hollom–Portier" Rademacher` | 0/6 | — |
| R41 | 20 | W | `site:github.com "AI" "open problems" mathematics solved proof list Rademacher sums` | 3/10 | F12, F13, F15 |
| R42 | 20 | W | `site:aixiv.online "Rademacher" "Hollom" OR "Tomaszewski"` | 3/5 | Bz4, Bz3, A2 |
| R43 | 20 | W | `site:hexagonmath.org "Rademacher" "Hollom" "conjecture"` | 1/1 | Bz1 |
| R44 | 20 | W | `site:arxiv.org Rademacher theorem "Tomaszewski" Formalization Lean AI proof` | 0/7 | — |
| R45 | 20 | W | `"Hollom" "Portier" tail cube "1/8" signed solutions 2026 -Barritz` | 4/9 | Bz4, Bz3, R2, R1 |
| R46 | 20 | W | `"probability" "one eighth" "Rademacher" sharp sqrt(2) sign sums` | 0/9 | — |
| R47 | 20 | W | `"Tomaszewski" "3/4" "√2" hypercube Rademacher 2026` | 5/10 | L1, A3, H2, L2, R2 |
| R48 | 20 | W | `"Rademacher" sharp upper tail "1/8" "sqrt{2}" -Barritz` | 3/8 | Bz1, Bz4, Bz3 |
| R49 | 20 | W | `"Zhubr" "N-cube" Rademacher pdf extremal problem` | 1/8 | Z2 |
| R50 | 20 | W | `"Edelman" "Student" Rademacher "P(S" tail bounds conjecture 2026` | 0/10 | — |
| L0 | 20 | T | `"Tight lower bounds for anti-concentration of Rademacher sums and Tomaszewski's counterpart problem"` | 4/4 | H1, C3, T1, K1 |
| L1 | 20 | T | `"Tight Anti-Concentration of Rademacher Sums" Hollom Portier` | 4/5 | C3, E2, H1, C9 |
| L2 | 20 | T | `"2306.07811" Rademacher` | 1/1 | H1 |
| L3 | 20 | T | `"Proof of Tomaszewski’s conjecture on randomly signed sums" Keller Klein Rademacher` | 7/7 | T2, C2, C3, T9, K1, C5, C4 |
| L4 | 20 | T | `"2006.16834" Keller Klein` | 4/4 | T2, D1, K1, T9 |
| L5 | 20 | T | `"Tomaszewski" "sums" "Keller" "Portier"` | 5/5 | C1, K1, C3, C9, H1 |
| L6 | 20 | T | `Rademacher sums Hollom Portier strict tail probability bound conjecture 6.1` | 5/6 | H1, C3, C14, C9, E2 |
| L7 | 20 | T | `Rademacher sums "Hollom" "1/8" square root of two` | 5/5 | C3, H1, E2, C7, C9 |
| L8 | 20 | T | `Rademacher sums tail upper extremal Keller Klein Prawitz a1` | 4/4 | K1, D1, H1, T5 |
| L9 | 20 | T | `Rademacher Efron Edelman Zhubr Pinelis counterexample self-normalized sums maximum tails` | 3/3 | P1, P3, M7 |
| L10 | 20 | T | `"Robert Barritz" Rademacher` | 0/9 | — |
| L11 | 20 | T | `"Coefficient Regimes and Tail Compensation for Rademacher Sums"` | 5/8 | B1, D1, T4, K1, C11 |
| L12 | 20 | T | `Tomaszewski sharp bound 3/4 slab cube signs sqrt 2` | 3/9 | C1, K1, H1 |
| L13 | 20 | T | `"Worst-case Nonparametric Bounds for the Student T-statistic" Pinelis 2026` | 2/3 | P3, E2 |
| L14 | 20 | T | `"Keller" "Klein" Tomaszewski 1/8 strict tail probability after:2023-01-01` | 4/4 | K1, C1, H1, D1 |
| L15 | 20 | T | `"Hollom" strict Rademacher probability bound 2026 1/8 after:2026-12-19` | 6/7 | H1, C14, E2, C3, C10, C7 |
| D0 | 20 | D | `"Tight lower bounds for anti-concentration of Rademacher sums and Tomaszewski's counterpart problem"` | 3/5 | H1, H2, R1 |
| D1 | 20 | D | `"Tight Anti-Concentration of Rademacher Sums" Hollom Portier` | 2/7 | H2, H1 |
| D2 | 20 | D | `"2306.07811" Rademacher` | 3/8 | R1, L3, C6 |
| D3 | 20 | D | `"Proof of Tomaszewski’s conjecture on randomly signed sums" Keller Klein Rademacher` | 2/9 | K2, K1 |
| D4 | 20 | D | `"2006.16834" Keller Klein` | 1/10 | R3 |
| D5 | 20 | D | `"Tomaszewski" "sums" "Keller" "Portier"` | 5/7 | R2, L1, R1, A1, H2 |
| D6 | 20 | D | `Rademacher sums Hollom Portier strict tail probability bound conjecture 6.1` | 3/5 | Bz4, Bz1, H2 |
| D7 | 20 | D | `Rademacher sums "Hollom" "1/8" square root of two` | 4/4 | Bz4, Bz1, L1, H2 |
| D8 | 20 | D | `Rademacher sums tail upper extremal Keller Klein Prawitz a1` | 2/7 | H2, Bz1 |
| D9 | 20 | D | `Rademacher Efron Edelman Zhubr Pinelis counterexample self-normalized sums maximum tails` | 1/10 | P2 |
| D10 | 20 | D | `"Robert Barritz" Rademacher` | 2/6 | Bz1, Bz3 |
| D11 | 20 | D | `"Coefficient Regimes and Tail Compensation for Rademacher Sums"` | 3/5 | Bz1, Bz4, Bz3 |
| D12 | 20 | D | `Tomaszewski sharp bound 3/4 slab cube signs sqrt 2` | 1/7 | L2 |
| D13 | 20 | D | `"Worst-case Nonparametric Bounds for the Student T-statistic" Pinelis 2026` | 2/6 | E2, P3 |
| D14 | 20 | D | `"Keller" "Klein" Tomaszewski 1/8 strict tail probability after:2023-01-01` | 3/7 | R1, Bz1, K2 |
| D15 | 20 | D | `"Hollom" strict Rademacher probability bound 2026 1/8 after:2026-12-19` | 4/6 | Bz4, Bz3, Bz1, H2 |
| A0 | 20 | W | `site:erdosproblems.com AI solved problems list` | R | — |
| A1 | 20 | W | `site:github.com/teorth/erdosproblems AI solved problems status` | 1/10 | F10 |
| A2 | 20 | W | `site:github.com/teorth/erdosproblems Rademacher OR Tomaszewski OR "Hollom-Portier"` | 3/10 | F3, HG, F13 |
| A3 | 20 | W | `site:github.com/google-deepmind/formal-conjectures "Tomaszewski"` | 1/9 | KC |
| A4 | 20 | W | `site:github.com/google-deepmind/formal-conjectures "Rademacher" "Keller"` | 0/3 | — |
| A5 | 20 | W | `site:leanprover-community.github.io "Rademacher" tail sum probability` | 0/8 | — |
| A6 | 20 | W | `site:leanprover-community.github.io/archive "Tomaszewski"` | 0/3 | — |
| A7 | 20 | W | `site:mathlib.org "Tomaszewski" "Rademacher"` | 0/0 | — |
| A8 | 20 | W | `site:isa-afp.org "Rademacher" random variables tail sums` | 0/3 | — |
| A9 | 20 | W | `site:github.com "Rademacher" "Tomaszewski" Lean Isabelle formal proof` | 1/10 | KC |
| A10 | 20 | W | `site:github.com "Rademacher" "Hollom" strict 1/8 tail Lean` | 2/2 | HG, HC |
| A11 | 20 | W | `site:github.com "Rademacher" "Portier" strict tail sqrt2` | 1/8 | HG |
| A12 | 20 | W | `site:leansearch.net "Rademacher" tails` | 0/0 | — |
| A13 | 20 | W | `"AI" open mathematics problem solved registry "Rademacher" "Hollom"` | 1/9 | Bz3 |
| A14 | 20 | W | `site:airr.science "Hollom" Rademacher sums "√2"` | 1/3 | A1 |
| A15 | 20 | W | `"Tomaszewski" "1/8" Rademacher conjecture site:zenodo.org` | 0/4 | — |
| A16 | 20 | W | `site:arxiv.org "tail" "Hollom" weighted Rademacher 2026` | 1/1 | C6 |
| A17 | 20 | W | `site:arxiv.org "Keller" "Klein" Rademacher 2026 Tomaszewski conjecture sums inequality` | 3/8 | K1, H1, C6 |
| A18 | 20 | W | `site:arxiv.org "Rademacher" "√2" conjecture Hollom 2026` | 1/4 | C6 |
| A19 | 20 | W | `"Tomaszewski" "Hollom" citation 2026 "Rademacher" conjecture probability after:2026-12-19` | 0/2 | — |
| A20 | 20 | W | `site:semanticscholar.org/paper "Tight anti-concentration of Rademacher sums"` | 0/0 | — |
| A21 | 20 | W | `site:semanticscholar.org/paper "Proof of Tomaszewski's conjecture on randomly signed sums"` | 0/0 | — |
| A22 | 20 | W | `site:openalex.org "Tight Anti-Concentration of Rademacher Sums"` | 0/0 | — |
| A23 | 20 | W | `site:openalex.org "Proof of Tomaszewski"` | 0/0 | — |
| A24 | 20 | W | `site:researchgate.net/publication "Proof of Tomaszewski's conjecture on randomly signed sums" cited by` | 3/10 | R4, R3, R1 |
| A25 | 20 | W | `"Tight Anti-Concentration of Rademacher Sums" citation cited by openalex zbmath 2026` | 2/8 | H2, Bz1 |
| A26 | 20 | W | `"Rademacher" "Hollom" "Portier" theorem optimal strict probability 0.125 site:mathoverflow.net` | 0/0 | — |
| A27 | 20 | W | `"Rademacher" "strict" "√2" "1/8" upper bound sign sums site:math.stackexchange.com` | 0/0 | — |
| A28 | 20 | W | `"A universal 1/16" "Tomaszewski" site:arxiv.org` | 0/0 | — |
| A29 | 20 | W | `"Tomaszewski" "Rademacher" inequalities collection github AI list conjectures solved December 20 2026` | 2/10 | A2, KC |
| A30 | 20 | W | `site:almostsuremath.com "Rademacher" "√2" conjecture true slab 2026` | 2/10 | L1, L2 |
| A31 | 20 | W | `site:arxiv.org "Rademacher" "strict" conjecture Klein maximum Rademacher tail "sqrt{2}"` | 0/0 | — |
| A32 | 20 | W | `site:arxiv.org "Milojević" weighted Bernoulli sums 2612.17934 expectation` | 1/8 | C14 |
| A33 | 20 | W | `"Keller" "Klein" "Berry-Esseen" Rademacher sums optimal 0.22 2026 new bounds` | 5/8 | K2, M5, K1, L1, R4 |
| A34 | 20 | W | `"A sharp" "Rademacher" "tail" "Keller" sums of weighted signs Tomaszewski finite signs Gaussian 2026` | 1/9 | A1 |
| A35 | 20 | W | `"Tomaszewski" "strict" probability "Hollom" Rademacher sums breakthrough` | 2/6 | L1, A1 |
| A36 | 20 | W | `"Rademacher" "Pinelis" sharp bound one sided 1.4142 tails signed sums` | 1/9 | P2 |
| A37 | 20 | W | `site:github.com "Hollom" "Tomaszewski" formalization arxiv` | 0/2 | — |
| A38 | 20 | W | `"Gowers" "AI" open problems solved list First Proof arxiv Lean mathematics 2026` | 0/8 | — |
| A39 | 20 | W | `"open problems solved by AI" tracker mathematical conjectures AI database Lean FrontierMath` | 1/9 | F11 |
| A40 | 20 | W | `"Rademacher" "Hollom" "Portier" Tomaszewski site:researchgate.net` | 2/10 | R1, R2 |
| A41 | 20 | W | `"Rademacher" "Hollom" "Portier" site:zenodo.org` | 0/0 | — |
| A42 | 20 | W | `"Rademacher" "Hollom" site:alphaxiv.org` | 0/3 | — |
| A43 | 20 | W | `"Strict" "Rademacher" "Barritz" proof site:openreview.net` | 0/0 | — |
| A44 | 20 | W | `"Rademacher" "Barritz" tail site:solveall.org OR site:aixiv.online` | 1/2 | Bz3 |
| A45 | 20 | W | `site:arxiv.org "2508.13226" "Comment" 2026 Student statistic` | 0/0 | — |
| A46 | 20 | W | `site:arxiv.org "Robert Barritz"` | 0/0 | — |
| A47 | 20 | W | `site:arxiv.org "Coefficient Regimes and Tail Compensation for Rademacher Sums"` | 0/0 | — |
| A48 | 20 | W | `"A sharp bound for weighted Bernoulli sums at their means" Rademacher "Portier" "Keller"` | 0/3 | — |
| X0 | 21 | W | `"Dainius Dzindzalieta" optimal probability inequalities 1.5 weighted Rademacher sums 1/8 dissertation` | 4/9 | M6, B1, R5, Z2 |
| X1 | 21 | W | `site:arxiv.org "Dzindzalieta" "1/8" Rademacher "upper" probability sharp supremum` | 0/0 | — |
| X2 | 21 | W | `"Sharp bounds" Rademacher "supremum" tails Zhubr Dzindzalieta Rademacher x probability 2026` | 0/10 | — |
| X3 | 21 | W | `Rademacher tail probability "1/8" normalized sum independent signs "sqrt(2)" weighted conjecture -Barritz -aixiv` | 4/8 | K2, Bz4, Bz1, H2 |
| X4 | 21 | W | `"largest" "Rademacher" "Hollom" probabilistic discrepancy partial slab strict problem conjecture Portier 2026 after:2026-12-19` | 0/9 | — |
| X5 | 21 | W | `"Rademacher sums" "conjecture" "tail" after:2026-12-19` | 3/9 | Bz4, Bz3, Bz1 |
| X6 | 21 | W | `"Rademacher" "Tomaszewski" after:2026-12-20 signed sums` | 0/10 | — |
| X7 | 21 | W | `"Robert Barritz" "Rademacher" after:2026-12-19` | 2/6 | Bz1, Bz3 |
| X8 | 21 | W | `"Concentration and related inequalities for the Student’s t-distribution" Hollom and Portier` | 0/10 | — |
| X9 | 21 | W | `"A Two-regime Khintchine Inequality" Keller Klein pdf arxiv` | 1/5 | C15 |
| X10 | 21 | W | `"Biased halfspaces" "Tomaszewski" 1/8 Chernoff Keller pdf arxiv` | 0/8 | — |
| X11 | 21 | W | `"Recurrence, transience and anti-concentration of Rademacher random walks" Tomaszewski Keller` | 1/5 | C8 |
| X12 | 21 | W | `"equal" "Rademacher" bounds tail sign sums 1.414 1/8 3/4 ratio to standard normal exact binomial 2026` | 4/10 | B1, L1, L2, Bz1 |
| X13 | 21 | W | `site:arxiv.org "optimal" "binomial" "Rademacher" "Tomaszewski" 3/4 1/8 concentration estimates root two` | 0/0 | — |
| X14 | 21 | W | `site:arxiv.org "Keller" "Klein" Prawitz improved Rademacher sums small coefficients 2026` | 1/9 | C6 |
| X15 | 21 | W | `site:github.com/LawrenceHollom "Rademacher" github lean vector balancing signed sums` | 2/10 | HG, HC |
| X16 | 21 | W | `"strict" "Rademacher" "Hollom" site:leanprover-community.github.io OR site:github.com/google-deepmind/formal-conjectures` | 0/0 | — |
| X17 | 21 | W | `site:github.com/leanprover-community/mathlib4 Probability Rademacher subGaussian bounded variable Hoeffding lemma sum` | 0/10 | — |
| X18 | 21 | W | `"strict" "Rademacher" site:isa-afp.org Hoeffding inequalities` | 0/0 | — |
| X19 | 21 | W | `site:arxiv.org "Rademacher" "Hollom" "Portier" 2026 conjecture anti-concentration Sudakov 2026 after:2026-01-01` | 0/0 | — |
| X20 | 21 | W | `site:mathoverflow.net "Rademacher" "tail" probability 1/8 slab "Tomaszewski" Pinelis 2026` | 0/0 | — |
| X21 | 21 | W | `"sharp Berry-Esseen bound" "Rademacher sums" 0.22 "Klein" 2026 new preprint` | 0/0 | — |
| X22 | 21 | W | `site:arxiv.org "Keller and Klein" "strict" concentration Rademacher sum counterexample 2026` | 0/0 | — |
| X23 | 21 | W | `site:zenodo.org "Coefficient Regimes and Tail Compensation for Rademacher Sums" 10.5281` | 0/0 | — |
| X24 | 21 | W | `"Hollom-Portier" "strict" Rademacher human proof ai theorem 2026 data 1/8 December` | 2/8 | Bz4, Bz3 |
| X25 | 21 | W | `"Rademacher" "Barritz" "Hollom" new "proof" after:2026-12-19 site:hexagonmath.org OR site:aixiv.online` | 1/1 | Bz1 |
| X26 | 21 | W | `"Tomaszewski" "Rademacher" threshold 1/8 slab site:arxiv.org after:2026-12-19` | 0/0 | — |
| X27 | 21 | W | `"Conjecture 6.1" "anti-concentration" "Portier" Rademacher signed sums 2026 site:github.com OR site:arxiv.org OR site:zenodo.org` | 0/0 | — |
| X28 | 21 | W | `"Rademacher" "a_1" "√2" strict tail Dzindzalieta extremal normalized 1/8 bound` | 4/8 | Z2, Bz4, B1, Bz1 |
| X29 | 21 | W | `site:arxiv.org "Rademacher" max tail "2.4" "Edelman" Pinelis optimum tail 2026 December` | 0/0 | — |
| X30 | 21 | W | `"Tomaszewski" "3/4" Rademacher site:almostsuremath.com OR site:mathoverflow.net` | 2/10 | L1, L2 |
| X31 | 21 | W | `"Keller" "Klein" "Rademacher" "Barritz" site:arxiv.org OR site:doi.org` | 0/0 | — |
| X32 | 21 | W | `site:github.com "Rademacher" "Hollom" "Proved" list AI solved mathematics conjectures directory` | 0/0 | — |
| X33 | 21 | W | `site:erdosproblems.com Rademacher probability` | R | — |
| X34 | 21 | W | `site:erdosproblems.com Tomaszewski` | R | — |
| X35 | 21 | W | `site:erdosproblems.com "Hollom" "Portier"` | R | — |
| X36 | 21 | W | `site:github.com/google-deepmind/formal-conjectures "Hollom" "Portier" Rademacher probability tail` | 1/3 | HG |
| X37 | 21 | W | `"Tomaszewski" site:leanprover.zulipchat.com OR site:leanprover-community.github.io/archive` | 0/3 | — |
| X38 | 21 | W | `"Hollom" "Rademacher" site:leanprover.zulipchat.com OR site:leanprover-community.github.io/archive` | 0/0 | — |
| X39 | 21 | W | `"Barritz" OR "Tomaszewski" site:epoch.ai/frontiermath OR site:github.com/teorth/erdosproblems/wiki OR site:github.com/DannyExperiments/Resolved-Open-Problems` | 0/10 | — |
| X40 | 21 | W | `site:arxiv.org "A sharp parity bound for signed sums" unit vectors` | 1/1 | C10 |
| X41 | 21 | W | `site:arxiv.org "Fourth-Moment Geometry of Rademacher Sums"` | 1/1 | C11 |
| X42 | 21 | W | `site:arxiv.org "Dimension comparison for Student's statistic under symmetric unimodality"` | 1/1 | C12 |
| X43 | 21 | W | `site:arxiv.org "Third-moment" "Wasserstein" "self-normalized central limit theorems"` | 1/1 | C13 |
| X44 | 21 | W | `site:arxiv.org "Hollom" "Portier" signed sums sphere slab sqrt2 conjecture after:2026-12-19` | 0/0 | — |
| X45 | 21 | W | `"Improved Berry-Esseen Bound for Rademacher Sum" "Theorem" n=5 n≥21 P(Z)` | 2/3 | M5, K2 |
| X46 | 21 | W | `"Hollom and Portier" Rademacher "tail" "conjecture" 1/8 site:zbmath.org OR site:mathscinet.ams.org OR site:scholar.google.com` | R | — |
| Y0 | 21 | W | `"A note on random signs" Dzindzalieta one-sided probability x endpoint "1/8" PDF` | 2/6 | K2, L1 |
| Y1 | 21 | W | `site:link.springer.com "A note on random signs" Dzindzalieta` | 0/1 | — |
| Y2 | 21 | W | `"Concentration and related inequalities" "Rong-Sheng Hu" Student t 2026 DOI` | 0/8 | — |
| Y3 | 21 | W | `"Keller" "Klein" "Tomaszewski" "counterpart" 2026 upper Rademacher arxiv strict 3/4 recent AI after:2026-12-19` | 0/10 | — |
| Y4 | 21 | W | `"Tomaszewski" "Rademacher" "Hollom" slab "√2" site:erdosproblems.com OR site:github.com/google-deepmind/formal-conjectures` | R | — |
| Y5 | 21 | W | `site:arxiv.org Mattner Schulz symmetric binomial normal approximation 1/sqrt Kolmogorov exact` | 1/9 | M1 |
| Y6 | 21 | W | `site:arxiv.org sharp Berry Esseen Rademacher sums symmetric coefficients nonuniform probability upper tail "Klein"` | 2/8 | K1, C6 |
| Y7 | 21 | W | `"Tomaszewski" "Lean" "formalization" verified "Keller" proof weighted signs arxiv verification` | 3/10 | F17, A1, A3 |
| Y8 | 21 | W | `"Barritz" Rademacher "doi" "critique" OR "replication" OR "review" (2026) 1/8 negative chamber` | 0/9 | — |
| Y9 | 21 | W | `"Hollom" "Portier" "Rademacher" tails "proof" after:2026-12-20` | 0/8 | — |
| Y10 | 21 | W | `"Rademacher" "Keller" "Klein" "1/8" "draft" self-normalized upper tails December 2026 arXiv` | 1/9 | F16 |
| Y11 | 21 | W | `site:aloxia.ai OR site:solvedby.ai OR site:proofindex.org OR site:aiproofs.org "Rademacher" OR "Tomaszewski"` | 0/0 | — |
| Y12 | 21 | W | `site:arxiv.org "Keller" "Klein" "recurrence and transience of Rademacher series"` | 0/0 | — |
| Y13 | 21 | W | `"weighted sum" "Rademacher" tail sharp signed sums "Hollom" 2026 probability "conjecture" site:arxiv.org` | 0/0 | — |
| Y14 | 21 | W | `"Tomaszewski" 1/8 site:github.com/teorth/erdosproblems/wiki OR site:github.com/leanprover-community/mathlib4 OR site:github.com/google-deepmind/formal-conjectures` | 1/10 | KC |

##### 6.5 Full-text checks inside opened documents

These are in-document Find requests during the 20–21 December review, separate from discovery. A 1 means a textual hit in that document, 0 means none returned and NA means unavailable. Relevance was then assessed by reading the passages. Formulas may be split across lines or have missing inequality strokes, so these flags do not establish mathematical presence or absence. Navigation by page, reference click and screenshot has no query string. Source IDs map to the URLs in §2.

| Source | Exact literal and number of documents matching (out of one) |
| --- | --- |
| K1 | `Theorem 1.2` 1 · `Theorem 3.1` 1 · `Proposition 4.2` 1 · `A.6` 1 · `Conjecture` 1 · `Problem` 1 |
| M5 | `Theorem 2` NA · `Theorem 3` NA · `Theorem 4` NA · `Theorem 5` NA · `Nathan` NA |
| R1 | `Citations (` 1 |
| R2 | `Citations (` 1 |
| R4 | `Citations (` 1 · `2025` 1 · `2026` 1 |
| K2 | `1/8` 1 · `frac{1}{8}` 1 · `0.125` 0 · `sqrt{2}` 1 |
| H2 | `1∕8` 1 · `Prawitz` 1 · `Lemma 2.1` 1 |
| P1 | `Proposition 1` 1 |
| E2 | `Portier` 1 · `strict` 1 · `Theorem 2` 0 · `1/8` 1 |
| F10 | `Hollom` 0 · `Tomaszewski` 0 · `Rademacher` 0 |
| K1 | `0.75` 1 · `3/4` 1 · `1/8` 1 · `0.125` 0 |
| C3 | `Keller` 1 · `Portier` 1 · `1/8` 0 · `0.125` 0 |
| C9 | `Keller` 1 · `Portier` 1 · `1/8` 1 · `0.125` 0 |
| C2 | `Keller` 1 · `Portier` 0 · `1/8` 0 · `0.125` 0 |
| C5 | `Keller` 1 · `Portier` 0 · `1/8` 1 · `0.125` 0 |
| C4 | `Keller` 1 · `Portier` 0 · `1/8` 1 · `0.125` 0 |
| C7 | `Keller` 0 · `Portier` 1 · `1/8` 1 · `0.125` 0 |
| C6 | `Keller` 1 · `Portier` 1 · `1/8` 1 · `0.125` 0 |
| C1 | `Keller` 1 · `Portier` 0 · `1/8` 0 · `0.125` 0 |
| M3 | `Keller` 0 · `Portier` 0 · `1/8` 1 · `0.125` 0 |
| M7 | `Keller` 0 · `Portier` 0 · `1/8` 0 · `0.125` 0 |
| Z2 | `Theorem 3.` 1 · `Chebyshev` 1 · `1/8` 1 |
| Z3 | `Theorem 3` 0 · `1/8` 1 |
| C8 | `Keller` 1 · `Portier` 0 · `1/8` 1 |
| F5 | `measure_sum_ge_le_of_iIndepFun` 1 |
| F3 | `Rademacher` 1 |
| H1 | `Keller` 1 · `Prawitz` 1 · `Theorem 1.1` 1 |
| B1 | `Berry` 1 · `0.56` 1 · `0.16` 1 |
| M3 | `Theorem 3.1` 1 · `Theorem 2.3` 1 · `strengthened version` 1 |
| H2 | `automated` 1 · `D0` 0 · `0.35` 1 |
| K1 | `0.25` 1 · `0.5` 1 · `Lemma 5.2` 1 · `1.5` 1 |
| F1 | `Tomaszewski` 0 · `Rademacher` 0 · `Hollom` 0 |
| F4 | `Tomaszewski` 0 · `Rademacher` 0 · `Hollom` 0 |
| F7 | `Tomaszewski` 0 · `Rademacher` 0 · `Hollom` 0 |
| F8 | `Tomaszewski` 0 · `Rademacher` 1 · `Hollom` 0 |
| F12 | `Tomaszewski` 0 · `Rademacher` 0 · `Hollom` 0 |
| F13 | `Tomaszewski` 0 · `Rademacher` 1 · `Hollom` 0 |
| F14 | `Tomaszewski` 0 · `Rademacher` 0 · `Hollom` 0 |
| F15 | `Tomaszewski` 0 · `Rademacher` 0 · `Hollom` 0 |
| F11 | `Tomaszewski` 0 · `Rademacher` 0 · `Hollom` 0 |
| F9 | `Tomaszewski` 0 · `Rademacher` 0 · `Hollom` 0 |
| C10 | `Keller` 0 · `Portier` 1 · `1/8` 1 · `Tomaszewski` 0 |
| C11 | `Keller` 0 · `Portier` 0 · `1/8` 1 · `Tomaszewski` 0 |
| C12 | `Keller` 0 · `Portier` 0 · `1/8` 0 · `Tomaszewski` 0 |
| C13 | `Keller` 0 · `Portier` 0 · `1/8` 1 · `Tomaszewski` 0 |
| C14 | `Keller` 1 · `Portier` 1 · `1/8` 1 · `Tomaszewski` 1 |
| C15 | `Keller` 1 · `Portier` 0 · `1/8` 1 · `Tomaszewski` 1 |
| D1 | `Prawitz` 1 · `1.4` 1 · `0.125` 0 · `1/8` 1 · `strict` 1 |
| H2 | `1.41` 0 · `1.4` 1 · `0.125` 0 · `D(0` 1 · `1.5` 1 |
| K1 | `1.4` 1 · `1.414` 0 · `0.875` 0 · `0.125` 0 · `0.75` 1 · `1.65` 1 |
| Bz1 | `Zenodo` 1 · `AI` 1 · `equality` 1 |
| B1 | `2.7` 1 · `Lemma 2.1` 1 |
| E1 | `1/8` 1 · `Hollom` 1 · `strict` 1 · `Theorem 2` 1 |
| L2 | `√2` 1 · `1/8` 0 · `3/4` 1 · `Theorem 1` 0 |
| H2 | `Theorem 6.2` 1 · `Theorem 6.3` 1 |
| F16 | `Hollom` 0 · `Tomaszewski` 0 · `Rademacher` 0 |
| F17 | `Hollom` 0 · `Tomaszewski` 1 · `Rademacher` 0 |
| M1 | `Theorem 1.3` 1 · `Remark 1.4` 1 · `binomial` 1 |
| A1 | `2306.07811` 1 · `Keller` 1 · `1/8` 0 |
| L1 | `√2` 1 · `1/8` 1 |
| K2 | `frac{3}{4}` 1 · `1.65` 0 · `0.35` 1 · `0.22` 1 |
| E1 | `1.5` 1 · `0.125` 1 · `Table 2` 0 |

#### 7. Blocked and NOT OPENED

##### 7.1 Native searches

All links in this table were requested on 20 December. Each returned the reader's internal error **“URL … is not accessible via this tool”**. No HTTP status or result count was exposed. For the first Google Scholar query a browser attempt also lost the tab from its session. MathSciNet site-filter searches separately reported robots exclusion. The web-search backend also reported robots exclusion for erdosproblems.com in the rows marked R. The matrix preserves the submitted URLs, before possible normalization of spaces or query-parameter order.

| §6.3 row | Google Scholar | arXiv abstract | Semantic Scholar | MathOverflow | zbMATH | MathSciNet |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [GS 1](https://scholar.google.com/scholar?q=%22Rademacher%20sums%22%20tail%20%E2%88%9A2%201%2F8) | [AX 1](https://arxiv.org/search/?query=%22Rademacher%20sums%22%20tail%20%E2%88%9A2%201%2F8&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 1](https://www.semanticscholar.org/search?q=%22Rademacher%20sums%22%20tail%20%E2%88%9A2%201%2F8) | [MO 1](https://mathoverflow.net/search?q=%22Rademacher%20sums%22%20tail%20%E2%88%9A2%201%2F8) | [ZB 1](https://zbmath.org/?q=%22Rademacher%20sums%22%20tail%20%E2%88%9A2%201%2F8) | [MS 1](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Rademacher%20sums%22%20tail%20%E2%88%9A2%201%2F8) |
| 2 | [GS 2](https://scholar.google.com/scholar?q=%22weighted%20Bernoulli%20sums%22%20tail%20bound) | [AX 2](https://arxiv.org/search/?query=%22weighted%20Bernoulli%20sums%22%20tail%20bound&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 2](https://www.semanticscholar.org/search?q=%22weighted%20Bernoulli%20sums%22%20tail%20bound) | [MO 2](https://mathoverflow.net/search?q=%22weighted%20Bernoulli%20sums%22%20tail%20bound) | [ZB 2](https://zbmath.org/?q=%22weighted%20Bernoulli%20sums%22%20tail%20bound) | [MS 2](https://mathscinet.ams.org/mathscinet/publications-search?query=%22weighted%20Bernoulli%20sums%22%20tail%20bound) |
| 3 | [GS 3](https://scholar.google.com/scholar?q=%22randomly%20signed%20sums%22%20tail) | [AX 3](https://arxiv.org/search/?query=%22randomly%20signed%20sums%22%20tail&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 3](https://www.semanticscholar.org/search?q=%22randomly%20signed%20sums%22%20tail) | [MO 3](https://mathoverflow.net/search?q=%22randomly%20signed%20sums%22%20tail) | [ZB 3](https://zbmath.org/?q=%22randomly%20signed%20sums%22%20tail) | [MS 3](https://mathscinet.ams.org/mathscinet/publications-search?query=%22randomly%20signed%20sums%22%20tail) |
| 4 | [GS 4](https://scholar.google.com/scholar?q=%22Tomaszewski%20conjecture%22%20variants) | [AX 4](https://arxiv.org/search/?query=%22Tomaszewski%20conjecture%22%20variants&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 4](https://www.semanticscholar.org/search?q=%22Tomaszewski%20conjecture%22%20variants) | [MO 4](https://mathoverflow.net/search?q=%22Tomaszewski%20conjecture%22%20variants) | [ZB 4](https://zbmath.org/?q=%22Tomaszewski%20conjecture%22%20variants) | [MS 4](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Tomaszewski%20conjecture%22%20variants) |
| 5 | [GS 5](https://scholar.google.com/scholar?q=%22Tomaszewski%20conjecture%22%20strengthening) | [AX 5](https://arxiv.org/search/?query=%22Tomaszewski%20conjecture%22%20strengthening&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 5](https://www.semanticscholar.org/search?q=%22Tomaszewski%20conjecture%22%20strengthening) | [MO 5](https://mathoverflow.net/search?q=%22Tomaszewski%20conjecture%22%20strengthening) | [ZB 5](https://zbmath.org/?q=%22Tomaszewski%20conjecture%22%20strengthening) | [MS 5](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Tomaszewski%20conjecture%22%20strengthening) |
| 6 | [GS 6](https://scholar.google.com/scholar?q=%22Tomaszewski%20conjecture%22%20one-sided) | [AX 6](https://arxiv.org/search/?query=%22Tomaszewski%20conjecture%22%20one-sided&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 6](https://www.semanticscholar.org/search?q=%22Tomaszewski%20conjecture%22%20one-sided) | [MO 6](https://mathoverflow.net/search?q=%22Tomaszewski%20conjecture%22%20one-sided) | [ZB 6](https://zbmath.org/?q=%22Tomaszewski%20conjecture%22%20one-sided) | [MS 6](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Tomaszewski%20conjecture%22%20one-sided) |
| 7 | [GS 7](https://scholar.google.com/scholar?q=%22Tomaszewski%20conjecture%22%20strict) | [AX 7](https://arxiv.org/search/?query=%22Tomaszewski%20conjecture%22%20strict&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 7](https://www.semanticscholar.org/search?q=%22Tomaszewski%20conjecture%22%20strict) | [MO 7](https://mathoverflow.net/search?q=%22Tomaszewski%20conjecture%22%20strict) | [ZB 7](https://zbmath.org/?q=%22Tomaszewski%20conjecture%22%20strict) | [MS 7](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Tomaszewski%20conjecture%22%20strict) |
| 8 | [GS 8](https://scholar.google.com/scholar?q=%22Hollom%20Portier%22%20conjecture) | [AX 8](https://arxiv.org/search/?query=%22Hollom%20Portier%22%20conjecture&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 8](https://www.semanticscholar.org/search?q=%22Hollom%20Portier%22%20conjecture) | [MO 8](https://mathoverflow.net/search?q=%22Hollom%20Portier%22%20conjecture) | [ZB 8](https://zbmath.org/?q=%22Hollom%20Portier%22%20conjecture) | [MS 8](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Hollom%20Portier%22%20conjecture) |
| 9 | [GS 9](https://scholar.google.com/scholar?q=%22cube%20slab%22) | [AX 9](https://arxiv.org/search/?query=%22cube%20slab%22&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 9](https://www.semanticscholar.org/search?q=%22cube%20slab%22) | [MO 9](https://mathoverflow.net/search?q=%22cube%20slab%22) | [ZB 9](https://zbmath.org/?q=%22cube%20slab%22) | [MS 9](https://mathscinet.ams.org/mathscinet/publications-search?query=%22cube%20slab%22) |
| 10 | [GS 10](https://scholar.google.com/scholar?q=%22hypercube%20slab%22) | [AX 10](https://arxiv.org/search/?query=%22hypercube%20slab%22&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 10](https://www.semanticscholar.org/search?q=%22hypercube%20slab%22) | [MO 10](https://mathoverflow.net/search?q=%22hypercube%20slab%22) | [ZB 10](https://zbmath.org/?q=%22hypercube%20slab%22) | [MS 10](https://mathscinet.ams.org/mathscinet/publications-search?query=%22hypercube%20slab%22) |
| 11 | [GS 11](https://scholar.google.com/scholar?q=%22fraction%20of%20the%20cube%20in%20a%20slab%22) | [AX 11](https://arxiv.org/search/?query=%22fraction%20of%20the%20cube%20in%20a%20slab%22&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 11](https://www.semanticscholar.org/search?q=%22fraction%20of%20the%20cube%20in%20a%20slab%22) | [MO 11](https://mathoverflow.net/search?q=%22fraction%20of%20the%20cube%20in%20a%20slab%22) | [ZB 11](https://zbmath.org/?q=%22fraction%20of%20the%20cube%20in%20a%20slab%22) | [MS 11](https://mathscinet.ams.org/mathscinet/publications-search?query=%22fraction%20of%20the%20cube%20in%20a%20slab%22) |
| 12 | [GS 12](https://scholar.google.com/scholar?q=%22Chv%C3%A1tal%20conjecture%22%20Rademacher) | [AX 12](https://arxiv.org/search/?query=%22Chv%C3%A1tal%20conjecture%22%20Rademacher&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 12](https://www.semanticscholar.org/search?q=%22Chv%C3%A1tal%20conjecture%22%20Rademacher) | [MO 12](https://mathoverflow.net/search?q=%22Chv%C3%A1tal%20conjecture%22%20Rademacher) | [ZB 12](https://zbmath.org/?q=%22Chv%C3%A1tal%20conjecture%22%20Rademacher) | [MS 12](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Chv%C3%A1tal%20conjecture%22%20Rademacher) |
| 13 | [GS 13](https://scholar.google.com/scholar?q=%22Oleszkiewicz%22%20Rademacher%20tail) | [AX 13](https://arxiv.org/search/?query=%22Oleszkiewicz%22%20Rademacher%20tail&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 13](https://www.semanticscholar.org/search?q=%22Oleszkiewicz%22%20Rademacher%20tail) | [MO 13](https://mathoverflow.net/search?q=%22Oleszkiewicz%22%20Rademacher%20tail) | [ZB 13](https://zbmath.org/?q=%22Oleszkiewicz%22%20Rademacher%20tail) | [MS 13](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Oleszkiewicz%22%20Rademacher%20tail) |
| 14 | [GS 14](https://scholar.google.com/scholar?q=%22Hitczenko%20Kwapie%C5%84%22%20Rademacher) | [AX 14](https://arxiv.org/search/?query=%22Hitczenko%20Kwapie%C5%84%22%20Rademacher&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 14](https://www.semanticscholar.org/search?q=%22Hitczenko%20Kwapie%C5%84%22%20Rademacher) | [MO 14](https://mathoverflow.net/search?q=%22Hitczenko%20Kwapie%C5%84%22%20Rademacher) | [ZB 14](https://zbmath.org/?q=%22Hitczenko%20Kwapie%C5%84%22%20Rademacher) | [MS 14](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Hitczenko%20Kwapie%C5%84%22%20Rademacher) |
| 15 | [GS 15](https://scholar.google.com/scholar?q=%22Montgomery-Smith%22%20Rademacher%20tail) | [AX 15](https://arxiv.org/search/?query=%22Montgomery-Smith%22%20Rademacher%20tail&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 15](https://www.semanticscholar.org/search?q=%22Montgomery-Smith%22%20Rademacher%20tail) | [MO 15](https://mathoverflow.net/search?q=%22Montgomery-Smith%22%20Rademacher%20tail) | [ZB 15](https://zbmath.org/?q=%22Montgomery-Smith%22%20Rademacher%20tail) | [MS 15](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Montgomery-Smith%22%20Rademacher%20tail) |
| 16 | [GS 16](https://scholar.google.com/scholar?q=%22Dzindzalieta%22%20Rademacher%20tail) | [AX 16](https://arxiv.org/search/?query=%22Dzindzalieta%22%20Rademacher%20tail&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 16](https://www.semanticscholar.org/search?q=%22Dzindzalieta%22%20Rademacher%20tail) | [MO 16](https://mathoverflow.net/search?q=%22Dzindzalieta%22%20Rademacher%20tail) | [ZB 16](https://zbmath.org/?q=%22Dzindzalieta%22%20Rademacher%20tail) | [MS 16](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Dzindzalieta%22%20Rademacher%20tail) |
| 17 | [GS 17](https://scholar.google.com/scholar?q=%22optimal%20Student%20tail%22) | [AX 17](https://arxiv.org/search/?query=%22optimal%20Student%20tail%22&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 17](https://www.semanticscholar.org/search?q=%22optimal%20Student%20tail%22) | [MO 17](https://mathoverflow.net/search?q=%22optimal%20Student%20tail%22) | [ZB 17](https://zbmath.org/?q=%22optimal%20Student%20tail%22) | [MS 17](https://mathscinet.ams.org/mathscinet/publications-search?query=%22optimal%20Student%20tail%22) |
| 18 | [GS 18](https://scholar.google.com/scholar?q=%22self-normalized%20sums%22%20optimal%20bound) | [AX 18](https://arxiv.org/search/?query=%22self-normalized%20sums%22%20optimal%20bound&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 18](https://www.semanticscholar.org/search?q=%22self-normalized%20sums%22%20optimal%20bound) | [MO 18](https://mathoverflow.net/search?q=%22self-normalized%20sums%22%20optimal%20bound) | [ZB 18](https://zbmath.org/?q=%22self-normalized%20sums%22%20optimal%20bound) | [MS 18](https://mathscinet.ams.org/mathscinet/publications-search?query=%22self-normalized%20sums%22%20optimal%20bound) |
| 19 | [GS 19](https://scholar.google.com/scholar?q=%22Pinelis%22%20Rademacher) | [AX 19](https://arxiv.org/search/?query=%22Pinelis%22%20Rademacher&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 19](https://www.semanticscholar.org/search?q=%22Pinelis%22%20Rademacher) | [MO 19](https://mathoverflow.net/search?q=%22Pinelis%22%20Rademacher) | [ZB 19](https://zbmath.org/?q=%22Pinelis%22%20Rademacher) | [MS 19](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Pinelis%22%20Rademacher) |
| 20 | [GS 20](https://scholar.google.com/scholar?q=%22Pinelis%22%20Student) | [AX 20](https://arxiv.org/search/?query=%22Pinelis%22%20Student&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 20](https://www.semanticscholar.org/search?q=%22Pinelis%22%20Student) | [MO 20](https://mathoverflow.net/search?q=%22Pinelis%22%20Student) | [ZB 20](https://zbmath.org/?q=%22Pinelis%22%20Student) | [MS 20](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Pinelis%22%20Student) |
| 21 | [GS 21](https://scholar.google.com/scholar?q=%22Pinelis%22%20%22exact%20tail%22) | [AX 21](https://arxiv.org/search/?query=%22Pinelis%22%20%22exact%20tail%22&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 21](https://www.semanticscholar.org/search?q=%22Pinelis%22%20%22exact%20tail%22) | [MO 21](https://mathoverflow.net/search?q=%22Pinelis%22%20%22exact%20tail%22) | [ZB 21](https://zbmath.org/?q=%22Pinelis%22%20%22exact%20tail%22) | [MS 21](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Pinelis%22%20%22exact%20tail%22) |
| 22 | [GS 22](https://scholar.google.com/scholar?q=%22Bentkus%22%20Rademacher%20%22tail%22) | [AX 22](https://arxiv.org/search/?query=%22Bentkus%22%20Rademacher%20%22tail%22&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 22](https://www.semanticscholar.org/search?q=%22Bentkus%22%20Rademacher%20%22tail%22) | [MO 22](https://mathoverflow.net/search?q=%22Bentkus%22%20Rademacher%20%22tail%22) | [ZB 22](https://zbmath.org/?q=%22Bentkus%22%20Rademacher%20%22tail%22) | [MS 22](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Bentkus%22%20Rademacher%20%22tail%22) |
| 23 | [GS 23](https://scholar.google.com/scholar?q=%22Efron's%20inequality%22%20Rademacher%20sum) | [AX 23](https://arxiv.org/search/?query=%22Efron's%20inequality%22%20Rademacher%20sum&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 23](https://www.semanticscholar.org/search?q=%22Efron's%20inequality%22%20Rademacher%20sum) | [MO 23](https://mathoverflow.net/search?q=%22Efron's%20inequality%22%20Rademacher%20sum) | [ZB 23](https://zbmath.org/?q=%22Efron's%20inequality%22%20Rademacher%20sum) | [MS 23](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Efron's%20inequality%22%20Rademacher%20sum) |
| 24 | [GS 24](https://scholar.google.com/scholar?q=%22Eaton's%20inequality%22%20Rademacher%20sum) | [AX 24](https://arxiv.org/search/?query=%22Eaton's%20inequality%22%20Rademacher%20sum&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 24](https://www.semanticscholar.org/search?q=%22Eaton's%20inequality%22%20Rademacher%20sum) | [MO 24](https://mathoverflow.net/search?q=%22Eaton's%20inequality%22%20Rademacher%20sum) | [ZB 24](https://zbmath.org/?q=%22Eaton's%20inequality%22%20Rademacher%20sum) | [MS 24](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Eaton's%20inequality%22%20Rademacher%20sum) |
| 25 | [GS 25](https://scholar.google.com/scholar?q=%22Khinchin%22%20inequality%20sharp%20tail) | [AX 25](https://arxiv.org/search/?query=%22Khinchin%22%20inequality%20sharp%20tail&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 25](https://www.semanticscholar.org/search?q=%22Khinchin%22%20inequality%20sharp%20tail) | [MO 25](https://mathoverflow.net/search?q=%22Khinchin%22%20inequality%20sharp%20tail) | [ZB 25](https://zbmath.org/?q=%22Khinchin%22%20inequality%20sharp%20tail) | [MS 25](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Khinchin%22%20inequality%20sharp%20tail) |
| 26 | [GS 26](https://scholar.google.com/scholar?q=%22Khintchine%22%20inequality%20sharp%20tail) | [AX 26](https://arxiv.org/search/?query=%22Khintchine%22%20inequality%20sharp%20tail&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 26](https://www.semanticscholar.org/search?q=%22Khintchine%22%20inequality%20sharp%20tail) | [MO 26](https://mathoverflow.net/search?q=%22Khintchine%22%20inequality%20sharp%20tail) | [ZB 26](https://zbmath.org/?q=%22Khintchine%22%20inequality%20sharp%20tail) | [MS 26](https://mathscinet.ams.org/mathscinet/publications-search?query=%22Khintchine%22%20inequality%20sharp%20tail) |
| 27 | [GS 27](https://scholar.google.com/scholar?q=%22tail%20jump%22%20Rademacher) | [AX 27](https://arxiv.org/search/?query=%22tail%20jump%22%20Rademacher&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 27](https://www.semanticscholar.org/search?q=%22tail%20jump%22%20Rademacher) | [MO 27](https://mathoverflow.net/search?q=%22tail%20jump%22%20Rademacher) | [ZB 27](https://zbmath.org/?q=%22tail%20jump%22%20Rademacher) | [MS 27](https://mathscinet.ams.org/mathscinet/publications-search?query=%22tail%20jump%22%20Rademacher) |
| 28 | [GS 28](https://scholar.google.com/scholar?q=%22atom%20at%20threshold%22%20Rademacher) | [AX 28](https://arxiv.org/search/?query=%22atom%20at%20threshold%22%20Rademacher&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 28](https://www.semanticscholar.org/search?q=%22atom%20at%20threshold%22%20Rademacher) | [MO 28](https://mathoverflow.net/search?q=%22atom%20at%20threshold%22%20Rademacher) | [ZB 28](https://zbmath.org/?q=%22atom%20at%20threshold%22%20Rademacher) | [MS 28](https://mathscinet.ams.org/mathscinet/publications-search?query=%22atom%20at%20threshold%22%20Rademacher) |
| 29 | [GS 29](https://scholar.google.com/scholar?q=%22sum%20of%20signs%22%20%22three-quarters%22) | [AX 29](https://arxiv.org/search/?query=%22sum%20of%20signs%22%20%22three-quarters%22&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 29](https://www.semanticscholar.org/search?q=%22sum%20of%20signs%22%20%22three-quarters%22) | [MO 29](https://mathoverflow.net/search?q=%22sum%20of%20signs%22%20%22three-quarters%22) | [ZB 29](https://zbmath.org/?q=%22sum%20of%20signs%22%20%22three-quarters%22) | [MS 29](https://mathscinet.ams.org/mathscinet/publications-search?query=%22sum%20of%20signs%22%20%22three-quarters%22) |
| 30 | [GS 30](https://scholar.google.com/scholar?q=%223%2F4%20of%20the%20hypercube%22) | [AX 30](https://arxiv.org/search/?query=%223%2F4%20of%20the%20hypercube%22&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 30](https://www.semanticscholar.org/search?q=%223%2F4%20of%20the%20hypercube%22) | [MO 30](https://mathoverflow.net/search?q=%223%2F4%20of%20the%20hypercube%22) | [ZB 30](https://zbmath.org/?q=%223%2F4%20of%20the%20hypercube%22) | [MS 30](https://mathscinet.ams.org/mathscinet/publications-search?query=%223%2F4%20of%20the%20hypercube%22) |
| 31 | [GS 31](https://scholar.google.com/scholar?q=%22unimodal%22%20%22Rademacher%22%20%22lattice%22%20tail) | [AX 31](https://arxiv.org/search/?query=%22unimodal%22%20%22Rademacher%22%20%22lattice%22%20tail&searchtype=abstract&abstracts=show&order=-announced_date_first&size=50) | [SS 31](https://www.semanticscholar.org/search?q=%22unimodal%22%20%22Rademacher%22%20%22lattice%22%20tail) | [MO 31](https://mathoverflow.net/search?q=%22unimodal%22%20%22Rademacher%22%20%22lattice%22%20tail) | [ZB 31](https://zbmath.org/?q=%22unimodal%22%20%22Rademacher%22%20%22lattice%22%20tail) | [MS 31](https://mathscinet.ams.org/mathscinet/publications-search?query=%22unimodal%22%20%22Rademacher%22%20%22lattice%22%20tail) |

##### 7.2 Individual URLs, partial reads and recovered failures

**U** in this table means the same reader error “URL … is not accessible via this tool”. It does not establish that a page does not exist. Duplicated retries are collapsed. “NOT OPENED” concerns that particular endpoint. A source available via a different link is identified in §2. No source request, contact form or author message was sent.

| URL | Error or limit | Disposition |
| --- | --- | --- |
| <https://zenodo.org/records/23287043> | U | Recovered in browser, Bz2 |
| <https://doi.org/10.5281/zenodo.23287043> | U | NOT OPENED |
| <https://api.datacite.org/dois/10.5281/zenodo.23287043> | U | NOT OPENED, record or citation lookup |
| <https://doi.org/10.3150/14-BEJ603> | U | NOT OPENED |
| <https://hexagonmath.org/2612.03467> | U | NOT OPENED |
| <https://zenodo.org/api/records/23287043> | U | NOT OPENED |
| <https://www.sciencedirect.com/science/article/abs/pii/S0001870822003759> | U | NOT OPENED |
| <https://arxiv.org/pdf/2508.13226v1> | U | Recovered on retry, E1 |
| <https://doi.org/10.5281/zenodo.22773903> | U | NOT OPENED |
| <https://zenodo.org/records/22773903> | U | NOT OPENED |
| <https://api.datacite.org/dois/10.5281/zenodo.22773903> | U | NOT OPENED, record or citation lookup |
| <https://zenodo.org/api/records/22773903> | U | NOT OPENED |
| <https://api.crossref.org/works/10.5281/zenodo.23287043> | U | NOT OPENED, record or citation lookup |
| <https://doi.org/10.1016/j.aim.2022.108558> | U | NOT OPENED |
| <https://www.sciencedirect.com/science/article/pii/S0001870822003759/pdfft?isDTMRedir=true&download=true> | U | NOT OPENED |
| <https://www.sciencedirect.com/science/article/pii/S0001870822003759/pdfft> | U | NOT OPENED |
| <https://arxiv.org/pdf/2508.13226v1.pdf> | U | NOT OPENED |
| <https://izvestia.komisc.ru/Archive/i10.pdf> | U | NOT OPENED, Zhubr original |
| <https://arxiv.org/pdf/2608.26421> | U | NOT OPENED |
| <https://arxiv.org/pdf/2612.17934> | U | NOT OPENED |
| <https://arxiv.org/pdf/2310.14878> | U | NOT OPENED, withdrawn record M4 |
| <https://arxiv.org/pdf/2612.12753> | U | NOT OPENED |
| <https://arxiv.org/abs/2608.26421> | U | Recovered via indexed arXiv text |
| <https://arxiv.org/abs/2612.17934> | U | Recovered via indexed arXiv text |
| <https://arxiv.org/abs/2612.12753> | U | Recovered via indexed arXiv text |
| <https://github.com/LawrenceHollom/rademacher-prod/tree/main/cases> | U | NOT OPENED |
| <https://github.com/LawrenceHollom/rademacher-prod/tree/main/src> | U | NOT OPENED |
| <https://github.com/ohadkel/tomaszewski-problem> | U | NOT OPENED |
| <https://www.erdosproblems.com/> | U | NOT OPENED |
| <https://www.isa-afp.org/topics/probability-theory/> | U | NOT OPENED |
| <https://www.erdosproblems.com/ai> | U | NOT OPENED |
| <https://github.com/search?q=Hollom+Portier+Rademacher&type=repositories> | U | NA, GitHub repositories query `Hollom Portier Rademacher` |
| <https://github.com/search?q=Tomaszewski+Rademacher&type=repositories> | U | NA, GitHub repositories query `Tomaszewski Rademacher` |
| <https://github.com/search?q=repo%3Agoogle-deepmind%2Fformal-conjectures+Tomaszewski&type=code> | U | NA, GitHub code query `repo:google-deepmind/formal-conjectures Tomaszewski` |
| <https://github.com/search?q=repo%3Agoogle-deepmind%2Fformal-conjectures+Rademacher&type=code> | U | NA, GitHub code query `repo:google-deepmind/formal-conjectures Rademacher` |
| <https://github.com/search?q=repo%3Aleanprover-community%2Fmathlib4+Tomaszewski&type=code> | U | NA, GitHub code query `repo:leanprover-community/mathlib4 Tomaszewski` |
| <https://api.openalex.org/works/https://doi.org/10.1016/j.aim.2022.108558> | U | NOT OPENED, record or citation lookup |
| <https://api.openalex.org/works/https://doi.org/10.48550/arXiv.2006.16834> | U | NOT OPENED, record or citation lookup |
| <https://api.semanticscholar.org/graph/v1/paper/ARXIV:2006.16834/citations?fields=title,year,externalIds&limit=100> | U | NOT OPENED, record or citation lookup |
| <https://api.opencitations.net/index/v2/citations/doi:10.1016/j.aim.2022.108558> | U | NOT OPENED, record or citation lookup |
| <https://www.semanticscholar.org/paper/arXiv:2006.16834> | U | NOT OPENED, record or citation lookup |
| <https://api.crossref.org/works/10.1016/j.aim.2022.108558> | U | NOT OPENED, record or citation lookup |
| <https://api.openalex.org/works/https://doi.org/10.1002/rsa.70024> | U | NOT OPENED, record or citation lookup |
| <https://api.openalex.org/works/https://doi.org/10.48550/arXiv.2306.07811> | U | NOT OPENED, record or citation lookup |
| <https://api.semanticscholar.org/graph/v1/paper/ARXIV:2306.07811/citations?fields=title,year,externalIds&limit=100> | U | NOT OPENED, record or citation lookup |
| <https://api.opencitations.net/index/v2/citations/doi:10.1002/rsa.70024> | U | NOT OPENED, record or citation lookup |
| <https://www.semanticscholar.org/paper/arXiv:2306.07811> | U | NOT OPENED, record or citation lookup |
| <https://api.crossref.org/works/10.1002/rsa.70024> | U | NOT OPENED, record or citation lookup |
| <https://doi.org/10.12460/j.issn.1001-4268.aps.2024.2022121> | U | NOT OPENED |
| <https://www.erdosproblems.com/520> | U | NOT OPENED |
| <https://erdosproblems.com/> | U | NOT OPENED |
| <https://github.com/LawrenceHollom/rademacher-prod/blob/main/src/main.rs> | U | NOT OPENED |
| <https://raw.githubusercontent.com/LawrenceHollom/rademacher-prod/main/src/main.rs> | U | NOT OPENED |
| <https://arxiv.org/html/2608.26421v1> | U | NOT OPENED |
| <https://arxiv.org/html/2612.17934v1> | U | NOT OPENED |
| <https://arxiv.org/html/2612.12753v1> | U | NOT OPENED |
| <https://arxiv.org/abs/2606.30287> | U | NOT OPENED |
| <https://zenodo.org/records/23287043/files/Coefficient_Regimes_and_Tail_Compensation_for_Rademacher_Sums_at_sqrt2.pdf?download=1> | U | NOT OPENED |
| <https://arxiv.org/pdf/2608.17802> | U | NOT OPENED |
| <https://arxiv.org/pdf/2611.40315> | U | NOT OPENED |
| <https://www.zurnalai.vu.lt/LMR/lt/article/download/18001/17160/30346> | U | NOT OPENED |
| <https://arxiv.org/pdf/2608.27908> | U | NOT OPENED |
| <https://github.com/LawrenceHollom/lean-vector-balancing> | U | NOT OPENED |
| <https://github.com/google-deepmind/formal-conjectures/tree/main/FormalConjectures> | U | NOT OPENED |
| <https://doi.org/10.1007/s10986-014-9252-x> | U | NOT OPENED |
| <https://www.researchgate.net/publication/publication/404892826_Double-jump_phase_transition_for_the_reverse_Littlewood-Offord_problem> | U | NOT OPENED |
| <https://www.erdosproblems.com> | U | NOT OPENED |
| <https://doi.org/10.1080/03610926.2026.2737740> | U | NOT OPENED |
| <https://www.tandfonline.com/doi/full/10.1080/03610926.2026.2737740> | U | NOT OPENED |
| <https://www.tandfonline.com/doi/abs/10.1080/03610926.2026.2737740> | U | NOT OPENED |
| <https://projecteuclid.org/journals/bernoulli/volume-21/issue-2/A-tight-Gaussian-bound-for-weighted-sums-of-Rademacher-random/10.3150/14-BEJ603.pdf> | HTML iframe only, no PDF content | NOT OPENED via Project Euclid. Reprint B1 opened. |
| <https://orcid.org/0009-0009-0515-060X> | JavaScript required | NOT OPENED, profile |
| <https://leanprover.zulipchat.com/> | “Error loading Zulip. Try reloading the page.” | NOT OPENED, live discussions |
| <https://aps.ecnu.edu.cn/en/article/pdf/preview/10.12460/j.issn.1001-4268.aps.2024.2022121.pdf> | U on later in-document retrieval | Partial, opening pages accessible |
| <https://arxiv.org/pdf/2306.07811> | Local DNS lookup failed | Opened through web reader, H1 |
| <https://onlinelibrary.wiley.com/doi/10.1002/rsa.70024> | Citation export widget reported unavailable data | Full text and aggregate counter opened |
| <https://link.springer.com/article/10.1007/s10986-014-9252-x> | Publisher subscription preview only | Z1 abstract opened, full text NOT OPENED |
| <https://www.researchgate.net/publication/415252432_Concentration_and_related_inequalities_for_the_Student%27s_t_-distribution> | Record says full text unavailable | C16 references only |
| <https://google-deepmind.github.io/formal-conjectures/browse/?subject=Probability+theory+and+stochastic+processes> | No populated results in retrieved interface | F2 filter only |
| <https://www.cslib.io/cslib-frontier/CslibFrontier/Probability/BitString/Rademacher/Tail.html> | JavaScript required for declarations | F6 documentation only |

#### 8. Recommended next steps

1. Use H2 §6, Problem 1 and Conjecture 6.1 as the citation of record. Keep H1 p. 23 for priority and L1 Conjecture 7 for the slab formulation.
2. Read K1 §§2–4, §7.2 and Appendices A.6, B and E.1 in full. Import Lemmas 2.1, 3.2, 3.6–3.7, Theorem 3.1 and Proposition 4.2 with their endpoint conventions intact.
3. Use B1 Theorem 1.1 and Lemma 2.1 as comparison checks. Read P1 Proposition 1 and P3 before relying on equal-weight or quantile reductions.
4. Treat Bz1 Theorems 2.1, 4.1, 9.1 and §10 as leads for independent scrutiny. Verify analytic imports and certificates separately from the AI review. Use the PDF's six-support exception.
5. The 17–18 December Hexagon and aiXiv activity identifies a recent overlapping effort by Robert Barritz. I found no verified post-19 December advance or evidence establishing that a solution is imminent.
6. Before asserting novelty, repeat the inaccessible native citation and code searches with working access, including C16 and the Formal Conjectures tree. The present verdict is evidence-limited.

---

[Back to contents](#contents)
