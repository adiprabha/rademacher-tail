# Standing rules

- Evidence before claims. Never state that a computation ran, a source was read, or a lemma was checked unless the command, file hash, or URL+page is in the log. "Model agreement" is not evidence.
- Separate status labels, used everywhere: CONJECTURAL / NUMERICAL / EXACT-FINITE / CONDITIONAL / PROPOSED / CHECKED / REFUTED. PROPOSED = proof written in full by one worker, not yet rederived by an independent reviewer. A lemma is CHECKED only after a reviewer who did not write it has rederived it from the statement alone.
- Network: read-only fetches of arxiv.org, doi.org, journal pages, github.com, zenodo.org. Nothing else. Never post, email, open issues, or contact anyone. Never push to any remote other than this repo. Never incur charges.
- If a fetch is blocked, log it in logs/blocked.md and move on; do not try workarounds.
- Every run: log command, seed, ranges, environment, wall time, output hash to logs/runs.jsonl. Uncovered regions go in logs/uncovered.md.
- Budget: this session may use at most 12 subagent calls. Stop and write RESTART.md when 9 are used or when the phase's deliverables are done, whichever first. RESTART.md is one page: strongest precise claim, status, open hypotheses, counterevidence, next falsification test, exact command to resume.
- Models: auditors and referees run on Fable. All other subagents (workers: analysis, duality, probability, geometry, constructions) run on Opus; escalate a worker step to Fable only for a single clearly specified step that two independent Opus passes have failed on. Log each escalation and each policy change in logs/escalations.md with the reason. At startup print which model each subagent definition resolves to.
- Blindness: workers must not read HINTS.md until the director writes `released: true` to HINTS_STATUS.md. Record in logs/hints_seen.md who saw hints and when.
- Reply style: short, deliverable first. No recaps.

# Repo mechanics

- Target: TARGET.md. Phase plan: PHASES.md. Resume point: RESTART.md.
- Run fixtures from the repo root: `python3 -m pytest tests -q`.
- `src/enum.py` shadows the stdlib `enum` module. `src` is a package: import as `from src import enum as sign_enum`. Never run `python3 src/<file>.py` directly and never add `src/` to `sys.path`; use `python3 -m src.<module>`.
- Logged runs: `python3 -m src.runlog --range "<ranges>" -- <command...>` appends one record to logs/runs.jsonl.
- Exact rational/integer arithmetic only; keep endpoints exact (compare y² with 2Σw², never floats).
- Claims go in claims/claims.jsonl (schema in claims/README.md). Memos go in memos/<role>.md.
