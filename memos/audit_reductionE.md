# Audit A: Reduction E (Phase 2)

Auditor A (Opus). Files opened before this section was written: TARGET.md, CLAUDE.md, HINTS_STATUS.md (only to check the released flag) (2026-12-21 05:23 UTC). Nobody else's argument was read before this section was written.

## Rederivation from statement alone

Notation as in the STATEMENT. R is symmetric with finitely many atoms; Q = E R^2; N^2 = a^2 + b^2 + Q; t = sqrt2 N; H(x) = Pr(|R|>x); s = a+b; d = a-b; h = t-s.

**Fact 0 (symmetry).** For x >= 0, Pr(R > x) = H(x)/2, because Pr(R<-x) = Pr(R>x). This holds at x = 0 as well.

**Sign of the cuts.** t^2 = 2a^2+2b^2+2Q = s^2 + d^2 + 2Q >= s^2, so h >= 0. Equality holds iff d = 0 and Q = 0. Next, t-d = h+2b >= 0, t+d >= 0, and 2t-h = t+s = h+2a+2b >= 0. All four arguments are therefore >= 0, so Fact 0 applies to each of them.

**E0.** If Q = 0 then R = 0 a.s. and X = a e1 + b e2 <= a+b <= sqrt(2(a^2+b^2)) = t by Cauchy–Schwarz. So Pr(X>t) = 0. If Q > 0 then t^2 > s^2, so h > 0. CONFIRMED.

**E1.** Condition on (e1,e2). The four values of ae1+be2 are s, d, -d, -s, and each has probability 1/4. So Pr(X>t) = (1/4)[Pr(R>t-s)+Pr(R>t-d)+Pr(R>t+d)+Pr(R>t+s)]. By Fact 0 this equals (1/8)[H(h)+H(t-d)+H(t+d)+H(2t-h)]. Hence Pr(X>t) <= 1/8 iff the sum is <= 1, iff 1-H(h) = Pr(|R|<=h) = p >= H(t-d)+H(t+d)+H(2t-h). On endpoints: X>t is strict and H is strict, so p must be inclusive (p = 1 - strict H(h)). This is exactly (E). The equivalence holds for every configuration, including h = 0. CONFIRMED.

**E2.** t^2 = (t-h)^2 + d^2 + 2Q expands to 0 = -2th + h^2 + d^2 + 2Q, i.e. Q = th - (h^2+d^2)/2. CONFIRMED.

**E3.** Put t = Q/h + (h^2+d^2)/(2h) (valid since h>0). Then t-d = Q/h + (d-h)^2/(2h) and t+d = Q/h + (d+h)^2/(2h). Also 2t-h = 2Q/h + (h^2+d^2)/h - h = 2Q/h + d^2/h. CONFIRMED.

**E4.** Given R (Q>0, max step m), h>0 and d, define t, a, b as stated. Then a+b = t-h and a-b = d. Also (t-h)^2 + d^2 + 2Q = t^2 - (2th - h^2 - d^2 - 2Q) = t^2 by the definition of t, so 2(a^2+b^2+Q) = t^2, and t > 0, so t = sqrt2 * norm. Now a >= b iff d >= 0. Next, b >= m iff t-h-d >= 2m. Multiply by 2h > 0: 2Q + h^2 + d^2 - 2h^2 - 2hd >= 4mh, i.e. (d-h)^2 >= 2(h^2 + 2mh - Q). And b >= m >= 0 gives a >= 0. Conversely, every configuration with Q>0 arises this way, with h = t-a-b > 0 and d = a-b. CONFIRMED. Side remark: for every h>0 some feasible d exists (take d large), so S quantifies over no vacuous pairs (R,h).

**E5.** Fix R and h. Then d/dd(t-d) = (d-h)/h, d/dd(t+d) = (d+h)/h > 0 and d/dd(2t-h) = 2d/h >= 0. So for d >= h all three cuts are nondecreasing; at d = h the first has derivative 0 and from there on it is strictly increasing. For 0 <= d < h the first cut decreases and the other two increase (the third is flat at d=0). Since H is nonincreasing, the right side of (E) is nonincreasing in d for d >= h. CONFIRMED.

**E6.** Let a be the largest coefficient and R1 = b e2 + R. Then Pr(X>t) = (1/2)[Pr(R1>t-a) + Pr(R1>t+a)], with t-a >= (sqrt2-1)a >= 0. This equals (1/4)[Pr(|R1|>t-a)+Pr(|R1|>t+a)], so target iff the bracket is <= 1/2 (C-0003). Condition on e2 and use the symmetry of R: Pr(|R1|>x) = Pr(|R+b|>x) = Pr(R>x-b) + Pr(R>x+b). At x = t-a this gives Pr(R>h) + Pr(R>t-d). At x = t+a it gives Pr(R>t+d) + Pr(R>2t-h). All arguments are >= 0, so the bracket equals (1/2)[H(h)+H(t-d)+H(t+d)+H(2t-h)]. Then bracket <= 1/2 iff (E). Same statement. CONFIRMED.

