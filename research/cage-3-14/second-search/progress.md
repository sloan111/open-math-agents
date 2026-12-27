# The cubic girth-14 problem, second search

**26 December 2026** · The search found no qualifying graph. The three computer-assisted restrictions below leave the unconditional bounds unchanged.

The [Left to Solve problem](https://lefttosolve.com/cs/p/cage-3-14) asks for an explicit simple cubic graph of girth at least 14 on at most 370 vertices. The cited lower bound is 262 and the comparison graph has 372 vertices, from [Exoo and Kolokolnikov](https://arxiv.org/abs/2611.09000v2). The symmetry reductions use the elementary Moore bound of 254, so the necessary conditions do not rely on the sharper published lower bound. Cubicity forces even order.

Throughout this report, X means a graph satisfying the target. Nothing here assumes that X is bipartite or symmetric except where specified. The local repair obstruction is directly relevant to attempts to shrink the record. The symmetry and paired-cycle restrictions address other possible constructions.

## 1. Local changes to the 372-vertex graph

Let G be the published graph on 372 vertices. Take any set U contained in a union of the indicated closed balls of G. Then **X cannot contain G − U even as a noninduced subgraph**. New edges between retained vertices are allowed. The arbitrary completion can have different symmetry and need not preserve the coloring of G.

| Radius | Centers allowed | Maximum vertices removed | Center sets tested up to symmetry |
|---:|---:|---:|---:|
| 0 | 6 | 6 | 9,205,741,233 |
| 1 | 5 | 20 | 150,615,077 |
| 2 | 4 | 40 | 2,058,461 |
| 3 | 2 | 44 | 270 |
| 4 | 1 | 46 | 5 |

In particular, deleting **any six vertices** and rebuilding with at most four new vertices fails. The result for subsets follows by restricting a hypothetical embedding to the complement of the full union.

For the first row there are 3,534,486,491,928 six-element sets. A group of 384 explicit automorphisms of G removes equivalent sets. Burnside counts independently check the number retained in every row. For six deletions, 14,329,566 representatives passed a necessary distance test. The remaining search tracks distances between deficient vertices, branching on adding old or new neighbors. For the four radius-two balls, 18,186 cases reached an initial limit, then 37 reached the next, then all 37 were excluded. All cases in the table finished without unresolved limits.

A further restriction covers some widely separated changes. In the supplied group of 384 automorphisms of G, take any subgroup of order six acting freely on vertices. **Even deleting any three of its orbits, 18 vertices in total, cannot work.** The 16 possible partitions are equivalent. For one partition the 37,820 choices reduce to 9,504 classes. Successive passes left 149, then 20, then 14 cases. Each of those 14 configurations leaves six isolated vertices. Forgetting those isolated vertices gives the search six more slots for fresh vertices and removes redundant choices. In every case forced steps alone then exceed the 370-vertex budget. A separate Python breadth-first calculation verified each of these 14 failures.

## 2. Restrictions on symmetry

A group acts freely on vertices if only its identity can fix any vertex. Such an action can still reverse an edge. A quotient vertex represents one orbit, and a diagonal entry counts the neighbors of a vertex that belong to its own orbit.

* Every subgroup of Aut(X) acting freely on vertices has order at most **16**. The bound is **14** if it is cyclic or if no edge is reversed.
* A free action of order 16 could occur only on **352 or 368** vertices. The possible numbers of odd diagonal entries of the quotient matrix are 4 or 6 at order 352 and 3, 5, 7 or 9 at order 368. These are necessary conditions.
* Every prime divisor of the order of Aut(X) is at most **13**. Every **odd-order subgroup** has order at most **13**, including subgroups with fixed vertices.
* If X is bipartite, every prime divisor is at most **7**, every odd-order subgroup has order at most **9**, and every free subgroup preserving both color classes has order at most **10**.

These restrictions do not bound the size of the entire automorphism group by 16. An odd-order subgroup bound applies to the odd part of each element order. For a solvable subgroup it also bounds the odd part of the subgroup order by Hall's theorem.

The free-action calculation generates quotient matrices, rejects projected edge-rooted trees that would exceed the capacity of an orbit, then tries group labels on the remaining edges. The labels reconstruct the full graph. The initial computation at orders at least 17 was repeated with matching summary logs. The 336-vertex extension for all 14 groups of order 16 covered 14,492,970,377 placements and kept 453,711 rows across six batches. No labeling succeeded. For orders 352 and 368 a further 23,993,275,054 placements with many odd diagonal entries ruled out counts of eight or more at 352 and eleven or more at 368.

For an odd-order subgroup the stabilizer of a vertex acts faithfully on the three neighbors, so its size is one or three. The free-action restrictions, divisibility and Sylow's theorems reduce orders above 15 to five exclusions, at 21, 27, 33, 39 and 45. These covered 79 orbit-size cases and 200 group runs. Four positive controls at girth ten tested the smaller-orbit machinery.

At group order 15, there is a single order-three subgroup. Its fixed vertices are mutually at distance at least seven. Each orbit of size five therefore gives a separate marked vertex in the graph of regular orbits. The radius-two trees around these marks are disjoint. A bridge in the regular part can isolate only a loop vertex, by the irregular Moore bound. This makes the possible placements tractable. At 350 vertices the search checked 5,198,154,368 placements and kept 676,317 for the label search. All failed. At 370 vertices and two orbits of size five, the 9,138,152,317 placements left 7,496,842 after projection. The search made 7,850,540,060 shift attempts with no solution. A separate program counted valid marked edges and pairs on the kernels. The counts agreed for every source. As a cross-check at 290 and 310 vertices, a second enumeration used all 2,317,172 connected cubic multigraphs on 18 vertices without first removing bridges. It reproduced the 0 and 46 projected survivors respectively. The placement totals can include equivalent graphs.

## 3. A core with paired cycle vertices

Take any disjoint cycles on a total of 192 vertices. Partition the vertices into 96 arbitrary pairs. For each pair add one terminal adjacent to both members. Call the resulting 288-vertex graph H.

If H has a group of automorphisms of order at least 24 acting freely on its cycle vertices, **every copy of H in X must have at least four additional edges between terminals**. The group can fix terminals and swap the two members of a pair. It is required only on H, before the extra edges are added. Neither those edges nor the rest of X need respect it.

The extra edges form a matching. Starting with the induced case, the calculation then tried exactly one, two and three extra edges. Among 60,605 retained core rows with an eligible pair, the three searches tried 71,706, 350,086 and 893,321 representative placements respectively. Catalogues can overlap. In the three-edge search the successive residual counts were 846, 24, 1 and 0. The last case took 44,234,953 completion states. The completed exclusions leave the case of four or more extra edges open.

During development a generator for involutions could miss a short cycle on a newly assigned matching. I corrected the check for each new matching and checked full retained rows by breadth-first search. The final claim uses the corrected calculation. The first induced-core search was also rerun from an archive with matching counts. A control recovered a graph isomorphic to the published 372-vertex example.

## Where to continue

The order-16 searches leave a short list of possible diagonal counts, but a very large number of quotients at those counts. A constructive search could first try an action on only part of the graph, then complete the graph without requiring the action to extend. There are concrete unfinished inputs for this in the exploratory archive. In the local searches, a useful first step is to forget isolated vertices before branching. This removed the expensive redundancy in the final three-orbit cases.

* In direct searches allowing any positive number of extra terminal edges, 93 rows from one catalogue and 59 from the other still met limits. The 152 rows in `flip/out/residual` may include equivalent cases. The search for exactly four extra edges reached limits on many cases. Only completed partitions of the first pass are included in the exploratory archive.
* Varying the number of terminals left 308 of 2,049 difficult rows after deeper searches. Some earlier generation passes were capped. The outer subgraph of the record with four vertices removed was only sampled. The previous exclusion for three removed vertices cannot be extended on this evidence.
* For G, three radius-three balls left 1,874 unresolved representatives. Two radius-four balls left 255 of 270. When deleting four orbits of size six, a second pass on 5,293 difficult classes left 4,008 unresolved with 20,000 states per class.
* Direct deletions and pairing of vacancies in the two alternative 380-vertex parents gave no improvement in 449,583,085 tests. For 51 expanded graphs on 374 through 382 vertices, 11,096,232,624 deletion tests gave no improvement. Both counts include repeats. The weighted group search also left 171 capped runs. These experiments supply starting points and no general exclusion.

## Evidence and limitations

The archives separate the three mathematical restrictions from experiments that still contain open cases. The first three have a checksum manifest and instructions for both log checks and longer computations.

| Archive | Contents |
|---|---|
| [Local repairs](local-repairs.zip) | Statement, algorithms, graph, permutations, source, residual lists, logs and orbit-count audit |
| [Symmetry](symmetry-extended.zip) | Quotient reductions, source, group data, input checksums, logs, audits and reproduction scripts |
| [Paired cycles](core-extended.zip) | Induced case, pair stabilizers, searches with one to three extra edges, controls and audits |
| [Exploratory searches](search-materials.zip) | Selected code, 56 checked starting graphs, commands, logs and unfinished cases |

Read each archive's README after extraction. The log audits check arithmetic, partition coverage and reported counts. They cannot by themselves validate the search implementations. The consolidated scripts were assembled from the separate runs. I checked the archived evidence from fresh extractions, including the 56 starting graphs. I have not rerun every consolidated script end to end. Full regeneration of the largest results takes substantial compute and uses the dependencies named in the archives. The results are computer-assisted and await independent review. No claim of novelty is made.
