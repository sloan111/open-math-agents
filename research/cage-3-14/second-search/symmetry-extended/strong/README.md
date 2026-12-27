# A bound on semiregular groups of automorphisms

**Computer-assisted result.** Suppose X is a simple cubic graph of girth at least 14 on at most 370 vertices. If a subgroup G of Aut(X) acts freely on vertices, then |G| ≤ 16. An action is free on vertices, or semiregular, when every nonidentity element fixes no vertex. Edge reversals are allowed. This bound does not apply to arbitrary groups with vertex stabilizers. It does not establish existence or nonexistence of X.

The two searches described in this archive use the same projection principle. The cyclic search in the prime directory handles all prime orders from 17 upward. The present search deals with general groups and independently repeats the prime label searches. The two computations share the projected walk count code, nauty, and the simple cubic graph inputs. Neither has been independently peer-reviewed or formally verified.

## Why the group list suffices

The edge-rooted Moore tree in X has 254 distinct vertices, as proved in the prime directory. Thus X is connected. Suppose a semiregular subgroup has order at least 17 and take a subgroup of it minimal by inclusion subject to that lower bound. Its action is still free. Write m for its order and n for the number of vertex orbits. Then 254 ≤ mn ≤ 370, mn is even, and n ≤ 21. In fact n ≤ 20, since n=21 would require m=17 and mn odd.

If m is prime use the prime search. For composite m there is no prime divisor p≥17, since the subgroup of order p would be proper. If a Sylow p-subgroup has order at least 17, then the group is itself a p-group. Such a group has subgroups of all smaller p-power orders, so m can only be 25, 27, 32, 49, 121, or 169. Otherwise m divides 16·9·5·7·11·13. This is a finite list, including a check at n=1.

The program groups.g uses the GAP Small Groups Library for the 63 arithmetically possible composite orders. It discards a group only upon finding a proper subgroup of order at least 17. For solvable groups it examines representatives of maximal subgroups. For other groups it uses Sylow normalizers and selected two-generator subgroups. Missing a witness merely increases the number of groups tested. There remain 120 multiplication tables and 444 pairs of a group type and an admissible n, all with n≥2. The largest retained m is 169.

## Describing every orbit structure

Use the symmetric matrix A whose ij entry counts neighbors of a vertex in orbit i belonging to orbit j. The action is transitive on each orbit. Equal orbit sizes give symmetry, and each row sums to 3. Its off-diagonal edges, with multiplicity, form a connected graph on n vertices. A diagonal entry records all incidences leading back to that vertex orbit. The projected tree bound from the prime directory works verbatim for A, even when an edge is reversed. Each position of the tree is counted by its ending orbit. At each step one excludes the single reverse incidence. The maximum coordinate h must be at most m. The generator uses the largest arithmetically allowed m for each n, and the label search applies the precise m.

For n≤12 grow connected matrices, filling one incidence at a time at a deficient vertex. Allow a single diagonal incidence, a link to any other deficient existing vertex or a link to one fresh vertex. Every completion can be ordered in this way. On isomorphic partial states the choice of deficient vertex can change, since all ways of filling it are tried. Using nauty on colored incidence graphs provides a relabelling. The actual multisets of neighbors in the resulting order serve as exact keys. Hash tables compare keys for equality.

For larger n a degree bound makes the following kernel decomposition practical.

### The cut inequality

Suppose a bridge in the off-diagonal multigraph separates a set of s orbits. In X, removing the m edges that lift that bridge leaves a graph on ms vertices on this side, of minimum degree at least two and average degree d=3−1/s. Necessarily

    ms ≥ 2 ∑_{j=0}^6 (d−1)^j.

Here is a proof of the irregular Moore bound in the form used. Start on a uniformly random oriented edge of that side and walk without immediate reversals, choosing uniformly at each step from the d(v)−1 choices. The uniform distribution on oriented edges is stationary because each has d(v)−1 possible incoming transitions, each of probability 1/(d(v)−1). For a fixed starting edge and j further steps, the number of continuations equals the expected reciprocal of a continuation's probability. By Jensen's inequality its average over starting edges is at least the exponential of the mean log reciprocal. Stationarity makes this mean j times the size-biased average of log(d(v)−1). By convexity of x log(x−1) on x≥2, that average is at least log(d−1). The paths of lengths 0 to 6 from the two ends, excluding the central edge, have distinct endpoints by the girth assumption. Summing the bounds proves the displayed inequality, including for a disconnected side.

One borderline case uses the exact degree proportions in the same argument. For s=8, the stationary probability of being at a degree-three vertex is 21/23. Hence the growth factor can be taken as 2^(21/23), which exceeds 47/25 since (47/25)^23 < 2^21. The simpler average-degree factor 15/8 alone falls just short when n=16 and m=23.

