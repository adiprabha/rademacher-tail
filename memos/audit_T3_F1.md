# Audit T3-F1: external Theorem 3 (memos/external_round3.md 2108-2433)

Auditor: T3-F1 (Fable). Started 2026-12-21T20:33:36Z. IN PROGRESS - sections filled as work proceeds.

## 1. Verdict

(pending - see end of file while in progress)

## 2. Stage 1 record (blind; proof not opened)

Files read in Stage 1: CLAUDE.md, TARGET.md, memos/external_round3.md lines 568-614 and 2108-2127,
src/enum.py, src/poly.py, src/runlog.py, claims/README.md. Nothing else.

### 2.1 Normalisation (rederived)

(10) rederived: H = h+a+b and H^2 = 2a^2+2b^2+2V give 2hH = h^2+d^2+2V, hence
t2 = H-d = h+2b = V/h+(d-h)^2/(2h), t3 = H+d = h+2a = V/h+(d+h)^2/(2h), t4 = 2H-h = (2V+d^2)/h. OK.
Units h = 1 from now on (h > 0; h = 0 forces a = b, V = 0, R = 0, (9) is 1 >= 0).
Residual R = L + Y, Y = sum w_i e_i with 0 <= w_i <= 1, sum w_i^2 = v (small part),
L = sum_{j<=n} c_j e_j with c_j > 1 (large part), V = v + sum c_j^2, M = sum of all residual magnitudes.
Free parameters: residual and d >= 0; then a+b = (d^2+2V-1)/2, b = ((d-1)^2+2V-2)/4, constraint b >= max residual weight.
So t2 = V+(d-1)^2/2 >= V, t3 = V+(d+1)^2/2 >= V+1/2, t4 = 2V+d^2 >= 2V.

### 2.2 Blind lemmas (all proved by me before opening the proof)

L0 (vanishing tails). If M <= V (units h=1) then all three strict tails are 0, so (9) holds as "centre >= 0".
  Proof: |R| <= M <= V <= t2 <= t3 <= t4 and the tails are strict.
  Consequence: EMPTY SMALL PART (v = 0), any n >= 0: M = sum c_j < sum c_j^2 = V, so (9) holds.
  More generally (9) is trivial unless sum w_i(1-w_i) > sum c_j(c_j-1).
  Both mandatory equality vectors are of this type: centre = 0 and tails = 0 (0 >= 0). So any proof for
  n >= 3 cannot rely on a positive lower bound for the centre; it must bound tails BY the centre.

L1 (derivative identity). For any f and F(t) = E[e^{tY} f(Y)], Y_i = Y - w_i e_i:
  F'(t) = sum_i w_i tanh(t w_i) F(t) + sum_i (w_i / (2 cosh(t w_i))) E[ e^{t Y_i} (f(Y_i+w_i) - f(Y_i-w_i)) ].
  Proof: condition on Y_i; (e^{u}f+ - e^{-u}f-)/2 - tanh(u)(e^{u}f+ + e^{-u}f-)/2 = (f+ - f-)/(2cosh u).

L2 (remainder bound). Let f = ramp of slope 1/2 on W = [x-1, x+1] (0 below, 1 above), p(x) = Pr(Y in W)
  (closed window), D = x+1, t >= 0. Then 0 <= remainder <= 2 v e^{tD} p(x).
  Proof: f(Y_i+w_i)-f(Y_i-w_i) in [0, w_i] (1/2-Lipschitz); it is nonzero only if the open segment
  (Y_i-w_i, Y_i+w_i), of length <= 2, meets (x-1,x+1); then at least one endpoint lies in the closed W
  (else the segment would have length > 2), and Y_i - w_i < x+1 so
  e^{tY_i}/cosh(tw_i) < e^{tD} e^{tw_i}/cosh(tw_i) <= 2e^{tD}. Each endpoint is a value of Y with
  conditional probability 1/2, so E[1{nonzero}] <= 2 p(x). Summing w_i * (1/2) * 2e^{tD} * w_i * 2p gives 2 v e^{tD} p.
  (This is the step the launch message says has an omitted justification; I confirm the repair
  "Y_i < x+1+w_i, e^{tw}/cosh(tw) <= 2" independently, before reading the proof.)

L3 (tail-vs-window; my guess at what (25) is). With q(x) = Pr(Y > x+1), tanh(u) <= u gives
  F' <= t v F + 2 v e^{tD} p, so F(t) <= e^{vt^2/2}(F(0) + 2 v p J_t), J_t = int_0^t e^{sD - v s^2/2} ds.
  F(0) = E f(Y) <= p + q and F(t) >= e^{tD} q. Hence for D > 0 and 0 < t < 2D/v:
      q(x) <= p(x) (1 + 2 v J_t) / (e^{tD - v t^2/2} - 1).

