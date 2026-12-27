# Consequences at order 15

Consider a group H of order 15 acting on X. It is cyclic by Sylow's theorems. Its free action was excluded in the general calculation. Thus the argument for cyclic groups in the odd-order calculation applies with r = 5. There are n regular orbits of size 15 and h orbits of size five, with 1 ≤ h ≤ 3. Their vertices are all fixed by the same subgroup of order three. The marked vertices in R are as defined in the main calculation.

## Separation of marks

There is no nonempty nonbacktracking walk of length at most four in R between two marks, possibly the same mark. Lift such a walk and adjoin at both ends the edges to the smaller orbits. This would be a nonbacktracking walk of length at most six between two fixed vertices. It cannot repeat any vertex by the girth condition, and different fixed vertices are too far apart. It follows that the three levels of each radius-two tree from a mark contain 1, 2 and 4 distinct regular orbits, and these trees are pairwise disjoint.

## The bipartite case

Every group of odd order preserves the two colors. If a and b of the smaller orbits are on the two respective sides, equality of color class sizes implies a and b agree modulo three. With one to three smaller orbits the possibilities are (1,1), (3,0) and (0,3). The latter two are impossible. They require three radius-two trees with all marks in the same color, giving 15 regular orbits in that color alone and hence at least 225 vertices on one side.

For (1,1), join the marks by an extra edge in R. This is a connected cubic bipartite multigraph on n vertices with n in {18,20,22,24}. Conversely start with the full multigraph lists from the bipartite search, before any projection filter, and try removing each edge. A connected cubic bipartite graph or multigraph has no bridge by the degree sum on the two parts of a putative bridge side. The program bip.cpp marks the two endpoints of each removal and runs the additive cyclic calculation in odd.cpp with the reduced size-five orbits. The projected test and the full edge checks both include these smaller orbits.

Thus there is no subgroup of order 15 in the bipartite case. Together with the odd-subgroup result and the separate bipartite exclusions at primes 11 and 13, this gives **order at most nine for any odd-order subgroup in the bipartite case**.

## Three smaller orbits with no color restriction

The three disjoint trees require at least 21 regular orbits. Since 15n + 15 is even and at most 370, n is 21 or 23. In R remove the three marks and their six immediate neighbors. There are twelve leaves of the trees now of degree two, and either zero or two additional vertices of degree three.

First separate all components consisting only of degree-two vertices. Each is a cycle, allowing loops and double edges. List cycle lengths in nondecreasing order. When n = 21 these use all leaves. When n = 23 the two additional vertices must lie in the same remaining component by parity of the degree sum. Suppressing the leaves gives either three edges between the two vertices or two loops and one ordinary edge. Distribute the remaining leaves as subdivision counts. For three parallel paths sort the counts. In the other case sort the two loop counts.

For each resulting pattern, assign the ordered leaf positions to the twelve leaves. First occurrences of the three trees are ordered, as are first occurrences of the two parents in each tree and of the two leaves at each parent. This uses only permutations preserving the three marked trees. There are 12! / (3! × 2³ × 2⁶) = 155,925 assignments. The script checks this and the partition counts. The projection bound automatically eliminates disconnected choices since each component would have to account for 254 vertices. Each accepted row is also checked for connectedness.

The program shape.cpp tests the resulting inputs with the same cubic lift and coset construction. Its exclusion is restricted to h = 3. It does not settle the nonbipartite cases h = 1 or 2.

## Limiting the graph orders for an order-15 action

The remaining actions have one or two smaller orbits. In the notation above, the equations give n = 17, 19, 21 or 23 when h = 1 and n = 18, 20, 22 or 24 when h = 2. We exclude n ≤ 22 by two calculations.

For n = 17 or 18 use all 204,638 connected cubic multigraphs on 16 vertices, and subdivide one or two distinct edges to give the marks. The two marks cannot be neighbors. The additive label calculation is the same as in the cyclic check. For n between 19 and 22 we use the following reductions.

