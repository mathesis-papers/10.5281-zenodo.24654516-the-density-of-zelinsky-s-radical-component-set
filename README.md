# The density of Zelinsky's radical-component set

**Authors:** Haobo Ma, Wenlin Zhang

We answer Joshua Zelinsky's question in arXiv:2005.12115v5, Section 3, p. 9: his radical-component set B has counting function (1 - log 2)x + O(x/log x), not density zero, by comparison with Dickman's largest-prime-factor cutoff. The comparison holds with any fixed positive multiplier in the radical bound. Erdős's sparsity bound then gives the three zero relative densities in Conjectures 10, 12 and 14 (pp. 9–10). The companion condition that at least one component meets the bound has density one.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24654517](https://doi.org/10.5281/zenodo.24654517)
- Concept DOI: [https://doi.org/10.5281/zenodo.24654516](https://doi.org/10.5281/zenodo.24654516)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [zelinsky-2026-radical-component-density](https://mathesis-omega-research.apps.chrono-ai.fun/papers/zelinsky-2026-radical-component-density?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The density of Zelinsky's radical-component set. Mathesis, version 2. https://doi.org/10.5281/zenodo.24654517

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/415b701de688bfbb9542c8583b0b16be1608eea8/D5/S3/Arith/Abundancy/ZelinskyRadicalComponentDensity.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/415b701de688bfbb9542c8583b0b16be1608eea8/D5/S3/Arith/Abundancy/ZelinskyRadicalComponentDensity.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/415b701de688bfbb9542c8583b0b16be1608eea8/D5/S3/Arith/Abundancy/ZelinskyRadicalComponentDensity.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
