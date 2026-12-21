# Claims registry

One JSON object per line in `claims/claims.jsonl`. Schema:

    {id, statement, assumptions, boundaries, status, author, reviewer, dependencies[], first_disputed_step, provenance, next_test, created, updated}

| field | meaning |
|---|---|
| id | stable short identifier, e.g. `C-0001` |
| statement | the precise claim, quantifiers and strict/inclusive comparators explicit |
| assumptions | every hypothesis the claim needs |
| boundaries | exact range covered (n, weight ranges, endpoints, atoms); what is NOT covered |
| status | one of CONJECTURAL / NUMERICAL / EXACT-FINITE / CONDITIONAL / PROPOSED / CHECKED / REFUTED |
| author | role that wrote it |
| reviewer | role that rederived it from the statement alone (null until then; required for CHECKED; must differ from author) |
| dependencies | list of claim ids it relies on |
| first_disputed_step | first step a reviewer could not rederive (null if none) |
| provenance | command + logs/runs.jsonl output hash, file path, or URL+page+theorem+date |
| next_test | the next falsification test |
| created, updated | ISO dates |
