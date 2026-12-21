# RESTART — Phase 5 in progress (2026-12-21, draft; final statuses in memos/report_phase5.md)

**Strongest precise claim (Theorem P++, C-0048, packet memos/packet_C-0048.md).** Unit vector, magnitudes a₁ ≥ a₂ ≥ …, h = √2−a₁−a₂. Pr(Σaᵢεᵢ > √2) ≤ 1/8 if any of: P1–P7 (Theorem P+, C-0037, CHECKED); P8 a₁ ≤ 24711/100000 (CONDITIONAL on Keller–Klein Prop 4.2, C-0042); P9 (K₁,K₂,1^k) with equality iff k odd and (K₁−K₂)²+2k ≤ 2(K₁+K₂) (C-0049, CHECKED); P10 (K₁,K₂,K₃,1^k) with equality iff s < dist(K₃,{−k,…,k}) (C-0052, PROPOSED, external, one audit, no disputed step); P11 residual a genuine sign sum unimodal on one centred lattice (C-0050, PROPOSED, external, one audit, no disputed step). Finite: all real vectors n ≤ 11 (C-0001).

**External round 3 (memos/external_round3.md), all PROPOSED until audited (Task 4d):** T4 a₁ ≤ 1/4 unconditional; T3 target if n ≥ 3 or v ≥ 10, where n = #{i ≥ 3: aᵢ > h}, v = Σ_{i≥3, aᵢ≤h} aᵢ²/h²; T2 real leaders a ≥ b ≥ A with residual (A^m,1^k).

**Uncovered (the explicit slice; valid only if T2–T4, P10, P11 survive audit).** A counterexample must satisfy ALL of:
1. a₁ > 1/4;
2. at most 2 residual weights exceed h (n ≤ 2);
3. small-residual squared mass Σ_{i≥3, aᵢ≤h} aᵢ² < 10h²;
4. positive central mass Pr(|R| ≤ h) > 0 (empty central interval forces the other three tails to vanish — external argument, unaudited);
5. residual R not unimodal on one common lattice;
6. residual not two-valued (A^m,1^k) with integer ratio, and not (c,1^k);
7. outside P1–P7: in particular a₁ < 2√2/3, a₃ > (5/32)h, Σaᵢ > √2+2a₂, and not (a₃ ≤ h/2 with √Q ≥ 3h); n ≥ 12.
Generic real vectors in this slice have incommensurable residual weights; nothing lattice-based applies to them.

**Open hypotheses.** PEEL(r) (CONJECTURAL, memos/mixture_peel.md): two-block certificate (log-concave domination for negative translates + moment LP) — the external document claims the second-moment certificate provably fails on (11,11;11,5,5,5,5) and (4,4;4,1⁹) (under audit).

**Counterevidence.** None. Exact scans: 12,343,870 vectors (K₁,K₂,c₁,c₂,1^k), 1,032,486 with three peeled weights, ~1.08e10 earlier lists: max = 1/8. Equality cases outside the known families: (7,7,3,3,3,1) (external, under audit).

**Next falsification test.** Exact scan inside the slice: integer vectors with n ≤ 2, v < 10, non-unimodal residual with ≥ 3 distinct values, a₁ > 1/4, n ≥ 12.

**Resume.** "Read RESTART.md, PHASES.md, CLAUDE.md, logs/decisions.md (Phase 5 section), then continue Phase 5 from the usage table." First command: `python3 -m pytest tests -q`.
