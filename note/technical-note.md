# AI-Guided Joint Affine Resynthesis of a 29-AND AES S-box

Nicolas Masselot  
31 July 2026 - Version 1.0

## Abstract

We give a straight-line implementation of the forward AES S-box with 29 AND,
161 XOR, and 4 NOT gates, ordinary depth 31, and AND-depth 6. The previously
released 29-AND construction has a concrete implementation with 195 XOR, 4
NOT, ordinary depth 35, and AND-depth 6. Our implementation preserves its exact
normalized nonlinear graph and jointly resynthesizes the final eight affine
outputs. A seeded common-subexpression search followed by depth-aware tree
balancing removes 34 XOR gates and four ordinary depth levels. Exhaustive
evaluation covers all 256 inputs; an independent algebraic AES definition and
formal XAG normalization provide separate checks. The successful proposal was
found in an AI-guided campaign lasting 672 seconds with no paid compute spend.

## 1. Problem and previous construction

NIST measures multiplicative complexity in one-bit circuits over AND, XOR, and
NOT. The public construction of 12 July 2026 proves an upper bound of 29 AND
gates for the forward AES S-box and releases a 228-instruction implementation:
29 AND, 195 XOR, and 4 NOT. Its ordinary depth is 35 and AND-depth is 6.

The normalized XAG certificate represents each affine value as a mask over the
constant, eight inputs, and preceding AND results. It fixes 29 ordered pairs of
factor masks and eight output masks. Any resynthesis that realizes the same
masks preserves the complete Boolean function and nonlinear schedule.

## 2. Joint-output affine resynthesis

The successful search freezes the released implementation through its 29th
AND. It decodes the eight homogeneous output masks into sets of available
signals. At each search step it counts every unordered signal pair appearing
together in two or more current output expressions. A selected pair is
materialized once as an XOR and substituted into every expression containing
both terms. Seeded tie-breaking explores different extraction orders. The
search stops when no shared pair gives an immediate gate saving.

The remaining expressions are emitted as balanced binary XOR trees, using the
known depth of every input signal as the leaf weight. Affine constants become
four explicit NOT gates. The winning seed is 29000570.

## 3. Circuit and metrics

The resulting circuit contains 194 total instructions: 29 AND, 161 XOR, and 4
NOT. Its ordinary depth is 31 and AND-depth is 6. Relative to the public
29-AND implementation it saves 34 XOR gates and four ordinary depth levels,
with identical AND and NOT counts. It therefore strictly dominates that
implementation under the stated gate model.

Candidate SHA-256:
229181ee31a6d16b660d18ebbaf700837d6932153cdd52e99abe7c753a87e3c4

## 4. Reproduction and verification

The release provides a one-command standard-library verifier:

    python3 verify_all.py

It checks strict acyclicity and dependencies, exact counts and depths, the
candidate digest, all 256 AES input/output pairs against a finite-field
inversion plus the FIPS affine map, and exact equality of the normalized 29
AND-factor pairs and eight output masks with the published certificate.

The search can be reproduced after fetching the pinned upstream commit:

    python3 scripts/fetch_upstream.py
    python3 scripts/output_cse_search.py --trials 1 --seed 29000570 \
      --balanced --out circuits/reproduced.slp
    python3 verify_all.py circuits/reproduced.slp

## 5. Prior-art limitations

A targeted search performed after discovery covered the NIST collection, the
public 29-AND source and all of its public GitHub state, exact and descriptive
web searches, GitHub code search, and older AES multiplicative-complexity
references. It located no 29-AND implementation matching or dominating
161 XOR and depth 31. This supports, but cannot prove, absence from private,
unindexed, or inaccessible artifacts. A publication-grade review should repeat
the search in scholarly databases and invite corrections.

## 6. AI and human contributions

Nicolas Masselot specified the objective, frontier criteria, budget,
anti-failure rules, and publication decision. OpenAI Codex using GPT-5.6 built
and ran the search and verification workflow. AI agents proposed and executed
the successful joint-output CSE and balancing operator. Correctness and metrics
are determined by deterministic programs rather than model judgment. The
campaign elapsed time was 672 seconds and paid compute spend was EUR 0.

## References

1. GPT-5.6 Pro and umizame, "A 29-AND Circuit for the AES S-box," 12 July
   2026. https://umizame.github.io/S-box_29-AND/
2. NIST, "Circuit Complexity: List of Circuits."
   https://csrc.nist.gov/Projects/circuit-complexity/list-of-circuits
3. NIST, FIPS 197-upd1, "Advanced Encryption Standard (AES)," May 2023.
4. J. Boyar, P. Matthews, and R. Peralta, "Logic minimization techniques with
   applications to cryptology," Journal of Cryptology 26(2), 2013.