For 13≤n≤20 these bounds exclude any side with s=2 or 3. For 15≤n≤20 they exclude every smaller side with 2≤s≤⌊n/2⌋. The short script cuts.py checks all these comparisons over rationals.

### Generating from kernels

Delete the vertices of off-diagonal degree one. Each has two diagonal incidences. A remaining vertex of degree one would have had one or two deleted neighbors. It and those neighbors would give a bridge side of size two or three. A remaining isolated vertex is impossible by connectivity and n>4. The remaining graph has degrees two and three. Every degree-two vertex has either one diagonal incidence or one attached terminal with two diagonal incidences. These decorations cost respectively one or two vertices, counting the vertex of degree two itself.

If there is no degree-three vertex the remainder is a cycle, which the generator treats separately. Otherwise suppress the vertices of degree two and keep the cubic kernel. Each edge is expanded by an ordered sequence of the two decorations, in all possible ways with the required total order. For n≥15 the kernel is bridgeless. A kernel bridge would separate two sides both containing at least two original quotient vertices. A single kernel vertex on one side would need a loop using its other two incidences. Such a loop must be subdivided in a genuine kernel of this form since an unsubdivided loop would already have given a deleted degree-one vertex.

For kernels through order 14 use the full cubic multigraph recursion described in the prime directory. For larger orders only bridgeless kernels are needed. They cannot have loops because the remaining incident edge of a loop vertex would be a bridge. Removing a double edge and joining the other two incidences of its endpoints preserves connectedness and bridgelessness. Indeed a bridge in the new graph would correspond to a bridge in the old graph, possibly at an end of the replaced path. Thus inverse double-edge expansions of smaller kernels together with the simple bridgeless inputs suffice. At order 20 the kernel allows no further decoration, so the projected tree test can be applied immediately. For orders 13 and 14 the program also retains the possibilities with bridges.

The 32,184,700 distinct projected matrices retained across all n include 26,221,721 at n=20. These counts include many with no viable labelling. For every n the histogram of h for matrices with no single diagonal incidence agrees exactly with the corresponding histogram of ordinary bases in the separate cyclic enumeration.

## Lifting the quotient

Identify each orbit with G, with the action by left multiplication. Every edge between distinct orbits is represented by a right multiplier x, with inverse multiplier in the reverse direction. Discovery edges have multiplier 1 after choosing the coordinates of each newly reached orbit. Within an orbit a single incidence uses an involution. Two incidences use either a pair of distinct involutions or an element and its distinct inverse. In the latter case the element must have order at least 14, since its edges form cycles of that length. The solver tries both kinds. An immediate repeat of the same neighbor is caught by the same tree test as a short cycle.

The program may permute the order of discovery and shares equal initial edge sequences. On non-discovery edges it considers representatives under automorphisms of G fixing the previous multipliers. These preserve the isomorphism class of the lift. The automorphisms are constructed by extending generator images, checking distinctness and all right generator transitions. In the large-automorphism fallback it uses inner automorphisms only. Using a smaller subgroup at this step can increase the work. For an inverse pair the two orientations are interchangeable. Choosing the smaller orientation and discarding any multiplier carried to a smaller one preserves at least a lexicographically minimal representative.

After inserting an edge orbit, grow the depth-six trees about one representative edge. A collision rules out the branch. Any new short cycle must contain an edge of this orbit, and left multiplication carries that edge to the tested representative. Every full assignment would produce an explicit graph. No full assignment was reached.

For three of the four parts of n=20, m=18 the solver has an extra filter. If walks of length ≤6 from orbits a and b starting at identity end at a common orbit with products g and h, the candidate multiplier x=g h⁻¹ for an edge a to b is forbidden. There is already a walk of length ≤12 from (a,1) to (b,x), since the second walk translated to start at x ends at xh=g. This rules out a new simple edge of girth at least 14. All remaining choices still undergo the original tree check. On 24 comparison cases the counts of accepted partial assignments and recursive visits agreed between the two implementations. The programs do not count rejected trials the same way.

## Reproduction and scope

The archive's root guide explains how to run the checks. The count of 498 complete segments includes 39 prime cases and 444 composite group cases, with the five cases at n=20, m=18 each split into four disjoint row congruence classes. The archive includes the corresponding logs. A positive control using group 48.18 on eight orbits returned two isomorphic 384-vertex examples. This larger order is outside the target.

Work conducted using Codex with GPT-6. The computation relies on correct execution of the supplied code, nauty, and the GAP Small Groups Library. The reductions restrict automorphisms and leave the [explicit graph problem](https://lefttosolve.com/cs/p/cage-3-14) unresolved.