L4 (window lower bound by full tilting). (F/prod cosh(t w_i))' = remainder / prod cosh(t w_i), and
  prod cosh(t w_i) >= cosh(t)^v for w_i <= 1 (log cosh(u)/u^2 is decreasing). So
  E_t f - E_0 f <= 2 v p(x) int_0^t e^{sD} cosh(s)^{-v} ds. As t -> inf, E_t f -> f(sum w_i) = 1 when
  sum w_i >= x+1 (true if v >= x+1 since sum w_i >= sum w_i^2), and E_0 f <= 1/2 for x >= 0. Hence
      p(x) >= 1 / (4 v I(x+1, v)),  I(D,v) = int_0^inf e^{sD} cosh(s)^{-v} ds   (x >= 0, v > x+1).

### 2.3 Blind proof of the case n = 0, v >= 10 (complete, my own constants)

Tails by Hoeffding: Pr(|Y| > T) <= 2 exp(-T^2/(2v)), with t2 >= v, t3 >= v+1/2, t4 >= 2v:
RHS(9) <= 2 e^{-v/2}(1 + e^{-1/2} + e^{-15}) for v >= 10. Centre: p(0) >= 1/(4 v I(1,v)) >= 1/(4 v I(1,10)).
e^{v/2}/v is increasing for v >= 2, so it suffices that e^5/10 > 8 I(1,10)(1+e^{-1/2}+e^{-15}).
Certified by interval arithmetic (src/audT3F1_blind.py, logs/audT3F1_blind.out):
I(1,10) in [0.53766, 0.54361]; 14.8413 > 6.9866. At v = 10: centre >= 0.04598 > 0.02155 >= tails.
Status of this sub-case from my side: rederived blind in full.

### 2.4 Not proved blind

- n >= 1 with v >= 10 (large weights present), and n >= 3 with 0 < v < 10. Plan I would follow:
  condition on the signing of L; centre = E_L p(-L); each tail = E_L Pr(Y > T - L); use L3 to charge
  every tail signing to a signing with |L'| small ("balanced"), and count multiplicities.
  Crux I expect: (i) the number of balanced signings and the charging map; (ii) L3's constant must
  beat ~2^n / #balanced; (iii) v small (v < x+1) where L4 is unavailable, so only L3-type bounds can be used.
- I did not find a blind proof of the balanced-signing count.

### 2.5 Blind falsifier (exact integer arithmetic; src/audT3F1_fals.py, src/audT3F1_hill.py)

All decisions are comparisons of integer squares with 2S; cross-checked against src/enum.py
(8*strict hits == 4*((2^m - centre) + t2 + t3 + t4)) on the mandatory vectors.

| run | result |
|---|---|
| mandatory (10,10,3,3,3) | n=3, v=0, centre 0/8, tails 0; strict hits 4/32 = 1/8 exactly. Equality 0 = 0. |
| mandatory (7,7,3,3,3,1) | n=3, v~0.2846, centre 0/16, tails 0; strict hits 8/64 = 1/8 exactly. Equality 0 = 0. |
| v = 10 exactly: (11,9,2^10), (17,11,2^10) (weights == h, counted small), (22,18,2^40) | admissible via v>=10 (v==10 detected exactly); slack 252/1024, 252/1024, 399617690334/2^40 |
| exhaustive gcd-1 non-increasing vectors: len 5 <=40, len 6 <=24, len 7 <=16, len 8 <=12, len 9 <=9 | 1,762,477 tested, 253,569 admissible (all via n>=3), 0 violations; 74,416 equalities, ALL with zero tails |
| random seeds 1,2 (6 styles, 40,000 vectors, len<=44) | 14,529 admissible (2,953 via v>=10), 0 violations; smallest slack with nonzero tails ~0.11 |
| boundary seed 7 (rational h: v==10 exactly 2,704 times, a weight == h 4,990 times) | 6,000 tested, 4,841 admissible, 0 violations |
| hill-climb seed 11 (minimise centre/tails with tails>0) | see section 6; best ratio found recorded there |

Hill-climb seed 11 result: 91,050 evaluations, 0 violations; smallest centre/tails ratio with nonzero
tails = 3, at (372,228,190,186,182,88,3): n=3, v~0.247, centre 12/32, tails 4/32 (need ratio >= 1).
Blind side-check (exact ints, exploration): #signings of n weights with |sum| <= max weight was >= C(n, n//2)
in every random/structured trial n <= 12 (no proof found blind).

Stage 1 closed and proof (lines 2128-2433) first opened at 2026-12-21T20:46Z (Stage 1 took ~13 min of the 45 allowed).
