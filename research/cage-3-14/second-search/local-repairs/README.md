# How much of the 372-vertex graph can survive?

Let G be the 372-vertex graph in Appendix C of [Exoo and Kolokolnikov, arXiv:2611.09000v2](https://arxiv.org/abs/2611.09000v2). A ball of radius r is the set of vertices of G at distance at most r from its center. Take a union U of balls, with centers chosen anywhere. Delete every vertex of U and all edges incident with those vertices.

**Computer-assisted obstruction.** No simple cubic graph X of girth at least 14 and order at most 370 contains G − U as a subgraph in any of the following cases.

| Radius | Number of centers | Maximum size of U | Classes of center sets |
|---:|---:|---:|---:|
| 0 | 6 | 6 | 9,205,741,233 |
| 1 | 5 | 20 | 150,615,077 |
| 2 | 4 | 40 | 2,058,461 |
| 3 | 2 | 44 | 270 |
| 4 | 1 | 46 | 5 |

In particular, **deleting any six vertices of G and rebuilding with at most four new vertices cannot improve the record**, even allowing new edges between retained vertices. The other rows allow larger changes concentrated in fewer neighborhoods. Balls can overlap. The claim holds for every subset of such a U by restriction of an embedding. No condition of bipartiteness or symmetry is imposed on X. This leaves the existence of X open.

The [additional calculation](#three-orbits-of-size-six) below also rules out deleting any three orbits of a subgroup of order six acting freely in the supplied automorphism group, for a total of 18 vertices.

## Coverage

The script baseline.py reconstructs G from the two trees, their cyclic action, the shifts of the leaves and the subsequent excision in the paper. The audit checks the supplied edge list against this reconstruction, verifies simplicity, degree and girth and checks a group of 384 permutations against every edge. The permutations are distinct and generate precisely the listed group. No assumption that this is the full automorphism group is necessary.

When a group element moves the set of centers to another set, it also moves the union of balls. Use lexicographically least sorted sets of centers. Every prefix of such a set is least in its orbit, because adjoining further elements to the image of a prefix can only make the first entries smaller. Here is how the programs determine allowed next elements y, all larger than the current prefix.

* For each group element p, sort the image of the prefix. When it is the same prefix, require p(y) ≥ y.
* Otherwise let i be the first differing position. The image entry there exceeds the original entry x at that position. Any p(y) less than x would produce a smaller prefix and is forbidden. A value greater than x leaves the comparison strictly favorable. For the single possible tie, explicitly sort the full extended image to determine the result.

These tests intersect bit sets of eligible vertices. Each position of a sorted set is chosen once. At depth three the large search partitions the list of viable prefixes by index modulo 12. A prefix with too few larger vertices remaining has no extensions and can be skipped.

For a separate count, a subset fixed by a permutation is a union of cycles. Thus the coefficient of z^k in the product of 1 + z^d over its cycle lengths d counts the fixed k-subsets. Burnside's lemma gives the orbit count by averaging over the group. Every reported class count agrees. For six centers, 3,534,486,491,928 subsets reduce to 9,205,741,233 classes. The searches at four and five single vertices were run separately as additional checks.

## The distance filter

Keep every vertex outside U, including isolated vertices. Each vertex has as many open incidences as deleted neighbors. Let L be the number of open incidences and B the maximum number of new vertices. At least L − 3B of the incidences must be paired directly with another old incidence. Such an edge can only join vertices at distance at least 13 in the retained graph. Upper-bound the number of usable incidences at each old vertex by the smaller of its deficiency and its number of potential partners.

All paths in G of length at most six between given endpoints are unique if they exist, by girth 14. Store the closed six-ball at x as a bit set, and for each vertex u the part reached from x through u. Subtracting the union of the latter sets for u in U gives exactly the closed six-ball at x after deletion. Two such balls meet exactly when the surviving distance is at most 12. This implements the filter without a fresh breadth-first search at every candidate. For six deletions, 14,329,566 representatives survive the filter.

## Unrestricted completion

For surviving cases compute actual distances between all deficient vertices, capping at 13. Most runs use ordinary breadth-first search. The five-center, radius-one run instead uses the same half-path method as the screen. The retained graph inherits a bipartition. For vertices in the same class, test distances at most 2r by intersecting intact balls of radius r. In opposite classes test at most 2r−1 by intersecting balls of radii r and r−1. For r from one to six the answers determine the truncated distance, including when the two vertices are disconnected. This variant recomputes the distances from scratch by breadth-first search every 200 cases and asserts agreement. Maintain only deficient vertices and their deficiencies, identities and distance matrix. Distances may decrease as edges are added. The new distance for each pair is the minimum of its old distance and the routes through the new edge in both directions. When a new vertex is attached by one edge, its distances equal the corresponding distances from its parent plus one. Distances above 13 are never needed.

An old neighbor must be at distance at least 13. Two old neighbors used by a vertex must be different and at mutual distance at least 12. The algorithm uses these facts to upper-bound the number of old neighbors available. It can ignore some constraints when three incidences are open, which only weakens pruning. The residual demand for new neighbors cannot exceed the remaining budget at one vertex or three times the budget in total. A mandatory new neighbor may be introduced immediately since all future vertices are unlabelled. Its two other incidences remain available in the search.

When there is no forced step, choose a deficient vertex. Try each possible old neighbor separately and also the option of taking distinct new neighbors at every open incidence of that vertex. These branches cover any completion. If there are no further open incidences, the program outputs the graph and exits. A search reaching its node limit records the case as unresolved. The four-center, radius-two run initially used a limit of 1,000 recursive calls. Of 2,058,461 representatives, 18,186 reached the limit. Repeating those with a limit of 250,000 left 37 cases. A final pass with a limit of 40 million excluded all 37. The intermediate lists are included. Each row of the table has zero unresolved cases after the last pass. This is a computational result, without formal verification or independent peer review.

## Reproduction

Use a fresh copy on Linux with Python 3.11 or later, a recent GNU C++20 compiler and a processor supporting AVX-512F. The supplied commands assume assertions are enabled. The log and group checks use Python only. From the archive root, run

```sh
sha256sum -c SHA256SUMS
python3 -B repair/audit.py
```

The logs in this archive are from the original runs. To rerun the calculations use

```sh
bash repair/replay.sh
```

The six-vertex computation takes several CPU hours. The twelve parts may also run concurrently. The script reproduces just the reported claims, including smaller checks at radii zero, one and two. Some exploratory rows in the original nearRecord log reached cutoffs outside the statement. The audit reads only the specified rows.

Developed with Codex and GPT-6 for [Left to Solve](https://lefttosolve.com/cs/p/cage-3-14).

## Three orbits of size six

This extension uses the group A of 384 supplied permutations of G. For every subgroup B of A acting freely on vertices and having order six, consider deleting a union U of any three B-orbits. These are sets of 18 vertices, which need not be close to each other.

**No candidate X can contain G − U.** As in the ball calculation, any extra edges on the retained vertices are allowed. The same conclusion holds for any subset of U. No group action is assumed on X.

All groups of order six have a normal subgroup of order three. Enumerate an element a of order three and an involution t that normalizes it, and check all five nonidentity elements of the resulting subgroup for fixed points. The 16 possible orbit partitions are equivalent under A. On the chosen partition into 62 orbits the permutations of A preserving the partition induce four permutations. There are 37,820 triples of orbits, giving 9,504 classes. The script check6.py verifies the group and subset calculation using the group already audited in the main calculation.

In each class delete the selected vertices, apply the original distance screen and run the same completion procedure. The first pass leaves 149 cases. Two retries leave 20 and 14. For all 14, the six isolated vertices in the retained graph form another B-orbit and their neighbors are exactly the deleted set. We can forget these six vertices because any embedding also restricts to the remaining graph. We gain six free vertex slots in the completion budget, eliminating many choices equivalent by permutation of the isolated vertices. This last step uses the solver in unlabelled.cpp on a graph of order 348. It allows all 22 additional vertices, and skips the original fast screen. Every remaining case is a union of six disjoint closed balls of radius one.

Run the main audit first, then `python3 -B repair/check6.py`. The complete additional search can be run with `bash repair/replay6.sh` after the main replay. Use a fresh copy because the intermediate lists are overwritten.

The final 14 failures can also be verified directly in Python. At each step compute all distances among the deficient vertices by breadth-first search. A current vertex at distance less than 13 is unavailable as a neighbor. For two current neighbors to be chosen simultaneously they need mutual distance at least 12. If the maximum allowed number of current neighbors falls short of the deficiency by b, any completion needs at least b distinct new vertices adjacent to this vertex. Add them immediately. On every one of the 14 residual cases this procedure alone runs out of vertices with the order bound 370. No branching is required.