### Bridges and loops

If a bridge of R separates regular orbits, delete the 15 edges corresponding to it in X. Each side includes its own smaller orbits. In the smaller side with v vertices, the minimum degree is at least two and the average is 3−15/v. By the [irregular Moore bound used earlier](../strong/README.md) we need

    v ≥ 2 Σ (2−15/v)^j,   j = 0 through 6.

Among multiples of five between 15 and 185 inclusive only v = 15 qualifies. This is one regular orbit. The corresponding vertex in R has a loop, its other edge is the bridge, and it is unmarked. Conversely, a regular vertex of R with a loop must be of this type.

Remove all loop vertices. Every remaining vertex has degree two or three. A vertex of degree one would have been marked with a deleted neighbor or unmarked with two deleted neighbors. Its side of the incident bridge would have size 35 or 45, with more than 15 vertices on the opposite side too. No isolated vertex can remain by connectivity and the order. Each degree-two vertex is either a mark or carries one deleted loop vertex.

Suppress all degree-two vertices. As in the earlier free-action calculation, the cubic kernel, when present, is bridgeless. Indeed any kernel bridge would give a bridge of R with more than one vertex on either side. A side consisting of one kernel vertex would need a loop on that vertex, necessarily subdivided since we already removed all loops.

### Decorations

Represent a mark by s. Represent a vertex with an attached loop vertex by d. A loop must have shift of order 15 to give girth at least 14. A loop vertex cannot be at distance l ≤ 3 from a mark in R. Travel from the mark to that vertex, travel five times around the loop, then return along the path in reverse. The shift is five times a generator, which lies in the unique subgroup of order three. Consequently the lifted endpoints at the mark are joined to the same vertex of a smaller orbit. Closing via that vertex gives a nonbacktracking closed walk of length 2l + 7 ≤ 13, a contradiction.

Consecutive d decorations are also impossible. The projected count for dd in the [short-chain check](../wide/add21.md) is 32, above 15. This particular check needs only the two ordinary loops and their connecting path, so it is unaffected by the smaller orbits. Consecutive marks are excluded by separation. These restrictions rule out a decorated cycle without a cubic kernel. On a cubic kernel we must choose distinct edges for all decorations. Two marked edges cannot share an endpoint. An edge for a d also cannot touch a marked edge, by the loop-distance argument.

Thus a kernel on k vertices uses h pairwise disjoint edges for marks. Select (n−h−k)/2 of the edges disjoint from the marks for d. The programs check_counts.cpp and check_counts18.cpp count these choices separately, using intersections of bit sets and a deletion test for bridges on small kernels. Their totals agree with the projection and assignment runs. All kernel lists are the same ones used in the wide calculation, including the bridgeless inputs through 20 vertices.

### Consequence through n = 22

The only possibilities left for a subgroup of order 15 are nonbipartite graphs of order **350** with five vertices fixed by the order-three subgroup, or order **370** with ten such vertices. In conjunction with the odd-order bound, every odd-order subgroup on any other order has at most 13 elements.

## One smaller orbit at order 350

Here n = 23. The same bridge argument applies. In a kernel K on k vertices there is one mark on an edge and d = (22−k)/2 loop attachments. As in the larger free-action enumeration, there are two sources for K at k = 22.

* Use all connected simple cubic graphs on 22 vertices and discard graphs with bridges.
* Take each bridgeless kernel of order 20, and insert a double edge into each of its 30 edge positions in turn. The logs call this source 24. The resulting order is 22. A nonsimple bridgeless cubic kernel of this order has such a double edge, and suppressing its two endpoints leaves a bridgeless kernel of order 20. Repetitions are allowed.

