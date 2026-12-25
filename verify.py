#!/usr/bin/env python3
"""Independent pure-stdlib verifier for 7-party HEC facet submissions.

Does NOT import any task or checker code. Checks for every facet in submission/facets.json:
  1. Valid region/weight syntax and integer gcd-normalized coefficient vector c in Z^127.
  2. Contraction-map table size, terminal boundary conditions for all 8 points (A..G, O),
     and exact weighted Hamming-1 contraction condition on every cube edge.
  3. Exact Dinic max-flow + flow-conservation + s-t cut certificate for all 127 min-cuts
     of every listed graph, exact saturation c . S = 0, and exact rank 126 modulo two
     distinct primes (2^61 - 1 and 10^9 + 7).
  4. Genuineness (no inseparable pair among the 8 points A..G, O).
  5. Exhaustive S_8 canonical form (all 40,320 permutations) confirming pairwise
     inequivalence among all submitted facets and zero overlap with the 8 accepted
     canonical hashes in Physics Commons #797 and #1253 or the 9 orbits in
     M. D. Stapleton (doi:10.5281/zenodo.24734549, public since 2 December 2026).
"""
import hashlib
import itertools
import json
import math
import os
import sys
from collections import deque

POINTS = "ABCDEFGO"
PARTIES = "ABCDEFG"
ORDER = [sum(1 << i for i in c) for k in range(1, 8) for c in itertools.combinations(range(7), k)]
IDX = {m: k for k, m in enumerate(ORDER)}
EXCLUDED_PC = {
    "c393ba52189d8d26fd569cb4": "PC#797_T44_#1253_split2",
    "9ddd680d56094cd8f9c11c35": "PC#797_T318_#1253_split1",
    "249b8e0c06219c866c7551d4": "PC#797_T319_#1253_split3",
    "5092e9b33ba11e97a9f66e67": "PC#797_T385",
    "6b4db6499d636ace0465c501": "PC#797_T386",
    "2c2c57e46e3934c8f2a98a9b": "PC#797_T33_#1253_split5",
    "19f61c64e1bbdf4107cc5a98": "PC#797_T40_#1253_split4",
    "b081b2fbd4f5a90c0f187c41": "PC#797_E4257",
}
# All 9 orbits from M. D. Stapleton (doi:10.5281/zenodo.24734549, 2026-12-02).
# Note: NEW7_1..NEW7_3 also coincide with PC #797 T44, T318, T386 respectively.
EXCLUDED_STAPLETON = {
    "c393ba52189d8d26fd569cb4": "Stapleton_NEW7_1_PC#797_T44",
    "9ddd680d56094cd8f9c11c35": "Stapleton_NEW7_2_PC#797_T318",
    "6b4db6499d636ace0465c501": "Stapleton_NEW7_3_PC#797_T386",
    "a076846821379552bd3c3592": "Stapleton_NEW7_4_former_f1",
    "337a439133d3bcd5ea018396": "Stapleton_NEW7_5",
    "026e71465a9867e634020f71": "Stapleton_NEW7_6",
    "8b447ee2aee35e56ff18ff98": "Stapleton_NEW7_7",
    "f449a1fa524553ace35bb6ce": "Stapleton_NEW7_8",
    "e48103d8e7a225aa66d9efdb": "Stapleton_NEW7_9",
}
PRIMES = [(1 << 61) - 1, 1000000007]


def parse_region(s):
    full = 0
    for ch in s:
        i = POINTS.index(ch)
        assert not ((full >> i) & 1), f"duplicate letter in {s}"
        full |= 1 << i
    assert 0 < full < 255
    if full & 128:
        full ^= 255
    return full


