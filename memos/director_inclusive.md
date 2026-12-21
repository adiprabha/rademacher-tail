# Director's remark: no boundary patterns at equality; an inclusive form (2026-12-21)

Status: PROPOSED (written by the director; to be rederived by a reviewer from the statements O1, O2 in memos/packet_round6.md, Part 2). Uses the theorem C-FINAL as a known result.

Let a be a unit vector in R^N. S(a) = {ε : a·ε > √2} (strict tail set), B(a) = {ε : a·ε = √2} (boundary set). For ε ∈ B(a) and a direction w, the function g(δ) = (a + δw)·ε − √2‖a + δw‖ has g(0) = 0 and g′(0) = w·ε − √2(a·w) = w·(ε − √2a). For ε ∈ S(a), (a + δw)·ε − √2‖a + δw‖ > 0 for all small |δ| by continuity.

**O1.** Suppose N ≥ 3 and |S(a)| = 2^(N−3). If some ε ∈ B(a), take w = ε: g′(0) = N − √2·√2 = N − 2 > 0, so for small δ > 0 the vector a + δε has ε and all of S(a) in its strict tail set: more than 2^(N−3) patterns, contradicting C-FINAL. So B(a) = ∅. Then every sign vector has a·ε ≠ √2, so S is constant near a: equality vectors form an open set with locally constant tail set. A central pattern has |R| ≤ h, and |R| = h would put (+,+,ρ) or (+,+,−ρ) on the boundary; so |R| < h.

**O2.** Let B′ ⊆ B(a) with √2a ∉ conv B′. conv B′ is compact and convex, so there are w and c with w·ε > c > w·(√2a) for all ε ∈ B′; hence g′(0) > 0 for every ε ∈ B′. For small δ > 0 the strict tail set of a + δw contains S(a) ∪ B′, and C-FINAL gives (|S(a)| + |B′|)/2^N ≤ 1/8. With B′ = B(a): the inclusive tail is ≤ 1/8 unless √2a ∈ conv B(a).

Remarks. (i) If √2a = m ∈ conv B(a), then ‖m‖² = 2 and m·ε = 2 for every ε in the support. Examples: (1,1)/√2; eight equal weights (m = (1/2)·1, inclusive tail 37/256); (2,1,1,1,1)/√8 (m = (1,½,½,½,½), inclusive tail 5/32). (ii) Not claimed: that the inclusive tail exceeds 1/8 for every vector in the exceptional set. (iii) Use for the equality conjecture: a counterexample (tail = 1/8 with c₀ > 0) would persist on an open set, so one may assume the vector generic (no nontrivial coincidences among finitely many prescribed linear forms and thresholds).
