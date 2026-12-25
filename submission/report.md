# Search and Certification Report: Eight New Genuine 7-Party HEC Facets

## Summary

We constructed and certified **eight genuine, pairwise $S_8$-inequivalent new facets** (`f1`–`f8`, the maximum per submission) of the seven-party holographic entropy cone (HEC) over parties `A..G` and purifier `O` (ambient dimension 127). All eight facets are:

- **Valid on the entire HEC** via exact binary contraction maps (`f1.map`–`f8.map`, 12 KiB total) satisfying the criterion of Bao, Nezami, Ooguri, Stoica, Sully, and Walter (arXiv:1505.07839).
- **Facets of dimension 126** via 126 explicit positive-integer-weighted graph models per facet (1,008 graphs total: 224 Bell pairs + 783 weighted star graphs + 1 three-bulk graph), each saturating $c \cdot S = 0$ with exact rank 126 over $\mathbb{Q}$ (certified modulo $2^{61}-1$ by the checker and modulo both $2^{61}-1$ and $10^9+7$ by an independent pure-stdlib verifier).
- **Genuine** (zero inseparable pairs among the eight points `A..G, O`).
- **Novel** relative to the 85,005 known classes (`known_facets.txt`, SHA-256 `3d8715bb1668fe8a7de39b4a1a8485e9a0dbdf799e79d22ccdf6dedd63d322ae`), and **disjoint** from all 8 accepted canonical orbits in Physics Commons `#797` (which also contains all 5 accepted orbits in `#1253`, per review `#1264`).

## Certified Facets

| Name | Canonical hash ($S_8$) | $(m, n)$ | Max weight | $n_{\text{exp}}-m_{\text{exp}}$ | $|{\rm Aut}(c)|$ | Cut sizes (pos) | Cut sizes (neg) | Saturating stars/pool |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `f1` | `a076846821379552bd3c3592` | (9, 11) | 2 | 1 | 1 | `3+5:1, 4+4:9` | `2+6:2, 3+5:9` | 126/126 (28 Bells; 28,407 tight in pool) |
| `f2` | `85569e27314282f9eb0bf58c` | (9, 11) | 1 | 2 | 1 | `3+5:5, 4+4:4` | `2+6:9, 3+5:1, 4+4:1` | 126/126 (28 Bells; 17,402 tight in pool) |
| `f3` | `cf13211382cf464a6f957253` | (9, 11) | 1 | 2 | 1 | `3+5:3, 4+4:6` | `2+6:8, 3+5:3` | 125/126 (28 Bells, 1 3-bulk; 16,439 tight) |
| `f4` | `e6816cc12bdb84c833ea79a9` | (9, 12) | 2 | 2 | 1 | `3+5:7, 4+4:3` | `2+6:9, 3+5:3` | 126/126 (28 Bells; 18,067 tight in pool) |
| `f5` | `c8c7ac69974636edf083e55e` | (10, 11) | 1 | 1 | 2 | `3+5:3, 4+4:7` | `2+6:3, 3+5:7, 4+4:1` | 126/126 (28 Bells; 30,941 tight in pool) |
| `f6` | `b02da00af46323b478701020` | (10, 11) | 1 | 1 | 2 | `3+5:3, 4+4:7` | `2+6:3, 3+5:7, 4+4:1` | 126/126 (28 Bells; 30,929 tight in pool) |
| `f7` | `eab517ac1b92be2005ed41b9` | (10, 11) | 1 | 1 | 2 | `3+5:1, 4+4:9` | `2+6:2, 3+5:9` | 126/126 (28 Bells; 27,999 tight in pool) |
| `f8` | `5eac380f47b54302482598a5` | (10, 11) | 1 | 1 | 2 | `3+5:1, 4+4:9` | `2+6:2, 3+5:9` | 126/126 (28 Bells; 27,991 tight in pool) |

