# Exact periods of even-indexed Fubini numbers for all moduli, extending Volkopat's proof of Provvedi's conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We extend Volkopat's solution (28 November 2026, OMA.solution) of Federico Provvedi's prime-period conjecture in OEIS A249938 (revision 76, Comments, 7 November 2020) to all moduli. Pairing opposite residues and tracking their cancellation at prime powers gives the least eventual period of the even-indexed Fubini numbers. We also characterize the moduli for which this period holds from the first positive index.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25585271](https://doi.org/10.5281/zenodo.25585271)
- Concept DOI: [https://doi.org/10.5281/zenodo.25585270](https://doi.org/10.5281/zenodo.25585270)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [prov249938](https://mathesis-omega-research.apps.chrono-ai.fun/papers/prov249938?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Exact periods of even-indexed Fubini numbers for all moduli, extending Volkopat's proof of Provvedi's conjecture. Mathesis, version 2. https://doi.org/10.5281/zenodo.25585271

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/94d226ebef4ab4d8c191614dd217ffe6414776b3/D5/S1/Recurrence/Periodic/ProvvediEvenFubiniLeastPrimePeriod.lean#L476) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/94d226ebef4ab4d8c191614dd217ffe6414776b3/D5/S1/Recurrence/Periodic/ProvvediEvenFubiniLeastPrimePeriod.lean#L476) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/94d226ebef4ab4d8c191614dd217ffe6414776b3/D5/S1/Recurrence/Periodic/ProvvediEvenFubiniLeastPrimePeriod.lean#L476) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
