# The strict Rademacher tail at √2

**Literature referee report · 20 December 2026 · New York**  
Priority window since the 19 December review. Final cross-checks continued after midnight on 21 December. Read-only review of the literature, claims and public registries. No proof search, simulation, certificate execution or formal verification.

## 1. Verdict

**(c) Apparently open, with partial results.** I found neither a verified proof nor a counterexample, including in the priority window. Coverage of native indexes was incomplete.  
**Strongest unrestricted strict upper bound located at this point** — Keller & Klein, [Theorem 1.2 and (1)–(2), p. 2](https://arxiv.org/pdf/2006.16834#page=2). For every finite unit-variance Rademacher sum, $P(|X|\le1)\ge1/2$, hence $P(X>t)\le1/4$ for every $t\ge1$. They establish sharpness on $[1,\sqrt2)$, which excludes √2.  
The exact $1/8$ is [Hollom & Portier, journal Conjecture 6.1, p. 21](https://onlinelibrary.wiley.com/doi/pdf/10.1002/rsa.70024#page=21). Published normal approximation bounds suffice in restricted regimes. The directly targeted Barritz claims are AI-assisted, partial and independently unverified.

## 2. Source table

**Reading key.** $X=\sum a_i\varepsilon_i$ with independent fair signs. **U** means all finite dimensions $n\ge1$, real coefficients, $\sum a_i^2=1$, allowing zeros and ties unless a row says otherwise. Removing zero terms, absorbing signs and sorting gives $a_1\ge\cdots\ge a_m>0$. Set $M=\max|a_i|$, $\rho=\sum|a_i|^3$, $r=\sqrt2$, $s=\sqrt3$, $Z\sim N(0,1)$, $\Phi$ its CDF, $\phi$ its density and $I=1-\Phi$. **U≤** allows squared norm at most one. No U result is normalized by the sum of absolute weights. “Closed” on a slab includes both boundary hyperplanes. One-sided and two-sided events are written explicitly.

The table has 83 rows. For the main comparisons read H1–H2, K1–K2, P1–P3, B1 and E1–E2. The Barritz manuscript and its records appear under Bz1–Bz4. The [exact texts](#24-hollomportier-publication-changes-and-computation), [Keller–Klein audit](#25-kellerklein-exact-statements-and-endpoint-audit), [comparison tables](#3-convention-comparison) and [search log](#6-search-log) can be read independently.

Pages are printed PDF pages unless identified as reprint pages. HTML, code and abstract records have no fixed pages, so the table gives the visible heading, equation, declaration or record instead. The source ID also identifies the row in subsequent tables. Multiple views of the same edition appear together. An abstract-only or index-only row documents only what was visible there. An inaccessible item is listed separately in §7.

### 2.1 Primary texts, versions and close comparisons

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

### 2.2 Adjacent results and citing papers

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

### 2.3 Citation indexes, AI deposits, code and formalization registries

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

### 2.4 Hollom–Portier, publication changes and computation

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

### 2.5 Keller–Klein, exact statements and endpoint audit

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

## 3. Convention comparison

Numbers in the evaluation column are direct substitutions or event complements, rounded for comparison. They are not additional theorems or new searches for extremizers. $I(r)=0.078649603525\ldots$. “At r” always means in unit-variance coordinates, except where the row explains why no such evaluation applies. In the event column “X” alone is one-sided, “∣X∣” is two-sided. “All” means dimension-free within the stated domain. The uniform columns concern confirmed results unless marked conjecture or claim.

### 3.1 Direct scalar bounds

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

### 3.2 Opposite tails, variants and conditional claims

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

## 4. Closest results and the remaining gap

### 4.1 Keller–Klein and the exact boundary

The difference between K1, (2), and the target is **0.125**. K1 proves a lower bound of 1/2 on the closed slab at 1. The question asks for 3/4 at r. The equal-pair example that saturates K1 below r gives zero strict right tail at r. The sharp range in K1 therefore leaves the endpoint open. The two statements in H1 and H2 and the equivalent formulation in L1 are explicit conjectures.

### 4.2 Small coefficients and normal approximation

For $M\le0.22$, K1 Lemma 4.6 is a convenient printed estimate but still gives about 0.16265. The simpler K2 specialization after (33) gives $I(r)+0.5583\rho$. Substituting $\rho=0.083$ gives $0.1249885035\ldots$. In particular this covers $M\le0.083$ by the inequality already printed there. **I chose 0.083 solely to illustrate the published formula.** M1 gives an equal-weight check without arbitrary coefficients. These are why the verdict includes partial coverage. I located no independent validation of the substantially larger cutoff 0.24 claimed in Bz1.

### 4.3 Bentkus–Dzindzalieta and related comparisons

[B1, pp. 1–2](https://arxiv.org/pdf/1307.3451#page=1) gives the optimal multiplicative constant $c_*=[4P(Z\ge\sqrt2)]^{-1}=3.1786555659\ldots$. Its product with $I(r)$ is **exactly 1/4**, double the proposed 1/8. The equality statement uses $X=(\varepsilon_1+\varepsilon_2)/\sqrt2$. The printed event is inclusive. It controls the strict event with the same numerical right side. Z1 reaches the same 1/4 at the closed right endpoint. In Z2 and Z3 the corresponding interval is open at r. The electronically reprinted B1 explicitly warns of repagination, so the page references here are to the reprint.

[P2, Thm 1.1, pp. 4–5](https://arxiv.org/pdf/1007.2137#page=4) uses $C=5\sqrt{2\pi e}\,P(|Z|<1)$ and the further strict comparison $I(t)+C\phi(t)/(9+t^2)<I(t)(1+C/t)$ for $t>0$. Its asymptotic accuracy at infinity gives no sharp value at r. For orthant-symmetric observations and $V=\sum Y_i/\sqrt{\sum Y_i^2}$, P2 Corollary 1.4 applies to V. B1 (1.3) names this self-normalized variable $T_n$. In the usual Student convention, P2 p. 5 and E2 §3 instead give $T=V\sqrt{(n-1)/(n-V^2)}$ when defined. A numerical cutoff on T cannot just be copied to V. For $Y_i=a_i\varepsilon_i$ under U, V is X.

### 4.4 Pinelis 1204.1761 and the equal-weight obstruction

[P1, pp. 1–3](https://arxiv.org/pdf/1204.1761#page=1) studies $M_*(x)=\sup_{\sum a_i^2=1}P(a\cdot\varepsilon\ge x)$ and the equal-support version $M_{=}(x)=\sup_{j\ge1}P(j^{-1/2}\sum_{i=1}^j\varepsilon_i\ge x)$. I use $M_*$ here to distinguish the paper's M from the coefficient maximum. These are **inclusive** in the rendered PDF. Plain-text extraction can lose the equality stroke. The paper writes Φ for the normal **tail**. Equation (1) gives the Gaussian lower comparison. Page 2 gives $M_*(x)=M_{=}(x)=1/2$ for $0<x\le1$.

In (3), $f^{(n,t)}$ has n copies of $\sqrt{(1-t^2)/n}$, one t and trailing zeros. [Proposition 1, p. 3 (7)](https://arxiv.org/pdf/1204.1761#page=3) gives
$$
 n=10,\quad x=\sqrt{37/5},\quad t=\sqrt{5/37},\qquad
 M_*(x)\ge P(f^{(n,t)}\cdot\varepsilon\ge x)>M_{=}(x).
$$
The proof compares supports through 50,640 computationally and uses $I(x)+0.4748/\sqrt{50641}$ for larger j by (8). On pp. 4–5, (9)–(13), Pinelis discusses Zhubr's finite-dimensional version and the family $x_n=\sqrt{n-3+4/n},\ t_n=1/x_n$ for $n\ge8$, with displayed probability $(n+1)/2^{n+1}$, giving $11/2048$ for the example. Page 5 also reports unrestricted comparisons at $n=8,\ x=\sqrt{11/2}$ and $n=9,\ x=\sqrt{58/9}$. It distinguishes the finite-dimensional comparison from the unrestricted one for large n. I follow the coefficient list in (3) in counting terms. Zhubr's original article was **NOT OPENED**. This result rules out the general optimizer shortcut. It gives neither a $1/8$ upper bound nor a violating example at r.

### 4.5 Student claims and their revisions

- **[E1 v1, 17 August 2025](https://arxiv.org/pdf/2508.13226v1#page=3).** Let $B_k(t)=2^{-k}\sum_{j=0}^{\lfloor(k-t\sqrt k)/2\rfloor}\binom{k}{j}$, interpreted as zero if the upper limit is negative. Thm 1, (4)–(5), claims $\sup_wP(S(w)\ge t)=\max_{1\le k\le n}B_k(t)$ for every $n\ge1,\ t>0$. Lemma 1, (6), claims equalizing two positive coordinates at fixed squared norm never decreases this tail for $t\ge0$. Corollary 1, (7), claims the strict maximum is $\max_{k\le n}\{B_k(t)-P(k^{-1/2}\sum_{i=1}^k\varepsilon_i=t)\}$. Theorem 2, (8), claims eventual constancy in n for each fixed positive t. The binomial count describes an equal vector. The general maximization is the disputed step.
- **[E2 v2, 2 September 2025](https://arxiv.org/pdf/2508.13226v2#page=1), latest version shown.** The cover reads 3 September. The abstract and (1)–(3) now concern a mid-quantile based on $P(S>t)+\tfrac12P(S=t)\ge\alpha$, with $\alpha<1/2$. The braces in (2) and the use of $M_n(t)$ for a supremum involving α in (3) are inconsistent. Thm 1 still uses $t>0$. Lemma 1, (5)–(7), now claims a two-coordinate rotation raises the upper median on the level set at any positive atom if the nonzero weights are unequal. Section 1.4 still references strict formulas. Section 3 claims an implication for continuous variables. Page 6 Table 2 is explicitly mid-tail, giving 0.125 at **1.5**, 0.0625 at **√3**, and 0.035156 at **2**. There is no row for r. Section 5 p. 8 acknowledges an erroneous earlier claim. A continuous-law statement does not dispose of the atoms of a fixed sign sum.
- **[P3 v3, 5 September 2025](https://arxiv.org/pdf/2509.02410#page=1), latest version shown.** ArXiv's history lists 2, 3 and 5 September 2025. The typeset p. 1 date “5 August 2015” conflicts with the version history. Pinelis directly rejects E1 using P1 Prop 1 and Zhubr, identifies a continuity mismatch and reports failure of E1 (12) at $\alpha=0,\ u=3/8,\ v=5/8,\ t=1/8$. For E2 he questions existence of the maximum in (2), the inference from Lemma 1, a sign in (6), and concavity of a nondegenerate discrete CDF on the positive half-line. His conclusion for v2 is that **at least its proof fails**. It would overstate the comment to report a disproof of every reformulated v2 claim.

E2 supersedes E1 on its own arXiv record. P3 is a separate critical comment. I found no subsequent arXiv version repairing the argument. Neither manuscript supplies a usable specialization to the target.

## 5. Unconfirmed or suspect items

### 5.1 Robert Barritz and the identifier collision

**The deposit is confirmed. The mathematics is UNCONFIRMED and excluded from the established results.** [arXiv:2612.03467](https://arxiv.org/abs/2612.03467) is Kun Fang's paper on qubit channels, v1 of 2 December 2026. The number used by [Hexagon](https://hexagonmath.org/2612.03467v1) belongs to that site's namespace. Searches by name, title, number and distinctive phrases found no arXiv record for the Barritz manuscript under another ID. This is a negative search result, not a guarantee against an unindexed or differently titled upload.

The byline, Hexagon contributor credit and [Zenodo record](https://zenodo.org/records/23287043) identify **Robert Barritz**, with ORCID 0009-0009-0515-060X displayed. I could not independently check his ORCID profile. Zenodo lists **version DOI 10.5281/zenodo.23287043**, version 2.0-candidate.2, published 10 October 2026 and modified 18 December. Hexagon v1 is dated 17 December, shows no separate assigned DOI, and names 10.5281/zenodo.22773903 as the master DOI in the contributor comments. I could not resolve the latter independently. I read the [23-page PDF served by Hexagon](https://hexagonmath.org/pdf/2612.03467v1), not a byte-verified copy from Zenodo. The landing page was accessible through a browser despite failed direct service requests. A DOI establishes the deposit's identity. It supplies no peer review.

Hexagon labels the text primarily AI-generated and records limited human understanding. The [aiXiv listing](https://aixiv.online/abs/2612.06996) indexed it on 18 December and relays a declaration of no human author claimed and no named tools. The manuscript itself, p. 22 under “Tools, computation and assurance,” describes Barritz directing the work and ChatGPT and Codex contributing to proofs, code, checking and exposition. It describes a fresh-context review using the same system, limits what was independently rederived, and records no qualified human technical assessment or formalization. I found no independent verification. The [aiXiv problem page](https://aixiv.online/problems/hollom-portier-conjecture-on-rademacher-tails-at-2) counts **three partial entries from one manuscript**. It labels the question unresolved.

### 5.2 What the manuscript actually claims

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

### 5.3 Other AI and formalization checks

- F1–F4 and F7–F11 yielded no verified formal statement or proof of either the exact target or the scalar Keller–Klein theorem in the material I could access. The Formal Conjectures subject browser returned a filter interface. Direct GitHub code search failed. F3, Erdős 520, concerns a random multiplicative function. I found no basis for assigning this tail question an Erdős problem number.
- F5 is mathlib's independent sub-Gaussian summation theorem. F6 documents finite-bit-string Rademacher tails. The documented one-sided bound is $e^{-1}$ here. I did not compile Lean or check declaration dependencies. Lean Zulip's live page failed, the archive index opened, and the AFP index opened. Those are limited checks.
- F10–F17 supplied no independently verified resolution in the pages seen. A1–A3 concern vector or spherical problems at radius 1. Model screening and deposit status were not treated as verification. L1 is a traceable personal-site restatement. M4 is a withdrawn preprint on a different inequality. No AI-generated disproof of the target was located.

## 6. Search log

### 6.1 Forward citations since January 2023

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

### 6.2 How to read the counts

I logged 453 discovery requests, including 40 robots exclusions, plus 186 native-form requests. The discovery tools were OpenAI web search (W, system2), a second web search backend (D, system3), and the arXiv full-text literature index (T, literature_search_query). Native search forms were also requested directly. All dates below are in New York. The search engine may ignore a date operator, so I checked dates on the records used for the verdict.

**Counts use a/b.** The numerator counts relevant sources matched to §2. The denominator counts distinct result URLs or paper identifiers returned to this review. It is a reproducible, deliberately narrow count of documented matches. Generic mentions, unopened leads and other mirrors can be relevant without being counted. It is not an engine's estimate of all matches. Counts use displayed result links, removing fragments and query strings, merging arXiv abstract/PDF/HTML and version links by ID, and grouping alternate primary links for the same work. E1 and E2 count as one arXiv ID, shown as E2 in the search log. Citation pages are separate records. Only matching hosts and paths count in the six site-filter columns. Result windows were limited. **0/0** means no results retained or returned in that window. **R** means robots exclusion, and **NA** means the requested interface failed, with hit count unknown. These are not negative searches.

### 6.3 Mandatory terminology, 20 December 2026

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

### 6.4 Additional discovery, forward citation, registry and recency searches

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

### 6.5 Full-text checks inside opened documents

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

## 7. Blocked and NOT OPENED

### 7.1 Native searches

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

### 7.2 Individual URLs, partial reads and recovered failures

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

## 8. Recommended next steps

1. Use H2 §6, Problem 1 and Conjecture 6.1 as the citation of record. Keep H1 p. 23 for priority and L1 Conjecture 7 for the slab formulation.
2. Read K1 §§2–4, §7.2 and Appendices A.6, B and E.1 in full. Import Lemmas 2.1, 3.2, 3.6–3.7, Theorem 3.1 and Proposition 4.2 with their endpoint conventions intact.
3. Use B1 Theorem 1.1 and Lemma 2.1 as comparison checks. Read P1 Proposition 1 and P3 before relying on equal-weight or quantile reductions.
4. Treat Bz1 Theorems 2.1, 4.1, 9.1 and §10 as leads for independent scrutiny. Verify analytic imports and certificates separately from the AI review. Use the PDF's six-support exception.
5. The 17–18 December Hexagon and aiXiv activity identifies a recent overlapping effort by Robert Barritz. I found no verified post-19 December advance or evidence establishing that a solution is imminent.
6. Before asserting novelty, repeat the inaccessible native citation and code searches with working access, including C16 and the Formal Conjectures tree. The present verdict is evidence-limited.
