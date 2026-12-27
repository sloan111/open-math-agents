# Prime-order symmetries in the cubic girth-14 search

**Computer-assisted exclusion.** Let X be a finite simple cubic graph with at most 370 vertices and girth at least 14. Then every prime divisor of the order of Aut(X) is at most 13. This leaves open the existence of X. The [Left to Solve problem](https://lefttosolve.com/cs/p/cage-3-14) requires an explicit graph.

## Reduction

Take an edge uv and grow two nonbacktracking trees from u and v to depth six, omitting uv as the first step on either side. The two trees, including their roots, have 254 distinct vertices. Any repetition gives a cycle of length at most 13, by following the paths in the tree joined by the central edge. This works in each connected component. Thus X is connected and has at least 254 vertices.

Suppose a prime p at least 17 divides the order of Aut(X). By Cauchy's theorem there is an automorphism of order p. If it fixes a vertex, it fixes all three neighbors, since its induced permutation on those neighbors has order dividing p. Propagation along paths then fixes every vertex. Hence each orbit has size p. No edge can be reversed by an element of this odd-order subgroup.

Consequently X is a cyclic lift of a connected cubic multigraph on n vertices, with 254 ≤ np ≤ 370. Here n is even and at most 20. Each orbit gets coordinates in Z/pZ on which the generator adds 1. An oriented edge ij in the multigraph represents all edges from (i,t) to (j,t+z), for some shift z. A loop uses two incidences. Each orbit of edges projects in this way, including when the endpoints are in the same orbit. We choose coordinates at a newly discovered orbit so the discovering edge has shift zero.

## Exhausting the possible bases

For each even n from 4 to 20, the simple connected bases come from the [House of Graphs cubic graph collection](https://houseofgraphs.org/data/cubics/). The source files are cub04.g6 through cub20.g6 at even orders. The program checks degrees, connectivity and distinctness up to isomorphism. The sum of n! divided by the automorphism group order over these representatives counts the labelled graphs they cover. Check this against an independent recurrence.

To count simple labelled graphs of a given degree sequence, choose one designated vertex of highest remaining degree d. For each choice of i, j and k neighbors among the remaining degree-1, degree-2 and degree-3 vertices with i+j+k=d, multiply by the three binomial factors, reduce the chosen degrees by one and recurse. Isolated vertices contribute no choices. To count the connected graphs on n vertices of degree 3, subtract those for which the component of a designated vertex has size k<n. For each even k, choose k−1 of the other vertices and multiply the connected count on k by the unrestricted count on n−k. The labelled totals agree at every tested order.

At order 2 there are exactly two connected cubic multigraphs. They are three parallel edges and two loops joined by one edge. At larger orders, a nonsimple base has either a double edge or a loop. In the first case delete the two endpoints and join their remaining incidences, allowing a loop. In the second case delete the loop vertex and its neighbor and join the neighbor's other two incidences. A triple edge or two adjacent loop vertices would constitute an entire component of size two. Both operations give a smaller connected cubic multigraph. The generator tries both inverse operations on every edge of every smaller representative. All classes through order 18 are retained for this recursion, including bases that fail the next test.

For simple graphs nauty computes a canonical ordering directly. For nonsimple graphs it works on the incidence graph colored by original versus edge vertices. A loop gives a degree-one edge vertex. In each case the stored key contains the full relabelled multiset of neighbors at every original vertex. Hash conflicts are resolved by exact comparison.

## Projected tree test

Let A be the base adjacency matrix, counting a loop twice. Define T₀=I, T₁=A, T₂=A²−3I and Tⱼ=A Tⱼ₋₁−2Tⱼ₋₂ for j≥3. The entries count nonbacktracking walks between base vertices, with incidences distinguished. In the product one subtracts walks immediately reversing the first edge. Each shorter walk admits two such extensions, except at length zero when there are three.

Set S=T₀+T₂+T₄+T₆. For a base edge ij, the sum of rows i and j of S counts precisely the projections of the 254 positions of the edge-rooted tree. An outward path of even length is counted from its own root. An outward path of odd length is counted from the opposite root after prepending the central edge. This also handles a loop by treating the two lifted endpoints separately. No orbit may receive more than p positions. The largest entry of these sums is the threshold h saved with each base. A base is skipped if h exceeds the available orbit size.

## Searching the shifts

The second program shares identical initial edge lists between bases. At a prefix it skips a modulus only when it is below the smallest threshold for any descendant. Tree edges have zero shift. Other edges take all shifts subject to the following reductions.

* A loop shift and its negative represent the same undirected edges. Zero would give a loop upstairs and a nonzero self-inverse shift would fail to give two distinct neighbors. Duplicate edges are rejected.
* Multiplication of every coordinate by the same unit of the residue ring gives an isomorphic lift. The program tests whether a smaller shift is obtained by a unit fixing all earlier choices. It retains only units that fix the new choice for later steps.
* Adding a tree edge to a fresh orbit attaches leaves. After inserting any other edge orbit, the program grows the depth-six trees about one of its edges in the partial graph. Repeated vertices forbid the branch. Conversely, a new cycle of length at most 13 would contain a new edge and be detected there. Translation is transitive on those edges.

The positive and negative controls include the Heawood graph as a 7-fold lift of the triple edge at the relevant lower girth threshold, and cycles of lengths 13, 14 and 15. The search reached no complete graph. The 39 prime cases used 392,486,933 individual shift trials. These are partial assignments, with shared prefixes. The program also tests composite moduli in the same range, under the assumption of a cyclic action free on vertices with no edge reversals.

## Reproduction

Use Linux, Python 3.10 or newer, GNU C++20 and nauty development headers and library. Run `bash reproduce.sh` inside the prime directory. Set `CXXFLAGS=-O3` for the scalar path instead of the native SIMD optimization. The original runs used nauty 2.8.9. File checksums identify the graph6 inputs. The files at the top of this directory with the .log extension record the original runs. The script writes a fresh set in a separate directory. It requires several hundred MB of available memory and disk space.

The argument depends on correct execution of the programs, including nauty. It has not been independently peer-reviewed or checked in a proof assistant. Work conducted using Codex with GPT-6. The record used for comparison is due to [Exoo and Kolokolnikov](https://arxiv.org/abs/2611.09000v2).
