# Audit T3-F2 — external round 3, Theorem 3 (v >= 10 or n >= 3 implies (9))

Auditor: T3-F2 (second, independent reviewer). Model: claude-fable-5-2.
Files of mine: memos/audit_T3_F2.md, src/audT3F2_*.py, logs/audT3F2_*.out.
Not read (per protocol): memos/audit_T3.md, memos/audit_T3_F1.md, src/audB3_*, src/audT3F1_*, logs/audB3_*, logs/audT3F1_*, HINTS.md.

STATUS OF THIS MEMO: IN PROGRESS (sections are filled as the work proceeds; anything not yet filled is NOT done).

## 1. Verdict

(pending — written last)

## 2. Stage 1 record (blind)

Stage 1 began 2026-12-21T20:33:36Z (`date -u`). Files opened in Stage 1: CLAUDE.md, TARGET.md,
memos/external_round3.md lines 568-614 and 2108-2127 only, src/enum.py, src/poly.py, src/runlog.py, claims/README.md.

### 2.1 Blind rederivation (written before opening the proof)

Units h = 1 (h > 0). S = small part (weights 0 < w_i <= 1, variance v), L = large part (n weights u_j > 1, all <= b),
V = v + U, U = sum u_j^2. From (10): t_2 = 1+2b = V + (d-1)^2/2 >= V, t_3 = t_2 + 2d, t_4 = 2V + d^2.
By symmetry of R, (9) <=> Pr(|S+L| <= 1) >= 2 sum_j Pr(S+L > t_j).

(a) Trivial region (PROVED by me): if v = 0 then max R = sum u_j < sum u_j^2 = V <= t_2, so all three tails are empty
and (9) is 0 <= centre. This is the mechanism behind both mandatory vectors being "equality": they are 0 = 0
(centre empty, tails empty), see 2.2. Any proof for n >= 3 must therefore bound the tails by something that
vanishes when no balanced signing puts S+L in [-1,1]; a bound of the form tail <= C * Pr(window) does that, a bound
with an additive Chernoff term does not.

(b) Shift of the tail threshold (PROVED): for a sign pattern tau of L, S + L_tau > t_2 forces
S > v + sum_j (u_j^2 - tau_j u_j) + (d-1)^2/2, and u_j^2 - u_j > 0, u_j^2 + u_j > 2.

(c) Differential inequality (PROVED by me, blind; this is what I expect (23) to be). Fix x, let
f(y) = clamp((y-x+1)/2, 0, 1) and G(t) = E[e^{tS} f(S)]. With Y_i = S - w_i e_i the exact identity
  E[e_i e^{tS} f(S)] = tanh(t w_i) G(t) + E[ e^{tY_i} (f(Y_i+w_i) - f(Y_i-w_i)) / (2 cosh(t w_i)) ]
holds for every real t (uses e^{tw}(1-tanh tw) = e^{-tw}(1+tanh tw) = 1/cosh tw). Hence
  G'(t) = (sum w_i tanh(t w_i)) G(t) + sum_i w_i E[ e^{tY_i} Delta_i / (2 cosh(t w_i)) ],  Delta_i = f(Y_i+w_i)-f(Y_i-w_i) in [0,w_i].
For t >= 0: w tanh(tw) <= t w^2, so the first term is <= t v G(t) (false for t < 0: there w tanh(tw) >= t w^2).
Delta_i = 0 unless x-1-w_i < Y_i < x+1+w_i ("zone"). If Y_i <= x+1: e^{tY_i}/cosh <= e^{t(x+1)} (t >= 0) and Delta_i <= w_i.
If x+1 < Y_i < x+1+w_i: Y_i - w_i > x >= x-1 (needs w_i <= 1) so Delta_i = (x+1+w_i-Y_i)/2 < w_i/2 while
e^{tY_i}/cosh(t w_i) <= e^{t(x+1)} e^{t w_i}/cosh(t w_i) <= 2 e^{t(x+1)}. So always
Delta_i e^{tY_i}/cosh(t w_i) <= w_i e^{t(x+1)} 1{zone}. On the zone at least one of S = Y_i +- w_i lies in [x-1,x+1]
(needs 2 w_i <= 2), so Pr(Y_i in zone) <= 2 p(x), p(x) := Pr(x-1 <= S <= x+1). Result:
  G'(t) <= t v G(t) + v e^{t(x+1)} p(x)      (t >= 0, all w_i <= 1).                         [my (23)]
