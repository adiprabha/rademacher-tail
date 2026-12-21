# Rederivation of external claim (B) -- auditor Y (second reviewer)

Code: `src/rederiveB.py` (exact `Fraction`/integer arithmetic; written blind). Outputs: `logs/rederiveB_*.out`,
records in `logs/runs.jsonl`. Stage 1 = blind (before reading the external document).

## Definitions
v unit; a >= b the two largest |v_i|; d = a-b; h = sqrt2-a-b; sigma^2 = 1-a^2-b^2; R = residual sign sum.
Conditioning on e_1,e_2: Pr(S > sqrt2) = T/4, T = sum_j Pr(R > t_j), t = (h, h+2b, h+2a, h+2a+2b).
Target <=> T <= 1/2. Identities: 2-(a+b)^2 = 2sigma^2+d^2, t_4 = (2sigma^2+d^2)/h, t_2+t_3 = t_1+t_4.

## Claim proved (status I recommend: CHECKED for (B) and (B1), see verdict)
(B1) R symmetric mixture of centred continuous uniforms, Var sigma^2 > 0, h > 0 => T < 1/2.
(B) R a Rademacher sum whose law is unimodal on one grid delta(p+2Z) => T <= 1/2.

## Majorant lemma (blind; used for both)
Ramps: for L > 0 and sorted thresholds 0 <= l_1 <= .. <= l_4, F(L) = sum_j (1-l_j/L)_+ = max_k (k - Lam_k/L).
If E L^2 = M, rho^2 = 4M/27, and 0 < ell <= min(l_1, rho) with
  (Dk) ell * Lam_k^2 >= ((k-1)rho + ell)^3, k = 2,3,4,
then F(L) <= 1 + (mu/M)(L^2 - M), mu = ell/rho, for all L >= 0, hence E F(L) <= 1.
Proof: k=0 line needs mu <= 1; for k >= 1, AM-GM gives lambda L^2 + Lam/L >= 3(lambda Lam^2/4)^{1/3};
cubing, the k-line holds iff Lam_k^2 >= rho^2 (k-1+mu)^3/mu, which is (Dk); k=1 is mu <= l_1/rho.

## (B1) blind, complete
2Pr(U[-L,L] > t) = (1-t/L)_+, M = 3sigma^2, rho = 2sigma/3. Lam_2 = 2(h+b), Lam_3 = 3h+2(a+b), Lam_4 = 4sqrt2.
mu = 1 branch (h >= rho): discriminants -32/81, -96 and 32 > 256/9. mu = h/rho < 1 branch (r = h/sigma < 2/3):
using h+2b >= sigma^2/h, Lam_3 >= h+2sigma^2/h, sigma^2 <= sqrt2 h, (Dk) reduce to
27(1+r^2)^2 > r(2+3r)^3, 27(2+r^2)^2 > r(4+3r)^3, 16 > r(2+r)^3 on [0,2/3] (exact, logs/rederiveB_b1.out).
Strict: majorant is tight only at L in {0, sigma}; such laws have E L^2 <= sigma^2 < 3sigma^2.

## Lattice case (blind, complete)
* Integrality: support in delta(p+2Z) forces v_i = delta n_i, n_i in Z_{>0}. Grid units X = R/delta, K = sum n_i^2,
  N = sum n_i <= K - m^2 + m, m = max n_i <= b/delta.
