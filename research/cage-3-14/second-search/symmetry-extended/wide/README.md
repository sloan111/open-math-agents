# Orders 15 and 16

These are extensions of the semiregular action calculation in the strong directory. A semiregular group acts freely on vertices. It can still contain involutions that interchange the ends of edges.

The [21-orbit extension](add21.md) subsequently excludes the 21-vertex quotient too.

## Claims and reductions

Let X be a simple cubic graph on at most 370 vertices with girth at least 14. All three statements concern subgroups of Aut(X).

1. Every cyclic subgroup acting freely on the vertices has order at most 14.
2. Every subgroup acting freely on vertices and without inversions of edges has order at most 14.
3. A subgroup acting freely on the vertices of order greater than 14 would have order 16. Its quotient would have 21, 22 or 23 vertices, of which at least three have an odd number of incidences to their own orbit. In the case of 22 vertices this lower bound is four.

For orders at least 17 see the strong directory. The only group of order 15 is cyclic, and the quotient has even order n in {18,20,22,24}. Odd-order groups have no edge inversions. For order 16 the quotient has 16 through 23 vertices. Through order 20 we use all the matrices previously generated in the strong search, now applying the precise bound on each coordinate of the projected tree for 15 or 16.

For larger n, the cut argument still excludes every bridge except a singleton cut. The audit checks the inequalities directly. Use the same kernel construction. An ordinary decoration puts a subdividing vertex on an edge with a terminal attached to it carrying two diagonal incidences, at cost two. The other decoration is a subdividing vertex with one diagonal incidence, at cost one. Let h be the number of these latter vertices. The parity of h is the parity of n.

* With no odd diagonal, generate all matrices for n=22,24. The code still allows the two diagonal incidences at a terminal to be two inverted edges whenever the group permits this.
* For order 16 also generate n=21,23 with h=1 and n=22 with h=2. Use all 14 groups of order 16 on these rows. These searches deliberately allow further inverted edges at vertices with two diagonal incidences.

The absence of a complete labelling proves statements 2 and 3. For statement 1 it remains to see why a cyclic group of order 16 cannot have three or more odd diagonals.

## A spacing restriction

In a cyclic group of order 16 every single diagonal incidence has the same label z, the central involution. Even a general group with a unique involution has this property. Two diagonal incidences at one vertex cannot both have this label in a simple lift.

Write S for the vertices with one diagonal incidence. A path of ordinary edges of length d between two distinct members of S gives a closed walk in X of length 2d+2. Lift the path, traverse the edge labelled z, return along the translate of the path in reverse, and take the edge labelled z at the start. Centrality ensures closure. The same argument works with an ordinary nonbacktracking return path from one member of S to itself. In both cases the walk is nonbacktracking, including at the junctions, because the first and last steps of the path are ordinary and the joining steps are the single incidences. A nonempty closed nonbacktracking walk contains a cycle of at most its own length. Hence both kinds of path are impossible for 1 ≤ d ≤ 5.

In particular the radius-two balls about the vertices of S, omitting the single incidences, are disjoint trees. Each has one root, two neighbors and four vertices at distance two. An identification or extra edge in a ball would give a nonbacktracking return of length at most five. An overlap or an edge between balls would give a path of length at most five between roots. This also excludes loops and parallel edges inside the balls. The four boundary vertices send eight incidences to the outside. Counting these incidences gives

    8h ≤ 3(n − 7h),   hence 29h ≤ 3n.

Since n ≤ 23, h ≤ 2. This proves statement 1. In particular a subgroup of order 16 as in statement 3 must have more than one involution.

## Inputs, enumeration and log checks

The connected simple cubic inputs through order 20 and their independent labelled counts are in the prime calculation. For orders 22 and 24 the files are from [House of Graphs](https://houseofgraphs.org/meta-directory/cubic). The download script and SHA-256 list identify the files. The audit checks all degrees, connectivity, exact distinct canonical adjacency matrices and the sum of n! divided by automorphism group sizes against the labelled recurrence from the prime calculation. The 22- and 24-vertex files contain 7,319,447 and 117,940,535 simple graphs, respectively.

The program raw.cpp retains all cubic kernels through 14 and all bridgeless kernels through 20. For a larger bridgeless kernel, use the simple input at its order or insert a double edge into a smaller bridgeless kernel. Iterating this operation down to order 20 suffices, since every larger nonsimple bridgeless cubic kernel contains a double edge. A one-edge loop would force a bridge. The exceptional triple edge has order two. A double-edge insertion replaces an edge by a path of length three with its middle edge doubled.

The ordered decorations go on the resulting kernel edges. The cycle alternative is generated separately, with one single diagonal chosen as starting point if h is positive. The generator checks the projected walk bound before canonicalizing, since this bound is independent of vertex order. The stored keys include the complete neighbor lists after relabelling. Identical rows in distinct pieces would only repeat label tests.

The audit compares the number of tested expansions with the numbers of kernels and decoration placements. With e kernel edges, h single decorations and d double decorations there are binomial(e+h+d−1,h+d) times binomial(h+d,h) placements. For kernels of order at least 20, account separately for further insertions on each of their edges. The script also checks all input row counts, group ranges, source partitions and solver partitions. It requires zero complete assignments from every run.

| n | h | Rows after the projected tree test and local duplicate removal |
|---:|---:|---:|
| 21 | 1 | 129,748 |
| 22 | 0 | 1,334,039 |
| 22 | 2 | 9,907,430 |
| 23 | 1 | 100,282,551 |
| 24 | 0 | 9,079,242 |

The stored caps for n=22 with h=0 allow order 16. The order-15 solver additionally filters those rows. The independent replay of the earlier semiregular computation and the audits here serve different purposes. None of this is a formal verification or a proof that X cannot exist.
