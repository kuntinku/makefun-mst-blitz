# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kuntinku/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kuntinku/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver for make.fun's
`Minimum Spanning Tree Blitz: Fastest Solver Wins` — one Python 3.13
program, stdlib only, no network. It reads the graph from
`/input/<id>.in` and writes the MST total weight (or `-1` when the graph
is disconnected) to `/output/<id>.out` (standard input is closed and
standard output is not read, so the file paths are the whole interface).

## How it solves

Plain Kruskal, tuned for constant factors:

- **Fast parse** — the whole file is read as bytes, split once, and
  converted with a single `map(int, ...)`; edges are built with slicing
  plus `zip`, so tuple construction stays in C.
- **Sort once** — edges sort as `(weight, u, v)` tuples, so the lightest
  edge always comes first and equal weights break deterministically.
- **Union-find** — iterative find with path halving and union by size;
  loops and repeated edges fall out naturally, and the loop stops as
  soon as `n - 1` tree edges are taken. Weights are exact Python ints
  (up to 2^62 − 1 per edge, totals past 2^63), never floats.

## Local results

All 7 public examples match the kit's reference outputs exactly,
including the practice test (17,600 vertices, 50,600 edges) in ~0.14 s
wall. Synthetic hidden-test shapes (dense 390-vertex/78k-edge graph,
49,800-vertex chain, disconnected graph, 87k-edge equal-weight graph)
all finish in 0.15–0.32 s wall and agree with an independent Prim's
implementation.

## License

MIT — see [LICENSE](LICENSE).