Note the structural diversity: `f1, f5, f6, f7, f8` belong to the $n_{\text{exp}} - m_{\text{exp}} = 1$ superbalanced class (2–3 negative `2+6` cuts, 27,991–30,941 tight graphs in the 71,739-graph pool), while `f2, f3, f4` belong to a distinct $n_{\text{exp}} - m_{\text{exp}} = 2$ class with 8–9 negative `2+6` cuts (16,439–18,067 tight graphs in the pool). All eight contain negative `2+6` cuts (an $S_8$ invariant absent from the three previously published literature genuine 7-party orbits).

## Method (written from scratch)

1. **Graph-model pool (`gen_graphs.cpp`)**: Generated 71,739 unique (ray-normalized) exact integer entropy vectors on 8 terminals `{A,B,C,D,E,F,G,O}`: 28 Bell pairs, 163 unit $k$-stars ($k=4..8$), 45,552 weighted star graphs with small profiles ($w_i \le 4$, $\sum w_i \le 11$), 13,597 random weighted stars ($w_i \le 5$), 973 unit 2-bulk trees, and 11,426 multi-bulk graphs (2–6 bulk vertices, cycles, $K_{3,3}$/prism-like graphs).
2. **Superbalanced $I_3$-move simulated annealing (`tabu_hec.cpp`)**: Every move adds or subtracts a tripartite-information atom $I_3(X:Y:Z) = S(X)+S(Y)+S(Z)+S(XYZ)-S(XY)-S(YZ)-S(XZ)$ over disjoint nonempty $X,Y,Z \subset \{A..G,O\}$ (6,804 atoms total), which guarantees exact superbalance (orthogonality to all 28 Bell pairs) throughout the search. Restarts started from randomly permuted cyclic $I_7$, lifted $I_5$, or small random sums of $I_3$ atoms. Screen-valid zero-singleton genuine candidates were checked against all 71,739 graph vectors and for exact rank 126 modulo $10^9+7$. This independently rediscovered 6 of the 8 accepted orbits in `#797` (excluded) plus 28 additional candidate orbits outside `known_facets.txt` and `#797`/`#1253`.
3. **Exact contraction-map synthesis (`synth_map.cpp` and `sat_map.py`)**: After terminal triangle-inequality and Hamming-1 bit fixing, each map table was synthesized either by our C++17 backtracking solver (`synth_map.cpp`) or by exact CNF encoding solved with CaDiCaL 1.9.5 (`python-sat`), using sequential-counter/pairwise AtMost-$k$ cardinality constraints for weighted Hamming-1 edges. Every table was strictly self-verified before writing.
4. **Basis selection and verification (`build_submission.py`, `verify.py`)**: Selected 8 distinct orbits with $m \le 10$, extracted 126 linearly independent saturating graphs (prioritizing Bell pairs and star graphs) verified mod $2^{61}-1$, and verified independently via `verify.py` (no task/checker imports) and the official OpenPhysics-Bench `hec-7party` checker.

## Reproduction Commands

```bash
g++ -O3 -std=c++17 gen_graphs.cpp -o gen_graphs
g++ -O3 -std=c++17 synth_map.cpp -o synth_map
g++ -O3 -march=native -std=c++17 tabu_hec.cpp -o tabu_hec
./gen_graphs graphs_pool.bin graphs_meta.txt
./tabu_hec graphs_pool.bin sa_hits_b1.txt 1001 5000000 1 23 1
./tabu_hec graphs_pool.bin sa_hits_b2.txt 1002 5000000 1 23 2
./tabu_hec graphs_pool.bin sa_hits_b3.txt 1003 5000000 2 23 1
./tabu_hec graphs_pool.bin sa_hits_c1.txt 2001 8000000 1 23 1
./tabu_hec graphs_pool.bin sa_hits_c2.txt 2002 8000000 1 25 2
./tabu_hec graphs_pool.bin sa_hits_m0.txt 101 2000000 0 27 2
python3 build_submission.py --cands all_new_cands.json --out-dir submission --max-facets 8 --max-m 10
python3 -B verify.py submission
```
