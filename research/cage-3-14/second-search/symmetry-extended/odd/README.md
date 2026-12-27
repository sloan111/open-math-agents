# Odd-order subgroups, including actions with fixed vertices

**Claim.** Every odd-order subgroup of the automorphism group of a simple cubic graph X of girth at least 14 and order at most 370 has order at most 15. In particular, the odd part of the order of an individual automorphism is at most 15. This result does not bound the odd part of the order of the full automorphism group by 15.

This computer-assisted conclusion uses the free-action result from the prime and strong directories. We use the same counts and group inputs as those calculations, and an additional enumeration below.

## Reduction to five orders

X is connected and has order N between 254 and 370 by counting the two depth-six trees on an edge. Write H for an odd-order subgroup. The stabilizer of a vertex acts faithfully on the three neighbors. Indeed, a member in the kernel fixes an edge pointwise. It fixes both other neighbors at either end since its order is odd. Propagation along edges fixes the whole graph. Thus a vertex stabilizer in H has order 1 or 3, and the order of H divides 3N. Every subgroup of order coprime to 6 acts freely. By the earlier calculations it has order at most 16. Consequently primes in H other than 3 belong to {5,7,11,13} and occur to the first power only.

We show that it suffices to exclude subgroups of the following orders.

    21, 27, 33, 39, 45

If 27 divides the order of H, a Sylow 3-subgroup has a subgroup of order 27. Otherwise write the order as a power of 3 of exponent at most two, times a product of distinct primes at least 5. This product divides N, so it is at most 185 since N is even. There are at most two such primes.

Suppose there are two, p < q. A subgroup of order pq would act freely, which is impossible. In particular neither Sylow subgroup can be normal, since otherwise their product would be a subgroup.

* At order 3pq the number of Sylow q-subgroups must be 3p. For the listed primes the congruence 3p = 1 modulo q forces p = 5, q = 7. Then the number of Sylow 5-subgroups must be 21. Their 84 nonidentity elements together with the 90 elements of order 7 exceed the order 105.
* At order 9pq, N is a multiple of 6pq. In the specified interval this leaves only N = 330 and (p,q) = (5,11). The nonnormal Sylow subgroups would number 45 for prime 11 and 11 for prime 5. Their 450 + 44 nonidentity elements leave no element of order 3 in a group of order 495.

With one prime p the order 3p is already on the list or at most 15. At order 9p the Sylow p-subgroup is normal by the congruence and divisibility conditions. If p ≥ 7, multiply it by a subgroup of order 3. For p = 5 the order is 45. This proves the reduction without requiring a solvability theorem.

## Structure of a nonfree action

Fix one of the five orders m and put r = m/3. The free case was already excluded. There are n orbits of size m and h ≥ 1 of size r. A vertex in a smaller orbit has a stabilizer transitive on its neighbors, so all three neighbors belong to one orbit. Two such smaller orbits joined to one another would already form a whole component of size at most 2r. A single orbit of odd cardinality cannot support a cubic component either. Thus each smaller orbit meets one regular orbit, with precisely one incidence at each vertex of the latter.

Two smaller orbits cannot meet the same regular orbit. Otherwise those three orbits would contain the subdivision of a cubic bipartite multigraph on 2r vertices. Its parallel edges or cycles of length at most six would lift to cycles of length below 14 in X. A simple cubic graph of girth at least eight needs at least 30 vertices by the edge-rooted tree count. This leaves only r = 15. At order 45 both Sylow subgroups are normal, so the group is abelian. The two partitions of the shared regular orbit into triples would be the cosets of two order-three subgroups. If they are the same the multigraph has parallel edges. If different, each coset of the order-nine product gives a complete bipartite graph with parts of size three, also impossible.

The regular orbits therefore form a connected multigraph R on n vertices, with h distinct marked vertices of degree two and all other vertices of degree three. An edge of R corresponds to a full orbit of edges in X. Odd order prevents an inversion. Each mark contributes one extra incidence to its own smaller orbit. The orbit count gives

    N = 3rn + rh,     1 ≤ h ≤ n,     n−h even.

The last parity follows from the degree sum. The largest possible n is 17. Suppress the marked vertices to obtain a connected cubic multigraph on b = n−h ≤ 16 vertices, allowing parallel edges and loops. When all vertices are marked the only possibility is a cycle.

## Enumeration and lift test

The kernel input uses the simple cubic graphs validated in the prime calculation. The file kernels.cpp generates the connected cubic multigraphs through 16 vertices by the same inverse loop and double-edge operations as in that calculation. It keeps all of them, including those with bridges. The counts agree through order 16. Put h subdivisions on the 3b/2 distinct edges with repetitions allowed. This gives a multiset coefficient of binomial(3b/2+h−1,h). The program all.cpp also includes the cycle case once.

The projection matrix A has row sum three. At a smaller orbit, all three entries in the neighbor list give the same regular orbit. The opposite row has just one such incidence. For a specified target orbit use its indicator as the initial column vector. The next vector is obtained by multiplication by A. For step two subtract three times the initial vector after multiplication. At each later step subtract twice the vector from two steps earlier. This counts nonbacktracking walks into the target by their starting orbit. The two endpoint rows of the sum for lengths 0, 2, 4, 6 count the projected vertices in the two depth-six trees on an edge, by the same cancellation as in the free-action computation. Reject a count larger than the target orbit size, m or r. This calculation uses the directed incidence counts, including the multiplicity three at a smaller orbit.

On each regular orbit use group elements with the left action. Each oriented ordinary edge has a right multiplier. A loop has its inverse in the opposite direction. Set a discovering edge's multiplier to the identity by choosing coordinates on the newly reached orbit. At a marked vertex, the edges to the smaller orbit partition its regular orbit into triples. In the chosen coordinates these are the left cosets gK of some order-three subgroup K. Choosing a generator of K specifies the partition. Each node of the stored prefix tree indicates an ordinary edge or the attachment of one such partition.

Use all multiplication tables for each group order from GAP. For a multiplier or generator, only a representative under automorphisms fixing the earlier choices is needed. For a loop or a generator there are also two inverse orientations. A least representative among the union of the two orbits survives both tests. For a loop, a multiplier of order below 14 is impossible. Actual insertion of each edge orbit is followed by a depth-six tree test at a representative edge. Every new short cycle contains an edge just inserted, and transitivity on the inserted edges transports it to this test. A successful leaf would write a graph and end the process.

## Cyclic check and controls

For a cyclic group there is only one subgroup of order three. Its fixed vertices are exactly those in the smaller orbits. Two distinct fixed vertices have distance at least seven. Otherwise their unique shortest path would be fixed pointwise, contrary to the faithful local action. The disjoint closed balls of radius three about them give 22rh ≤ N. This leaves eleven triples (r,n,h), with h at most two. In particular the marked vertices cannot be adjacent. A second calculation in odd.cpp uses distinct edges for the subdivisions and additive shifts modulo m. It reproduces the projected counts in all one-mark cases. Both computations use the same basic tree traversal code.

Four positive controls lower the girth requirement to 10, with projection and local search depth four. Two use the cyclic procedure. Two use the full group procedure. The separate checker recomputes degrees, simplicity and girth on the resulting graphs of orders 96, 110, 112 and 140. These graphs are controls only. The short audit checks the arithmetic case list, kernel and placement counts, multiplication tables and group coverage. As with the other exclusions, validating the actual searches requires rerunning them. The programs have not been formally verified or independently peer reviewed.
