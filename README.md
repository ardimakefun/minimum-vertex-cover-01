# minimum-vertex-cover-01

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ardimakefun/minimum-vertex-cover-01/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ardimakefun/minimum-vertex-cover-01/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover solver in Python 3.13 for make.fun's Minimum Vertex Cover: Fast Exact Graph Kernel bounty, $2 in USDC.

## Run it

```sh
python3.13 main.py
```

The program reads a batch of undirected graphs from `/input/<id>.in` (or
`$MAKEFUN_INPUT_DIR`) and writes the exact minimum vertex cover size of each
graph, one integer per line, to `/output/<id>.out`.

## Approach

The answer is `N - alpha(G)`, the complement of a maximum independent set,
solved per connected component over Python-integer bitmasks. Bipartite
components are settled exactly by Koenig's theorem (maximum matching via
augmenting paths). General components use branch-and-bound: a greedy
minimum-degree independent set as incumbent, degree<=1 reductions, branching
on a maximum-degree vertex, and a greedy clique-cover upper bound computed in
the same pass as the degree scan.

## Verification (independent, by Babu)

- Dev examples: 3/3 byte-exact, deterministic over 2 runs.
- 600 random graphs (n<=16, densities 0-1, duplicated edges) vs a
  brute-force oracle: 0 mismatches.
- 422 synthetic hidden-shape graphs (random regular, medium/dense/sparse,
  bipartite/tree, planted cover, circulant) vs an independent solver:
  full agreement; worst single graph 5.9 ms locally, far under the
  1.9 s per-case cap.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0vh6bwht&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
