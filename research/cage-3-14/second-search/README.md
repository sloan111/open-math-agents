# Three restrictions on cubic graphs of girth at least 14

**[Left to Solve cage-3-14](https://lefttosolve.com/cs/p/cage-3-14) · 26 December 2026 · Computer-assisted partial results**

The goal is a simple cubic graph X of girth at least 14 on at most 370 vertices. The search found no such graph. The three results below rule out particular constructions and leave the general bounds unchanged.

| Approach | What the calculation rules out | Evidence | LTS Wiki |
|---|---|---|---|
| [Local changes](local-repairs/README.md) | Delete any six vertices of the 372-vertex graph and rebuild with at most four new ones, even allowing new edges between retained vertices. The exclusion also covers specified unions of balls and triples of six-vertex orbits. | [Local repairs archive](local-repairs.zip) | [Note](https://wiki.lefttosolve.com/api/knowledge/insights/37ba764dccf0c2662f9b) |
| [Symmetry](symmetry-extended/README.md) | A subgroup of automorphisms of X acting freely on vertices cannot have order above 16. The limit is 14 for a cyclic free action or a free action without edge reversals. Every odd-order subgroup has order at most 13, even with fixed vertices. | [Symmetry archive](symmetry-extended.zip) | [Note](https://wiki.lefttosolve.com/api/knowledge/insights/2a531645ba2b337690e8) |
| [Paired cycles](core-extended/README.md) | Pair 192 cycle vertices and join the members of each pair to a new terminal. If a group of order at least 24 acts on this core freely on the cycle vertices, any copy in X needs at least four extra edges between terminals. Symmetry need only hold on the core. | [Paired cycles archive](core-extended.zip) | [Note](https://wiki.lefttosolve.com/api/knowledge/insights/54ae31391f205397a05b) |

The LTS Wiki links open the public JSON records. Each is classified as an unverified obstacle and identifies the corresponding archive by its SHA-256 digest.

The [search report](progress.md) gives the precise scope, counts and unresolved cases. The [exploratory material](search-materials/README.md) includes unfinished searches and 56 checked starting graphs. Its [archive](search-materials.zip) is provided for further work. Cases that hit a search limit remain open.

## Checking the evidence

The linked notes reproduce the documentation inside each archive. Download the relevant ZIP for source code, inputs and logs. Extract each archive separately and follow its README. The [checksums](SHA256SUMS) cover the four ZIPs and the accompanying documents. From this directory in a checkout, run

```sh
sha256sum --quiet -c SHA256SUMS
```

With just the four ZIPs and the checksum file, run

```sh
grep '  .*\.zip$' SHA256SUMS | sha256sum -c -
```

The checks on fresh extractions passed. They cover file integrity, recorded counts and search coverage. An audit of the logs cannot establish that the search code is correct. Some runs were repeated, and a complete replay of every consolidated script is still outstanding. The results await independent review.

The 372-vertex reference graph is from [Exoo and Kolokolnikov, Appendix C](https://arxiv.org/abs/2611.09000v2). The [earlier completion bounds](../README.md) concern a fixed subgraph of that construction. These calculations were developed with Codex (GPT-6).
