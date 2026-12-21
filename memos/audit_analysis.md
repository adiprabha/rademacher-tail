# Audit D — analysis worker's claims A1–A3 (C-0006 and equal weights)

Auditor D, 2026-12-21. Order kept: TARGET.md and CLAUDE.md read, this section written, and only then were memos/analysis.md and src/ana_diffuse.py opened.
Code: src/audit_ana.py. Logged run: `python3 -m src.runlog --range "A1:Q(sqrt2) enclosure; A2: h in [0.06,0.16] step .005, c in [0.10,0.40] step .01; A3: n=1..3000" -- python3 -m src.audit_ana` (logs/runs.jsonl, 2026-12-21).

Notation: S = Σ a_i ε_i, Σ a_i² = 1, Q(x) = 1 − Φ(x), G ~ N(0,1).

## Rederivation from statement alone

**Rigorous enclosure of Q(√2).** Q(√2) = (1 − erf(1))/2 exactly, because Φ(x) = (1 + erf(x/√2))/2. erf(1) = (2/√π)·Σ_k (−1)^k/(k!(2k+1)). The terms decrease from k = 0 on, so by the alternating series test consecutive partial sums bracket the sum. π is enclosed by Machin's formula, 16·arctan(1/5) − 4·arctan(1/239); both arctan series alternate with decreasing terms, and the enclosure width is about 1e−85. All arithmetic uses `Fraction`. Result: Q(√2) ∈ [0.078649603525143, 0.078649603525143] (both ends agree to 15 digits), hence **slack := 1/8 − Q(√2) > 0.0463503964**.

**A1.** Take X_i = a_i ε_i, independent and centred, with σ_i² = a_i², β_i = E|X_i|³ = |a_i|³, σ = 1, and ε_n = Σ|a_i|³ ≤ a_max·Σ a_i² = a_max. Zero coefficients give X_i ≡ 0 and can be dropped. The event {S > √2} is exactly the complement of {S ≤ √2}, so
Pr(S > √2) = 1 − Pr(S ≤ √2) ≤ 1 − Φ(√2) + C·ε_n. Kolmogorov distance is defined through Pr(· ≤ x), so the strict event comes out with no endpoint issue.
For a sufficient condition we need Q(√2) + 0.5606·L ≤ 1/8, i.e. L ≤ slack/0.5606. The certified value is ≥ **0.0826799794**. With L = 413/5000 the bound is ≤ 0.124955163525 < 1/8 (margin 4.48e−5), so the target even holds strictly. 0.0827 cannot be certified (Q_lo + 0.5606·0.0827 > 1/8). So 413/5000 is the correct 4-digit threshold.

