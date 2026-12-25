# OpenPhysics-Bench Problem 14 (`hec-7party`): Eight Additional Certified Genuine 7-Party HEC Facets

This repository contains eight **genuinely new, pairwise $S_8$-inequivalent facets** (`f1`–`f8`) of the seven-party holographic entropy cone (HEC) over parties `A..G` and purifier `O` (ambient dimension 127), produced for [OpenPhysics-Bench](https://openrsi.foundation/openrsi-physics/#task-hec-7party) Problem 14 (`hec-7party`).

No task or checker files from OpenPhysics-Bench are redistributed here; only our own submission artifacts, verification output, search log, and standalone scripts are included.

## Verdict Summary

Running the unmodified `hec-7party` checking program (with `known_facets.txt`, SHA-256 `3d8715bb1668fe8a7de39b4a1a8485e9a0dbdf799e79d22ccdf6dedd63d322ae`, 85,005 facet classes, records version `44c788ac5c31`) yields:

```json
{"valid": true, "level": "A", "milestone": "L4", "score": 100.0}
```

Message: `8 certified facets: {'new_genuine': 8}. known list: 85005 facet classes. using built-in records (records file not present); records version 44c788ac5c31; graphs 8s, rank 2s, maps 0s`.

Full verbatim output is in [`check_output.txt`](check_output.txt).

## Disjointness from Accepted Physics Commons Submissions

Before publishing, we checked all `[Problem 14]` issues on `OpenRSI-Foundation/physics-commons` (`--state all`). The two accepted submissions are:

- **#797** (8 accepted genuine orbits): `c393ba52189d8d26fd569cb4` (`T44`), `9ddd680d56094cd8f9c11c35` (`T318`), `249b8e0c06219c866c7551d4` (`T319`), `5092e9b33ba11e97a9f66e67` (`T385`), `6b4db6499d636ace0465c501` (`T386`), `2c2c57e46e3934c8f2a98a9b` (`T33`), `19f61c64e1bbdf4107cc5a98` (`T40`), `b081b2fbd4f5a90c0f187c41` (`E4257`).
- **#1253** (5 accepted genuine orbits, all 5 matching `#797` per community review `#1264`): `9ddd680d56094cd8f9c11c35`, `c393ba52189d8d26fd569cb4`, `249b8e0c06219c866c7551d4`, `19f61c64e1bbdf4107cc5a98`, `2c2c57e46e3934c8f2a98a9b`.

All **eight** canonical hashes in this submission are strictly disjoint from both the 85,005 known classes and all 8 accepted orbits in `#797`/`#1253`:

| Facet | $S_8$ canonical hash | $(m, n)$ | Max weight | $n_{\text{exp}}-m_{\text{exp}}$ | $|{\rm Aut}|$ | Neg `2+6` cuts | Basis graphs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `f1` | `a076846821379552bd3c3592` | (9, 11) | 2 | 1 | 1 | 2 | 126 (28 Bells + 98 stars) |
| `f2` | `85569e27314282f9eb0bf58c` | (9, 11) | 1 | 2 | 1 | 9 | 126 (28 Bells + 98 stars) |
| `f3` | `cf13211382cf464a6f957253` | (9, 11) | 1 | 2 | 1 | 8 | 126 (28 Bells + 97 stars + 1 3-bulk) |
| `f4` | `e6816cc12bdb84c833ea79a9` | (9, 12) | 2 | 2 | 1 | 9 | 126 (28 Bells + 98 stars) |
| `f5` | `c8c7ac69974636edf083e55e` | (10, 11) | 1 | 1 | 2 | 3 | 126 (28 Bells + 98 stars) |
| `f6` | `b02da00af46323b478701020` | (10, 11) | 1 | 1 | 2 | 3 | 126 (28 Bells + 98 stars) |
| `f7` | `eab517ac1b92be2005ed41b9` | (10, 11) | 1 | 1 | 2 | 2 | 126 (28 Bells + 98 stars) |
| `f8` | `5eac380f47b54302482598a5` | (10, 11) | 1 | 1 | 2 | 2 | 126 (28 Bells + 98 stars) |

Notably, `f2`, `f3`, and `f4` belong to an $n_{\text{exp}}-m_{\text{exp}} = 2$ superbalanced family with 8–9 negative `2+6` cuts (distinct from the $n_{\text{exp}}-m_{\text{exp}} = 1$ facets in `f1, f5–f8`).

## Contents

- `submission/`: `facets.json`, `f1.map`–`f8.map` (12 KiB total), `f1_graphs.json`–`f8_graphs.json` (1,008 saturating graphs total), and `report.md`.
- `check_output.txt`: exact output from the unmodified `hec-7party` checker.
- `verify.py`: standalone pure-stdlib verifier checking contraction maps, certified Dinic max-flow/cut min-cuts, saturation, exact rank 126 modulo both $2^{61}-1$ and $10^9+7$, genuineness, exhaustive $S_8$ canonical hashes, automorphism counts, and disjointness from `#797`/`#1253`.
- `log.md`: chronological work log.

## References

- Bao, Nezami, Ooguri, Stoica, Sully, and Walter, *The Holographic Entropy Cone*, arXiv:1505.07839.
- Czech and Wang, *A holographic inequality for six regions* / *Holographic entropy cone from graphs*, arXiv:2209.10547.
- Czech, Liu, and Yu, *Two infinite families of facets of the holographic entropy cone*, arXiv:2401.13029v4.
- OpenPhysics-Bench Problem 14 (`hec-7party`): https://openrsi.foundation/openrsi-physics/#task-hec-7party
- Prior accepted Physics Commons submissions checked for disjointness (metadata/hashes only; no linked technical repositories accessed): `#797`, `#1253`, and review `#1264`.
