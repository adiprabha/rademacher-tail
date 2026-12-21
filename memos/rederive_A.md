# Blind rederivation of external statement (A) -- auditor X (Phase 5 Task 5)

Status of (A) after this memo: see Stage 2 / verdict at the end. Labels per CLAUDE.md.

## Definitions
K1>=K2>=K3=c>=1 integers, k>=0, S = sum of k signs, L_k = {-k,-k+2,..,k}, N^2 = K1^2+K2^2+c^2+k,
T = sqrt2 N, s = T-K1-K2, F(t) = Pr(S>t), G(x) = Pr(S>=x), l(t) = #{x in Z, x = k mod 2, |x|<=t} (t>=0).
Thresholds T - (e.K): t1 = s-c, t2 = s+c, B-+ = s+2K2-+c (t3 = B-), C-+ = s+2K1-+c, D-+ = s+2K1+2K2-+c.

## Claim (A)
8 Pr(K.e + S > T) <= 1, with equality iff s < dist(c, L_k).

## Stage 1: own proof (written blind, before opening the external document)

R1 (reformulation; rigorous). F(t1)+F(t2) = Pr(S>s-c)+Pr(S<-s-c) = 1-Q, Q := Pr(-s-c<=S<=s-c) = Pr(|S-c|<=s).
So 8Pr = 1 - Q + R, R := sum of the six tails at B,C,D. (A) <=> R <= Q and (Q>0 => R<Q). Q = 0 <=> no point of
L_k within distance s of c <=> s < dist(c,L_k) (every point of L_k has positive mass). Cross-check: src/rdA_xcheck.py,
k<=12, K<=20, 20020 instances, 8*count == 2^k - Q + R in all (runs.jsonl 19:38:40, out sha 85ce23aa...).

R2 (geometry of s; rigorous). p=K1+K2, q=K1-K2>=0: (s+p)^2 = p^2+q^2+2c^2+2k, so 2K2 = ((q-s)^2+2c^2+2k-2s^2)/(2s)
>= (c^2+k-s^2)/s. s>0 since 2(K1^2+K2^2) >= (K1+K2)^2 and c>=1. Hence t3 = min of the six >= (c^2+k)/s - c.

R3 (R=0 region; rigorous). R>0 => t3<k. If s<=1: t3 >= c^2+k-c >= k, so R=0. If c>=k: t3 >= s+c > k. So R>0 => s>1, c<k.
Equality: Q=0 => [c-s,c+s] contains no point of L_k; if c<k this forces 2s<2, so s<1, so R=0. Hence equality cases have
R=0 and (A) reduces to: R>0 => R<Q (and Q>0 automatically there).

