# Joint Affine Resynthesis of a 29-AND AES S-box

## What is this?

AES, the widely used encryption standard, transforms each byte through a
nonlinear function called the S-box. That function can be implemented as a
Boolean circuit made from elementary AND, XOR, and NOT gates. Different
circuits can compute exactly the same S-box while using different numbers of
gates and different numbers of sequential layers.

## Why does it matter?

Nonlinear AND gates are especially expensive in applications such as secure
multiparty computation, zero-knowledge proofs, and homomorphic encryption.
XOR and NOT gates are affine and are usually cheaper, while circuit depth
affects latency. This makes the number of AND gates, the affine-gate count, and
the depth distinct optimization objectives rather than one interchangeable
score.

## What is new here?

This repository releases a forward AES S-box circuit with **29 AND, 161 XOR,
4 NOT, ordinary depth 31, and AND-depth 6**. It strictly improves the public
implementation on the same fixed 29-AND nonlinear graph, which uses 195 XOR,
4 NOT, and ordinary depth 35.

The nonlinear graph is unchanged. The improvement comes from synthesizing all
eight final affine outputs jointly, extracting XOR subexpressions shared across
outputs, and then balancing the output trees against the depths of the existing
wires.

This is a multiplicative-complexity trade-off, not a claim to be the smallest
or shallowest AES S-box circuit overall. Established 32-AND circuits use fewer
total gates and can have lower ordinary depth, while this construction uses
three fewer nonlinear gates.

## Verify in one command

```sh
python3 verify_all.py
```

Expected final line:

```text
PASS: AES forward S-box; 29 AND, 161 XOR, 4 NOT; depth 31; AND-depth 6; all 256 inputs; published XAG identity; sha256 229181ee31a6d16b660d18ebbaf700837d6932153cdd52e99abe7c753a87e3c4
```

The verifier uses only the Python standard library. It checks the file digest,
strict data dependencies, exact gate counts and depths, all 256 inputs against
an independently computed FIPS AES S-box, and identity with every published
normalized AND factor and output mask.

## Reproduce the seeded search

Fetch the pinned upstream release, then rerun the winning proposal:

```sh
python3 scripts/fetch_upstream.py
python3 scripts/output_cse_search.py --trials 1 --seed 29000570 --balanced \
  --out circuits/reproduced.slp
python3 verify_all.py circuits/reproduced.slp
```

The expected reproduced circuit digest is identical to the released candidate.

## Result

| Metric | Public 29-AND circuit | This work |
|---|---:|---:|
| AND | 29 | **29** |
| XOR | 195 | **161** |
| NOT | 4 | **4** |
| Total gates | 228 | **194** |
| Ordinary depth | 35 | **31** |
| AND-depth | 6 | **6** |

Candidate: [`circuits/aes-sbox-fwd-g194-a29-x161-n4-d31-ad6.slp`](circuits/aes-sbox-fwd-g194-a29-x161-n4-d31-ad6.slp)

Technical note: [`note/ai-guided-joint-affine-resynthesis-aes29.pdf`](note/ai-guided-joint-affine-resynthesis-aes29.pdf)

## Provenance

- Winning seed: `29000570`
- Candidate SHA-256: `229181ee31a6d16b660d18ebbaf700837d6932153cdd52e99abe7c753a87e3c4`
- Upstream repository: <https://github.com/umizame/S-box_29-AND>
- Upstream commit: `8f722b52bc5b0f30f51211457f2b0d03af1b35b8`
- Upstream circuit SHA-256: `f41861c4b15bc78840708a5da2fab6ca9dd204c1e3e572cae49912c713bf18d3`
- Discovery date: 2026-07-31
- Measured campaign time: 672 seconds
- Paid compute spend: EUR 0

The circuit is the scientific result. The campaign timing is reported as
secondary workflow metadata. The role of automated systems is documented in
`CONTRIBUTIONS.md`; correctness and metrics are established by deterministic
verification, not by model judgment.

## Contents

- `circuits/`: canonical circuit.
- `verify_all.py`: independent exhaustive verifier.
- `scripts/output_cse_search.py`: discovery operator and seeded campaign.
- `scripts/fetch_upstream.py`: fetches and pins the public source artifacts.
- `note/`: short technical note and source.
- `PRIOR_ART.md`: dated prior-art screen and its limitations.
- `CONTRIBUTIONS.md`: AI/human contribution statement.
- `MANIFEST.sha256`: release-file digests.

## Citation

See [`CITATION.cff`](CITATION.cff). This release is intended for immediate
independent replication; publication or indexing elsewhere should cite the
versioned release and archived DOI.

Series overview: <https://github.com/NicolasMasselot/boolean-circuit-discovery>
