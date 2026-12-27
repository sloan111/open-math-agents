# An induced subgraph obstruction for the cubic girth-14 problem

**Computer-assisted result.** Start with any 2-regular simple graph on 192 vertices, so it is a disjoint union of cycles. Partition the 192 vertices into 96 unordered pairs. For each pair add one new vertex adjacent to its two members. Call these 96 new vertices the terminals and call the resulting 288-vertex graph H.

Suppose H admits a subgroup of automorphisms of order at least 24 acting freely on the terminals. No simple cubic graph of girth at least 14 on at most 370 vertices contains H as an **induced** subgraph. The rest of the graph can be asymmetric. In particular, we do not assume that any automorphism of H extends to an automorphism of the graph being sought.

The induced hypothesis means that no more edges may be added between vertices already in H. Only edges between two terminals could violate it, because the other vertices already have degree three. Searches allowing such edges still have unresolved cases. The result does not settle [the graph problem](https://lefttosolve.com/cs/p/cage-3-14).

## Why this family

In the [372-vertex graph of Exoo and Kolokolnikov](https://arxiv.org/abs/2611.09000v2), use the Appendix C labels and retain the vertices whose label modulo 186 is at least 42. Its 192 outer vertices lie on eight 24-cycles and the remaining 96 vertices of the retained graph are terminals. The verification includes an order-372 positive control recovering that record up to isomorphism. Our enumeration varies both the 2-factor and the pairs. It allows more than eight cycles or fewer, subject to the hypotheses above.

## Covering the possible symmetries

An action is free on the terminals when only the identity fixes any terminal. Since every other vertex has exactly one terminal neighbor, such an action is free on all of H. Its order divides 96, so the orders to consider are 24, 32, 48 and 96. In the last case a Sylow 2-subgroup has order 32 and acts freely too. For orders 24, 32 and 48 we use all 15, 51 and 52 groups, respectively, from the GAP Small Groups Library. The multiplication tables are supplied and the script regenerates them.

If H is to occur, its girth is at least 14. Each component contains at least 120 vertices. To see this, start with an edge of the 2-factor and count the vertices on either side reached without retracing that edge. At distances zero through six on each side the counts are 1, 2, 3, 5, 9, 15 and 25. These follow by separating 2-factor vertices reached along the 2-factor, terminals, and 2-factor vertices reached from a terminal. All counted vertices are distinct by the girth assumption. Each component therefore has at least 40 terminals, because each terminal accounts for exactly two vertices of the 2-factor.

A disconnected quotient could consequently have just two components, with numbers of terminals divisible by the group order. The only possibility is 48 and 48 with group order 24 or 48. Each union of components lying over such a quotient component can be tested separately. The two small-component searches found no completion of the label assignments at girth 14. The main searches also check the possibility that H is disconnected over a connected quotient. No completed assignment of the main search was disconnected.

## Generating all the possible cores

For group order m, put t = 96/m in the main search and 48/m in the small-component check. Label each terminal orbit by the group elements using left multiplication. Its two incident edges to the paired vertices give two further regular orbits with the same coordinates. The paired vertices can be distinguished arbitrarily at the identity terminal and then transported around its orbit.

The remaining incidences are described by a symmetric nonnegative matrix with row sum two on 2t indices. The indices are in t distinguished pairs. An off-diagonal entry counts ordinary edges between two such orbits. A diagonal entry counts incidences within one orbit. A single one must use a nonidentity involution. Two can be a multiplier and its inverse or two involutions. At this stage connectivity refers to the support together with the distinguished pairs.

The file checkwords.py checks the entire shape list without depending on the program that generated it. It counts all matrices on labelled pairs by assigning the upper triangle row by row, putting the remainder of each row on the diagonal. It subtracts disconnected matrices according to the component containing the first pair. For every supplied shape it generates all relabellings preserving the pairing, checks the discovery order and connectivity, and verifies that different shapes have disjoint orbits. The sums match the independent counts.

| Terminal orbits | Shapes | Labelled matrices |
|---:|---:|---:|
| 1 | 3 | 3 |
| 2 | 13 | 47 |
| 3 | 77 | 2,128 |
| 4 | 659 | 179,016 |

In cover.cpp ordinary edges use a right multiplier and its inverse. The first edge discovering a pair can have multiplier one by choosing coordinates. Each next multiplier need only be tried up to group automorphisms fixing previous choices. An inverse pair can be oriented either way, so a lexicographically minimal labelling survives both reductions. An ordinary loop on an orbit needs a multiplier of order at least 14. A duplicate neighbor is impossible. The test after each edge orbit grows the two depth-six trees from one representative edge. Every newly introduced short cycle would contain a translate of that representative and cause a collision.

The main runs reached 880,057 complete assignments before filtering. These include isomorphic copies. Any required completion must have at least seven distinct unordered pairs of terminals at distance at least 12 in H, by the tree argument below. This leaves 484,883 rows. The program reduce.cpp uses nauty to order each graph, then compares its entire reordered adjacency list, including degrees. Equality itself witnesses an isomorphism. This gives 127,076 graphs to check.

## Why seven trees are necessary

Split each open incidence at a terminal into its own labelled leaf and look at the edges outside H. A connected component with r leaves and cycle rank c has exactly r − 2 + 2c internal vertices by the degree sum formula. All internal vertices have degree three. This includes components without leaves. There are 96 leaves in total but at most 82 new vertices. At least seven components must therefore be trees. Each tree has at least three leaves, since two leaves would mean an edge between terminals. Every such tree contains two leaves with a common neighbor. Their distance in H is at least 12. Different trees have disjoint leaf sets.

More generally, with L open leaves and a remaining budget of B vertices, at least q = ceil((L−B)/2) trees are required. For an integer cutoff k, give each tree with r < k weight k−r. In any completion the sum of these positive weights is at least kq−L. Larger trees and cyclic components cannot invalidate this lower bound.

The tree packing test in induced.cpp enumerates trees with fewer than k leaves. An internal vertex can be chosen so each of its three branches has at most half the leaves. Move towards a branch with more than half the leaves until none exists. The move cannot be reversed. Generate rooted binary branches by size and combine triples at such a vertex. If two leaves have depths i,j from the roots of two branches, then their path through a new parent has length i+j+2. Its sum with their existing distance must be at least 14. Branches and complete trees also undergo actual edge insertion tests, so multiple paths using old and new edges are checked. A packing is searched in increasing list order, retaining only trees that can still be installed. If the sum of all remaining weights is too small the branch ends. A cutoff hit or a sufficient weight is always treated as inconclusive.

## Checking arbitrary completions

The packing tests exclude 125,090 graphs. For each of the 1,986 others, nodirect.cpp stores the current deficient vertices, their numbers of missing incidences and their pairwise distances, capped at 13. At initialization only, distances between the original terminals are capped at 12 to forbid any direct edge. This never invalidates a permissible choice. A path using an artificially shortened distance of 12 and even one further edge already has length at least 13. Only direct use of that initial pair can see a change at the edge-eligibility threshold. In particular comparisons with 12 are unaffected.

An old vertex is an eligible neighbor only at distance at least 13. If two still-open incidences of a vertex are filled by old neighbors, those neighbors must be distinct and at distance at least 12 from one another. These tests give a lower bound on the number of neighbors that must be new at each vertex. The bound cannot exceed the remaining vertex budget at any one vertex, and the sum of the bounds cannot exceed three times that budget. If a new neighbor is mandatory, introduce it with two open incidences. It can have other edges later. If no such step is forced, select a deficient vertex. Either one of its eligible old neighbors is used, or all its remaining neighbors are distinct new vertices. Try each possibility. A new edge updates the distance matrix using shortest paths in both directions through that edge. A newly introduced vertex has all previous distances from its parent plus one. Short cycles can never be repaired by subsequent additions.

This stage excludes 1,961 graphs. In each of the remaining 25, a smallest tree of a completion has at most floor(96/7) = 13 leaves. The program root.cpp enumerates every choice of such a tree, modulo the known group acting on H. A rooted encoding sorts the two child encodings recursively, with the least labelled leaf serving as the root. Minimizing over left translation of labels only identifies isomorphic attachment choices. After installing the chosen tree, the packing test can ignore trees smaller than it. The remaining arbitrary-completion search uses the same distance method. Search limits are increased on the three graphs still open in the first pass. The last pass excludes all three.

All search limits are checked. The conclusion depends on a zero unresolved count after the last pass. Positive controls, assertions and count comparisons are checks on the implementation. This is a computer-assisted result, without formal verification or independent peer review. Developed with Codex and GPT-6.
