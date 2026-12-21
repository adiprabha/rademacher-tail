# Escalations to Fable

None. (Format: date, step, the two failed Opus passes, reason.)

## Policy changes

- 2026-12-21 20:00Z — POLICY CHANGE by the user (typed instruction, Phase 5): from now on auditors and referees run on Fable; workers stay on Opus unless a step has failed two independent Opus passes. Applied: `.claude/agents/auditor.md` and `.claude/agents/referee.md` set to `model: fable`; CLAUDE.md "Models" rule rewritten. Auditors and the referee already running at that time (calls 18, 19, 21, 22, 23) stay on Opus as launched. This is a standing policy, not a per-step escalation; no step has yet failed two Opus passes, so the per-step escalation list above remains "None".
