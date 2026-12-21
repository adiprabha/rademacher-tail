# Audit I: three-step results (U1-U4)

Files opened, in order (UTC 2026-12-21): 06:37 TARGET.md, CLAUDE.md, HINTS_STATUS.md (released: true; HINTS.md not opened).
Step 1 section below written 06:45 BEFORE opening memos/route_threestep.md, src/three_e3.py, src/three_pack.py.

## Step 1. Rederivation from statement alone

U1. Conditioning on (e1,e2,e3): 8 Pr(X>t) = sum over s=+-a+-b+-c of Pr(R3 > t-s). The eight thresholds are
h-c (s=a+b+c), h+c (a+b-c), h+2b-c, h+2b+c (a-b+-c), h+2a-c, h+2a+c (-a+b+-c), h+2a+2b-c, h+2a+2b+c.
R3 symmetric => Pr(R3 > h-c) = Pr(R3 < c-h). h >= 0 always (a+b <= sqrt2 sqrt(a^2+b^2) <= t), so c-h <= c+h and
1 - Pr(R3<c-h) - Pr(R3>c+h) = Pr(c-h <= R3 <= c+h): window CLOSED both sides, tails STRICT. Identity E3 holds with no
ordering and no sign assumption beyond a,b,c >= 0 (needed only for h>=0 via a+b<=...; actually |a|+|b| would do).
Thresholds may be negative (e.g. c > h+2b); identity unaffected. If a,b >= c: h+2b-c >= h+c and h+2a-c >= h+c, the other four
are larger, so all six T_s >= c+h. CONFIRMED (own derivation).

U2 (T1). WLOG a_i >= 0 sorted, L = sum a_i. X > sqrt2 iff the set N of minus signs has sum(N) < (L - sqrt2)/2 <= a2.
If a2 = 0 then X = +-a1 = +-1, probability 0. Otherwise any N containing index 1 or 2 has sum >= a2, so X > sqrt2 forces
e1 = e2 = +1. Hence Pr(X>sqrt2) <= (1/4) Pr(R2 > h0), R2 = sum_{i>=3} a_i e_i, h0 = sqrt2 - a1 - a2 >= 0, and
Pr(R2 > h0) <= Pr(R2 > 0) <= 1/2 by symmetry. So Pr <= 1/8. No Tomaszewski / Keller-Klein needed. CONFIRMED.
Region: a2 <= a1, so {L <= sqrt2 + 2a2} is contained in C-0005's {L <= sqrt2 + 2a1}; strictly (e.g. (a1 > a2) cases with
sqrt2+2a2 < L <= sqrt2+2a1). T1 is a smaller region, unconditional.
Automatic for n <= 5, not for n = 6:
 n<=4: L - 2a2 = a1 - a2 + a3 + a4 <= a1 + a4 <= sqrt2 sqrt(a1^2+a4^2) <= sqrt2.
 n=5: L - 2a2 <= a1 + a4 + a5 (a3 <= a2). With m=(a4+a5)/2: 4m^2 = (a4+a5)^2 <= 3a4^2 + a5^2 (difference 2a4(a4-a5) >= 0)
      <= a2^2+a3^2+a4^2+a5^2, so a1 + 2m <= sqrt2 sqrt(a1^2+4m^2) <= sqrt2. Equality at (2,1,1,1,1)/(2sqrt2).
 n=6: (5,3,3,3,3,3)/sqrt70: L - 2a2 = 14/sqrt70 = sqrt(2.8) > sqrt2. Not automatic.
So T1 reproves the target for all n <= 5 unconditionally (plus every longer vector meeting the hypothesis).

U3 (attempt before reading). Natural route: if for every interval J of length >= (L3 - T) + 2a4 inside the support hull
[-L3, L3] one has Pr(R3 in J) >= Pr(R3 > T) (a "top tail is sparsest" lemma), then disjoint J_s packed into
[c-h, c+h] intersect [-L3, L3] give the target. Danger points I flag in advance: (a) the single-interval lemma itself
needs an injection whose inverse is recoverable (prefix-flip stopping index); (b) disjoint images for different s require
the six maps to land in DISJOINT intervals, which is automatic only if each image is forced into its own J_s;
(c) the window can stick out above L3 (c+h > L3) or the packing must account for that; (d) closed/open atoms at
J_s endpoints shared by neighbours. Not proved by me in Step 1.

U4(i). Path from all-plus (R3 = L3 >= c+h) flipping one coordinate at a time to all-minus (R3 = -L3 <= -(c+h) <= c-h);
each step moves by 2a_i <= 2a4 <= 2h = length of the CLOSED window, so some point lies in [c-h, c+h]; that configuration
has probability 2^-(n-3) > 0. Degenerate R3 empty: L3 = 0 forces c = h = 0 and R3 = 0 in window. CONFIRMED.

## Step 2. Review of the worker's argument (opened 06:39: memos/route_threestep.md, src/three_e3.py, src/three_pack.py; then src/poly.py, src/enum.py, src/runlog.py, claims/claims.jsonl line C-0005)

U1 (route_threestep.md "Lemma 1"). Same derivation as mine (+++ term via symmetry, ++- term = c+h, six T_s). Endpoints match
(closed window, strict tails). Threshold ordering list checked line by line. Only remark: the memo states a,b,c >= 0; the
identity in fact holds for signed a,b,c too (h >= 0 still), confirmed numerically. CONFIRMED.
**Verdict U1: CHECKED** (rederived; exact identity on 2500 vectors, signed/unsorted/zeros/ties/empty R3, 0 violations,
brute force and src.poly agree on every hit count).

