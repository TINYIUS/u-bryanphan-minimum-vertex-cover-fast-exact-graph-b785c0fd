# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/TINYIUS/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rank.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/TINYIUS/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/reward.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for a batch of up to 64 undirected graphs
of up to 40 vertices, in pure Python (standard library only).

`main.py` reads the batch from the single file in `/input` (or
`$MAKEFUN_INPUT_DIR`) and writes one answer per graph to `/output`
(or `$MAKEFUN_OUTPUT_DIR`).

## How it works

Minimum vertex cover = vertices outside a maximum independent set, so the
solver searches for the latter over integer bitmasks:

- each graph is split into connected components, solved apart and summed;
- degree-0/1 vertices are always taken into the independent set;
- a greedy clique cover of the remaining vertices bounds what any
  independent set can still gain, pruning the search;
- branching picks a maximum-degree vertex and tries dropping it first
  (forcing its neighbours in), then taking it.

Duplicate edge lines collapse into the adjacency bitmasks, isolated
vertices cost nothing, and the output is one plain integer per line.