R4 (finiteness for fixed k, uniform in K1,K2; rigorous). R>0 => t3<k => 2K2 < k+c (as s>0) and, since
s >= (sqrt2-1)K1 - K2, (sqrt2-1)K1 < k-K2+c. So for each k only finitely many (K1,K2,c) have R>0; all others satisfy (A)
by R1+R3 with no computation. src/rdA_fin.py enumerates exactly that set (stop rule 41K1 >= 100(k-K2+c), K2 <= (k+c+1)//2)
in integer arithmetic (S > T-L <=> S+L >= isqrt(2N^2)+1).

R5 (mixture; rigorous). Binomial p_x on L_k is symmetric, unimodal: p = sum_m w_m U_m, U_m uniform on L_m, m=k mod 2,
w_m = (m+1)(p_m - p_{m+2}) >= 0 (check: sum_{m>=|x|} w_m/(m+1) = p_|x|). Var U_m = ((m+1)^2-1)/3 gives E W^2 = 3k+1 =: V,
W = m+1 in [1,k+1].

R6 (ramp; rigorous). For t>=0: #{x in L_m, |x|<=t} = min(W, l(t)), so 2Pr(U_m>t) = (1-l(t)/W)_+. l(t) > t-1, l(t)>=0.

R7 (majorant lemma; my own, rigorous). Let 0<=tau_1<=..<=tau_8, l_i = l(tau_i), P_j = l_1+..+l_j. If some b in (0,2)
satisfies, for every j=1..8 with e_j := j-2+b > 0,  e_j^3 < (27/4)(b/V) P_j^2,  then sum_i F(tau_i) < 1.
Proof. f(W) := sum_i (1-l_i/W)_+ = max_{0<=j<=8} (j - P_j/W) (positive terms form a prefix). With B=b/V,
j - P_j/W - 2 - B(W^2-V) = e_j - (P_j/2W + P_j/2W + BW^2) <= e_j - 3(B P_j^2/4)^{1/3} < 0 (AM-GM) when e_j>0, and < 0
trivially when e_j<=0 (BW^2>0). So f(W) < 2 + B(W^2-V) for all W>0; E f(W) < 2; sum F = E f/2 < 1.

R8 (scaled sufficient condition; rigorous). sig=s/sqrtk, gam=c/sqrtk, kap=q/sqrtk; scaled thresholds are exact functions
of (sig,gam,kap) (u = 2K2/sqrtk = ((kap-sig)^2+2gam^2+2-2sig^2)/(2sig), u>=2gam, v = u+2kap). If y_(i) are sorted scaled
lower bounds, Pi_j = sum_{i<=j} y_(i)^+, eps0 = 1/sqrt(K0), k>=K0: P_j > sqrtk Pi_j - j >= sqrtk(Pi_j - j eps0) and
V <= 3k(1+eps0^2/3), so R7 holds if  e_j^3 (1+eps0^2/3) <= (9/4) b (Pi_j - j eps0)^2, Pi_j - j eps0 > 0.

R9 (d<0 via log-concavity; my own, rigorous given the standard fact that tails of a log-concave sequence are log-concave
; own proof: with G(y-2)=p_{y-2}+G(y), G(y)=p_y+G(y+2),
G(y)^2 - G(y-2)G(y+2) = p_y G(y) - p_{y-2} G(y+2) = sum_{i>=0} (p_y p_{y+2i} - p_{y-2} p_{y+2i+2}) >= 0 termwise by
log-concavity of the binomial on L_k). Case c>s. Let alpha = least point of L_k >= c-s, alpha0 = k mod 2
(least nonnegative point), Delta = alpha-alpha0 (even, 0 <= Delta < c-s+2-alpha0). If Q=0, s<1 and R=0 (R3). If Q>0:
alpha <= c+s, G(alpha)>0. r(y)=G(y+2)/G(y) nonincreasing => G(alpha+delta)G(alpha0) <= G(alpha)G(alpha0+delta).
Every t_i (i>=3) and c+s have least lattice point above them >= alpha, and translation by Delta commutes with that, so
F(t_i) <= G(alpha)F(t_i-Delta)/G(alpha0), F(c+s) <= G(alpha)F(c+s-Delta)/G(alpha0), Q = G(alpha) - F(c+s).
G(alpha0) = 1 - F(0) for both parities. Therefore R < Q follows from the REDUCED instance
   F(0) + F(t2') + sum_{i>=3} F(t_i') < 1,  t2' = c+s-Delta in [alpha0, 2s+alpha0], t_i' = t_i-Delta > t_i-(c-s)-2,
whose thresholds are >= 0 and ordered 0 <= t2' <= t3' (K2>=c), so R7 applies. l(0)+l(t2') > 2s-2 and >= 2.
Scaled lower bounds: pair credit 2sig; B'- = ((kap-sig)^2+2(gam-sig)^2+2)/(2sig) - 2eps0 (also >= 2sig-2eps0),
B'+ = 2sig+u-2eps0, C' = B'+2kap, D' = B'+u+2kap.

R10 (large k, k >= 400; rigorous modulo code correctness of the cell certificate).
 (a) sig >= 2: b=1, Pi_j >= (j-1)sig (P) or >= (j-1)(2sig-2eps0) (M); (j-1)^3(1.001) <= (9/4)(1.9(j-1))^2 for j-1<=7.
 (b) sig <= 1/10 (s<=0.1 sqrtk, s>1): take b = P_2/sqrtV (instance-dependent). j=2 holds since 1 < 27/4. For j>=3,
     P_j >= (j-2) lam, lam = l(t3) > k/s - s/4 - 1 (P; uses c^2-cs >= -s^2/4) or l(t3') > k/s - 3 (M; t3' >= ((c-s)^2+k)/s - 2).
     b <= (2s+3)/sqrt(3k) <= 0.21; sufficient: pi lam^2 > (6(1.21)^3/6.75)(5.203) k^{1.5} ~ 8.1 k^{1.5}; lam^2 >= 0.97 k^2/s^2;
     pi >= 2 (s<2) gives pi/s^2 >= 0.5 > 8.4/20; pi >= 2s-2 >= s (s>=2) gives pi/s^2 >= 10/sqrtk > 8.4/sqrtk.
 (c) 1/10 <= sig <= 2: src/rdA_cert.py, exact Fractions, b in {i/64}, cells bisected to depth 14, kap tail [8,inf) and
     (M) gam tail [4,inf) handled by monotonicity (bounds use only lower endpoints there). eps0 = 1/20:
     mode P 6022 cells, mode M 10319 cells, 0 uncertified (runs.jsonl 19:38:32 P sha 2eac1f86..., 19:38:00 M sha d48c05f0...).
     Also eps0 = 1/25 passes (19:30). Non-vacuity: eps0 = 1/12 FAILS (4860 uncertified cells in P; logged run
     logs/rdA_cert_P12_fals.out). Scaled-limit exploratory float margin (not evidence): worst ratio ~1.12 at sig~1.4,gam=0,kap=0.

R11 (finite k; rigorous by exact computation). src/rdA_fin.py: k=0..90 (3,999,355 instances with R>0) and k=91..143
(21,285,371) : 0 failures of R<Q; no instance with t3<k has Q=0. Smallest (Q-R)/2^k at k=142, (K1,K2,c)=(136,100,100), ~0.000253.
Independent brute force src/rdA_brute.py: k<=14, K1<=40: 172,200 instances, 0 violations, equality <=> criterion in all
(84,287 equalities).

### Stage 1 completion record
Completed blind with full rigour: R1-R9, R10(a),(b); R10(c) and R11 rigorous as exact computations (code is mine, unreviewed).
Further exact enumeration: k=144..220 (115,667,034 instances, 0 failures; runs.jsonl 19:45), single k = 300, 399
(6,438,945 and 15,147,950 instances, 0 failures). Cert at eps0 = 1/14, 1/16, 1/17 FAILS (2164/702/294 cells), so my
constants give K0 = 400 (passes at 1/20, 1/25). Small-sig lemma R10(b) rechecked with the sharper bound
max_m (m+b)^3/m^2 = (6+b)^3/36 (valid for m >= 2b): it would hold down to k >= 196, so the cell part is the bottleneck.
Also k=221..260 (133,619,987 instances, 0 failures; runs.jsonl 19:50).
NOT completed blind: k in [261, 399] except k = 300, 399 (finite enumeration is O(k^4); ~70 CPU-min more would close it).
Equality characterisation: complete (R1+R3).
Stage 1 ended: Mon Dec 21 20:00:15 UTC 2026 (memos/external_proof_3weights.md not opened before this line).
