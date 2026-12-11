# Minimum Spanning Tree Blitz

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dewhush/makefun-minimum-spanning-tree-blitz/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dewhush/makefun-minimum-spanning-tree-blitz/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum spanning tree solver for the [make.fun Minimum Spanning Tree Blitz](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty.

`main.py` (Python 3.13, stdlib only) reads one graph from `/input/<id>.in` and writes the MST total weight — or `-1` when disconnected — to `/output/<id>.out`. Kruskal's algorithm with union-find (path halving + union by size); edges packed as single ints so sorting orders by weight. Exact big-integer weights (answers can exceed 2^63). 7/7 public examples pass; practice test ~116 ms locally.
