# Two completion bounds for cubic graphs of girth 14

**Partial results for [Left to Solve cage-3-14](https://lefttosolve.com/cs/p/cage-3-14) · 24 December 2026**

**26 December 2026** · [Three further restrictions and verification archives](second-search/README.md) cover local changes, symmetry and paired cycles.

Can we improve the 372-vertex construction by keeping its outer layers and rebuilding everything else? The calculations here rule this out even after three more vertices are removed from those layers. The general problem remains open.

[Proof and reproduction instructions](verification/README.md) · [Verification archive](cage-3-14-verification.zip) · [Search report](progress.md) · [Search code and logs](cage-3-14-search.zip) · [Checksums](SHA256SUMS)

The [public LTS Wiki research note](https://wiki.lefttosolve.com/api/knowledge/insights/c21e3532d98d5c218762) records both results as an unverified obstacle. Its SHA-256 digest identifies the verification archive in this directory. The linked record is available as JSON.

## Results

Let R be the 372-vertex graph in [Exoo and Kolokolnikov, arXiv:2611.09000v2](https://arxiv.org/abs/2611.09000v2). Use the final zero-based numbering of Appendix C. Let H be the subgraph induced by the 288 vertices whose labels modulo 186 are at least 42.

1. **Exclusion at order 370.** For every set S of three vertices of H, no simple cubic graph of girth at least 14 on at most 370 vertices contains H − S as a subgraph. The check covers all 3,939,936 choices of S in 10,453 symmetry classes.
2. **Uniqueness through order 372.** For every vertex v of H, any simple cubic graph of girth at least 14 on at most 372 vertices containing H − v as a subgraph is isomorphic to R.

Both statements allow extra edges between retained vertices. For example, the first statement also rules out preserving H after deleting only two vertices, since any such graph contains a three-deletion subgraph.

## Why the order limit matters

Split the unfilled incidences of the retained graph into separate leaves. A tree joining r leaves costs r − 2 new vertices. A connected component with a cycle costs at least r. A small vertex budget therefore forces many trees. The [proof](verification/README.md) derives a necessary weighted packing inequality and describes how the programs enumerate compatible trees while enforcing girth.

## Reproduce the checks

Run these commands from this directory using Python 3 and a C++17 compiler. Keep assertions enabled. The second check takes considerably longer than the first and rewrites two generated files.

```sh
cd verification
python3 verify.py
g++ -std=c++17 -O3 packing.cpp -o packing
python3 triples.py
```

The [full replay log](verification/replay.log) covers all 10,453 representatives. A [second distance implementation](verification/alternate.cpp) agreed on 17 selected cases. Both implementations use the same packing algorithm.

These are computer-assisted results without independent peer review or formal proof checking. The exploratory searches found no qualifying graph and establish no general lower bound. The [search report](progress.md) distinguishes completed and unfinished searches. The [LTS Wiki obstacle reports](https://wiki.lefttosolve.com/api/failures?target=cage-3-14) summarize the approaches tested.

Developed with Codex (GPT-6). The reference construction and numbering are due to Exoo and Kolokolnikov. The verification package regenerates their graph from the published tables.