For a mark subdividing edge uv the union of the two open neighborhoods of u and v in K must have six vertices. Indeed u,v and their other four neighbors must be distinct by the radius-two tree test. No other edge incident with u or v is changed by a loop attachment. Precisely five edge positions are incident to u or v when the test passes. Choose d of the remaining 3k/2−5 positions for the attachments.

The program one.cpp evaluates the complete projected tree test one target at a time. The accelerated implementation uses the same recurrence with one 16-bit lane per starting orbit. Each of the three columns of neighbor indices selects one preceding entry per lane. A step adds the three values and subtracts the contribution of immediate reversals. The largest possible total over even lengths up to six from one vertex is 127, so 16 bits suffice. Only the actual orbits take part in the comparison. A scalar computation checks all survivors and a sample of rejections. Compiling the accelerated implementation without AVX-512BW uses the scalar path throughout. Both implementations then use the same additive search.

All assignments failed. A subgroup of order 15 could therefore occur only at order 370 with two orbits of size five.

## Direct comparison of scalar and accelerated paths

The first batch of simple kernels at order 350 was also run through singlefast.cpp. The two runs agreed on all counts below. The file one.cpp is the scalar implementation. Compile it as onescalar for the consolidated script. The comparison is optional.

    ./odd/onescalar 23 0 8 22
    ./odd/singlefast 23 0 8 22

| Count | Both runs |
|---|---:|
| Accepted mark choices | 25,450,072 |
| Through projected tree check | 29,138 |
| Prefix tree nodes | 437,573 |
| Solver states reached | 1,952,219 |
| Shift attempts | 20,507,041 |
| Solutions | 0 |

The accelerated source was used for orders below 20 of the kernel and for the nonsimple order-22 kernel source except its third part (index two). This split is encoded by dispatch.sh. For each batch the raw logs include the source and partition. Only the accelerated batches have the skip and checked counters.

At order 370, in pilot batches, a version computing only the two smallest target columns in vector form and testing all survivors by the scalar code was compared with pair.cpp, which uses the vector check on all columns. Both used partition 0 out of 256. These figures agree between the two versions, and are separate from any main run. Compile pair.cpp without AVX-512BW to do the same tests entirely in scalar form.

| Source | Placements | Through projection | Shift attempts |
|---:|---:|---:|---:|
| 22 | 3,250,097 | 11,300 | 15,185,332 |
| 24 | 18,346,092 | 11,595 | 14,774,576 |
| 20 | 10,701,140 | 5,668 | 4,267,262 |

## Two smaller orbits at order 370

Now n = 24 and h = 2. The kernel order again satisfies k = 22−2d. The same sources apply. Check each pair of edges proposed for the marks. Each edge must give a six-vertex set as above, and these sets must be disjoint. The marks cannot be neighbors or have a common neighbor, so they subdivide disjoint edges. The two sets are precisely the two trees without their roots. The tests exclude an edge between endpoints of the two marked edges. Consequently there are exactly 3k/2−10 positions available for d loop attachments. The code in pair.cpp generates combinations from these positions and performs the projected tree test followed by the additive search. We allow repeated tests of equivalent graphs.

An independent count is in check_last.cpp. The bridge check tests whether the union of the fundamental cycles of a spanning tree covers all edges, for the sources requiring bridge detection. For each edge it checks whether both endpoints have three distinct neighbors and the two neighborhoods have empty intersection. For a possible second mark, exclude edges having an endpoint within two steps of an endpoint of the first edge. This uses bit sets of nearby edges. Its counts of single choices and compatible pairs can be compared with the direct checks before enumerating loop attachments. The code skips a choice count if there are fewer edge positions than the total number of required decorations.

All the remaining cases at order 370 failed. **No subgroup of order 15 is possible.** The bound on every odd-order subgroup is therefore 13, including actions with fixed vertices. This bounds the odd part of each individual element order. A solvable subgroup has a Hall subgroup of odd order, so the bound also applies to the odd part of the order of any solvable subgroup. The argument need not apply to the full group if it is nonsolvable.