**A2 (own complete argument, no cited constant).** Fix h, c > 0 and set g(x) := Φ((x − √2 + c)/h).
(i) Smoothing, in the correct direction for an upper bound on a strict tail: for x > √2 we have g(x) ≥ Φ(c/h), and g ≥ 0 everywhere. So 1{x > √2} ≤ g(x)/Φ(c/h), and Pr(S > √2) ≤ E g(S)/Φ(c/h).
(ii) Gaussian value: with Z ~ N(0,1) independent, E g(G) = Pr(G + hZ > √2 − c) = Q((√2 − c)/√(1+h²)).
(iii) Lindeberg swap: replace a_iε_i by a_i g_i one coordinate at a time, with W independent of the swapped coordinate. By the 3rd-order Taylor expansion with 4th-order remainder, |g(W+X) − Σ_{k≤3} g^{(k)}(W)X^k/k!| ≤ ‖g⁗‖X⁴/24. The moments E X^k for k = 1, 2, 3 agree (0, a_i², 0). The fourth moments are a_i⁴ and 3a_i⁴. So each swap costs at most ‖g⁗‖(1+3)a_i⁴/24, and the total is ≤ ‖g⁗‖Σa_i⁴/6 ≤ ‖g⁗‖a_max²/6, using Σa_i⁴ ≤ a_max²Σa_i² = a_max².
(iv) ‖g⁗‖ = ‖φ'''‖/h⁴, where φ'''(y) = (3y − y³)φ(y). **Claim: ‖φ'''‖ ≤ 4/5.**
  - On |y| ≤ √3: |3y − y³| ≤ 2 (the maximum of 3y − y³ on [0, √3] is at y = 1), and φ ≤ 1/√(2π) < 2/5 since 2π > 6.25.
  - On |y| > √3, write t = y² ≥ 3. Then |φ'''| ≤ (2/5)·t^{3/2}e^{−t/2}. This is decreasing for t ≥ 3, and at t = 3 it is 3√3·e^{−1.5} < 1.16, so |φ'''| < 0.47.
  - Numerically the supremum is about 0.5506, so 4/5 is crude but proven.
(v) Combining (i)–(iv): Pr(S > √2) ≤ [Q((√2−c)/√(1+h²)) + (4/5)a_max²/(6h⁴)] / Φ(c/h).
At h = 23/200 and c = 3/20, with rational enclosures (√2, √(1+h²), erf series, π as above):
  - Q-term ≤ 0.104569594;
  - Φ(30/23) ≥ 0.903942492;
  - slack (1/8)Φ − Q ≥ 0.008423217.
  The target therefore holds whenever a_max² ≤ 1.1049e−5, i.e. **a_max ≤ 0.003324 (I vouch for a_max ≤ 33/10000)**.
This is weaker than the claimed 0.00566. Using the exact ‖φ'''‖ ≈ 0.5506 and keeping the 4th-order term explicit (6th-order remainder) are the obvious improvements, and they plausibly reach that range. I have not proved that they do.

**A3.** Exact count. For each n ≤ 3000, N(n) = Σ C(n,k) over the k with y = 2k − n > 0 and y² > 2n (integers only), and I compare 8·N(n) with 2ⁿ.
Result: **equality only at n = 3; no n ≤ 3000 violates.** The largest value other than 1/8 is 58/512 = 0.11328 at n = 11. Digest: sha256 of the lines "n:N(n)" for n = 1..3000 is 8d020ab21fea9405cd9a1dd5c97d9b3d5cfbe0281a9cac168b90054f2abbb668.

**Source read.** arXiv:0912.0726v1, I. Tyurin, "New estimates of the convergence rate in the Lyapunov theorem" (only version, submitted 3 Dec 2009). The PDF was fetched 2026-12-21 (sha256 24579581…e485).
  - Page 1, Introduction: centred independent X_j with variances σ_j² and finite absolute third moments β_j; ε_n = Σβ_j/σ³; inequality (1): sup_x |P(S_n ≤ x) − P(N ≤ x)| ≤ C·ε_n.
  - Page 6, **Theorem 7**: "The constant C in inequality (1) does not exceed 0.5606, and in the case of identically distributed summands C ⩽ 0.4785."
  - The hypotheses match A1 exactly; non-identical summands are covered by the 0.5606 constant. The proof of Theorem 7 (pp. 16–17, which uses numerical computation) is not audited.

## Review of memos/analysis.md and src/ana_diffuse.py (opened only after the section above was written)

The final logged run is in logs/runs.jsonl at 2026-12-21T05:27:54Z (output sha256 3f077998…8772, src_sha256 f1a2b7eb…, 12.8 s). Earlier runs logged the same day came from buggy versions of my script and are superseded: one was missing the A3 edge case, one had wrong Hermite coefficients.

**T1 / A1.** Their argument matches mine line by line: X_i = a_iε_i, σ = 1, ε_n = L3 ≤ a_1, the complement of {S ≤ √2}, and Theorem 7 of Tyurin (p. 6, constant 0.5606, non-iid). Their Φ̄(√2) enclosure agrees with mine to 12 digits. The direction and strictness are right. **Verdict A1: CONDITIONAL-CHECKED.** "L3 ≤ 413/5000 (hence a_max ≤ 413/5000) ⇒ Pr(S>√2) < 1/8" holds given Tyurin 2009 Thm 7. The only remaining condition is the cited theorem itself, whose numerically assisted proof on pp. 16–17 was not audited. I agree not to rely on the 0.5600 constant, because that source was not read.

