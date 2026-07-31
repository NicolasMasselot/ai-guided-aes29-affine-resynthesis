# Dated prior-art screen

Screen performed: **31 July 2026**, after the 29-AND/161-XOR/depth-31 candidate
had passed automatic verification.

## Result of the screen

No public circuit matching or dominating the candidate at 29 AND was found.
The only located public 29-AND AES forward S-box construction is the 12 July
2026 release by umizame and GPT-5.6 Pro. Its concrete implementation has 29
AND, 195 XOR, 4 NOT, ordinary depth 35, and AND-depth 6.

The present circuit has 29 AND, 161 XOR, 4 NOT, ordinary depth 31, and
AND-depth 6. It therefore improves both affine gate count and ordinary depth
without changing the nonlinear graph.

## Sources and searches

The screen covered:

- the public 29-AND article and source repository;
- the NIST Circuit Complexity list and `usnistgov/Circuits` corpus;
- Yale's circuit-minimization collection and older AES multiplicative-
  complexity papers referenced by the public construction;
- exact and descriptive web searches for combinations of `AES S-box`,
  `29 AND`, `161 XOR`, `depth 31`, and affine resynthesis;
- GitHub code search for `AES29-XAG`, the normalized certificate masks, the
  published filename, and the candidate metrics;
- all public branches, tags, issues, and pull requests of the upstream source
  repository.

GitHub code search located `AES29-XAG` only in the upstream repository. The
upstream repository had one public branch at commit
`8f722b52bc5b0f30f51211457f2b0d03af1b35b8`, no tags, no issues, and no pull
requests. No 29-AND/161-XOR or 29-AND/depth-31 artifact was found.

Primary URLs:

- <https://umizame.github.io/S-box_29-AND/>
- <https://github.com/umizame/S-box_29-AND>
- <https://csrc.nist.gov/Projects/circuit-complexity/list-of-circuits>
- <https://github.com/usnistgov/Circuits>
- <https://www.cs.yale.edu/homes/peralta/CircuitStuff/CMT.html>

## Limitation

This search supports the claim that the released implementation was previously
unpublished in publicly accessible and indexed sources on the screening date.
It cannot prove the absence of an inaccessible, private, unindexed, or
independently obtained circuit. Any archival paper should repeat the search in
scholarly databases and invite corrections from specialists.