U2 (T1). Memo proof: L3 <= T_b <= every T_s => Sigma6 = 0 <= pi, then E3. Equivalent to my forced-pair proof
(a1+a2+a3+L3 <= sqrt2+2a2). Correct; no Keller-Klein. T1 region is contained in C-0005's and is strictly smaller
(4374 vs 3029 lists below); automatic exactly for n <= 5 (C-0005's auditor also gets 5 for the larger region, consistent).
**Verdict U2: CHECKED** (rederived; 0 violations among 3029 exhaustive members).

U3 (T2). Lemma used: first-passage reflection R0 (tau = first k with S_k >= l, flip all later signs; R3 -> 2S_tau - R3,
involution, l <= S_tau < l + m3 strict). Checked each step of the memo's T2 proof:
 (i) l_k > 0: alpha_k + L3 > (c-h) + T_b >= 2c >= 0 (uses s in A and T_b = min T_s, needs b >= c). OK.
 (ii) l_k <= T_k <=> alpha_k + lambda_k <= T_k; holds since alpha_k + lambda_k <= alpha_{N+1} - 2m3 <= c+h <= T_k. OK.
 (iii) image R-values in [2l_k - L3, 2l_k + 2m3 - T_k) = [alpha_k, alpha_{k+1}); upper end strict (both S_tau < l+m3 and
 R3 > T_k strict). OK. Width needs 2m3 (S_tau ranges over width m3, doubled): the theorem uses kappa = 2, the passing version.
 Disjointness: the images for different k are sets of sign vectors whose R3-values lie in pairwise disjoint intervals
 [alpha_k, alpha_{k+1}); so they are disjoint even though each k uses its own stopping time. Each map is injective
 (involution). Sum over k <= Pr(R3 in [c-h, alpha_{N+1})) <= pi. Atoms at shared endpoints: half-open, each atom counted once.
 Window sticking above L3 is harmless (only alpha_{N+1} <= c+h used). No integrality used; zero steps fine.
 Independent numerical test of the stronger PER-INTERVAL inequality #{R3>T_k} <= #{R3 in [alpha_k,alpha_{k+1})} (both
 orderings of A): 0 failures.
 DISPUTED (wording only, not the theorem): family sentence "T2 covers it iff (k+2)d <= 2sqrt2 - 3c" (route_threestep.md,
 "Explicit family" bullet) is false in the "only if" direction when h < 2d: T2 also covers the A-empty (T1) members.
 Correct statement: covered iff kd <= sqrt2 - c OR (k+2)d <= 2sqrt2 - 3c. Exact counterexample to the "iff": (9,9,9,7,7)
 (3c >= t holds; T1 and T2 true, (k+2)d <= 2t-3K false). 310 such (K,K,K,d^k), K <= 30, all T1-covered (asserted).
 Examples confirmed by exact count (poly): (7,7,7,1^11) slack 1-8Pr = 229/2048; (14,14,14,1^21) slack 82157/2097152;
 both satisfy T2's hypothesis and not T1/C-0005 (a=b so C-0005 = T1).
 **Verdict U3: CHECKED** for Theorem T2 as stated (every step verified by me); the family "iff" sentence needs the fix above.

U4. (i) Memo's Lemma C (chain v_j) = my path argument; memo additionally uses c >= m3, which is not needed. 0 failures on
3000 random cases. **Verdict U4(i): CHECKED.** (ii) (a,b,c,h) = (1,1,1,4/5): t = 14/5, t^2 = 196/25 = 2(3+Q3) => Q3 = 23/25;
law R3 in {0 (77/100), +-2 (23/200 each)}: E R3^2 = 92/100 = 23/25; W = [1/5, 9/5] contains no atom, pi = 0;
T_a = T_b = 9/5 < 2 gives Sigma6 = 23/100 exactly (other T_s >= 19/5). Numbers CONFIRMED. It rules out only certificates that
use symmetry + E R3^2 alone (the law is not a Rademacher sum with steps <= c); it refutes no vector.
**Verdict U4(ii): CHECKED (as an obstruction to variance-only certificates; not a law about Rademacher sums).**

## Exact cross-check (src/audit_three.py, independent code)
Command: `python3 -m src.runlog --range "<as logged>" -- python3 -m src.audit_three`; logs/runs.jsonl 2026-12-21T06:40:46Z,
src sha ff48c93f...d28d, output sha 5c03507e...9739, wall 3.9 s. Results:
- U1: 2500 vectors, 0 violations. Exhaustive nonincreasing lists, entries 1..7, length 1..9 (11439 lists): T1 3029,
  C-0005-hyp 4374, T2 3210, T2 not T1 216, T2 not T1 and not C-0005: 0 (no new coverage in this small box), violations 0.
- Adversarial boundary T2 members (adding one more unit tail step breaks the hypothesis), heads <= 15, n <= 40: 269 members,
  120 of them outside T1 and C-0005's hypothesis, 0 violations, 0 per-interval failures; worst slack
  4094231/67108864 ~ 0.0610 at (15,15,14,1^27).
Worst example: (15,15,14,1^27), slack 0.0610, T2-covered. Falsification test for T2: per-interval reflection inequality on
larger heads (K <= 40, mixed tails); any failure would locate an error in R0. Next step: fix the family "iff" wording and
promote T1, T2, E3, Lemma C to CHECKED in claims (director).