**T2 / A2.** I checked each step.
1. Test function: f = Φ((x−c)/h) with c = √2 − kh. This is my g with c_mine = kh.
2. Smoothing: f(√2)·1{S>√2} ≤ f(S), which gives Pr ≤ E f(S)/Φ(k). The direction is correct for an upper bound on the strict tail.
3. Gaussian value: E f(G) = Φ̄(c/√(1+h²)). Correct.
4. Lindeberg swap with a 6th-order Taylor expansion: the moments of orders 1, 2, 3 and 5 agree. The 4th-order term is exactly −a⁴E f⁗(W)/12, because (1 − 3)/24 = −1/12. The remainder is ≤ ‖f⁽⁶⁾‖a⁶(1 + 15)/720 = ‖f⁽⁶⁾‖a⁶/45. All correct.
5. Derivatives: ‖f⁽ᵐ⁾‖ = h^{−m}·sup|He_{m−1}φ|, which is correct since φ^{(j)} = (−1)^j He_j φ.
6. Summation: Σa⁴ ≤ a_1² and Σa⁶ ≤ a_1⁴. Correct.

I recomputed every constant with independent code (src/audit_ana.py, `a2_theirs`/`M_upper`). M_upper brackets the critical points as roots of He₄ and He₆ in t = x², asserts that all deg-many real roots are found, and evaluates them with interval arithmetic. Results:
  - M4 ≤ 0.5505878395 and M6 ≤ 2.3071059296, matching their 0.55058784 and 2.30710593;
  - Φ̄(c/√(1+h²)) ≤ 0.105786623;
  - Φ(13/10) ≥ 0.903199515;
  - error ≤ 0.007106103;
  - total bound at a_max = 283/50000 is 0.124992014 ≤ 1/8, an exact Fraction comparison, identical to theirs;
  - at 284/50000 the bound is 0.1250479 > 1/8, so their threshold is the sharp grid value for this (h, k).
Their budget split (0.038475 smoothing, 0.007868 Lindeberg) is consistent.

Minor code remarks, which do not affect validity:
  - In `sup_He_phi_hi`, the expected root count `want` is computed but never asserted. My independent code asserts the count and gets the same suprema.
  - `expneg_iv` computes unused lower/upper locals.

**Verdict A2: CHECKED.** "a_max ≤ 283/50000 ⇒ Pr(S>√2) < 1/8" is unconditional. It is rederived independently: my own 4th-order version gives a_max ≤ 33/10000, and their 6th-order steps and constants were recomputed with independent rational enclosures. I vouch for 283/50000.

**D1 / A3.** Their count is the same set as mine, indexed by j = n − k. My independent count agrees: no violation for n ≤ 3000, equality only at n = 3, and max_{n≥4} P_n = 29/256 at n = 11. **Verdict A3: CHECKED as EXACT-FINITE for n ≤ 3000.** Their T3 extension to all n uses Shevtsova (arXiv:1111.6554, C0 = 0.4748). I did not audit it and do not vouch for it.

**Worst example (for the record).** Equal weights at n = 146 have a_max = 0.08276. This is just above 413/5000 and still satisfies the target. The certified T1 threshold has only 4.5e−5 of probability margin at L3 = 0.0826.

**Falsification test.** Any vector with Σ|a_i|³ ≤ 0.0826 and an exact count > 2ⁿ/8 would refute Tyurin's Theorem 7 rather than C-0006's logic. For T2, any vector with a_max ≤ 0.00566 and a strict tail > 1/8 would contradict a CHECKED proof, so none is expected.

**Next step.** The analysis worker's route to an uncited T1 is a characteristic-function proof (Esseen/Prawitz smoothing). It should be rederived from scratch by a separate auditor once it is written.

## Files and URLs opened (2026-12-21, in this order)
TARGET.md, CLAUDE.md (in context), HINTS_STATUS.md (status only; HINTS.md was not opened), src/runlog.py, https://arxiv.org/abs/0912.0726 and https://arxiv.org/pdf/0912.0726v1 (pp. 1, 6), memos/analysis.md, src/ana_diffuse.py. Created src/audit_ana.py and this memo.
