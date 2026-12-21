# Audit F: all-real-vector prover (claim C-0001), auditor F, 2026-12-21

Order kept: Step 1 used only TARGET.md and CLAUDE.md. Step 2 (src/audit_allreal.py) was written and run before src/allreal.py was opened. Step 3 is the code review. No sources outside the repo were read.

## Rederivation from statement alone (Step 1)
Notation: a ∈ K = {a₁ ≥ … ≥ a_n ≥ 0}, a ≠ 0. S_j(x) = x₁+…+x_j. Abel summation: a·x = Σ_j (a_j − a_{j+1}) S_j(x), with a_{n+1} = 0, and every coefficient a_j − a_{j+1} ≥ 0.
- **F0 CONFIRMED.** The map w ↦ (sign(a_i)·w_{π(i)}) is a bijection of {±1}ⁿ (sign(0) := +1). It carries hits for a to hits for |a| sorted, and |a|₂ does not change. Zero padding from m to n multiplies the hit count by 2^{n−m} and keeps the fraction. So "n holds" implies that every m ≤ n holds.
- **F1 CONFIRMED.** If S_j(w′) ≥ S_j(w) for all j, Abel summation gives a·w′ − a·w ≥ 0. Because the comparison a·w > √2|a| is strict and monotone, hits form an up-set and non-hits a down-set.
- **F2 CONFIRMED.** Suppose every w_i with c_i > 0 were a hit. Then a·V = Σc_i a·w_i > √2·c·|a|, which uses c > 0 and a ≠ 0. But a·V = Σ(a_j−a_{j+1})S_j(V) ≤ Σ(a_j−a_{j+1})S_j(P) = a·P ≤ |a||P| ≤ √2·c·|a|. This is a contradiction. Only the nonnegativity of a_j − a_{j+1} is used, so P ∈ K is not needed. Inclusive variant: the same argument needs |P|² < 2c².
- **F3 CONFIRMED.** A node stands for A = {a ∈ K∖0 : all of H are hits, none of D are}. Each rule bounds #hits(a) for all a ∈ A, or shows A = ∅. (count) hits(a) ⊆ (not D) ∖ (F2-impossible). (infeasible) A certificate on a subset of H, or H ∩ D ≠ ∅, gives A = ∅. (clique) hits(a) ⊆ H ∪ U, and each pairwise-incompatible set holds at most one hit, so #hits ≤ #H + c. The two branches split A exactly into "w hit" and "w not hit". In the hit branch, up(w) ⊆ hits by F1. A partner u of w with a pair certificate is not a hit by F2, so down(u) are non-hits by F1. In the non-hit branch, down(w) are non-hits by F1. Each branch adds the undecided w to H or D, so the search terminates. Symmetry: if u′ ≤ u in prefix order and c_u ≥ 0, then S_j(c_u u′ + c_w w) ≤ S_j(c_u u + c_w w) ≤ S_j(P), so the same (P, c) still works. A consequence is that "u ∈ down(partner of w)" implies "u and w are never both hits", so the relation is semantically symmetric.
- **F4 CONFIRMED.** By Moreau, min{|P| : S(P) ≥ S(V)} = min{|P| : P ∈ V + K*} = |Π_K V|. Π_K V is the decreasing isotonic regression clipped at 0, built from block means with block length ≤ n. So L·P is an integer vector for L = lcm(1..n), and both tests become integer comparisons: L·S_j(V) ≤ S_j(LP), and |LP|² ≤ 2c²L². Soundness does not need the optimality. It needs only an explicit re-check of these two inequalities.

