# Large outputs kept out of git

Files over 8 MB are not committed. Each can be regenerated with the logged command (see logs/runs.jsonl) and verified against the hash below. They exist on the session container's disk only and are lost when it is reclaimed.

| file | bytes | lines (= equality cases) | sha256 | regenerate (about 60 s each) |
|---|---|---|---|---|
| logs/cons6_eq_S2.txt.gz | 15,931,196 | 867,138 | 6b8bc25580d6c5b0a3c04aa8acfe36bbffdb2062d79166f26ef7dc35aa7cd76f | `python3 -m src.runlog --range "S2 box" -- python3 -m src.cons6_search S2 60 12 150 25 40` |
| logs/cons6_eq_S3ccd.txt.gz | 18,333,679 | 1,013,947 | c3e72dd6af8b2318fb12f6ff3d8b5ff2b7ff238c1c014f0a7a40d7c72d644bdb | `python3 -m src.runlog --range "S3ccd box" -- python3 -m src.cons6_search S3ccd 60 12 150 25 40` |
| logs/cons6_eq_S2wide.txt.gz | about 65 MB | 3,407,734 (reported by the worker; file deleted by the worker after its check logs/cons6_check_D.out) | not recorded | `python3 -m src.runlog --range "S2 wide box" -- python3 -m src.cons6_search S2 100 40 150 25 40` |

Note: gzip output is byte-reproducible only if the generator writes with a fixed mtime; if the hash differs after regeneration, compare the decompressed content (line count and sorted lines).
| /tmp/claude-0/s/575874993120/scratchpad/r5CV/certA.txt (worker CV, n=0 cover, roots k=0..59) | 121,055,874 | 547,965 | 686d0eacaaf39dc8db3f6c74ddbd2e4cdb682ff213a2fdd3cd37709cd5e23e67 | `g++ -O2 -o $S/cover src/r5CV_cover.cpp; python3 -m src.runlog --range "..." -- $S/cover 0 60 $S/certA.txt 0 1` (~105 s) |
| /tmp/claude-0/s/575874993120/scratchpad/r5CV/certB.txt (worker CV, roots k=60..155) | 18,672,117 | 15,079 | f24f7c37a2bb0b17a3391978ae1b16163882c97d0fad06dd01da05f33d6db1a2 | `$S/cover 60 156 $S/certB.txt 1000000000 1` (~31 s) |
| /tmp/claude-0/s/575874993120/scratchpad/r6CV/e3A.txt (worker CV, round 6, n=0 cover at budget 1 − 3·10⁻⁶, first part) | 122,901,105 | 548591 | df943add9a232f8fe62c38386652d8acfb74a5f798e349f0ef211a23173edd91 | regenerate with src/r6CV_cover.cpp as recorded in memos/cover_n0.md, section "Round 6: tightened budget" (director's entry; command not re-run by the director) |
| /tmp/claude-0/s/575874993120/scratchpad/r6CV/e3B.txt (worker CV, round 6, second part) | 18,623,916 | 15079 | 79f4a6eae329a1b600ebca5baeed8d682baf0d2e9c445f97894c7c960d0ebe1b | same |