**E7.** We need A <= t-d, B <= t+d and C <= 2t-h for every feasible d (d >= 0, b >= m).
- t-d = Q/h + (d-h)^2/(2h) >= Q/h. Also t-d = h + 2b >= h + 2m. So A <= t-d.
- t+d = Q/h + (d+h)^2/(2h) >= Q/h + h/2 because d >= 0. Also t+d >= t-d >= h+2m. So B <= t+d.
- 2t-h = 2Q/h + d^2/h >= 2Q/h. Also 2t-h = h + 2a + 2b >= h + 4m. So C <= 2t-h.
H is nonincreasing, so H(A)+H(B)+H(C) >= the right side of (E). Hence S(R,h) implies (E) for every feasible d, and together with E0 S implies the target. No cut fails. Tightness: A = Q/h is attained at d = h; h+2m at b = m; Q/h + h/2 at d = 0; 2Q/h at d = 0; h+4m at a = b = m. These minimizers are generally not simultaneous, so S is strictly stronger than "E for all feasible d" (lossy but valid). CONFIRMED.

## Exact cross-check
`src/audit_E.py` (sha256 4a9ce319...) does exact arithmetic in Q(sqrt(T2)) (sign of alpha+beta*t by squaring). It covers 471 vectors: all sorted nonneg integer vectors with n=1..6 and entries 0..4, plus 10 extras (e.g. (3,3,1^4), (10,1^8), (2^5,1^3), (3^7)). Each vector is padded with two zeros, which covers ties a=b, b=m, zeros, Q=0 (81 cases) and Q>0 (390 cases). The script asserts the following:
- the E1 identity 8 Pr(X>t) = H(h)+H(t-d)+H(t+d)+H(2t-h), checked against the strict count from src.poly;
- 8 Pr(X>t) = 1 - p + rhs, so target <=> E;
- the one-step bracket identity (E6);
- E2, E3 as exact identities;
- feasibility <=> b >= m (E4);
- every cutoff of A, B, C <= its cut;
- S => E.
All assertions pass. S held on all 390 Q>0 instances. Runs are logged in logs/runs.jsonl at 2026-12-21T05:24:59Z and 05:25:15Z. The final run has src_sha256 1ce1a8c8... and checks the strengthened I2 identity; its full output sha256 is in the log.
Falsification test of the checker: I replaced p by the strict Pr(|R|<h) and the I2 identity assertion fired on (4,1,1). There t=6, h=1 and |R|=1=h, an exact endpoint tie. So the endpoint convention is genuinely exercised.

## Comparison with others' arguments (opened after the above, 05:25 UTC)
Opened after writing: HINTS.md (lines 3-9: statement of E and S only, no proof), memos/probability.md, claims C-0003..C-0005 (grep), and a grep of memos/duality.md and memos/geometry.md (no Reduction E material).
- HINTS.md states E/E2-E5/S in normalized scale (t = sqrt2). The free-scale version is equivalent: every cut, h, d, m and Q/h is homogeneous of degree 1 and Q of degree 2. No discrepancy.
- C-0003 proof (probability.md (1)) matches my E6 derivation. Its assumption "sqrt2 - a > 0" equals my t - a >= (sqrt2-1)a >= 0.
- HINTS line 9 says "A failure of S may be an infeasible d". By E7 the cutoffs are each attained by some feasible d (A=Q/h at d=h, h+2m at b=m, Q/h+h/2 and 2Q/h at d=0, h+4m at a=b=m), but not simultaneously. So a failure of S is never infeasible for each single cut; it is a failure of the joint relaxation. Phase 2 must still reconstruct d and test E directly.

## Verdicts (director may set status)
- E0: CONFIRMED, rederived. CHECKED.
- E1: CONFIRMED, rederived, endpoints verified (p inclusive, H strict, all cut arguments >= 0, including h = 0). CHECKED.
- E2, E3: CONFIRMED, rederived, plus exact identities on 390 instances. CHECKED.
- E4: CONFIRMED, iff exactly as stated (d >= 0 <=> a >= b; (d-h)^2 >= 2(h^2+2mh-Q) <=> b >= m). For every h > 0 some feasible d exists. CHECKED.
- E5: CONFIRMED. Precise form: for fixed (R,h), d/dd of the cuts is (d-h)/h, (d+h)/h, 2d/h. CHECKED.
- E6: CONFIRMED; (E) and C-0003 coincide after conditioning on e2. C-0003 may be promoted to CHECKED on this rederivation.
- E7: CONFIRMED, no failing cut. t+d >= Q/h + h/2 holds because d >= 0, and 2t-h = h+2a+2b >= h+4m. S => target (with E0). CHECKED. Caveat: S is a strictly stronger (lossy) condition than "E for all feasible d", so S failing does not refute anything.

