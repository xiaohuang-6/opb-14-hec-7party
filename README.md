# OpenPhysics-Bench Problem 14 (`hec-7party`): Seven Additional Certified Genuine 7-Party HEC Facets

This repository contains **seven genuinely new, pairwise $S_8$-inequivalent facets** (`f2`–`f8`) of the seven-party holographic entropy cone (HEC) over parties `A..G` and purifier `O` (ambient dimension 127), produced for [OpenPhysics-Bench](https://openrsi.foundation/openrsi-physics/#task-hec-7party) Problem 14 (`hec-7party`).

Former `f1` (`a076846821379552bd3c3592`) from the initial revision was removed from `submission/` after review identified it as an independent rediscovery of `NEW7_4` (`0xf25550c4b3b55890`) in M. D. Stapleton's Zenodo record (`doi:10.5281/zenodo.24734549`, public since 2 December 2026) under the exact relabeling `A->B, B->G, C->O, D->C, E->F, F->E, G->D, O->A`.

No task or checker files from OpenPhysics-Bench are redistributed here; only our own submission artifacts, verification output, search log, and standalone scripts are included.

## Verdict Summary

Running the unmodified `hec-7party` checking program (with `known_facets.txt`, SHA-256 `3d8715bb1668fe8a7de39b4a1a8485e9a0dbdf799e79d22ccdf6dedd63d322ae`, 85,005 facet classes, records version `44c788ac5c31`) yields:

```json
{"valid": true, "level": "A", "milestone": "L4", "score": 100.0}
```

Message: `7 certified facets: {'new_genuine': 7}. known list: 85005 facet classes. using built-in records (records file not present); records version 44c788ac5c31; graphs 4s, rank 1s, maps 0s`.

Full verbatim output is in [`check_output.txt`](check_output.txt).

## Disjointness from Accepted Physics Commons Submissions and Public Literature

We verified strict disjointness against all `[Problem 14]` submissions on `OpenRSI-Foundation/physics-commons` (`--state all`), all 9 orbits in M. D. Stapleton's Zenodo record, and all 23 `N=7` entries in `ahippelainen/unscaled-contraction-public`:

- **#797** (8 accepted genuine orbits): `c393ba52189d8d26fd569cb4` (`T44`), `9ddd680d56094cd8f9c11c35` (`T318`), `249b8e0c06219c866c7551d4` (`T319`), `5092e9b33ba11e97a9f66e67` (`T385`), `6b4db6499d636ace0465c501` (`T386`), `2c2c57e46e3934c8f2a98a9b` (`T33`), `19f61c64e1bbdf4107cc5a98` (`T40`), `b081b2fbd4f5a90c0f187c41` (`E4257`).
- **#1253** (5 accepted genuine orbits, all 5 matching `#797` per community review `#1264`): `9ddd680d56094cd8f9c11c35`, `c393ba52189d8d26fd569cb4`, `249b8e0c06219c866c7551d4`, `19f61c64e1bbdf4107cc5a98`, `2c2c57e46e3934c8f2a98a9b`.
- **M. D. Stapleton, Zenodo `doi:10.5281/zenodo.24734549`** (9 orbits, public since 2 December 2026):
  - `NEW7_1` (`c393ba52189d8d26fd569cb4`), `NEW7_2` (`9ddd680d56094cd8f9c11c35`), and `NEW7_3` (`6b4db6499d636ace0465c501`) coincide with `#797` (`T44`, `T318`, `T386`).
  - `NEW7_4` (`a076846821379552bd3c3592`) matches our independently rediscovered and **excluded** former `f1` under `A->B, B->G, C->O, D->C, E->F, F->E, G->D, O->A`.
  - `NEW7_5`–`NEW7_9` (`337a439133d3bcd5ea018396`, `026e71465a9867e634020f71`, `8b447ee2aee35e56ff18ff98`, `f449a1fa524553ace35bb6ce`, `e48103d8e7a225aa66d9efdb`) have zero overlap with `f2`–`f8` (and zero overlap with all 20 remaining unsubmitted candidates from our search sweep).
- **`ahippelainen/unscaled-contraction-public`** (`certificates/inequalities.txt`, all 23 `N=7` entries including `F7`): zero signature overlap with `f2`–`f8`.

All **seven** canonical hashes in `submission/` (`f2`–`f8`) are strictly disjoint from the 85,005 known classes, `#797`/`#1253`, Stapleton `doi:10.5281/zenodo.24734549`, and `ahippelainen/unscaled-contraction-public`:

| Facet | $S_8$ canonical hash | $(m, n)$ | Max weight | $n_{\text{exp}}-m_{\text{exp}}$ | $|{\rm Aut}|$ | Neg `2+6` cuts | Basis graphs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `f2` | `85569e27314282f9eb0bf58c` | (9, 11) | 1 | 2 | 1 | 9 | 126 (28 Bells + 98 stars) |
| `f3` | `cf13211382cf464a6f957253` | (9, 11) | 1 | 2 | 1 | 8 | 126 (28 Bells + 97 stars + 1 3-bulk) |
| `f4` | `e6816cc12bdb84c833ea79a9` | (9, 12) | 2 | 2 | 1 | 9 | 126 (28 Bells + 98 stars) |
| `f5` | `c8c7ac69974636edf083e55e` | (10, 11) | 1 | 1 | 2 | 3 | 126 (28 Bells + 98 stars) |
| `f6` | `b02da00af46323b478701020` | (10, 11) | 1 | 1 | 2 | 3 | 126 (28 Bells + 98 stars) |
| `f7` | `eab517ac1b92be2005ed41b9` | (10, 11) | 1 | 1 | 2 | 2 | 126 (28 Bells + 98 stars) |
| `f8` | `5eac380f47b54302482598a5` | (10, 11) | 1 | 1 | 2 | 2 | 126 (28 Bells + 98 stars) |

*(Former `f1`, `a076846821379552bd3c3592`, `(9, 11)`, max weight 2, is excluded from `submission/` as an independent rediscovery of Stapleton's `NEW7_4`.)*

Notably, `f2`, `f3`, and `f4` belong to an $n_{\text{exp}}-m_{\text{exp}} = 2$ superbalanced family with 8–9 negative `2+6` cuts (distinct from the $n_{\text{exp}}-m_{\text{exp}} = 1$ facets in `f5`–`f8`).

## Contents

- `submission/`: `facets.json`, `f2.map`–`f8.map` (11 KiB total, 11,264 bytes), `f2_graphs.json`–`f8_graphs.json` (882 saturating graphs total: 196 Bell pairs + 685 star graphs + 1 three-bulk graph), and `report.md`.
- `check_output.txt`: exact output from the unmodified `hec-7party` checker.
- `verify.py`: standalone pure-stdlib verifier checking contraction maps, certified Dinic max-flow/cut min-cuts, saturation, exact rank 126 modulo both $2^{61}-1$ and $10^9+7$, genuineness, exhaustive $S_8$ canonical hashes, automorphism counts, and disjointness from `#797`/`#1253` and all 9 orbits in Stapleton (`doi:10.5281/zenodo.24734549`).
- `log.md`: chronological work log.

## References

- Bao, Nezami, Ooguri, Stoica, Sully, and Walter, *The Holographic Entropy Cone*, arXiv:1505.07839.
- Czech and Wang, *A holographic inequality for six regions* / *Holographic entropy cone from graphs*, arXiv:2209.10547.
- Czech, Liu, and Yu, *Two infinite families of facets of the holographic entropy cone*, arXiv:2401.13029v4.
- Stapleton, M. Drake, *Nine Brand-New Genuine 8-Party (N=7) Holographic Entropy Cone Facet Orbits (292,320 New Facet Inequalities): Pure-Omega Discovery and Zero-Gap Standalone Lean 4.36.0 Formalization*, Zenodo (2026), https://doi.org/10.5281/zenodo.24734549 (public since 2 December 2026).
- Hippeläinen, *unscaled-contraction-public* (`certificates/inequalities.txt`), https://github.com/ahippelainen/unscaled-contraction-public.
- OpenPhysics-Bench Problem 14 (`hec-7party`): https://openrsi.foundation/openrsi-physics/#task-hec-7party
- Prior accepted Physics Commons submissions checked for disjointness (metadata/hashes only; no linked technical repositories accessed): `#797`, `#1253`, and review `#1264`.
