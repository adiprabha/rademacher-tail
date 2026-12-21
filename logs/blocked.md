# Blocked fetches

| date (UTC) | who | URL | result | note |
|---|---|---|---|---|
| 2026-12-21 | director | https://github.com/LawrenceHollom/rademacher-prod | HTTP 403 via `curl` (reachability probe only) | not retried, no workaround; arxiv.org 200, doi.org 302, zenodo.org 200 in the same probe |
| 2026-12-21 | director | hexagonmath.org, aixiv.online | not attempted | outside the permitted host list in CLAUDE.md and the environment allowlist |