def max_flow_cert(nv, arcs, s, t):
    head = [[] for _ in range(nv)]
    to, cap, orig = [], [], []
    for a, b, c in arcs:
        head[a].append(len(to)); to.append(b); cap.append(c); orig.append(c)
        head[b].append(len(to)); to.append(a); cap.append(0); orig.append(0)
    flow = 0
    while True:
        lvl = [-1] * nv
        lvl[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for e in head[u]:
                if cap[e] > 0 and lvl[to[e]] < 0:
                    lvl[to[e]] = lvl[u] + 1
                    q.append(to[e])
        if lvl[t] < 0:
            break
        it = [0] * nv

        def dfs(u, f):
            if u == t:
                return f
            while it[u] < len(head[u]):
                e = head[u][it[u]]
                v = to[e]
                if cap[e] > 0 and lvl[v] == lvl[u] + 1:
                    d = dfs(v, min(f, cap[e]))
                    if d > 0:
                        cap[e] -= d
                        cap[e ^ 1] += d
                        return d
                it[u] += 1
            return 0

        while True:
            d = dfs(s, 10 ** 18)
            if not d:
                break
            flow += d
    net = [0] * nv
    for e in range(0, len(to), 2):
        fe = orig[e] - cap[e]
        assert 0 <= fe <= orig[e]
        net[to[e + 1]] -= fe
        net[to[e]] += fe
    assert net[s] == -flow and net[t] == flow
    assert all(net[u] == 0 for u in range(nv) if u not in (s, t))
    reach = [False] * nv
    reach[s] = True
    q = deque([s])
    while q:
        u = q.popleft()
        for e in head[u]:
            if cap[e] > 0 and not reach[to[e]]:
                reach[to[e]] = True
                q.append(to[e])
    assert not reach[t]
    cut = sum(orig[e] for e in range(0, len(to), 2) if reach[to[e + 1]] and not reach[to[e]])
    assert cut == flow
    return flow


def entropy_vec(edges):
    names = list(POINTS)
    idx = {x: i for i, x in enumerate(names)}
    for u, v, _ in edges:
        for x in (u, v):
            if x not in idx:
                idx[x] = len(names)
                names.append(x)
    nv = len(names)
    s, t = nv, nv + 1
    base, tot = [], 0
    for u, v, w in edges:
        base.append((idx[u], idx[v], w))
        base.append((idx[v], idx[u], w))
        tot += w
    big = tot + 1
    vec = []
    for msk in ORDER:
        arcs = list(base)
        for i in range(8):
            if i < 7 and ((msk >> i) & 1):
                arcs.append((s, i, big))
            else:
                arcs.append((i, t, big))
        val = max_flow_cert(nv + 2, arcs, s, t)
        assert val < big
        vec.append(val)
    return vec


def rank_mod(rows, p):
    r = [[x % p for x in row] for row in rows]
    rk = 0
    for col in range(127):
        piv = next((i for i in range(rk, len(r)) if r[i][col]), None)
        if piv is None:
            continue
        r[rk], r[piv] = r[piv], r[rk]
        inv = pow(r[rk][col], p - 2, p)
        pr = [x * inv % p for x in r[rk]]
        r[rk] = pr
        for i in range(rk + 1, len(r)):
            if r[i][col]:
                f = r[i][col]
                r[i] = [(a - f * b) % p for a, b in zip(r[i], pr)]
        rk += 1
    return rk


def build_perms():
    out = []
    for perm in itertools.permutations(range(8)):
        sb = [1 << perm[i] for i in range(8)]
        img = [0] * 128
        for m in range(1, 128):
            low = m & -m
            img[m] = img[m ^ low] | sb[low.bit_length() - 1]
        pos = []
        for m in ORDER:
            v = img[m]
            if v & 128:
                v ^= 255
            pos.append(IDX[v])
        out.append(pos)
    return out


def canon_hash_s8(c, perms):
    nz = [(k, x) for k, x in enumerate(c) if x]
    best = None
    aut = 0
    for pos in perms:
        v = [0] * 127
        for k, x in nz:
            v[pos[k]] = x
        if v == c:
            aut += 1
        if best is None or v < best:
            best = v
    h = hashlib.sha256(("hec8:" + ",".join(map(str, best))).encode()).hexdigest()[:24]
    return h, aut


def main():
    sub = sys.argv[1] if len(sys.argv) > 1 else "submission"
    with open(os.path.join(sub, "facets.json")) as f:
        data = json.load(f)
    perms = build_perms()
    seen = {}
    for fc in data["facets"]:
        name = fc["name"]
        lhs = [(parse_region(r), w) for r, w in fc["lhs"]]
        rhs = [(parse_region(r), w) for r, w in fc["rhs"]]
        c = [0] * 127
        for m, w in lhs:
            c[IDX[m]] += w
        for m, w in rhs:
            c[IDX[m]] -= w
        g = 0
        for x in c:
            g = math.gcd(g, abs(x))
        assert g > 0
        c = [x // g for x in c]

        # Genuineness
        sup = [ORDER[k] for k, x in enumerate(c) if x]
        insep = [(POINTS[p], POINTS[q]) for p in range(8) for q in range(p + 1, 8)
                 if all(((m >> p) & 1) == ((m >> q) & 1) for m in sup)]
        assert not insep, f"{name}: reducible {insep}"

        # S_8 canonical hash & automorphism count
        h, aut = canon_hash_s8(c, perms)
        assert h not in seen, f"{name} eq {seen[h]}"
        assert h not in EXCLUDED_PC, f"{name} collides with {EXCLUDED_PC[h]}"
        assert h not in EXCLUDED_STAPLETON, f"{name} collides with {EXCLUDED_STAPLETON[h]}"
        seen[h] = name

        # Contraction map
        m_len, n_len = len(lhs), len(rhs)
        width = next(w for w in (1, 2, 4, 8) if 8 * w >= n_len)
        with open(os.path.join(sub, fc["map_file"]), "rb") as f:
            raw = f.read()
        assert len(raw) == (1 << m_len) * width
        tbl = [int.from_bytes(raw[i * width:(i + 1) * width], "little") for i in range(1 << m_len)]
        assert max(tbl) < (1 << n_len)
        for p in range(8):
            xp = sum(1 << l for l, (msk, _) in enumerate(lhs) if (msk >> p) & 1)
            yp = sum(1 << r for r, (msk, _) in enumerate(rhs) if (msk >> p) & 1)
            assert tbl[xp] == yp, f"{name}: boundary fail at {POINTS[p]}"
        bw = [w for _, w in rhs]
        for x in range(1 << m_len):
            fx = tbl[x]
            for l in range(m_len):
                if (x >> l) & 1:
                    continue
                d = fx ^ tbl[x | (1 << l)]
                wdist = 0
                while d:
                    bit = d & -d
                    wdist += bw[bit.bit_length() - 1]
                    d ^= bit
                assert wdist <= lhs[l][1], f"{name}: contraction fail at x={x} l={l}"

        # Graphs & rank
        with open(os.path.join(sub, fc["graphs_file"])) as f:
            graphs = json.load(f)["graphs"]
        assert 126 <= len(graphs) <= 200
        rows = []
        for gi, gr in enumerate(graphs):
            sv = entropy_vec(gr)
            assert sum(a * b for a, b in zip(c, sv)) == 0, f"{name}: graph {gi} not tight"
            rows.append(sv)
        rks = [rank_mod(rows, p) for p in PRIMES]
        assert rks == [126, 126], f"{name}: ranks={rks}"

        # Cut-size histogram (S_8 invariant)
        hist_pos, hist_neg = {}, {}
        for k, x in enumerate(c):
            if not x:
                continue
            sz = bin(ORDER[k]).count("1")
            a, b = min(sz, 8 - sz), max(sz, 8 - sz)
            key = f"{a}+{b}"
            if x > 0:
                hist_pos[key] = hist_pos.get(key, 0) + x
            else:
                hist_neg[key] = hist_neg.get(key, 0) - x
        print(f"OK {name}: h={h} aut={aut} m={m_len} n={n_len} graphs={len(graphs)} ranks={rks} pos={dict(sorted(hist_pos.items()))} neg={dict(sorted(hist_neg.items()))}")

    print(f"ALL {len(seen)} FACETS INDEPENDENTLY VERIFIED (maps, flows/cuts, rank 126 mod 2 primes, genuine, pairwise S8-inequivalent, 0 overlap with PC #797/#1253 or Stapleton Zenodo 24734549).")


if __name__ == "__main__":
    main()
