# Allowing pair swaps in the induced subgraph

The main proof starts with 192 vertices forming disjoint cycles. It adds a new terminal at each of 96 disjoint pairs. Write H for this 288-vertex graph. In this extension a group must act freely only on the **192 vertices on the cycles**. It may stabilize a terminal while interchanging the two vertices in its pair. No action on any vertex outside H is assumed.

Under this weaker symmetry hypothesis, the same obstruction holds for the group orders verified by the accompanying audit. A graph of girth at least 14, cubic and simple, on at most 370 vertices cannot contain the indicated H as an induced subgraph. The proof uses the packing and completion arguments in [the first calculation](../shells/README.md). This section explains the additional cases.

## Permitted actions

An action free on the cycle vertices has order dividing 192. Among orders at least 24, it suffices to test 24, 32 and 48. A group of order 64, 96 or 192 contains a subgroup of order 32, by Sylow's theorem and the subgroup orders in finite 2-groups. If the action on terminals is free as well, use the first calculation. In any other case, an element fixing a terminal must swap the two vertices it joins. The stabilizer then has order two.

Label each cycle-vertex orbit by a copy of the group with its regular left action. The pairing induces an equivariant involution on these vertices without fixed points. It either pairs two distinct orbits, or it pairs vertices in the same orbit by a right multiplier of order two. In the first case choose the coordinates of the second orbit to make the pairing multiplier the identity. In the second, put one terminal on each unordered pair, for half as many terminals as cycle vertices in the orbit. At least one such single orbit is required in the additional search.

After adjoining this pairing, the remaining 2-factor still corresponds to a symmetric matrix with row sums two. The matrix together with the distinct-orbit pairs must have connected support, subject to the separate small-component check below. Choose the coordinates at each newly discovered orbit, or newly discovered pair of orbits, so the discovering edge has label one. The script checks this discovery order. A self-pairing label in the newly discovered orbit is chosen after fixing that coordinate. All involutions are available up to the residual group automorphisms. Every newly installed edge orbit capable of closing a cycle, including a self-pairing after a discovery edge, is checked by growing both trees of depth six about an edge. For a new self-pairing it suffices to test one edge to a terminal. The action carries that edge to all terminal incidences in that orbit, with the involution exchanging the two incidences of each pair.

Each component of H contains at least 80 cycle vertices by the same edge-rooted counting argument as before. With a disconnected quotient the only possible sizes over two quotient components are 96 and 96, as both must be multiples of the group order. The first calculation handled the all-paired cases with 96 cycle vertices for orders 24 and 48. For order 32, three orbits of size 32 force a single orbit. The small checks here exclude all three orders with at least one single orbit. The larger runs check the actual connectedness of every complete graph too.

## Independent shape counts

For p distinct-orbit pairs and s single orbits, fix those pairs and count symmetric nonnegative matrices with row sum two on the 2p + s indices. A recursion assigns the upper triangle and fills the diagonal with the unused row sum. To remove disconnected matrices, subtract by the component containing the first pair, or first singleton if no pair is available. For each possible number of other pairs and singletons in this component, multiply the choices of the labels by the connected count inside the component and the unrestricted count outside it.

The Python audit expands each supplied shape over the permutations of pairs, reversals inside pairs and permutations of singleton indices. It checks pair types and row sums, disjointness of the resulting orbits, the discovery order and the total labelled counts. The numbers of additional shapes for 4, 6 and 8 cycle-vertex orbits are 14, 155 and 2,291.

## Completion stages

For the action on terminal labels in the smallest-tree calculation, map one of the paired cycle vertices by left multiplication and take the unique terminal adjacent to its image. This also works when a group element stabilizes a terminal. The program compares whole tree encodings. The repeated completion search assumes no other symmetry.

| Group order | Completed assignments | Retained rows | Distinct in that order | After packing | After the first unrestricted induced search |
|---:|---:|---:|---:|---:|---:|
| 48 | 7,138 | 4,397 | 1,897 | 122 | 14 |
| 32 | 168,581 | 108,090 | 42,032 | 1,465 | 36 |
| 24 | 1,251,613 | 753,221 | 354,123 | 22,073 | 229 |

Counts in different orders can overlap, including with the first calculation. Only a zero unresolved count after the final pass establishes an exclusion. The program stops if it obtains a graph meeting the requested bound. The computations are subject to the same software and verification limitations as the first result.
