# RESTART — end of Phase 1 (2026-12-21)

**Strongest precise claim.** C-0001: the target holds for every real vector with n ≤ 11 (EXACT-FINITE, director's src/allreal.py; corroborated for n ≤ 8 by the geometry worker's independent method, C-0010). No proof for general n; no counterexample.

**Status of the target.** CONJECTURAL / open. Referee: it is exactly bullet 1 of Hollom–Portier arXiv:2306.07811v1 Conj 6.2 (p.23), stated open there; no source read proves or refutes it (C-0002). Nothing is CHECKED: no claim has had an independent reviewer.

**Partial results filed (claims/claims.jsonl, all unreviewed).**
- C-0003 one-step reduction: target ⇔ Pr(|R|>√2−a) + Pr(|R|>√2+a) ≤ 1/2 (a = largest coefficient, R = rest). Three workers derived it independently.
- C-0004 a₁² ≥ 8/9 ⇒ target. C-0005 (CONDITIONAL on Tomaszewski/Keller–Klein) Σ|a_i| ≤ √2 + 2a_max ⇒ target. C-0006 (CONDITIONAL on Tyurin's constant) a_max ≤ 0.0826 ⇒ target; self-contained a_max ≤ 0.00566.
- C-0009 no integer counterexample in the ranges listed there (≈42M lists + block families).

**Open hypotheses.** The gap is a_max ∈ (0.0826, 2√2/3). Missing implication, stated the same way by probability, duality and geometry: a *coupled* two-tail bound G1 + G2 ≤ 1/2 — no bound on one tail at a time can give it (duality's fake law at a = 3/5 reaches 17/128 under variance, 4th-moment and Tomaszewski constraints).

**Counterevidence / obstructions.** Zero slack on large sets: (a,a,1^m) for odd m ≤ 2a, (x,y,y) for x < 4y, an open set of n = 3 vectors, 609,906 primitive integer equality cases (C-0008). Geometry (unreviewed): no finite list of excluded configurations covers all n. Near-misses lose exactly one sign pattern (best 1023/1024 of 1/8). Edelman arXiv:2508.13226 would imply the target but is disputed by Pinelis 2509.02410 — do not cite as support.

**Caveats.** Not read (blocked, logs/blocked.md): journal version doi:10.1002/rsa.70024, Bentkus–Dzindzalieta, github rademacher-prod. "Barritz 2612.03467" is not an arXiv paper; the real object is Zenodo 10.5281/zenodo.23287043, AI-written, self-described as conditional. Blindness is self-reported (logs/hints_seen.md). The status vocabulary has no label for "proof written, not yet reviewed"; such claims are filed CONJECTURAL. Subagent calls this session: 6 of 12. No escalations.

**Next falsification test.** Referee's suggestion: exact integer neighbourhoods of vectors with a large atom at √2 and inclusive mass > 1/8, e.g. (2,1,1,1,1) (inclusive 5/32) extended by 3–6 small tail weights; and constructions' unscanned band, entries 13..24 at length 9..12.

**Resume.** New session, first message: "Read RESTART.md, PHASES.md and CLAUDE.md, then run Phase 2." First command: `python3 -m pytest tests -q`.