Integrating: e^{-v eta^2/2} G(eta) <= G(0) + v p(x) I_eta(x), I_eta(x) = int_0^eta e^{s(x+1) - v s^2/2} ds, and
G(eta) >= e^{eta T} Pr(S >= T) for T >= x+1, G(0) = E f(S) (= 1/2 at x = 0; <= 1/2 for x >= 0).
The requirement "t >= 0" and "w_i <= 1 = half-width of the window" are both essential; my constant in front of
v e^{t(x+1)} p(x) is 1. If the document has a smaller constant it needs a finer case analysis and I will test it.

(d) What I could NOT prove blind (plan only): elimination of the additive G(0) term (needs either a lower bound on p(x)
from the same inequality via G(eta) >= prod cosh(eta w_i) - e^{eta(x+1)}, or the absorption
[e^{eta(x+1)-v eta^2/2} - 1] Pr(S >= x+1) <= p(x)(1 + v I_eta)), and the combinatorial comparison of tail sign patterns of L
with centre ("balanced") sign patterns for arbitrary unequal real large weights (e.g. (1.01,1.01,50), where no signing
has |L| small). Expected weak points to examine in Stage 2: (i) validity range of t; (ii) G(0); (iii) monotonicity in
x / D / v used to reduce to a finite table; (iv) balanced signing for odd n and unequal weights; (v) extension to all n;
(vi) v tiny but positive with n >= 3 (e.g. one small weight 1/2 and three large weights 1.01: tail threshold falls
INSIDE the window [x-1,x+1] with x ~ 1; centre 3/8 vs tails 1/8).

### 2.2 Falsifier (own code src/audT3F2_fals.py; exact integer decisions; see docstring for the reductions)

Mandatory vectors (logs/audT3F2_vectors.out): (10,10,3,3,3): N=454, h~1.3073, n=3, v=0, centre 0, tails 0, strict tail
4/32 = 1/8 exactly, (9) holds with equality 0=0. (7,7,3,3,3,1): N=252, h~1.8745, n=3, v~0.2846, centre 0, tails 0,
strict tail 8/64 = 1/8 exactly, equality 0=0. Both confirmed against src/enum.py. 2996 random vectors: my scalar
evaluator, my vectorised evaluator and src/enum.py agree (identity 2*strict = total - centre + tails).

Searches (all exact, no violation of Theorem 3, no violation of (9) even outside the hypothesis):
- exhaustive a <= 12, residual length 1..8: 646,555 vectors, 18,895 in hypothesis (all n >= 3, v < 10);
  1,027 equalities, all 0=0; largest tails/centre = 1/3 at (12,9,7,7,7,4).
- mix (ones/twos/threes + up to 2 extra weights in 2..8, b <= 60, d <= 40): 126,678,930 grid points; hypothesis classes
  n=0,v>=10: 421,503; n=1,v>=10: 889,645; n=2,v>=10: 745,060; n>=3,v<10: 39,918,248; n>=3,v>=10: 629,476;
  9,066 points with v = 10 EXACTLY (convention v >= 10 inclusive exercised); largest tails/centre:
  n=0: 0.0083, n=1: 0.0038, n=2: 0.0016, n>=3 & v<10: 1/3 (at (4,3,2,2,2,1,1)), n>=3 & v>=10: 0.0002.
Observation (NUMERICAL): at v ~ 10 the truth has a factor >= 100 of room; the only tight cases under the hypothesis are
0 = 0 with n >= 3, and the largest positive ratio seen is 1/3 (three large weights just above h, tiny small part).
So the falsifier cannot discriminate a correct proof from an incorrect one near v = 10; the line-by-line check is the audit.

- random quasi-real, seed 31, scale M=12 (h near 12; large weights M+1.. 6M; d in {0,1,2,6,12,24,36,60,108}):
  6,919,191 grid points; hypothesis classes n=0,v>=10: 75,568; n=1: 123,861; n=2: 111,377; n>=3,v<10: 3,087,181;
  n>=3,v>=10: 270,088; 15 points with v = 10 exactly; no violation; largest ratios 0.0082 / 0.0036 / 0.0018 / 1/3 / 0.0009.
  (This run started before a cosmetic edit of the script that added a "weight == h" counter; the src digest in
  logs/runs.jsonl for this run is that of the edited file. Decisions are unaffected.)

### 2.3 Stage 2 start

Proof (memos/external_round3.md lines 2128-2433) first opened at 2026-12-21T20:43Z (`date -u` output 20:42:28Z
immediately before the first Read of those lines). Stage 1 lasted about 9 minutes of wall clock (limit 45).
