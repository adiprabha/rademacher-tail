# RESTART — end of Phase 0 (2026-12-21)

**Strongest precise claim.** C-0001: for every n ≤ 11 and every real a with Σa_i² = 1, Pr(Σ a_i ε_i > √2) ≤ 1/8 (strict). Nothing is claimed for n ≥ 12.

**Status.** EXACT-FINITE, not CHECKED. Evidence: `RUN_SLOW=1 python3 -m pytest tests -q` → 39 passed on clean commit c7866b0 (logs/runs.jsonl, 2026-12-21T04:08:04Z, output sha256 b405ae12…); standalone n = 11 run closed 632,505 nodes with 0 open (2026-12-21T04:00:43Z, sha256 2c8828cb…). Method (src/allreal.py): reduce to sorted nonnegative a; hit sets are upsets of the prefix order; branch on words; close a branch by count, by a clique cover of pair-incompatible words, or by an exact integer prefix-majorant certificate. Written and tested by the director only; no independent rederivation yet.

**Fixtures (all pass).** 1: equal weights n = 2, 3, 8 → (0, 1/4), (1/8, 1/8), (9/256, 37/256). 2: (4,4,1⁷) → 1/8. 3: masks 28/48/64 → union of prefix upsets 33, each pair jointly possible (integer witnesses in tests). 4: strict fractions (5,5,2,1⁵) = 1/8, (5,3,3,1⁵) = 7/64, (5,2,1⁶) = 23/256; enum = poly. 5: n ≤ 11 as above. 6: harness found no disproof on steps 1..6, length ≤ 14 (38,759 lists); the largest (y_k/|w|)² was exactly 2 at (6,6), i.e. the inclusive endpoint, not a hit.

**Open hypotheses.** The target for n ≥ 12 (CONJECTURAL). Everything in HINTS.md (sealed, unverified).

**Counterevidence.** None found. Equality 1/8 is attained by (1,1,1), (4,4,1⁷), (5,5,2,1⁵), so any proof has zero slack there.

**Uncovered / caveats.** logs/uncovered.md. The prior baselines quoted in HINTS.md are not reproduced beyond n ≤ 11. github.com returned 403 to a curl probe (logs/blocked.md). Agent files were created mid-session and never spawned: `model: opus` resolution and the `omitClaudeMd` key are unverified. Subagent calls used this session: 0 of 12. No escalations. Hints seen by: director only.

**Next falsification test.** Phase 1 constructions agent: run `python3 -m src.search` beyond steps 1..6 / length 14 and on multiscale lists; auditor (Phase 2) rederives Facts 1–2 of src/allreal.py from the statements and writes an independent replay of n ≤ 11.

**Resume.** New session, first message: "Read RESTART.md, PHASES.md and CLAUDE.md, then run Phase 1." First commands:

    python3 -m pytest tests -q                 # fast fixtures, ~5 s
    RUN_SLOW=1 python3 -m pytest tests -q      # adds n = 10, 11, ~5 min on 4 cores
