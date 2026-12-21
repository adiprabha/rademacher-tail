Every derivation below needs verification. No priority claimed.

Reduction E. Change signs, sort magnitudes, pad with zeros. Write X = aε₁ + bε₂ + R with a ≥ b ≥ m, m = largest absolute residual coefficient (0 if R empty). Q = E R², t = √2, d = a−b, h = t−a−b, H(x) = Pr(|R| > x), p = Pr(|R| ≤ h). If Q = 0 use Cauchy–Schwarz; otherwise h > 0. Conditioning on two signs, the target is exactly
    (E)  p ≥ H(t−d) + H(t+d) + H(2t−h).
Q = th − (h²+d²)/2. The three cuts equal Q/h + (d−h)²/(2h), Q/h + (d+h)²/(2h), 2Q/h + d²/h. In free scale set t = Q/h + (h²+d²)/(2h), a,b = (t−h±d)/2; require d ≥ 0, b ≥ m, i.e. (d−h)² ≥ 2(h² + 2mh − Q). Total variance t²/2. For d ≥ h all cuts increase; for 0 ≤ d ≤ h they compete.

Sufficient conjecture S. For every finite residual R and every h > 0:
    (S)  p ≥ H(A) + H(B) + H(C),  A = max(h+2m, Q/h), B = max(h+2m, Q/h + h/2), C = max(h+4m, 2Q/h).
Each cutoff lower-bounds its exact one. A failure of S may be an infeasible d; reconstruct feasible d and recheck E before claiming a disproof.

Working lemmas to rederive or improve:
• Adjoin a fresh sign with coefficient (Q/h − h)/2; its sum with R has s.d. (Q/h + h)/2. Keller–Klein gives H(h) + H(Q/h) ≤ 1 — pays for the first tail only. Find slack for the other two.
• r = least attainable |R|, L = sum of absolute residual steps. Show Q ≥ rL. (Orient a minimizing signing; weights below r are negative there with total T; any positive weight w ≥ r+T, else flipping improves r; sum w(w−r).) If p = 0 then Q/h > L and S holds.
• For m ≤ h/2 and z = √Q/h ≥ 3: reflect paths ending in [u, u+h], u ≥ h, after first reaching u/2; overshoot ≤ h/2 gives an injection into [−h,h]. Cover [−2√Q, 2√Q], Chebyshev gives p ≥ 3/[4(4z+1)]; the three sub-Gaussian tail bounds sum to ≤ 4exp(−z²/2), smaller. Check and improve.
• In a minimal-support counterexample, h ≥ √(2Q) is impossible via the claim for the shorter residual plus comparison of the four cuts. Verify support and endpoints.

Other attacks: disjoint transport of three tagged remote events into the central family; if injection fails, fractional transport or Hall inequality on path structure. Bellman: keep a joint continuation law; adaptive coefficients enlarge the problem. LP: keep interval and step constraints with variance; outward rounding; exact dual certificates on whole regions. Fourier: common frequency across cuts; isolate endpoint atoms; drop any smoothing whose error exceeds slack near equality.
Geometric form: any set of > 2^n/8 vertices has convex hull meeting the closed ball of radius √2 (converse via closest point). Sorted coefficients: larger prefix sums dominate in dot product. A convex mixture of supposed hits is excluded by a prefix majorant of squared norm ≤ 2; pool adjacent blocks of increasing means, clip negative ending means to 0. Prove the prefix comparison; seek multiword exclusions and a coverage theorem.

Known traps: at n=8 the masks 28/48/64 triple mixture with weights 2,1,1 is excluded by prefix majorant (4,2,2,6/5,6/5,6/5,6/5,6/5)/4; pair compatibility alone fails; maximizing tails separately after exposing a₁ = 3/5 fails. Two and seven equal normalized residual steps give separate probabilities 1/4 and 1/128 at (5√2−3)/4 and (5√2+3)/4, averaging > 1/8. Gaussian even-moment bounds alone admit a spurious symmetric law: magnitude 2 w.p. δ = 10⁻²⁰⁰, else magnitude √((0.01−4δ)/(1−δ)), with a = b = √(0.99/2); check it violates the desired inequality for general residual laws.

Prior baselines (unverified here): two programs passed all real vectors through n=11; 10,518,299 sorted positive lists with steps 1–8, length ≤ 24; S passed 5,852,924 residual lists over 258,991,590 threshold cells. No finite table proves the target.

Computation plans for later phases: (3) test S by parity of integer absolute outcomes on cells [l,r), lower-bound increasing terms at l, decreasing at r, minimize Q/h + h/2 at clamped √(2Q), integer floors for strict tails; (4) all-real word branching: remove impossible words, dominated words on absence, incompatible pairs/triples on presence, positive integer mixtures of total weight ≤ 10 (pairs) / ≤ 8 (triples); node closes at ≤ 2^n/8 possible words; any open branch is inconclusive.