## Independent replay (Step 2): src/audit_allreal.py (sha256 fc90bd81…; src digest 034df513… in runs.jsonl)
- **Method.** Branch and bound written by me.
  - Tables: words are bitmasks with bit i = (w_i = +1), which is not the director's convention. up/down are built by direct prefix comparison. A word is impossible if a single-word F2 certificate exists. The pair-incompatibility table tries weights (1,1), (1,2), (2,1) and is then closed downward (sound by F3 symmetry).
  - Closing rules: H∩D; a pooled certificate on H; a pooled certificate on min(H); a weighted certificate on min(H), where Frank–Wolfe in floats only proposes weights and every certificate is re-checked in exact integers; count; greedy clique cover.
  - Branching: on the undecided word that maximises min(#up, #down).
- **Table self-test.** For 3000 random integer a ∈ K per n, n = 2..8 (seed 12345, logged), I enumerated the hits exactly. There were 0 violations of "impossible ⇒ never hit", "incompatible ⇒ never both hit" and the up-set property.
- **Logged run.** Command: `python3 -m src.runlog --range "n=1..10 …" -- python3 -m src.audit_allreal 1 … 10`. Wall time 311.9 s on 1 core; output sha256 27819184….
  - Target 1/8, strict: **CLOSED for every n = 1..10.** Node counts per n = 1..10 are 1, 1, 1, 1, 1, 7, 27, 197, 2463, 86683. n = 10 took 299 s CPU.
  - Control with bound 1/9: CLOSED for n = 1, 2 (correct) and **NOT CLOSED for n = 3..6**. The open leaf at n = 3 is H = {+++}, which is the (1,1,1) instance.
  - Control with inclusive hits: CLOSED for n = 1 and **NOT CLOSED for n = 2..6**. The open leaf at n = 2 is H = {++}, which is the (1,1) instance giving 1/4.
- **Result.** The target holds for every real vector of length ≤ 10, by a code path that does not depend on src/allreal.py.

## Code review (Step 3): src/allreal.py (working tree sha256 4da85816…; HEAD blob a54bb69)
- **Mask convention** (high bit first, 0 = +) and **dominance direction:** correct. In up[w], v dominates w. The precedence of `tab.down[w] & hits == 1 << w` is correct.
- **pooled_majorant / certificate_ok:** P = clip(PAV). certificate_ok recomputes it and re-verifies both inequalities in integers. scale//l is exact. It requires k > 0 and counts ≥ 0. The only closing path from joint_status is "infeasible", and that path always goes through certificate_ok, either in small_mixture_certificate or in the iteration. The "feasible" and "unknown" outcomes never close a node. **Sound.**
- **Impossible words, kills table, clique cover:**
  - single_possible excludes only words with a verified 1-word certificate.
  - kills[w] ⊇ down(u) for each verified pair (w,u). If w ≤ u, then w ∈ kills[w]; this is correctly caught as H ∩ ¬possible.
  - kills is built only from the branch word, not from all of up(best). This loses nothing: the weight list is symmetric and the certificates are monotone.
  - In the clique cover, each new member lies in kills of every earlier member, which is enough by F3 symmetry.
- **Branch updates and termination:** these match F3 exactly. Node order does not affect soundness.
- **Parallel driver:** it runs BFS to the frontier, then closes each frontier root with the same _step. I emulated it sequentially (no pool): totals match serial exactly at n = 8 (4 roots), n = 9 (10 roots) and n = 10 (22 roots). For example, at n = 10 both give 8043 nodes, 2981 count leaves, 1041 infeasible leaves and 0 open. A crash in a worker raises an error; it does not count as closed. The director's Tables also passed my exact random-a test at n = 7, 8, 9 (2000 a each, 0 violations), including "root clique bound ≥ true count". This run is logged; the script sha256 d9cc0fa0… was in a scratch path.
- **Findings (no soundness bug found):**
  1. **Provenance gap.** The n = 11 record (runs.jsonl line 3, 04:00:43Z) ran on a dirty tree at ff7ace3, before allreal.py was first committed (c7866b0, 04:03Z). The record has no src_sha256. The current working tree differs from HEAD: the greedy order in clique_cover_size changed and a `--frontier` CLI option was added (file mtime 05:42Z). No n = 11 run of the current file is logged. Both versions are sound by the review above, but the code that produced the n = 11 output is not hash-pinned.
  2. **The tests have no inclusive-hit control.** certificate_ok hard-codes `<=`, and there is no strict/inclusive switch. The 1/9 control only shows that the prover is not vacuous; it does not check that the open leaf is a genuine instance.
  3. **The parallel path is tested only under RUN_SLOW.** There is no fast serial-versus-split equivalence test; my emulation above fills this gap for n ≤ 10.
  4. In test_f5_majorant…, the brute-force check uses n = 6 with entries 0..4 only. It never exercises triple certificates or the iteration certificates. My random tests at n = 7..9 partly cover this.
- **Not done:** I did not rerun n = 11, by instruction (CPU reserved for other jobs).

## Verdict (for C-0001)
- **Method CHECKED.** F0–F4 were rederived independently, and the closing rules and branch updates in src/allreal.py match them.
- **Result independently replayed up to n = 10** (src/audit_allreal.py, exact integers, both negative controls behave as required).
- **The n = 11 result rests on the director's code, reviewed but not independently recomputed.** Its producing version is not hash-pinned (finding 1).
- **Next step:** rerun `python3 -m src.runlog --range "n=11" -- python3 -m src.allreal 11 11 --workers 4` on the committed file, so that the record carries src_sha256. Optionally run src.audit_allreal at n = 11 (estimated at about 1–2 h on 1 core).
