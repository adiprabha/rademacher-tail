# Escalations to Fable

None. (Format: date, step, the two failed Opus passes, reason.)

## Policy changes

- 2026-12-21 20:00Z — POLICY CHANGE by the user (typed instruction, Phase 5): from now on auditors and referees run on Fable; workers stay on Opus unless a step has failed two independent Opus passes. Applied: `.claude/agents/auditor.md` and `.claude/agents/referee.md` set to `model: fable`; CLAUDE.md "Models" rule rewritten. Auditors and the referee already running at that time (calls 18, 19, 21, 22, 23) stay on Opus as launched. This is a standing policy, not a per-step escalation; no step has yet failed two Opus passes, so the per-step escalation list above remains "None".
- 2026-12-21 23:18Z **Escalation of one worker step to the auditors' model (call 51).** Step: E3′ — for every unit vector with N ≥ 4, n ∈ {1,2} residual coefficients above h, v < 10 and nonempty central interval, the central mass strictly exceeds the three far tails (so the tail is < 1/8). Reason: two independent passes on the workers' model failed on it — call 47 (probability worker; reduced to the set G, memos/equality_E3.md) and call 50 (geometry worker; reduced to a cone statement, memos/equality_E3_pass2.md). Scope: this one step, one call; no other worker is moved off the workers' model. No policy change.