* Ramp lemma (strict endpoints): lattice-unimodal law = mixture of U_m' on {-m',..,m'} (step 2), W = m'+1 <= N+1,
  W ≡ p+1, E W^2 = 3K+1. 2Pr(U_m' > tau) = (1 - l(tau)/W)_+, l(tau) = tau'+1, tau' = max{x in p+2Z : x <= tau}
  (a grid point equal to tau does not count). l in (tau-1, tau+1], integer.
* Exact parametrisation: s = h/delta, d' = d/delta: tau = (s, ((d'-s)^2+2K)/(2s), ((d'+s)^2+2K)/(2s), (d'^2+2K)/s),
  b/delta >= m <=> (d'^2+2K)/s - s - 2d' >= 4m. Every real (a,b) gives such (s,d'); conversely only a superset
  is checked. On the feasible set s^2 < d'^2+2K, so tau_2, tau_3 decrease in s; tau_3, tau_4 increase in d'.
* Trivial: s <= 1 => tau_2 >= K/s >= K >= N, tails 2-4 vanish, T <= 1/2 (equality e.g. three equal weights).
  h = 0 or R = 0 => Pr = 0.
* For s > 1: l_1 >= max(1, s-1); Lam_2 >= l_1 + K/s - 1, Lam_3 >= l_1 + s + 2K/s - 2, Lam_4 >= l_1 + s + 4K/s - 3
  (from tau_2 >= K/s, tau_2+tau_3 = s+tau_4, tau_4 >= 2K/s). M = 3K+1, rho^2 = (12K+4)/27. Mixture-only.
* Large K (K >= 312, every m, p, s > 1, d'): Case A s-1 >= rho (ell = rho): AM-GM gives Lam_2 >= 2k-2,
  Lam_3 >= 4k-3, Lam_4 >= 4sqrt2 k-4 (k = sqrt K); (Dk) <=> quadratics in k positive and increasing for
  k >= 17.66 (17.66^2 <= 312). Case B s-1 < rho (ell = max(1,s-1), s <= ell+1 <= sqrt(2K)): with x = ell/rho in
  [eps,1], eps = 1/rho <= 1/11, (Dk) become x[(x^2+9/4)-(4/3)e^2]^2 >= (1+x)^3(x+e)^2,
  x[(2x^2+9/2)+xe-(5/3)e^2]^2 >= (2+x)^3(x+e)^2, x[(2x^2+9)-(10/3)e^2]^2 >= (3+x)^3(x+e)^2; small-x zone
  x <= 1/8 by (x+e)^2 <= 4x^2, rest by exact box cover. logs/rederiveB_analytic.out.
* Finite part K <= 311 (why finite: for fixed K finitely many integer vectors; s >= N+2 => no tail; d' beyond
  D(s) => tau_2 >= N+2, only ramp 1 alive; so a bounded (s,d') region). Case split:
  - m >= 3: mixture only; m = 3, N = K-6 dominates all m >= 3 (feasible set shrinks, W-range shrinks).
  - m <= 2 (weights in {1,2}; all-2 is all-1 on the coarser grid): mixture-only with m = 1, N = K dominates;
    where it fails (it must: the 28/55 example is K = 28), exact laws of every lattice-unimodal 2^x 1^y, 4x+y = K.
  Per s-interval try the 1-parameter (Dk); else per (s,d') box exact lower bounds of tau_j -> integer l_j ->
  (Dk) with actual l_j, else exact two-point envelope (upper hull; equals pairwise optimum on 300 random
  cases, logs/rederiveB_selftest.out), else exact tails. `python3 -m src.rederiveB hybrid3 1 311`.
  RESULT (logged, out sha 75662992..): 0 bad boxes for K=1..311. m>=3: every box certified by (Dk).
  m<=2: mixture-only fails at K in {5,7,9,10,12-16,22,23,28,29,34,37,38,46,47,58,69,82}; there all 163
  lattice-unimodal 2^x1^y pass exactly, worst 2T = 29/32 (K=9, nine unit weights).
* Lossy relaxation that forgets the (s,d') coupling fails (K=49, m=3: 93/91); coupling is load-bearing.

## Falsification
`sanity`: 1957 random integer vectors with lattice-unimodal residual, max strict fraction exactly 1/8 (8,7,[1]).
Earlier independent run `ones12b 90` (exact laws, all boxes, no Dk shortcut): 1058 configs, worst T = 15/32.

## Stage 1 end: Mon Dec 21 20:00:09 UTC 2026
Blind work complete for every part listed above; finite run (launched 19:48 UTC from blind code) still running.

## Stage 2 (after reading external_proof_3weights.md: 'A common estimate', section 2 to end of 'All Rademacher residuals ...')
Every part was completed blind, so Stage 2 is comparison, not repair.
* Common estimate (1): same majorant as my lemma (their r=1, u = my mu, 3L^2 = my M); their extremum computation
  (max of cW - uW^3/(3L^2) = (2/3)L c^{3/2}/sqrt u) and strictness remark rechecked line by line: correct.
* Tests (2): rechecked (V_j >= 2sqrt(ABK); P_j/L > (1-f)rho(AD+B/D); affine-vs-convex endpoint argument goes the
  right way; AM-GM at u=U). Row values for (r,beta,U,eta^2,lambda,n0)=(1,1,1,8/9,1,20), rho=1200/1201: j=2:
  0.9492>0.9428, 8>=4, 8>=8; j=3: 0.9617, 32>=32, 32>=27; j=4: 0.9638, 128>=108, 64>=64. All pass (three equalities,
  allowed since only (1) must be strict and it is via eta<(1-f)rho).
* (A_j,B_j) = (1,1),(2,2),(2,4): identical to my lower bounds Lam_2 >= s+K/s, Lam_3 >= 2s+2K/s, Lam_4 >= 2s+4K/s.
  Their large-K cutoff 400 (u = min(1,(s/L)^2)) vs mine 312 (mu = max(1,s-1)/rho): different choices, no conflict.
* Finite part: their lower bounds (m,u0,v0,w0) are d-free. I checked v0 <= tau_3 myself, which the text only
  asserts ("same decreasing-function argument"): if z^2 <= 2K, s/2+K/s decreases on (0,z]; if z^2 > 2K then
  (2K+z^2)/(2z) < z <= m+2B <= tau_2 <= tau_3, so v0 = u0. Valid. Their M>=3 test uses a 25-point grid of slopes
  and W <= K+1 (weaker than my exact envelope, still sufficient); their M<=2 test needs no unimodality.
* Own replay from the text (not their script): `doc10` gives 39800 nonempty intersections and 2676500 passing
  M<=2 comparisons, matching the document's counts exactly (logs/rederiveB_doc10.out).
* first_disputed_step: null. Only presentational gap: the v0 bound in the z^2 > 2K regime is not spelled out.
