# Blocked fetches

| date (UTC) | who | URL | result | note |
|---|---|---|---|---|
| 2026-12-21 | director | https://github.com/LawrenceHollom/rademacher-prod | HTTP 403 via `curl` (reachability probe only) | not retried, no workaround; arxiv.org 200, doi.org 302, zenodo.org 200 in the same probe |
| 2026-12-21 | director | hexagonmath.org, aixiv.online | not attempted | outside the permitted host list in CLAUDE.md and the environment allowlist |
| 2026-12-21 | referee | https://doi.org/10.1002/rsa.70024 -> onlinelibrary.wiley.com | HTTP 403 (Cloudflare challenge page) | journal Conj 6.1 p.21 not read; no workaround |
| 2026-12-21 | referee | https://doi.org/10.3150/14-BEJ603 -> projecteuclid.org | proxy connect_rejected 403 (host not allowed) | Bentkus–Dzindzalieta not read via DOI; no mirror tried |
| 2026-12-21 | referee | https://github.com/LawrenceHollom/rademacher-prod | HTTP 403 (repo access not enabled for session) | not retried |
| 2026-12-21 | analysis | https://link.springer.com/10.1134/S1064562410060062 (doi redirect for Shevtsova 2010 Doklady) | ENOTFOUND (host not in session allowlist) | not retried; BE non-iid constant marked CONDITIONAL unless found on arxiv |
| 2026-12-21 | referee | https://zenodo.org/api/records?q=Rademacher+tail+1/8 | HTTP 500 (search API error) | other Zenodo queries returned 200; not retried |
| 2026-12-21 05:21Z | director (retry, Phase 2 prep) | https://doi.org/10.1002/rsa.70024 -> onlinelibrary.wiley.com | HTTP 403 again | still blocked; not retried further |
| 2026-12-21 05:21Z | director (retry, Phase 2 prep) | https://doi.org/10.3150/14-BEJ603 -> projecteuclid.org | proxy connect_rejected 403 (host not allowed) | still blocked |
| 2026-12-21 05:21Z | director (retry, Phase 2 prep) | https://github.com/LawrenceHollom/rademacher-prod | HTTP 403 again | still blocked |
| 2026-12-21 17:32Z | referee (Phase 5 T0 retry) | https://doi.org/10.1002/rsa.70024 -> onlinelibrary.wiley.com | HTTP 403 (Cloudflare "Just a moment") | journal Conj 6.1 p.21 still not opened by us; one retry only |
| 2026-12-21 17:32Z | referee (Phase 5 T0 retry) | https://github.com/LawrenceHollom/rademacher-prod | HTTP 403 (repo access not enabled for session) | one retry only; README content rests on external review |
| 2026-12-21 17:40Z | referee (Phase 5 T0) | https://www.sciencedirect.com/science/article/pii/S0001870822003759 (K2, Adv. Math. 407) | proxy connect_rejected 403 (host not allowed) | K2 constant C<=0.5583 not verified in K2 itself; no workaround |
| 2026-12-21 17:47Z | duality (Phase 5 T2) | https://doi.org/10.4064/sm-70-3-231-283 (Haagerup 1981, Studia Math. 70) -> www.impan.pl | host does not resolve (not allowed) | ENT row stays CONDITIONAL on an unread source; not retried |
| 2026-12-21 17:53Z | auditor S (Phase 5 T2 review) | https://doi.org/10.4064/sm-70-3-231-283 -> http://www.impan.pl/get/doi/10.4064/sm-70-3-231-283 | ENOTFOUND (host not allowed) | ENT stays CONDITIONAL on Haagerup 1981; not retried |
