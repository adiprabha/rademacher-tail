# Statement-only packet — claim C-0024 ("Theorem P"), frozen 2026-12-21

This page is self-contained. It states a partial result on an open problem; it does not claim the full conjecture. No proof is included on purpose: the reader is asked to prove or refute it from this statement alone.

## Setting

Let n ≥ 1, let a = (a₁, …, a_n) be real with Σ a_i² = 1, and let ε₁, …, ε_n be independent, each +1 or −1 with probability 1/2. Put X = Σ a_i ε_i.

**Open conjecture (not claimed here).** Pr(X > √2) ≤ 1/8 for every such a. The inequality inside the probability is strict. (Three equal coefficients give exactly 1/8; with "≥ √2" the statement is false, since two equal coefficients give 1/4.)

## Notation

Reorder so that |a₁| ≥ |a₂| ≥ |a₃| ≥ … (put a_i = 0 for i > n). Define

- h = √2 − |a₁| − |a₂|,
- Q = 1 − a₁² − a₂² = Σ_{i≥3} a_i²,
- m = |a₃|.

## Theorem P (claimed)

Pr(X > √2) ≤ 1/8 holds whenever at least one of the following holds.

- **(P1)** |a₁| ≥ 2√2/3.
- **(P2)** Q ≤ min( h², (h + 2|a₂|)²/2, (h + 2|a₁|)²/3, (h + 2|a₁| + 2|a₂|)²/4 ).
- **(P3)** Q > 0, m ≤ h/2 and √Q ≥ 3h.

## What a replay should check

1. Each of (P1), (P2), (P3) separately, for all n, real coefficients, zeros and ties included, with every strict/inclusive endpoint.
2. That the three regions are non-empty and what they contain. For instance (P3) is claimed to contain the unit-normalised vectors proportional to (200, 200, 8, …, 8) with 300 eights.
3. An exact numerical spot check on integer vectors: for integer weights w, "hit" means y = Σ w_i ε_i > 0 and y² > 2 Σ w_i²; the claim is #hits ≤ 2^n/8 for every integer vector whose normalisation satisfies (P1), (P2) or (P3).

## Hints the reader may or may not want

A natural route conditions on ε₁ (for P1) or on ε₁, ε₂ (for P2, P3) and studies the law of the remaining sum R = Σ_{i≥3} a_i ε_i, which is symmetric with variance Q and steps at most m.
