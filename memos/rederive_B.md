# Rederivation of external claim (B) -- auditor Y (blind, Stage 1)

Status labels per CLAUDE.md. Code: `src/rederiveB.py` (exact `Fraction` arithmetic only).

## Definitions
v unit, a >= b the two largest |v_i|, s_0 = a+b, d = a-b, h = sqrt2 - a - b, sigma^2 = 1-a^2-b^2,
R = sum_{rest} v_i e_i. Pr(S > sqrt2) = (1/4) sum_j Pr(R > t_j), t = (h, h+2b, h+2a, h+2a+2b)
(conditioning on e_1, e_2; R symmetric). Target <=> T := sum_j Pr(R > t_j) <= 1/2.
Identities (checked by expansion): 2 - s_0^2 = 2 sigma^2 + d^2; t_4 = (2sigma^2+d^2)/h;
t_2 = sigma^2/h + (d-h)^2/(2h); t_2 + t_3 = t_1 + t_4 = 2 sqrt2; h >= sigma^2/sqrt2.

## Trivial cases (blind, complete)
* h <= 0: forces a=b=1/sqrt2, R=0, Pr = 0. (h<0 impossible since a+b <= sqrt(2(a^2+b^2)).)
* R = 0 (sigma=0): max S = a+b <= sqrt2, Pr = 0.
* Lattice case, s := h/delta <= 1: t_2 >= sigma^2/h = K delta/s >= K delta >= N delta = max R
  (N = sum n_i <= sum n_i^2 = K), so tails 2..4 vanish and T = Pr(R > h) <= 1/2.

## (B1) blind, complete
Claim: R symmetric mixture of U[-L,L] (L>=0 random, E L^2 = 3 sigma^2, sigma>0), h>0 => T < 1/2.
Proof. 2Pr(U[-L,L] > t) = (1 - t/L)_+ for t>=0, so 2T = E f(L), f(L) = sum_j (1-t_j/L)_+ =
max_{k=0..4}(k - P_k/L), P_k = t_1+..+t_k (t sorted since a>=b); P_2 = 2(h+b), P_3 = 3h+2s_0, P_4 = 4sqrt2.
Majorant f(L) <= 1 + lambda(L^2 - 3sigma^2), lambda = mu/(3 sigma^2), mu in (0,1]. k=0 needs mu<=1.
For k>=1, AM-GM: lambda L^2 + P_k/L >= 3(lambda P_k^2/4)^{1/3}, so it suffices that
 (Ck) P_k^2 >= 4 sigma^2 (k-1+mu)^3 / (9 mu); (C1) <=> mu <= 3h/(2 sigma).
Take mu = min(1, 3h/(2sigma)).
* mu = 1: C2 <= (sqrt2-a)^2 >= (8/9)(1-a^2) (disc of (17/9)a^2 - 2sqrt2 a + 10/9 is -32/81 < 0);
  C3 <= (3sqrt2-s_0)^2 >= 12(1 - s_0^2/2) (disc of 7s^2 - 6sqrt2 s + 6 is -96 < 0); C4: 32 > 256/9.
* mu = 3h/(2sigma) < 1, r = h/sigma < 2/3: C2 <=> 108h(h+b)^2 >= (2sigma+3h)^3; with h+2b >= sigma^2/h
  it suffices 27(1+r^2)^2 > r(2+3r)^3. C3 <=> 27hP_3^2 >= (4sigma+3h)^3; P_3 >= h + 2t_2 >= h+2sigma^2/h,
  suffices 27(2+r^2)^2 > r(4+3r)^3. C4 <=> 32h >= (2sigma+h)^3 <=> 32r >= sigma^2(2+r)^3; h >= sigma^2/sqrt2
  gives sigma <= sqrt2 r, sigma^2 <= 2r^2, so it suffices that 16 > r(2+r)^3.
  The three one-variable inequalities on [0,2/3]: exact monotone-split proof, `python3 -m src.rederiveB b1`.
* Strictness: tight points of the majorant lie in {0 (only if mu=1), sigma (only C1)}; a law on {0,sigma}
  has E L^2 <= sigma^2 < 3 sigma^2. So E f < 1. QED.

## Lattice case: ramp lemma (blind, complete)
v_i = delta n_i, n_i integers >= 1 (support in delta(p+2Z) forces 2v_i in 2delta Z). Grid units:
X = R/delta, K = sum n_i^2 = Var X, N = sum n_i <= K - m^2 + m (m = max n_i <= b/delta).
Unimodal symmetric law on p+2Z = mixture of U_m' (uniform on {-m',...,m'} step 2), weights
(m'+1)(q_m' - q_{m'+2}) >= 0; W = m'+1 <= N+1, W ≡ p+1 (mod 2), E W^2 = 3K+1 (Var U_m' = (W^2-1)/3).
2Pr(U_m' > tau) = (1 - l(tau)/W)_+ with l(tau) = tau'+1, tau' = max{x in p+2Z: x <= tau} (a grid point
equal to tau is NOT > tau: strict endpoint built in). l in (tau-1, tau+1], l ≡ W (mod 2), l >= 0.
Equivalent smoothing: Y = X + U[-1,1] is a uniform mixture and Pr(X > tau) = Pr(Y > l(tau)).

## Exact (s,d) parametrisation (blind)
Grid units, s = h/delta: tau = (s, ((d-s)^2+2K)/(2s), ((d+s)^2+2K)/(2s), (d^2+2K)/s), d = (a-b)/delta >= 0,
constraint b/delta >= m <=> (d^2+2K)/s - s - 2d >= 4m. On the feasible set s^2 < d^2 + 2K, so tau_2,
tau_3, tau_4 are decreasing in s; tau_3, tau_4 increasing in d. This gives exact rational lower bounds
of every tau_j on any box [s0,s1]x[d0,d1] (corner/clamp); F is monotone decreasing in each l_j.
Finiteness: for fixed K only finitely many (m,N,p) and integer vectors; s >= N+2 => F = 0; d >= D
(tau_2 >= N+2) => F <= ramp_1 < 1; so the real (a,b) range reduces to a bounded (s,d) box.

## Finite checks below K0 (blind; own code)
* m >= 3 (mixture only, W <= K-m^2+m+1): sup over two-point laws of W (E W^2 = 3K+1) of E F <= 1 on every box.
  `env2 9 90`: see logs/runs.jsonl. [result line filled below]
* m <= 2 (weights in {1,2}; all-2 rescales to all-1): exact law via `src.poly`, only lattice-unimodal
  vectors, T <= 1/2 on every box. `ones12b 90`. [result filled below]
* A relaxation that forgets the (s,d) coupling (tau_2 >= max(s+2m, K/s), tau_3 >= tau_2) FAILS
  (e.g. K=49, m=3: 93/91 > 1; and 2^0 1^29) -- the coupling identity is load-bearing.

## Large K (NOT completed blind)
Smoothing turns the lattice problem into B1 with sigma^2 -> K+1/3, thresholds -> tau_j - 1 (and l_1 >= 1).
Float exploration (not evidence): the B1 majorant with mu = min(1, 3(s-1)/(2sqrt(K+1/3))) passes for
K >= ~400 except s in (1, ~1.02], where l_1 >= 1 instead of s-1 should rescue it. I did not write a
rigorous large-K argument with explicit K0.
