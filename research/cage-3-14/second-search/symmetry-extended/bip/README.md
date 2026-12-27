# A smaller symmetry bound for bipartite candidates

Let X be a simple bipartite cubic graph of girth at least 14 with at most 370 vertices. The search in this directory tests actions of orders 11 through 15 that are free on vertices and preserve both color classes. The order-16 calculation in the wide directory includes all color-preserving free actions since these cannot reverse edges. For higher orders use the earlier semiregular bound.

## Quotients that preserve the colors

A connected regular bipartite graph has equally many vertices of each color. The Moore bound implies X is connected. The quotient by such a group of order m is a connected, bipartite, cubic multigraph on n vertices. It has two colors, no loops, no inverted edges and no diagonal incidences. The search needs even n with 254 ≤ mn ≤ 370. The table gives the ranges and numbers of multiplication tables.

| Group order | Even quotient orders | Group types |
|---:|---:|---:|
| 11 | 24–32 | 1 |
| 12 | 22–30 | 5 |
| 13 | 20–28 | 1 |
| 14 | 20–26 | 2 |
| 15 | 18–24 | 1 |

Order 15 with n=18 is covered by the full calculation in the wide directory. The solver uses the same right multipliers and tests as in the strong calculation. Ordinarily multiple base edges correspond to different shifts.

## Generating the multigraphs through 30 vertices

Use the connected simple bicubic graph6 files from House of Graphs. The exact URLs are in get.sh and checksums are in the wide directory. The generator checks the graph format, degrees, connectedness and bipartiteness. The canonical key is the full list of sorted neighbors in an order supplied by nauty on the support. A key match entails isomorphism even with parallel edges. Every simple input must have a new key.

The sum of n! divided by the automorphism orders of the simple inputs is checked independently. For a fixed ordered bipartition of two sets of size s, count binary matrices with all line sums three by taking one row at a time. If the remaining column sums have a,b,c occurrences of 1,2,3, selecting i,j,k of them with i+j+k=3 leaves counts a−i+j,b−j+k,c−k. Weight this transition by the product of three binomial coefficients. From the total subtract the cases where the component containing a fixed row uses strictly fewer than s rows, counting its choices of rows and columns. The labelled connected graph count is the result times binomial(2s,s)/2, since each connected bipartite graph has two choices for the first color.

Apart from the triple edge of order two, any nonsimple quotient here has a double edge. Delete its endpoints and join the vacated incidences. Their ends have opposite colors and the result is connected and cubic. The inverse operation replaces one edge by a path of length three with a doubled middle edge. At each order through 26 the program retains the full multigraph list for expansion, even when a graph fails the projected tree cap for lifting. It uses all these inputs to generate order 28. For 30 vertices, process the simple 30 inputs, the expansions of simple 28 inputs, and two consecutive expansions from every order-26 input. When both expansions use distinct original edge slots they commute up to relabelling, so one order suffices. The labels at order 30 use a high part with a carry at 10^35 to avoid integer overflow.

## Generating the order-32 quotients for cyclic order 11

Only this final case uses the following reductions. In an abelian lift, a theta with three internally disjoint paths P,Q,R of total length at most six is impossible. The cyclically nonbacktracking walk P Q⁻¹ R P⁻¹ Q R⁻¹ has length at most twelve and identity product. The lift contains a cycle of at most that length. A pair of disjoint double edges joined by a single edge is also impossible. Base the walk around the first double edge at the near endpoint, and transport the walk around the second there along the intervening edge. Their commutator is cyclically nonbacktracking, has length twelve and has identity product.

**Simple quotients.** Two vertices cannot have the same three neighbors, by the theta condition with three paths of length two. Remove the endpoints of a chosen edge. The two old neighbors on each side can be paired across the colors in either of two ways to restore degree three. If neither produces a simple graph there is an already present edge in each pairing. Those two edges share an endpoint, giving two vertices with identical neighborhoods in the original graph, a contradiction.

One can also preserve connectivity. A connected cubic bipartite graph has no bridge, since a single cut edge cannot account for three times the difference between the color class sizes on one side. If removing the two endpoints disconnects the graph, each component must have at least two of the four vacated incidences. There are then two components with two each. A pairing across the components is simple and connected.

Consequently all relevant simple cases arise by cutting two independent edges of a connected simple 30-vertex input, attaching their four ends to two new vertices according to color, and joining the new vertices. If the desired graph has a four-cycle, choose the removed edge on such a cycle. The opposite edge then joins endpoints of the two edges cut in the smaller graph. If the desired graph has no four-cycle, the two cut edges must hit every four-cycle in the smaller graph. The program enumerates the union of these two sets of choices. It counts four-cycles by pairs of vertices in one color class with two common neighbors.

**Nonsimple quotients.** Suppress all double edges simultaneously. The commutator restriction ensures that none of their endpoints are adjacent to endpoints of another double edge. This yields a connected cubic bipartite graph with marked edges for the suppressed paths. It is simple, as follows.

If two edges have the same ends, at least one must be marked. If exactly one is marked, the expanded graph has a theta of path lengths 1,1,3. If both are marked, take an endpoint of the doubled middle edge on one of the expanded paths. There are two nonbacktracking returns of each of lengths two, four and six just around that doubled edge. There are also eight nonbacktracking returns of length six going around both expanded paths, counting both orientations and both choices at each doubled edge. Including the empty walk gives at least 15 returns in the projected even-walk sum at that vertex, exceeding the cap 11. This reasoning covers a further parallel edge as well.

It therefore suffices to mark (32−s)/2 distinct edges of a simple input of order s. There must be at least as many edges as marks, so s ≥ 8. The audit checks the number of choices for every even s from 8 to 30. In the generation programs a surviving row can be repeated across partitions. The solver checks every partition.

## Consequences of the completed runs

The full audit requires zero solutions in all listed cases. With the wide and strong computations, this bounds a free color-preserving subgroup by 10. In particular every prime divisor of the order of Aut(X) is at most 7. Indeed a prime-order element of order p greater than 3 acts freely in a connected cubic graph, since a fixed vertex forces all its at most three neighbors fixed and then the entire graph fixed. An element of odd prime order cannot interchange the colors. Apply Cauchy's theorem.

A subgroup that interchanges the colors need not itself satisfy the order-10 bound. Likewise the bound on prime divisors is not a bound on the full automorphism group order. No assertion of nonexistence of X follows from these tests.
