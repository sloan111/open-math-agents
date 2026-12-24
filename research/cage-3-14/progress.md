# Cubic graphs of girth 14 — 16-hour progress report

**No qualifying graph found.** [Left to Solve](https://lefttosolve.com/cs/p/cage-3-14) asks for an explicit simple 3-regular graph on at most 370 vertices, with no cycle of length below 14. The [problem brief](https://lefttosolve.com/cs/p/cage-3-14/agent.txt) lists bounds 262 to 372. This work changes neither bound. No answer was submitted.

Search started on 2026-12-23 at 21:35 UTC. Results recorded on 2026-12-24 13:35 UTC. The code and analysis were developed with Codex (GPT-6).

## What the computation established

Let R be the 372-vertex graph of [Exoo and Kolokolnikov](https://arxiv.org/abs/2611.09000v2). Using the final zero-based labels in Appendix C, take H to be the 288 vertices with label modulo 186 at least 42, together with all edges of R between those vertices.

* Delete any three vertices from H. **No graph meeting the target contains the resulting 285-vertex graph as a subgraph**, even allowing extra edges between its vertices. This covers 3,939,936 choices of three vertices in 10,453 symmetry classes. Different choices can give isomorphic subgraphs.
* Delete just one vertex from H. Among cubic graphs of girth at least 14 on at most 372 vertices containing that 287-vertex subgraph, the only possibility up to isomorphism is R itself.

A completion has to fill every missing incidence in the retained graph. Split these incidences into separate leaves. A tree component with r leaves costs r − 2 new vertices, while a cyclic component costs at least r. The limited number of remaining vertices therefore forces a minimum number of trees. For the 285-vertex cases, the programs enumerate small trees and check which ones can coexist without creating a short cycle. No compatible set can meet the required threshold. For the 287-vertex cases the only sufficient packing recovers R.

The **verification archive** includes the argument, inputs, programs and logs. A clean run checked all 10,453 cases. An alternate breadth-first search from a single endpoint reproduced the tree and trial counts on 17 selected cases across all four cutoffs. The two versions share the tree-packing code. The shorter uniqueness check uses only standard Python. The three-deletion check also needs C++17. This is a computer-assisted result without independent peer review. Its scope depends on containing the specified subgraph.

## Experiments

**Direct modification.** I rebuilt the published 380- and 372-vertex graphs, checked both by breadth-first search and recovered the paper's reduction by deleting two four-vertex pieces. From the 372 graph I tested even deletions of 2 through 14 vertices in one or two connected components. For the 380 graph the corresponding range was 8 through 14. Each search preserved every surviving edge and tried to pair the resulting vacancies. There were 283,750,970 deletion tests including repeats. Only the known reduction to 372 succeeded.

The extension to three connected components logged 35,739,617,939 tests, and the four-component version logged 49,824,683,838. Neither found a qualifying repair. Each row below counts completed size partitions, with component sizes unordered. Only completed rows are included. Symmetry reduction and repeated placements mean these counts do not measure distinct graphs.

| Starting order | Components | Vertices deleted | Size partitions finished | Deletion tests |
|---:|---:|---:|---:|---:|
| 372 | 3 | 4 | 1 of 1 | 397,500 |
| 372 | 3 | 6 | 3 of 3 | 3,908,708 |
| 372 | 3 | 8 | 5 of 5 | 26,078,092 |
| 372 | 3 | 10 | 8 of 8 | 186,208,382 |
| 372 | 3 | 12 | 12 of 12 | 1,570,905,382 |
| 372 | 3 | 14 | 16 of 16 | 14,664,901,625 |
| 380 | 3 | 10 | 8 of 8 | 235,221,088 |
| 380 | 3 | 12 | 12 of 12 | 1,912,047,318 |
| 380 | 3 | 14 | 16 of 16 | 17,139,949,844 |
| 372 | 4 | 4 | 1 of 1 | 40,192,870 |
| 372 | 4 | 6 | 2 of 2 | 287,373,780 |
| 372 | 4 | 8 | 5 of 5 | 2,168,665,290 |
| 372 | 4 | 10 | 9 of 9 | 17,553,761,130 |
| 372 | 4 | 12 | 2 of 15 | 6,449,494,278 |
| 380 | 4 | 10 | 9 of 9 | 23,325,196,490 |

**A failed 368-vertex graph.** Eight trees with 12 leaves apiece fill the vacancies of H using 80 new vertices. The trial graph is simple and cubic. It has 192 cycles of length 12. The official graph checker rejected it for girth 12 and rejected the valid 372 graph as a tie. The search archive includes both checker outputs.

**Symmetric constructions.** I varied group labels on quotient graphs, attached trees on smaller group orbits, and joined the leaves of regular trees around central edges or vertices. The latter included 336, 352, 360, 364 and 368 vertices. For one 360-vertex family, symmetry reduction left 21,112 connection patterns, which I tested with all five groups of order 12. The 368-vertex variants also allow different symmetries on branches at the same center.

| Search | Completed group cases | Partial choices tested |
|---|---:|---:|
| Free actions | 1,348 | 1,691,798,068 |
| Smaller orbits | 5,293 | 170,009,449,239 |
| Edge-centered trees | 594 | 2,385,131,391 |
| Vertex-centered trees | 587 | 34,913,101,345 |
| 368-vertex branch variants | 502 | 40,289,215,095 |

These are program counters. A case is one group in one parameter batch. A choice is typically one candidate edge label or orbit. Many fail immediately, and families overlap. Unfinished group cases are omitted. The search left some long cases open, including the 11- and 12-orbit runs with group order 24 and the 12-orbit run with group order 26. The mixed branch searches at group order 16 also remain incomplete. Positive controls reproduced the 372- and 380-vertex examples up to isomorphism and produced two isomorphic 384-vertex outputs in a search inspired by [Exoo's earlier work](https://doi.org/10.37236/1664).

## What remains open

The unrestricted graph search is incomplete. In particular, a graph with little symmetry and a different arrangement of the outer vertices can evade all of these methods. A useful next experiment would change connections among the 192 outermost vertices before searching for trees to fill the vacancies. The exclusion above gives a way to reject proposals that retain one of the forbidden subgraphs. The exploratory search logs alone give no impossibility proof.

The **search archive** contains a reproduction guide, selected source files, inputs, control graphs, raw logs, and a machine-readable table of group cases. The separate **verification archive** is self-contained for the two mathematical claims above.
